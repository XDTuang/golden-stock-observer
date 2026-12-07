#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""兜是宝 · 云端实时盯盘「会话守候」调度器

问题（2026-12-03 定位）：
  实时盯盘原先依赖两条触发链 ——
    ① GitHub `schedule`（4 档 10:15/11:15/13:15/14:15）—— 平台队列积压，实测延迟
       20~314 分钟、甚至整天只命中 2 档；12-03 全天只有 10:23 / 13:01 两次，
       14:15 档到 14:47 仍无 run，线上数据停在 13:01。
    ② 外部 SCF 定时触发器打 `workflow_dispatch` —— 12-03 11:16 之后彻底停摆
       （09:15~11:16 正常每 30 分钟一次，之后 11:45/12:15/13:15/14:15/14:45 全缺），
       疑为 PAT 到期或云函数侧故障，需控制台人工处理。
  ⇒ 只要「每分钟都靠平台按时触发」，云端盘中更新就必然取决于平台心情。

本方案（守候模式 + push 启动器）：
  **任何一次**进入窗口的触发都会接管到收盘 —— 进程内自己循环：「抓一轮 → 睡 15 分钟 → 再抓」。
  这样成功率不再取决于「触发次数×每次都对」，而只取决于「窗口内至少有一次触发成功」。

  启动器优先级（2026-12-07 二次改版）：
    ① push 事件（本机 launchd 05:00/08:50 必推）—— 即时事件，不排平台定时队列；
    ② cron 6 档 —— 仅兜底（实测 12-07 全天零命中：平台是真的整天不给，不是延迟）。
  早到（07:30–09:25）不白跑：休眠到 09:25 再起跑，但休眠计入 6h 预算，
  于是 deadline = min(15:00, 起跑时刻 + 350 分钟)（08:50 起跑 → 收 14:40）。

设计约束：
  · 07:30 前的触发直接退出（凌晨 push 不占用 runner）。
  · 单轮硬超时 600s（网络挂死时不让整个守候僵住）。
  · 单轮失败只记账不中止；收盘后统一断言「今日是否真有数据」，没有就大声红。

用法（CI）：python tool/ci_realtime_guard.py
自测：      python tool/ci_realtime_guard.py --now "2026-12-03 09:20"   # 只判窗口不抓取
           python tool/ci_realtime_guard.py --once --now "2026-12-03 14:50"
