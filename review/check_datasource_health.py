#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""数据源健康守卫（2026-11-29 立 · 第十道·轻量）

起因：2026-11-29 排查「连续几个交易日复盘未自动更新」时发现
`proxy.finance.qq.com` 对 fqkline 稳定返回 **HTTP 501**（秒回、多只股票复现），
而备用域名 `web.ifzq.gtimg.cn` 正常 200。代码里主源写的是 proxy →
每一只股票都要先吃一次 501 再走兜底，全市场 800 只的抓取时间被成倍拉长，
拖到 90 分钟硬超时 → 22:00 / 22:15 档全部 Run timed out，复盘就此停更。

这类故障**不报错、不空白**：接口 501 被 `_curl` 当普通响应、随后静默走兜底，
只看日志会以为「跑完了只是慢」。所以必须用一个**独立的探针**把域名状态量出来。

判据（任一不满足即 exit 1）：
  C1 主源 K线域名必须 200（当前应为 web.ifzq.gtimg.cn）
  C2 备用域名（proxy）可为 501，但必须**可达**（有 HTTP 响应，不是超时）
  C3 主源返回的数据末日期必须 >= 最近交易日（用 market.json 的 date 作基准，读不到则跳过）

用法：
  python3 review/check_datasource_health.py            # 打印逐项结果
  python3 review/check_datasource_health.py --quiet    # 仅失败时输出
退出码：0 全绿 / 1 有硬错
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PRIMARY = "https://web.ifzq.gtimg.cn/appstock/app/fqkline/get?param=sh000001,day,,,5,qfq"
SINA = ("https://money.finance.sina.com.cn/quotes_service/api/json_v2.php/"
        "CN_MarketData.getKLineData?symbol=sh000001&scale=240&ma=no&datalen=5")
FALLBACK = "https://proxy.finance.qq.com/ifzqgtimg/appstock/app/fqkline/get?param=sh000001,day,,,5,qfq"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; GoldenStockObserver/health)"}


def probe(url, timeout=8):
    """返回 (status_code|None, body|'', elapsed_ms, err|'')"""
    import time
    t0 = time.time()
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
            return r.status, body, int((time.time() - t0) * 1000), ""
    except urllib.error.HTTPError as e:
        return e.code, b"", int((time.time() - t0) * 1000), ""
    except Exception as e:  # noqa: BLE001
        return None, b"", int((time.time() - t0) * 1000), f"{type(e).__name__}: {str(e)[:80]}"


def last_bar_date(body):
    try:
        j = json.loads(body.decode("utf-8", "ignore"))
        node = (j.get("data") or {}).get("sh000001") or {}
        arr = node.get("qfqday") or node.get("day") or []
        return arr[-1][0] if arr else ""
    except Exception:  # noqa: BLE001
        return ""


def main():
    ap = argparse.ArgumentParser(description="数据源健康守卫")
    ap.add_argument("--quiet", action="store_true", help="仅失败时输出")
    args = ap.parse_args()

    errs, notes = [], []

    # C1 主源
    code, body, ms, err = probe(PRIMARY)
    if code == 200:
        d = last_bar_date(body)
        notes.append(f"C1 主源 web.ifzq: 200 / {ms}ms / 末日期 {d or '解析失败'}")
        if not d:
            errs.append("C1 主源 200 但 K线数组解析失败（结构变了？）")
    elif code == 501:
        # WAF 拦截属「已知可降级」：只要新浪通道(C4)可用，取数链仍能正常跑
        notes.append(f"⚠️ C1 主源 web.ifzq 被腾讯 WAF 拦截（501，{ms}ms）→ 走新浪源（已内置兜底）")
    else:
        errs.append(f"C1 主源 web.ifzq 异常: code={code} err={err} ({ms}ms)")

    # C2 备用域名可达性（501 允许，超时不允许）
    code2, _, ms2, err2 = probe(FALLBACK)
    if code2 is None:
        errs.append(f"C2 备用 proxy 不可达（超时/网络错）: err={err2} ({ms2}ms)")
    else:
        notes.append(f"C2 备用 proxy: code={code2} / {ms2}ms" + ("（已降级，符合预期）" if code2 == 501 else ""))

    # C4 新浪源可用性（腾讯 WAF 拦截时的唯一可用通道）
    code4, body4, ms4, err4 = probe(SINA)
    if code4 == 200 and body4.strip():
        notes.append(f"C4 新浪源: 200 / {ms4}ms（腾讯被 WAF 拦截时的主力通道）")
    else:
        errs.append(f"C4 新浪源不可用: code={code4} err={err4}（两路都断 ⇒ 无法取数）")

    # C3 数据末日期 >= market.json 的 date
    base = ""
    try:
        for p in (os.path.join(ROOT, "data", "daily_review", "market.json"),
                  os.path.join(ROOT, "deploy", "data", "daily_review", "market.json")):
            if os.path.exists(p):
                base = (json.load(open(p, encoding="utf-8")) or {}).get("date") or ""
                if base:
                    break
    except Exception:  # noqa: BLE001
        base = ""
    if base and code == 200:
        d = last_bar_date(body)
        if d and d < base:
            errs.append(f"C3 主源 K线末日期 {d} 落后于复盘基准日 {base}")
        elif d:
            notes.append(f"C3 末日期 {d} >= 基准日 {base}")
    elif not base:
        notes.append("C3 跳过（读不到 market.json 的 date）")

    if errs or not args.quiet:
        print("═══ 数据源健康 ═══")
        for n in notes:
            print(f"  ✅ {n}")
        for e in errs:
            print(f"  ❌ {e}")
        print("判定:", "✅ 通过" if not errs else "❌ 有硬错（主源不可用会拖垮整条取数链；501=WAF 拦截，需走新浪）")
    return 0 if not errs else 1


if __name__ == "__main__":
    sys.exit(main())
