#!/bin/bash
# 复盘发布看门狗（2026-11-29 立）
# 目的：不依赖 WorkBuddy 自动化引擎，独立检查「最新交易日的复盘是否真的推到线上」。
# 起因：11-23~11-28 全部自动化档位 `Run timed out`（会话未 spawn + sourceKey 串行锁），
#       复盘从 11-25 起停更，而没有任何面向用户的告警。
#
# 判据（两个都要满足才算「已发布」）：
#   E1 origin/main 的 v3_reasoning_latest.enc 解密后 data_date == 最新交易日
#   E2 origin/main 的 analysis.html.enc 解密后含 data-review-date == 最新交易日
# 最新交易日 = origin/main 的 market.json.enc 解密后的 date（云端 market 由 CI 每日刷新，最可靠）
#
# 输出：告警写 ~/Library/Logs/golden-review-watchdog.log，并用 osascript 弹系统通知。
# 退出码：0 正常 / 2 未发布（告警）/ 3 无法判定（网络或密钥问题）
set -uo pipefail

REPO="/Users/samt/Desktop/兜是宝/golden_stock_observer"
PY="/Users/samt/.workbuddy/binaries/python/envs/default/bin/python"
LOG="$HOME/Library/Logs/golden-review-watchdog.log"
mkdir -p "$(dirname "$LOG")"

ts() { date '+%Y-%m-%d %H:%M:%S'; }

cd "$REPO" || { echo "[$(ts)] ✗ 仓库不存在: $REPO" >>"$LOG"; exit 3; }

# 只读、不改工作区：把 origin 的三个密文导出到临时目录再解密
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

git fetch origin main --quiet 2>/dev/null || { echo "[$(ts)] ⚠️ 无法判定：git fetch 失败（网络？）" >>"$LOG"; exit 3; }

for f in data/daily_review/market.json.enc output/v3_reasoning_latest.json.enc data/daily_review/analysis.html.enc; do
  base="$(basename "$f")"
  git show "origin/main:$f" >"$TMP/$base" 2>/dev/null || echo "[$(ts)] ⚠️ origin 缺少 $f" >>"$LOG"
done

RESULT="$("$PY" - "$TMP" <<'PY'
import json, os, sys
sys.path.insert(0, "/Users/samt/Desktop/兜是宝/golden_stock_observer")
try:
    from tool import secure_io
    key = secure_io._load_key()
except Exception as e:
    print("ERR|密钥加载失败: %s" % e); raise SystemExit(0)

tmp = sys.argv[1]
def unseal(path):
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return None
    try:
        return secure_io._unseal(key, open(path, "rb").read())
    except Exception as e:
        print("ERR|解密失败 %s: %s" % (os.path.basename(path), e)); raise SystemExit(0)

mk = unseal(os.path.join(tmp, "market.json.enc"))
if mk is None:
    print("ERR|缺 market.json.enc"); raise SystemExit(0)
try:
    expect = json.loads(mk).get("date") or ""
except Exception as e:
    print("ERR|market.json 解析失败: %s" % e); raise SystemExit(0)

got_v3 = ""
raw = unseal(os.path.join(tmp, "v3_reasoning_latest.json.enc"))
if raw:
    try:
        got_v3 = json.loads(raw).get("data_date") or ""
    except Exception:
        got_v3 = ""

got_html = ""
raw2 = unseal(os.path.join(tmp, "analysis.html.enc"))
if raw2:
    try:
        t = raw2.decode("utf-8", "ignore")
        import re
        m = re.search(r'data-review-date="([^"]+)"', t)
        got_html = m.group(1) if m else ""
    except Exception:
        got_html = ""

print("OK|%s|%s|%s" % (expect, got_v3, got_html))
PY
)"

# ── E3 自动化引擎健康：最近 5 次 run 全失败 ⇒ 引擎可能整体失效（本机自动化全灭的典型形态）──
ENGINE="$("$PY" - <<'PY'
import os, sqlite3
db = os.path.expanduser("~/.workbuddy/workbuddy.db")
if not os.path.exists(db):
    print("NA|无 workbuddy.db"); raise SystemExit(0)
try:
    c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    rows = c.execute("""SELECT status, result_success, failure_code, reason_code
                        FROM automation_runs ORDER BY updated_at DESC LIMIT 5""").fetchall()
except Exception as e:
    print("NA|%s" % e); raise SystemExit(0)
if not rows:
    print("NA|无 run 记录"); raise SystemExit(0)
bad = sum(1 for r in rows if (r[0] == "ACCEPTED" and not r[1]) or (r[3] or "") == "interrupted")
print("OK|%d|%d" % (bad, len(rows)))
PY
)"

case "$ENGINE" in
  OK\|*)
    IFS='|' read -r _ eng_bad eng_n <<<"$ENGINE"
    echo "[$(ts)] 引擎健康：最近 ${eng_n} 次 run 中失败 ${eng_bad} 次" >>"$LOG"
    if [ "${eng_bad:-0}" -ge 5 ]; then
      echo "[$(ts)] ❌ 引擎疑似整体失效：最近 ${eng_n} 次 run 全部失败（会话未 spawn / Run timed out）" >>"$LOG"
      osascript -e "display notification \"最近 ${eng_n} 次定时任务全部失败，自动化引擎可能失效，请重启 WorkBuddy\" with title \"⚠️ 定时任务引擎异常\" sound name \"Sosumi\"" >/dev/null 2>&1 || true
    fi
    ;;
  *) echo "[$(ts)] 引擎健康：跳过（${ENGINE#NA|}）" >>"$LOG" ;;
esac

case "$RESULT" in
  OK\|*)
    IFS='|' read -r _ expect got_v3 got_html <<<"$RESULT"
    echo "[$(ts)] 期望交易日=${expect} | origin V3=${got_v3} | origin 复盘页=${got_html}" >>"$LOG"
    if [ -n "$expect" ] && [ "$got_v3" = "$expect" ] && [ "$got_html" = "$expect" ]; then
      echo "[$(ts)] ✅ 已发布（V3 与复盘页均为 ${expect}）" >>"$LOG"
      exit 0
    fi
    echo "[$(ts)] ❌ 未发布：期望 ${expect}，实际 V3=${got_v3:-空} / 页=${got_html:-空}" >>"$LOG"
    osascript -e "display notification \"最新交易日 ${expect} 的复盘未上线（V3=${got_v3:-空} / 页=${got_html:-空}）\" with title \"⚠️ 每日复盘未自动发布\" sound name \"Basso\"" >/dev/null 2>&1 || true
    exit 2
    ;;
  ERR\|*)
    echo "[$(ts)] ⚠️ 无法判定：${RESULT#ERR|}" >>"$LOG"
    exit 3
    ;;
  *)
    echo "[$(ts)] ⚠️ 无法判定：探针输出异常 [$RESULT]" >>"$LOG"
    exit 3
    ;;
esac
