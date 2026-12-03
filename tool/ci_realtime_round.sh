#!/usr/bin/env bash
# 兜是宝 · 云端实时盯盘「单轮」执行器
#
# 定位：供 tool/ci_realtime_guard.py 在盘中守候循环里反复调用（每轮一次抓取+推送）。
#       不再由 workflow 内联写一遍 bash —— 内联写法无法单独测试，改一次就要整条 workflow 重跑。
#
# 退出码（供守候循环判定，循环不会因单轮失败而中止）：
#   0 = 正常（含「非盘中不写文件」「数据无变化」两种预期情况）
#   2 = 盘中却未产出当日数据（抓取失败 / 交易日历误判）
#   3 = 抓取成功但提交推送失败
#
# 环境变量：
#   DRY_RUN=1     只抓取并校验，不加密、不提交、不推送（本地自测用）
#   SKIP_PUSH=1   走完加密/重整/提交，但不推送（在临时 worktree 里做全链路演练用）
#   PYTHON=...    指定解释器（CI 为 python，本机可传绝对路径）
set -uo pipefail

PY="${PYTHON:-python}"
DRY="${DRY_RUN:-0}"
TODAY="$(date +%Y-%m-%d)"

echo "──── 单轮 $(date '+%H:%M:%S') ────"

# ── 1. 抓取（非盘中/非交易日由 fetch_realtime.py 内部早返回，不写文件）──
if ! "$PY" fetch_realtime.py --out realtime.json; then
  echo "❌ 抓取脚本异常退出（见上方日志）"
  exit 2
fi

# ── 2. 产出校验（铁律：文件存在 ≠ 有新数据）──
#    判据是 meta.updated_at 的日期，而不是 realtime.json 是否存在 —— 该文件常驻仓库，
#    「存在于否」恒为真，会把「今天一个字没写」伪装成 success（2026-10-08 就是这么被藏了一天）。
UPD=$("$PY" -c "import json;print(json.load(open('realtime.json',encoding='utf-8'))['meta']['updated_at'][:10])" 2>/dev/null || echo "")
ST=$("$PY" -c "import sys,datetime as dt;sys.path.insert(0,'.');from fetch_realtime import market_status;print(market_status(dt.datetime.now()))" 2>/dev/null || echo "unknown")
echo "updated_at=${UPD:-空} / 市场状态=${ST} / 今日=${TODAY}"

if [ "$UPD" != "$TODAY" ]; then
  if [ "$ST" = "trading" ]; then
    echo "❌ 盘中却未产出当日数据（updated_at=${UPD:-空}）—— 疑似抓取失败或交易日历误判" >&2
    exit 2
  fi
  echo "ℹ️ 非盘中（${ST}），未产出新数据属预期"
  exit 0
fi

# ── 3. 同步 deploy 副本 + 判断是否有变化 ──
#    本地预览根目录是 deploy/（不是项目根），只 add 不 cp → 预览永远看不到更新。
cp -f realtime.json deploy/realtime.json 2>/dev/null || true
[ -f realtime.json ] && git add -f realtime.json || true
[ -f deploy/realtime.json ] && git add -f deploy/realtime.json || true
if git diff --cached --quiet; then
  echo "ℹ️ 数据无变化，跳过推送"
  exit 0
fi

if [ "$DRY" = "1" ]; then
  echo "🧪 [DRY_RUN] 跳过加密/提交/推送；已抓取成功（updated_at=${UPD}）"
  git reset -q
  exit 0
fi

# ── 4. 加密 + 重整暂存区 + 提交 ──
git config user.email "actions@github.com"
git config user.name "GitHub Actions"
"$PY" tool/protect_assets.py --encrypt --purge || { echo "❌ 加密失败"; exit 3; }
bash tool/ci_restage.sh || { echo "❌ ci_restage 失败（暂存区未就绪）"; exit 3; }
if ! git commit -q -m "实时盯盘数据: $(date '+%Y-%m-%d %H:%M')"; then
  echo "ℹ️ 暂存区无实际改动，跳过推送"
  exit 0
fi

# ── 5. 推送（铁律 35：禁止对单写者产物用 pull --rebase）──#    realtime.json 在本 workflow 守候期间是单写者产物，与远端各有更新时 rebase 必冲突，
#    而 .enc 是二进制、冲突标记会直接写坏密文。改为「以远端为基线重放本档产物」：
#    备份本档密文 → reset 到远端 → 放回密文 → 重新暂存 → 重新提交 → 重试推送。
push_retry() {
  local i
  for i in 1 2 3; do
    if git push origin HEAD:main; then
      echo "✅ 已推送 realtime.json（第 ${i} 次尝试）"
      return 0
    fi
    echo "⚠️ 推送被拒（第 ${i} 次）→ 以远端为基线重放本档产物"
    cp -f realtime.json.enc /tmp/_rt_root.enc 2>/dev/null || true
    cp -f deploy/realtime.json.enc /tmp/_rt_dep.enc 2>/dev/null || true
    git fetch origin main -q || true
    if ! git reset --hard origin/main -q; then
      echo "❌ reset 到 origin/main 失败"
      return 3
    fi
    cp -f /tmp/_rt_root.enc realtime.json.enc 2>/dev/null || true
    cp -f /tmp/_rt_dep.enc deploy/realtime.json.enc 2>/dev/null || true
    if ! bash tool/ci_restage.sh >/dev/null; then
      echo "❌ 重放后 ci_restage 失败"
      return 3
    fi
    git commit -q -m "实时盯盘数据: $(date '+%Y-%m-%d %H:%M')（重放）" || true
    sleep 20
  done
  echo "❌ 推送 3 次均失败" >&2
  return 3
}

if [ "${SKIP_PUSH:-0}" = "1" ]; then
  echo "🧪 [SKIP_PUSH] 已完成加密/重整/提交，跳过推送（仅演练用）"
  exit 0
fi

push_retry
exit $?
