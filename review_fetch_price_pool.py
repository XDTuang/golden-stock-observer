#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
复盘专用价格池抓取器（review_price_pool）

为什么单独建池而不复用 kline_all.json：
  kline_all.json 由信号计算链路（gate_scan.py / _build_diamond.py）产出，
  其前复权口径为本地口径，实测与腾讯/东财标准前复权存在差异
  （sh600188 2025-10-15：本地 13.95 vs 腾讯 13.75 vs 东财 13.75）。
  跨源混用会使收益率偏差约 1.9pp ⇒ 复盘必须使用单一、可追溯的价格源。
  同时不改动 kline_all.json，避免波及信号层。

数据源：腾讯 newfqkline（qfq 前复权），与东方财富 fqt=1 交叉一致。
纪律：低频（随机间隔）、超时保护、失败重试、增量更新、失败留痕。
"""
import json
import os
import random
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tool"))
import history_io  # noqa: E402

BASE = "/Users/samt/golden_stock_observer/output"
HIST = os.path.join(BASE, "golden_diamond_history.json")
CUR = os.path.join(BASE, "golden_diamond.json")
POOL = os.path.join(BASE, "review_price_pool.json")
FAILED = os.path.join(BASE, "review_price_pool_failed.json")
IDX_POOL = os.path.join(BASE, "review_index_pool.json")

# 🔴 2026-11-29：proxy 稳定 501 → 改用 web.ifzq（newfqkline 返回 200、qfqday 结构一致、含最新交易日）
API = ("https://web.ifzq.gtimg.cn/appstock/app/newfqkline/get"
       "?param=%s,day,,,340,qfq")
IDX_API = "https://web.ifzq.gtimg.cn/appstock/app/kline/kline?param=%s,day,,,340"
BENCH = ["sh000300", "sh000001", "sz399001", "sz399006"]
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120 Safari/537.36"
TIMEOUT = 12
MAX_WORKERS = 4


def collect_codes():
    """history 累计出现 + 当前主产物，取并集（未来新标的自动纳入）。"""
    codes = {}
    hist = history_io.load_history(HIST)
    for dt in sorted(hist.get("snapshots") or {}):
        for c, v in hist["snapshots"][dt].items():
            if c not in codes:
                codes[c] = v.get("primary", "")
    if os.path.exists(CUR):
        with open(CUR, encoding="utf-8") as f:
            cur = json.load(f)
        for x in cur.get("stocks", []):
            codes.setdefault(x["code"], x.get("primary", ""))
    return codes


def fetch(code):
    """返回 (code, kline_list, name) 或 (code, None, err)。"""
    url = API % code
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                j = json.loads(r.read().decode("utf-8"))
            node = (j.get("data") or {}).get(code) or {}
            arr = node.get("qfqday") or node.get("day")
            if not arr:
                return code, None, "empty(%s)" % (j.get("msg") or "no qfqday")
            kl = []
            for r0 in arr:
                if len(r0) < 6:
                    continue
                kl.append({
                    "date": r0[0],
                    "open": float(r0[1]),
                    "close": float(r0[2]),
                    "high": float(r0[3]),
                    "low": float(r0[4]),
                    "volume": float(r0[5]),
                })
            name = ""
            qt = (j.get("data") or {}).get(code, {}).get("qt") or {}
            if isinstance(qt, dict) and qt.get(code) and len(qt[code]) > 1:
                name = qt[code][1]
            return code, kl, name
        except Exception as e:
            if attempt == 2:
                return code, None, "%s: %s" % (type(e).__name__, e)
            time.sleep(1.2 * (attempt + 1))
    return code, None, "unreachable"


def refresh_index_pool():
    """指数池：基准口径独立持久化，不依赖 /tmp（重启即失效）。"""
    pool = {}
    if os.path.exists(IDX_POOL):
        with open(IDX_POOL, encoding="utf-8") as f:
            pool = json.load(f)
    for code in BENCH:
        try:
            req = urllib.request.Request(IDX_API % code, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                j = json.loads(r.read().decode("utf-8"))
            day = (j.get("data") or {}).get(code, {}).get("day")
            if not day:
                print("  指数 %s 无数据，保留旧值" % code)
                continue
            pool[code] = [
                {"date": r0[0], "close": float(r0[2])} for r0 in day if len(r0) >= 3
            ]
            print("  指数 %s: %d 条 %s -> %s" % (
                code, len(pool[code]), pool[code][0]["date"], pool[code][-1]["date"]))
            time.sleep(random.uniform(0.4, 0.8))
        except Exception as e:
            print("  指数 %s 抓取失败（保留旧值）: %s" % (code, e))
    if pool:
        with open(IDX_POOL, "w", encoding="utf-8") as f:
            json.dump(pool, f, ensure_ascii=False)


def main():
    print("[1/2] 指数池")
    refresh_index_pool()

    targets = collect_codes()
    pool = {}
    if os.path.exists(POOL):
        with open(POOL, encoding="utf-8") as f:
            pool = json.load(f)

    todo = [c for c in sorted(targets) if c not in pool or not pool[c].get("kline")]
    print("[2/2] 个股价格池")
    print("目标标的 %d | 已有 %d | 待抓 %d" % (len(targets), len(pool), len(todo)))
    if not todo:
        print("价格池已完整，无需抓取。")
        return

    ok, failed = 0, {}
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = {}
        for i, c in enumerate(todo):
            futs[ex.submit(fetch, c)] = c
            if i % MAX_WORKERS == 0:
                time.sleep(random.uniform(0.25, 0.55))
        for n, fut in enumerate(as_completed(futs), 1):
            code, kl, extra = fut.result()
            if kl:
                pool[code] = {
                    "code": code,
                    "name": extra or "",
                    "market": code[:2],
                    "source": "tencent_qfq",
                    "fetched_at": time.strftime("%Y-%m-%d %H:%M:%S"),
                    "kline": kl,
                }
                ok += 1
            else:
                failed[code] = extra
            if n % 50 == 0:
                print("  进度 %d/%d | 成功 %d 失败 %d | %.0fs" % (
                    n, len(todo), ok, len(failed), time.time() - t0))
                with open(POOL, "w", encoding="utf-8") as f:
                    json.dump(pool, f, ensure_ascii=False)

    with open(POOL, "w", encoding="utf-8") as f:
        json.dump(pool, f, ensure_ascii=False)
    with open(FAILED, "w", encoding="utf-8") as f:
        json.dump(failed, f, ensure_ascii=False, indent=1)

    print("完成：成功 %d / 失败 %d / 池内共 %d | 耗时 %.0fs" % (
        ok, len(failed), len(pool), time.time() - t0))
    if failed:
        print("失败清单（前 10）:", list(failed.items())[:10])


if __name__ == "__main__":
    main()