"""
import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import time

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROUND = os.path.join(BASE, "tool", "ci_realtime_round.sh")
RT = os.path.join(BASE, "realtime.json")

SESSION_START = "09:25"      # 早于此时不抓取（集合竞价后再接手，避免抓半成品）
EARLIEST = "07:30"           # 早于此的触发直接退出（凌晨 push 不占用 runner）
SESSION_END = "15:00"        # 收盘即收工；之后 fetch_realtime 自身会判 closed 早返回
MAX_SPAN_MIN = 350           # 单 job 预算 5h50m（GitHub 硬上限 6h，留 10 分钟余量）
INTERVAL = int(os.environ.get("GUARD_INTERVAL", "900"))          # 轮询间隔 15 分钟
ROUND_TIMEOUT = int(os.environ.get("GUARD_ROUND_TIMEOUT", "600"))


def _min(s: str) -> int:
    h, m = s.split(":")
    return int(h) * 60 + int(m)


def _upd_date() -> str:
    try:
        with open(RT, encoding="utf-8") as f:
            return json.load(f)["meta"]["updated_at"][:10]
    except Exception:
        return ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--now", help="覆盖当前时间 'YYYY-MM-DD HH:MM'（自测窗口判定，默认不真跑抓取）")
    ap.add_argument("--end", default=SESSION_END, help=f"守候截止（默认 {SESSION_END}）")
    ap.add_argument("--interval", type=int, default=INTERVAL, help="轮询间隔秒（默认 %(default)s）")
    ap.add_argument("--once", action="store_true", help="只跑一轮（会真抓取；配合 --now 可用于演练）")
    args = ap.parse_args()

    fixed_now = dt.datetime.strptime(args.now, "%Y-%m-%d %H:%M") if args.now else None
    # --now 单独使用 = 只做窗口判定（不抓取、不推送），自测安全；
    # 要真跑一轮必须显式加 --once，避免「只想验证窗口」却意外触发抓取/推送。
    if fixed_now and not args.once:
        args.dry_window = True
    else:
        args.dry_window = False

    now = fixed_now or dt.datetime.now()
    sys.path.insert(0, BASE)
    try:
        from market_calendar import is_trading_day
        trading = is_trading_day(now.date())
    except Exception as e:                                  # 日历不可用 → 交给单轮自己判定
        print(f"[guard] ⚠️ 交易日历不可用（{type(e).__name__}: {e}），继续执行")
        trading = True

    if not trading:
        print(f"[guard] {now:%Y-%m-%d} 非 A 股交易日 → 退出")
        return 0

    cur_min = now.hour * 60 + now.minute
    if cur_min < _min(EARLIEST):
        print(f"[guard] 现在 {now:%H:%M} 早于 {EARLIEST} → 不接手（凌晨/夜间 push 不占用 runner）")
        return 0
    if cur_min >= _min(args.end):
        print(f"[guard] 现在 {now:%H:%M} 已过守候窗口（{args.end}）→ 不接手")
        return 0

    # ── 早到（07:30–09:25）：先等到 09:25 再起跑 ──
    # 本机 launchd 每天 ~08:50 有盘前双推（git push），push 事件是**唯一不受平台排队影响的触发器**，
    # 但 08:50 起跑 + 守候到 15:00 = 6h10m > GitHub 单 job 6h 上限 → 必须让「休眠」吃在预算里：
    # deadline = min(15:00, 起跑时刻 + 350 分钟)。08:50 起跑 → 收 14:40（末段 20 分钟交给 14:15 档兜底）。
    start = now
    if cur_min < _min(SESSION_START) and not fixed_now:
        wait_s = (_min(SESSION_START) - cur_min) * 60
        print(f"[guard] 早到 {now:%H:%M}：休眠 {wait_s // 60} 分钟，等 {SESSION_START} 起跑"
              f"（休眠计入 6h 预算，截止会自动前移）")
        time.sleep(wait_s)
        now = dt.datetime.now()
        start = now

    end_dt = dt.datetime.combine(start.date(), dt.time(*(int(x) for x in args.end.split(":"))))
    deadline = min(end_dt, start + dt.timedelta(minutes=MAX_SPAN_MIN))
    print(f"[guard] {now:%Y-%m-%d %H:%M} 进入盘中守候 → 截止 {deadline:%H:%M}"
          f"（窗口 {args.end} / 预算 {MAX_SPAN_MIN} 分钟），间隔 {args.interval}s")
    if args.dry_window:
        print("[guard] --now 未加 --once：仅做窗口判定，不抓取不推送（退出）")
        return 0

    ok = fail = 0
    while True:
        cur = fixed_now or dt.datetime.now()
        if cur >= deadline:
            print(f"[guard] {cur:%H:%M} 到达守候截止（{deadline:%H:%M}）→ 收工")
            break

        t0 = time.time()
        try:
            rc = subprocess.run(["bash", ROUND], cwd=BASE, timeout=ROUND_TIMEOUT).returncode
        except subprocess.TimeoutExpired:
            print(f"[guard] ❌ 单轮超时（>{ROUND_TIMEOUT}s）")
            rc = 124
        if rc == 0:
            ok += 1
        else:
            fail += 1
            print(f"[guard] ⚠️ 单轮失败 rc={rc}（不中止守候，{args.interval}s 后重试）")

        if args.once:
            break

        elapsed = time.time() - t0
        left = int((deadline - dt.datetime.now()).total_seconds())
        if left <= 0:
            break
        nap = min(args.interval - elapsed, left)
        if nap > 0:
            print(f"[guard] 休眠 {int(nap)}s（本轮 {int(elapsed)}s，累计 ok={ok} fail={fail}）")
            time.sleep(nap)

    # ── 收盘断言：盘中守候过，今日就必须真有数据 ──
    upd = _upd_date()
    today = (fixed_now or dt.datetime.now()).strftime("%Y-%m-%d")
    print(f"[guard] 汇总：成功 {ok} 轮 / 失败 {fail} 轮；realtime.updated_at 日期={upd or '空'}")
    if upd != today:
        print(f"❌ 守候结束但今日（{today}）仍无实时数据 —— 云端盯盘未更新，请人工核查", file=sys.stderr)
        return 1
    print("✅ 今日实时数据已产出")
    return 0


if __name__ == "__main__":
    sys.exit(main())
