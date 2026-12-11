#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
兜来米金融 · 每日复盘引擎（定时任务：本地 19:30 / 云端 08:15）
=========================================================
汇总当日投喂（feed_index.json）+ 拉取当日盘面（signals.json /
golden_diamond.json / market.json 可选）→ 交叉分析 → 输出后市预测。

产出:
  output/feed_review_<T>.json      — 完整复盘（含当日投喂、盘面摘要、交叉分析、预测）
  output/feed_review_latest.json   — 前端「每日复盘」页动态加载的最新版

🔴 日期口径（2026-09-16 用户拍板 · 见 review/check_review_dates.py）：
  · **文件名 <T> = 复盘日 = data_date**（该份复盘在复的那一天，也是本脚本默认取到的 signals 数据日）
  · **for_date（指引日）= 复盘日的下一交易日**，由 market_calendar.next_trading_day(d + 1) 计算（跳过周末/节假日）
  · 两者一律由脚本产出，**禁 agent 手写**（`for_date` 此前全仓无人生成 → 历史件该字段全缺/漂移）

用法:
  python daily_feed_review.py                 # 跑当日（date=最新交易日）
  python daily_feed_review.py --date 2026-08-26
  python daily_feed_review.py --no-feed       # 无投喂时仍输出盘面复盘
"""
import os, sys, json, re, argparse, datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE)
try:
    from market_calendar import next_trading_day as _next_trading_day
except Exception as _e:  # 交易日历缺失时降级（不阻断复盘生成）
    _next_trading_day = None
    print(f"  ⚠️ market_calendar 导入失败，for_date 将置空：{_e}")

INDEX = os.path.join(BASE, "feed", "archive", "feed_index.json")
SIGNALS = os.path.join(BASE, "signals.json")
GD = os.path.join(BASE, "output", "golden_diamond.json")
MARKET = os.path.join(BASE, "deploy", "data", "market.json")
OUT_DIR = os.path.join(BASE, "output")

# 情绪词典（简单可解释规则，不替代 AI 分析）
POS = ["上修", "涨价", "需求", "催化", "放量", "突破", "超预期", "景气", "增持", "中标", "订单", "回暖", "新高", "共振"]
NEG = ["减持", "风险", "下跌", "破位", "利空", "暴雷", "亏损", "处罚", "下调", "退市", "警示", "调查"]


def load_json(p, default=None):
    """读 JSON；明文不存在时回退到 `.enc`（加密下线后的唯一真实来源）。

    🔴 2026-12-11 教训（铁律 38 家族）：本脚本原先只 open() 明文，而夜间链
    `protect_assets.py --encrypt --purge` 会把 window_latest.json / market.json
    等受保护产物收成 .enc。于是 19:30 的复盘档稳定拿到 `window=None` →
    降级为「仅复盘日」且 `window: null` 写进产物（不报错、不空白，页面窗口层
    静默变空）。改为明文优先、.enc 兜底。
    """
    if not os.path.exists(p):
        if os.path.exists(p + ".enc"):
            try:
                sys.path.insert(0, os.path.join(BASE, "tool"))
                import secure_io
                return secure_io.load_json_any(p, default)
            except Exception:
                return default
        return default
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return default


def feeds_of_day(date):
    idx = load_json(INDEX, {"entries": []})
    return [e for e in idx["entries"] if e.get("date") == date]


def feeds_in_window(days):
    """★ 窗口内累积投喂（2026-09-16 方案 A · 用户拍板）。

    口径 = window.display_days = [复盘基准日] ∪ span：
      · 普通日：基准日 + 当天盘前增量（2 天）
      · **跨周末：基准日(周五) + 周六 + 周日 + 周一（如 9/18→9/19,9/20,9/21）**
        —— 原先 `feeds_of_day(date)` 只取基准日，周末投喂在周一盘前会整段丢失。
    """
    idx = load_json(INDEX, {"entries": []})
    s = set(days or [])
    return [e for e in idx["entries"] if e.get("date") in s]


def feeds_recent(n=30):
    """近期滚动（按素材日倒序取 n 条）—— 供「投喂记录」滚动视图参考，不参与窗口判定。"""
    idx = load_json(INDEX, {"entries": []})
    return sorted(idx["entries"],
                  key=lambda e: (str(e.get("date") or ""), str(e.get("archived_at") or "")),
                  reverse=True)[:n]


def read_feed_content(e):
    p = os.path.join(BASE, e.get("file", ""))
    if os.path.exists(p):
        try:
            return open(p, encoding="utf-8", errors="ignore").read(1500)
        except Exception:
            return ""
    return ""


def sentiment(text):
    pos = sum(1 for w in POS if w in text)
    neg = sum(1 for w in NEG if w in text)
    return {"pos": pos, "neg": neg, "score": pos - neg}


def market_summary():
    sig = load_json(SIGNALS)
    gd = load_json(GD)
    market = load_json(MARKET)
    out = {}
    if sig:
        st = sig.get("stats", {})
        out["signals"] = {
            "data_date": sig.get("data_date"),
            "total": st.get("total_stocks", 0),
            "ema_strong": (st.get("ema_7_7", 0) or 0) + (st.get("ema_5_6", 0) or 0),
            "ema_perfect": st.get("ema_7_7", 0),
            "grades": {k: st.get(k, 0) for k in ["四喜临门", "三线共振", "双线", "单信号"]},
        }
        th = sig.get("top10_history", {})
        dates = sorted(th.keys(), reverse=True)
        if dates:
            out["top10"] = th[dates[0]].get("top10", [])[:5]
    if gd:
        ov = gd.get("overview", {})
        out["golden"] = {"data_date": gd.get("data_date"), "total": ov.get("total", 0),
                         "up": ov.get("up", 0), "buy": ov.get("buy", 0), "hz": ov.get("hz", 0)}
    if market:
        out["market_date"] = market.get("date")
    return out


def cross_analyze(feeds, mkt):
    """投喂关键词 × 盘面信号标的 交叉验证"""
    # 构建信号标的池：TOP10 + 金钻命中 + 观测池
    pool = []
    for r in mkt.get("top10", []):
        pool.append((r.get("name", ""), r.get("code", ""), "TOP" + str(mkt["top10"].index(r) + 1)))
    gd = load_json(GD)
    if gd:
        for s in gd.get("stocks", []):
            pool.append((s.get("name", ""), s.get("code", ""), s.get("primary", "金钻")))
    pool = list({(n, c, t): None for n, c, t in pool}.keys())

    rows = []
    for e in feeds:
        content = read_feed_content(e)
        # 用信号池股票名称/6位代码全集 匹配 投喂标题+全文（避免关键词切碎丢名）
        haystack = (e.get("title", "") + " " + content).lower()
        hits = []
        for n, c, t in pool:
            raw = c.lower().replace("sh", "").replace("sz", "")
            if n.lower() in haystack or raw in haystack:
                hits.append(f"{n}({c}·{t})")
        se = sentiment(content)
        rows.append({
            "feed": f"{e['category']}·{e['source']}·{e['title']}",
            "content": content.strip()[:120],
            "keywords": e.get("keywords", [])[:6],
            "related_stocks": hits[:5],
            "sentiment": se,
            "verdict": "共振" if hits and se["score"] >= 0 else ("背离" if hits and se["score"] < 0 else "无匹配"),
        })
    return rows


def predict(date, mkt, crosses):
    """规则预测（机械可解释；深度预测由 AI 挂点补充）"""
    reasons, bias_score = [], 0

    s = mkt.get("signals", {})
    if s:
        ratio = (s.get("ema_strong", 0) / s.get("total", 1)) if s.get("total") else 0
        if ratio >= 0.2:
            bias_score += 1; reasons.append(f"EMA 强趋势占比 {ratio:.0%}，结构偏强")
        elif ratio <= 0.1:
            bias_score -= 1; reasons.append(f"EMA 强趋势占比仅 {ratio:.0%}，结构偏弱")

    g = mkt.get("golden", {})
    if g.get("total"):
        if g.get("up", 0) >= 3:
            bias_score += 1; reasons.append(f"金钻起涨 {g['up']} 只，启动信号活跃")
        if g.get("total", 0) >= 15:
            reasons.append(f"金钻命中 {g['total']} 只，信号面正常")

    feed_score = sum(c["sentiment"]["score"] for c in crosses)
    if feed_score > 0:
        bias_score += 1; reasons.append(f"投喂语料偏正面（净分 {feed_score}）")
    elif feed_score < 0:
        bias_score -= 1; reasons.append(f"投喂语料偏负面（净分 {feed_score}）")

    bias = "偏多" if bias_score >= 2 else ("偏空" if bias_score <= -2 else "中性")

    t1 = []
    if g.get("up"):
        t1.append(f"跟踪金钻起涨 {g['up']} 只回踩确认")
    for c in crosses[:3]:
        if c["verdict"] == "共振":
            t1.append(f"{c['feed']} 与信号共振，重点跟踪 {c['related_stocks'][:2]}")
    if not t1:
        t1.append("无新增共振，维持既有持仓观察")

    risks = []
    if g.get("hz", 0) > g.get("total", 1) * 0.4:
        risks.append({"prob": "中", "impact": "高", "desc": "金钻命中多为红区黄柱（蓄势非启动），大盘转弱易集体哑火"})
    if any(c["sentiment"]["neg"] > 0 for c in crosses):
        risks.append({"prob": "中", "impact": "中", "desc": "投喂语料含负面信息，注意相关个股避险"})

    return {
        "bias": bias, "bias_score": bias_score, "reasons": reasons,
        "t1_focus": t1, "risks": risks,
        "pending_ai": True,  # AI 深度预测挂点：本机 agent / 专家对话补全
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default="")
    ap.add_argument("--no-feed", action="store_true", help="无投喂时仍生成盘面复盘")
    args = ap.parse_args()

    mkt = market_summary()
    date = args.date or mkt.get("signals", {}).get("data_date") or mkt.get("market_date") or \
           datetime.date.today().strftime("%Y-%m-%d")

    # 指引日 = 复盘日的**下一交易日**（严格晚于 date；next_trading_day 本身是「不早于」语义）
    for_date = ""
    if _next_trading_day is not None:
        try:
            for_date = _next_trading_day(
                datetime.date.fromisoformat(date) + datetime.timedelta(days=1)
            ).isoformat()
        except Exception as e:
            print(f"  ⚠️ 指引日计算失败：{e}")

    # ── 信息窗口（2026-09-16 方案 A）────────────────────────────────
    # 投喂纳入范围 = window.display_days = [复盘基准日] ∪ span（跨周末自动含周六周日）。
    # 窗口与本次 for_date 不一致（窗口过期/未生成）时降级为「仅复盘日」，并明确告警。
    win = load_json(os.path.join(OUT_DIR, "window_latest.json"))
    feeds_days = [date]
    if win and win.get("for_date") == for_date and win.get("display_days"):
        feeds_days = list(win["display_days"])
        print(f"  🪟 窗口 {win.get('data_date')} → {for_date} ｜ 投喂纳入 {len(feeds_days)} 个日历日："
              f"{feeds_days[0]} … {feeds_days[-1]}")
        if win.get("span_is_weekend_cross"):
            print(f"     ⚠️ 跨非交易日窗口（span {win.get('span_text')}）→ 已纳入周末投喂")
    elif win:
        print(f"  ⚠️ 窗口 for_date={win.get('for_date')} ≠ 本次 {for_date} → 降级为仅复盘日 {date}")
    else:
        print(f"  ⚠️ 未找到 output/window_latest.json → 降级为仅复盘日 {date}"
              f"（建议先跑 review/build_window.py）")
    if win and win.get("missing"):
        print(f"  ⚠️ 窗口缺口 {len(win['missing'])} 项（页面须红字提示）：{win['missing'][0]}"
              + (" …" if len(win["missing"]) > 1 else ""))

    feeds = [] if args.no_feed else feeds_in_window(feeds_days)
    crosses = cross_analyze(feeds, mkt)
    pred = predict(date, mkt, crosses)

    result = {
        "data_date": date,          # 复盘日（= 文件名日期）
        "for_date": for_date,       # 指引日（= 复盘日的下一交易日）
        "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "source": "local" if os.environ.get("GITHUB_ACTIONS") != "true" else "cloud",
        # ★ 信息窗口（2026-09-16 方案 A）：承接层 carry + 增量 span，供页面/守卫读
        "window": win,
        "feeds_days": feeds_days,          # 投喂纳入的日历日（= window.display_days）
        "feeds": feeds,                    # ★ 口径改为「窗口内累积」
        "feed_count": len(feeds),
        "feeds_recent": [] if args.no_feed else feeds_recent(30),  # 近期滚动（参考）
        "market": mkt,
        "cross_analysis": crosses,
        "prediction": pred,
    }

    os.makedirs(OUT_DIR, exist_ok=True)
    out_full = os.path.join(OUT_DIR, f"feed_review_{date}.json")
    out_latest = os.path.join(OUT_DIR, "feed_review_latest.json")
    # 🔴 命名自检（2026-09-16）：文件名日期必须等于复盘日，否则归档检索与回测对不上号
    assert os.path.basename(out_full) == f"feed_review_{date}.json", "归档文件名必须 = 复盘日"
    if not for_date:
        print("  ⚠️ for_date 为空（market_calendar 不可用）→ review/check_review_dates.py 会报错，请排查")
    # ── 字段级合并（2026-08-28 审计修复）────────────────────────────
    # 背景：此处原为整文件 json.dump，云端 cron 以 --no-feed 重跑时会全量覆写，
    #       抹掉本机 agent 产出的 feeds[] / ai_synthesis / synthesis_sources。
    # 规则：① 仅同日（data_date 一致）才合并，跨日视为全新一天不继承；
    #       ② ai_synthesis / synthesis_sources 为本机独占，存在即保护；
    #       ③ feeds 为空（--no-feed 模式）时保留本机已有投喂，不置空。
    LOCAL_ONLY = ("ai_synthesis", "synthesis_sources")
    for p in (out_full, out_latest):
        existing = {}
        try:
            if os.path.exists(p):
                with open(p, encoding="utf-8") as f:
                    existing = json.load(f) or {}
        except Exception:
            existing = {}
        protected = []
        if existing.get("data_date") == date:
            payload = dict(existing)
            payload.update(result)
            for k in LOCAL_ONLY:
                if existing.get(k):
                    payload[k] = existing[k]
                    protected.append(k)
            if not result.get("feeds") and existing.get("feeds"):
                payload["feeds"] = existing["feeds"]
                payload["feed_count"] = len(existing["feeds"])
                protected.append("feeds[]")
            # 2026-09-21 增：feeds_recent 同款空值保护。
            # 背景：云端 cron 以 --no-feed 重跑时 result["feeds_recent"] 恒为 []，
            #       而同日 payload.update(result) 会把它覆写掉 → 本机产出的「投喂记录」滚动视图被抹成空。
            #       2026-09-21 实测：云端 13:18 补跑后 feeds_recent 由 N 条变为 []（feeds[] 已被保护，feeds_recent 漏了）。
            if not result.get("feeds_recent") and existing.get("feeds_recent"):
                payload["feeds_recent"] = existing["feeds_recent"]
                protected.append("feeds_recent[]")
        else:
            payload = dict(result)
            # 2026-09-03 防呆补充：盘前推演产物 data_date=T-1 / guide_date=T，
            # 次日晚间以 T 重跑属跨日，但 guide_date 匹配即为本日推演结论，仍须保留
            if existing.get("guide_date") == date:
                for k in LOCAL_ONLY:
                    if existing.get(k):
                        payload[k] = existing[k]
                        protected.append(f"{k}(跨日·guide_date匹配)")
        if protected:
            print(f"   🔒 {os.path.basename(p)} 保留本机产物: {', '.join(protected)}")
        with open(p, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
    print(f"✅ 复盘完成 {date} | 投喂 {len(feeds)} 条（窗口 {len(feeds_days)} 日累积） "
          f"| 预测: {pred['bias']} (score {pred['bias_score']})")
    print(f"   {out_full}")
    print(f"   {out_latest}")
    for r in pred["reasons"]:
        print(f"   · {r}")


if __name__ == "__main__":
    main()
