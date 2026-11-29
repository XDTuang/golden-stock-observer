#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""V3 独立版（review_v3/）守卫自检（2026-09-11 立 · 2026-09-18 增至 10 项）

跑法：python3 review/check_v3_style.py
期望：全部通过；任何失败 = V3 存在副本漂移或渲染缺陷，必须修。

立此脚本的原因（2026-09-11 全站自检实测）：
  1. `deploy/review_v3/index_hide89.html` 落后线上 1 个版本（86801 vs 88533 字节），
     其内容停留在 2026-09-08 —— 含两处已知 bug 的旧实现：
       · `num()` 缺兜底、`toLocaleString()` 直调 → us_sox.close=null 时抛 TypeError
         → main() reject → 全页永久卡「加载中…」
       · 缠论买点仍从 obs_deduce 读（该源无 chan 字段）→ 该列全为「—待补」
     而 `review/REVIEW_SOP.md` 的推送清单里仍列着 index_hide89.html
     → 一旦推送即把线上正确版**回退成旧 bug 版**。属防回退红线范畴。
  2. V3 的结论卡此前仅「金色标题 + 无色正文」，且 chips 仍用旧模式
     `esc(asText(x) || x)`（白名单缺 event，对象会渲染成 [object Object]）。
  3. V3 是四副本结构（根 index / 根 hide89 / deploy index / deploy hide89），
     无生成脚本、纯手工同步 → 必然漂移，需要机器守卫。
  4. （2026-09-11 增 · [8/10]）V3 第 6 段「重点观测股推演」原为「32 行平表 + 6 列」，
     窄视口折行、重点票与全池票无区分。已按老站 daily_review 7.2 段改造为
     **分层折叠卡**（L2 重点票三情景 + L1 全池关键位），交互走原生 <details> + 纯 CSS。
     折叠卡共有 27 个 obs-*/b-*/kl-* 类，任一缺 CSS 定义即「有标记无样式」静默退化
     （与老站 dk-dn 同类）→ 必须机器守卫。
  5. （2026-09-16 增 · [9/10]）V3 第 7 段「新闻 × 资金 交叉验证」原为**硬编码的固定 Top-N 预览**
     `mkList('背离',5,true)+mkList('共振',3,true)+mkList('暗线',3,false)` —— 三个问题：
       · 第一象限 `filter(x => x.verdict === '共振')` 的**字面值与生成器不符**
         （build_cross_analysis.py 的 verdict_of 原返回「真共振」）→ 共振明细**永远漏空**，
         长期被「当日共振=0」掩盖 → 潜伏 bug。
       · 小标题括号取**截断后**长度（arr.length），与上方 chips 的真实总数自相矛盾（背离（5）vs 背离 17）。
       · 双冷**从未渲染**、四类只做三类；截断无提示无展开 → 17 条里 12 条永久不可见。
     现改为：生成器侧 QUADRANTS 为字面值唯一权威（共振/背离/暗线/双冷）+ `verdict_raw` 留档追溯；
       前端 `QUAD` 数组须与之**逐项相等**，四类各一张 `<details>` 全量展开卡（复用第 6 段 obs-fold 纯 CSS），
       并在数据漂移时前端显式报警。本项守卫即防「字面值漂移 / 截断写法」两类回退。
"""
import re
import sys
import hashlib
import os

ROOT = 'review_v3/index.html'
COPIES = [
    'review_v3/index.html',
    'review_v3/index_hide89.html',
    'deploy/review_v3/index.html',
    'deploy/review_v3/index_hide89.html',
]

fails = []


def md5(p):
    return hashlib.md5(open(p, 'rb').read()).hexdigest()


# ── [1/10] 四副本必须逐字节一致 ────────────────────────────────────────────
# index_hide89.html 经核实与 index.html 无任何差异（"hide89" 关键词 0 次，
# 不含隐藏 8/9 段逻辑），且无脚本生成、无页面引用 → 它就是 index 的同内容副本。
# 既然同内容，就必须保持一致，否则会出现「推送旧副本覆盖线上新版」的回退事故。
ok1 = True
note1 = []
existing = [p for p in COPIES if os.path.exists(p)]
missing = [p for p in COPIES if not os.path.exists(p)]
if missing:
    note1.append(f'⚠️ 缺失副本：{missing}')
    ok1 = False
if len(existing) >= 2:
    hashes = {p: md5(p) for p in existing}
    uniq = set(hashes.values())
    if len(uniq) != 1:
        ok1 = False
        note1.append('⚠️ 副本内容不一致（会导致推送后线上版本回退）：')
        for p, h in hashes.items():
            note1.append(f'      {h[:10]}  {len(open(p, "rb").read()):>7} B  {p}')
        note1.append('   → 修法：cp review_v3/index.html 到其余三份（V3 为同内容多副本结构）')
    else:
        note1.append(f'{len(existing)} 份副本逐字节一致 ✓ md5={list(uniq)[0][:10]}')
print(f"{'✅' if ok1 else '❌'} [1/10] 四副本一致性（防推送旧副本回退线上）：{'通过' if ok1 else '未通过'}")
for n in note1:
    print(f'      {n}')

if not os.path.exists(ROOT):
    print(f'❌ {ROOT} 不存在，后续检查中止')
    sys.exit(1)
s = open(ROOT, encoding='utf-8').read()

# ── [2/10] dk-* 语义色定义齐备且唯一 ─────────────────────────────────────
# 结论卡按性质着色依赖这套类；缺失即静默无色（与老站 dk-dn 同类问题）。
ok2 = True
note2 = []
DK = ['dk-main', 'dk-caution', 'dk-risk', 'dk-data', 'dk-neutral', 'dk-dn']
for k in DK:
    n = len(re.findall(r'\.' + re.escape(k) + r'\s*\{', s))
    if n != 1:
        note2.append(f'⚠️ .{k} 定义 {n} 次（须=1）')
        ok2 = False
if s.count('/* DK-SEMANTIC-CSS v1') != 1:
    note2.append(f"⚠️ DK-SEMANTIC-CSS 块数={s.count('/* DK-SEMANTIC-CSS v1')}（须=1）")
    ok2 = False
if ok2:
    note2.append(f"{len(DK)} 个 dk-* 类定义各 1 次 ✓；CSS 块唯一 ✓")
print(f"{'✅' if ok2 else '❌'} [2/10] dk-* 语义色定义（结论卡着色依赖）：{'通过' if ok2 else '未通过'}")
for n in note2:
    print(f'      {n}')

# ── [3/10] 结论卡分类渲染逻辑在位 ────────────────────────────────────────
ok3 = True
note3 = []
i_rc = s.find('function renderConclusion')
if i_rc < 0:
    note3.append('⚠️ 未找到 renderConclusion 函数')
    ok3 = False
else:
    seg = s[i_rc:i_rc + 4000]
    for kw, why in [('rc-block', '结论块分类 class 未生成'),
                    ('dk-risk', 'risk 分类规则缺失'),
                    ('dk-caution', 'caution 分类规则缺失'),
                    ('dk-data', 'data 分类规则缺失'),
                    ('dk-main', 'main 分类规则缺失'),
                    ('border-left:3px solid', '块左侧色条未生成')]:
        if kw not in seg:
            note3.append(f'⚠️ renderConclusion 缺 {kw}（{why}）')
            ok3 = False
    # 首句加粗阈值须存在
    if not re.search(r'cut\s*<=\s*\d+', seg):
        note3.append('⚠️ 首句加粗阈值判断缺失')
        ok3 = False
if ok3:
    note3.append('renderConclusion 含 rc-block 分类 + 5 色规则 + 左侧色条 + 首句阈值 ✓')
print(f"{'✅' if ok3 else '❌'} [3/10] 结论卡分类渲染逻辑：{'通过' if ok3 else '未通过'}")
for n in note3:
    print(f'      {n}')

# ── [4/10] 旧模式 esc(asText(x) || x) 必须清零 ───────────────────────────
# 老站 2026-09-10 已治本为 esc(asTxt(x))；V3 曾残留旧模式。
# 判据必须精确到「esc( 包住整个 asText(x) || x 表达式」——
#   否则会误判 asTxt 自身实现里的 `asText(v) || Object.values(...)`（那是兜底逻辑，正确写法）。
# 同时跳过注释行，避免说明文字被当成代码。
ok4 = True
note4 = []
bad = []
for ln, line in enumerate(s.splitlines(), 1):
    if line.strip().startswith('//'):
        continue
    if re.search(r'esc\(\s*asText\([^)]*\)\s*\|\|\s*\w+\s*\)', line):
        bad.append(ln)
if bad:
    note4.append(f'⚠️ 旧模式 esc(asText(x) || x) 残留于行 {bad}（对象会渲染成 [object Object]）')
    note4.append('   → 修法：改用 esc(asTxt(x))，asTxt 已含对象字段兜底拼接')
    ok4 = False
else:
    note4.append('无旧模式残留 ✓（asTxt 内部的 asText(v) || … 为正确兜底，不计入）')
print(f"{'✅' if ok4 else '❌'} [4/10] 旧模式 esc(asText(x) || x) 清零：{'通过' if ok4 else '未通过'}")
for n in note4:
    print(f'      {n}')

# ── [5/10] asArr/asText/asTxt 三件套与老站对齐（asText 白名单须含 event）───
ok5 = True
note5 = []
if 'const asTxt' not in s:
    note5.append('⚠️ 缺 asTxt 定义')
    ok5 = False
m_at = re.search(r'const asText\s*=[^\n]*\n[^\n]*', s)
if not m_at:
    note5.append('⚠️ 未找到 asText 定义')
    ok5 = False
elif 'event' not in m_at.group(0):
    note5.append('⚠️ asText 白名单缺 event（V3 的 t1_radar 产物为 {time,event,impact}）')
    ok5 = False
if 'chips' in s and ('rich(asTxt(x))' not in s and 'esc(asTxt(x))' not in s):
    # 2026-09-18：chips 改用 rich(asTxt(x))（富文本白名单放行，详 [10/10]）；
    #   此处兼容旧写法 esc(asTxt(x))，两者居其一即通过
    note5.append('⚠️ chips 未使用 rich(asTxt(x)) / esc(asTxt(x))')
    ok5 = False
if ok5:
    _chip_fn = 'rich(asTxt(x))' if 'rich(asTxt(x))' in s else 'esc(asTxt(x))'
    note5.append(f'asArr/asText（含 event）/asTxt 齐备，chips 用 {_chip_fn} ✓')
print(f"{'✅' if ok5 else '❌'} [5/10] 文本归一化三件套（对齐老站）：{'通过' if ok5 else '未通过'}")
for n in note5:
    print(f'      {n}')

# ── [6/10] 空值兜底 + 逐段隔离在位（防「全页永久加载中」复发）────────────
ok6 = True
note6 = []
for kw, why in [('const num =', '数值格式化兜底 num() 缺失'),
                ('safe(', '单段渲染隔离 safe() 缺失'),
                ('unhandledrejection', '未捕获 promise 兜底缺失')]:
    if kw not in s:
        note6.append(f'⚠️ {kw}（{why}）')
        ok6 = False
# 禁止在**无空值守卫**的情况下直调 toLocaleString（us_sox.close=null 曾致整页卡死）。
# 判据按行：命中 `X.close.toLocaleString()` 的行若不含 `!= null` / `num(` 守卫则红灯
#   —— 例：`(s.close != null ? s.close.toLocaleString() : '—')` 是合法写法，不得误判。
_bad_ts = []
for ln, line in enumerate(s.splitlines(), 1):
    if line.strip().startswith('//'):
        continue
    if re.search(r'\b\w+(?:\.\w+)?\.close\.toLocaleString\(\)', line):
        if '!= null' not in line and '!=null' not in line and 'num(' not in line:
            _bad_ts.append(ln)
if _bad_ts:
    note6.append(f'⚠️ 无空值守卫的 close.toLocaleString() 直调，行 {_bad_ts}')
    ok6 = False
if ok6:
    note6.append('num() 兜底 + safe() 逐段隔离 + unhandledrejection 兜底齐备；close 直调均有 null 守卫 ✓')
print(f"{'✅' if ok6 else '❌'} [6/10] 空值兜底与逐段隔离：{'通过' if ok6 else '未通过'}")
for n in note6:
    print(f'      {n}')

# ── [7/10] 缠论买点数据源须为 gate_data.chan（obs_deduce 无该字段）────────
ok7 = True
note7 = []
if 'gate_data' not in s:
    note7.append('⚠️ 未从 gate_data 读取（缠论买点唯一有效源）')
    ok7 = False
elif 'chan' not in s:
    note7.append('⚠️ 未见 chan 字段读取')
    ok7 = False
else:
    i_chan = s.find('chanMap')
    if i_chan < 0:
        note7.append('⚠️ 未见 chanMap 构建（缠论列可能退回读 obs_deduce → 全为「—待补」）')
        ok7 = False
    else:
        seg = s[max(0, i_chan - 600):i_chan + 600]
        if 'obs_deduce' in seg and 'chanMap' not in seg[:seg.find('chanMap') + 10]:
            note7.append('⚠️ chanMap 附近仍引用 obs_deduce，请确认缠论源未被回退')
            ok7 = False
if ok7:
    note7.append('缠论买点源 = gate_data.chan（chanMap 构建在位）✓')
print(f"{'✅' if ok7 else '❌'} [7/10] 缠论买点数据源（gate_data.chan）：{'通过' if ok7 else '未通过'}")
for n in note7:
    print(f'      {n}')

# ── [8/10] 6 段「重点观测股推演」分层折叠卡（对齐老站 7.2 段 · 2026-09-11 增）──
# 背景：V3 原为「32 行平表 + 6 列」，窄视口折行、重点票与全池票无区分。
#   2026-09-11 按老站 daily_review 7.2 段改造为分层折叠卡：
#     L2 · 重点票完整三情景（源 obs_scenarios.json，可选）
#     L1 · 全池关键位总览（源 obs_deduce_latest.json，关键位全部机械计算）
#   守卫点 ① CSS 起止标记各 1 次（防重复插入 / 幂等替换误删后方代码）
#          ② 27 个折叠卡类必须有 CSS 定义（否则「有标记无样式」静默退化成普通文字）
#          ③ 关键函数在位 ④ L2 必须优雅降级（obs_scenarios 缺失不得破页）
#          ⑤ 旧平表已移除 ⑥ L1 触发线不得含动作词（红线：仅客观技术表述）
ok8 = True
note8 = []
CSS_S, CSS_E = '/* OBS-FOLD-CSS v3-1 ·', '/* /OBS-FOLD-CSS v3-1 */'
if s.count(CSS_S) != 1:
    note8.append(f'⚠️ CSS 起始标记出现 {s.count(CSS_S)} 次（须=1）')
    ok8 = False
if s.count(CSS_E) != 1:
    note8.append(f'⚠️ CSS 结束标记出现 {s.count(CSS_E)} 次（须=1）→ 幂等替换会误删后方代码')
    ok8 = False
_style = '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>', s, re.S))
OBS_CLS = ['obs-sec', 'obs-list', 'obs-grid', 'obs-fold', 'obs-nm', 'obs-cd', 'obs-sc', 'obs-bd',
           'obs-cv', 'obs-px', 'obs-kl', 'obs-line', 'obs-body', 'obs-rsn', 'obs-stbl', 'obs-sum',
           'obs-stwrap', 'ob-tag', 'ob-tag-a', 'ob-tag-b', 'ob-tag-c',
           'b-up', 'b-dn', 'b-ms', 'kl-s', 'kl-r', 'kl-n']
_lack = [c for c in OBS_CLS if not re.search(r'\.' + re.escape(c) + r'\s*[,{]', _style)]
if _lack:
    note8.append(f'⚠️ 折叠卡类无 CSS 定义（会静默退化成普通文字）：{_lack}')
    note8.append('   → 修法：在 OBS-FOLD-CSS 块内补定义（勿动 index 其他部分）')
    ok8 = False
for _fn in ['obsKey', 'obsTrigger', 'obsKl', 'obsL2', 'obsL1', 'obsSum', 'loadObsDeduce']:
    if not re.search(r'function\s+' + _fn + r'\s*\(', s):
        note8.append(f'⚠️ 缺函数 {_fn}()')
        ok8 = False
# 数据源纪律（2026-09-11 增）：主源必须是**配对载荷 obs_panel.json**（第 5 段映射分析 + 第 6 段观测股 = 2 处），
#   回退才是 obs_deduce_latest + obs_scenarios。旧「直读 latest 当唯一源」必须清零 ——
#   否则盘后 latest 被刷成当日、而页面口径还是上一交易日 → 卡片上的收盘价与情景里的价位不是同一套数据。
# 2026-11-29 更新：第 5 段的「A 股映射分析」已按审计②移除（与第 6 段同源重复）→
#   主源 obs_panel.json 现在只有第 6 段 1 处引用；若将来恢复 5 段映射，应把阈值改回 2。
_n_panel = s.count("tryJ('../output/obs_panel.json')")
if _n_panel < 1:
    note8.append(f'⚠️ 主源 obs_panel.json 引用 {_n_panel} 处（期望 ≥1：第 6 段观测股）')
    note8.append('   → 修法：python3 build_obs_section.py --data-date <上一交易日> --panel-only 产出载荷后重跑生成器')
    ok8 = False
# 反向防回退：5 段不得再出现 A 股映射 chips（与第 6 段重复）；美股映射必须保留（6 段不含该项）
if '<b style="color:var(--red)">主线契合</b>' in s:
    note8.append('⚠️ 第 5 段 A 股映射（主线契合）已按审计②移除，检出回退 → 会与第 6 段重复')
    ok8 = False
if 'holding_map.us）：' not in s:
    note8.append('⚠️ 第 5 段「美股映射（v3_reasoning.holding_map.us）」丢失（第 6 段不含该项，删了即丢信息）')
    ok8 = False
if s.count("const od = await tryJ('../output/obs_deduce_latest.json')"):
    note8.append('⚠️ 第 5 段映射分析仍直读 obs_deduce_latest.json（未走配对载荷）→ 数据日会与页面口径错位')
    ok8 = False
for _k, _w in [("tryJ('../output/obs_scenarios.json')", 'obs_scenarios.json'),
               ("tryJ('../output/obs_deduce_latest.json')", 'obs_deduce_latest.json')]:
    if _k not in s:
        note8.append(f'⚠️ 未保留 {_w} 回退（载荷缺失时会破页，须优雅降级）')
        ok8 = False
if "'(9-8 " in s or '· 9-8 数据' in s:
    note8.append('⚠️ 残留硬编码数据日「9-8」（日期一律取实际 data_date，禁写死）')
    ok8 = False
if '<th>开盘方式</th>' in s:
    note8.append('⚠️ 旧平表残留（<th>开盘方式</th>）')
    ok8 = False
_i_tr = s.find('function obsTrigger')
_seg_tr = s[_i_tr:s.find('function obsKl', _i_tr)] if _i_tr >= 0 else ''
_bad_w = [w for w in ['买入', '卖出', '减仓', '加仓', '清仓', '止损', '止盈'] if w in _seg_tr]
if _bad_w:
    note8.append(f'⚠️ L1 触发线含动作词 {_bad_w}')
    note8.append('   → 红线：动作词只允许出现在 L2 的「推测专家操作」列，L1 须纯客观技术表述')
    ok8 = False
if '推测专家操作' not in s:
    note8.append('⚠️ 缺「推测专家操作」列标题（红线委婉口径）')
    ok8 = False
# 生成链反查（铁律 15 第四维）：该段 JS 由 build_v3_obs_section.py 拥有，手工改过就会被抓
_GEN = 'build_v3_obs_section.py'
if not os.path.exists(_GEN):
    note8.append(f'⚠️ 缺生成脚本 {_GEN}（本段 JS 由它拥有，手工改会被覆盖）')
    ok8 = False
else:
    import subprocess
    _r = subprocess.run([sys.executable, _GEN, '--check'], capture_output=True, text=True)
    if _r.returncode != 0:
        note8.append(f'⚠️ {_GEN} --check 未通过（段内容与生成器不一致）：')
        for _l in ((_r.stdout or '') + (_r.stderr or '')).strip().splitlines()[:4]:
            note8.append('      ' + _l)
        note8.append('   → 修法：改 build_v3_obs_section.py 的 NEW_JS 后重跑，勿直接手改 index')
        ok8 = False
if ok8:
    note8.append(f'CSS 起止标记各 1 次 ✓；{len(OBS_CLS)} 个折叠卡类定义齐备 ✓；7 个函数在位 ✓')
    note8.append('主源 obs_panel.json（配对载荷）✓；回退链齐备 ✓；无硬编码数据日 ✓')
    note8.append('旧平表已移除 ✓；触发线无动作词 ✓；「推测专家操作」口径在位 ✓')
print(f"{'✅' if ok8 else '❌'} [8/10] 6 段分层折叠卡（对齐老站 7.2）：{'通过' if ok8 else '未通过'}")
for n in note8:
    print(f'      {n}')

# ── [9/10] 第 7 段「新闻 × 资金交叉验证」象限字面值一致性 + 全量展开（2026-09-16 增）──
# 背景见文件头第 5 条。四项判据：
#   ① 渲染侧 QUAD 数组 == 生成器侧 QUADRANTS（逐项相等且 = 4 类）→ 否则对应类明细静默漏空
#   ② verdict_of 的 return 字面值必须全部 ⊆ QUADRANTS
#   ③ 第 7 段内截断写法（mkList( / .slice(0, n)）清零 → 防「固定 Top-N 预览」回退
#   ④ 字面值越界的前端报警在位 → 数据漂移时页面自曝，而非静默少一块
ok9 = True
note9 = []
GEN9 = 'review/build_cross_analysis.py'
_rq, _gq = [], []
_i9 = s.find('function loadCrossAnalysis')
_seg9 = s[_i9:s.find('function loadBacktest', _i9)] if _i9 >= 0 else ''
if not _seg9:
    note9.append('⚠️ 未找到 loadCrossAnalysis()（第 7 段渲染入口）')
    ok9 = False
else:
    _m9 = re.search(r"const QUAD = \[([^\]]*)\]", _seg9)
    if not _m9:
        note9.append('⚠️ loadCrossAnalysis 内缺 QUAD 象限字面值数组（须与生成器 QUADRANTS 同源）')
        ok9 = False
    else:
        _rq = re.findall(r"'([^']+)'", _m9.group(1))
    if not os.path.exists(GEN9):
        note9.append(f'⚠️ 缺生成脚本 {GEN9}（象限字面值权威源）')
        ok9 = False
    else:
        _g9 = open(GEN9, encoding='utf-8').read()
        _gm9 = re.search(r'QUADRANTS\s*=\s*\(([^)]*)\)', _g9)
        _gq = re.findall(r'"([^"]+)"', _gm9.group(1)) if _gm9 else []
        if not _gq:
            note9.append('⚠️ 生成器缺 QUADRANTS 元组（字面值唯一权威）')
            ok9 = False
        _rets9 = re.findall(r'return\s+"([^"]+)"\s*,\s*"', _g9)
        if _gq and (set(_rets9) - set(_gq)):
            note9.append(f'⚠️ verdict_of 返回值 {sorted(set(_rets9))} 越界于 QUADRANTS {_gq}')
            ok9 = False
    if _rq and _gq:
        if _rq != _gq:
            note9.append(f'⚠️ 渲染侧 QUAD {_rq} ≠ 生成器侧 QUADRANTS {_gq} → 对应类明细会静默漏空')
            ok9 = False
        if len(_rq) != 4:
            note9.append(f'⚠️ 象限数 {len(_rq)} ≠ 4（四象限须全覆盖）')
            ok9 = False
    for _bad9 in ['mkList(', '.slice(0, n)']:
        if _bad9 in _seg9:
            note9.append(f'⚠️ 第 7 段残留截断写法「{_bad9}」（每类须全量可展开，禁固定 Top-N）')
            ok9 = False
    if 'unk.length' not in _seg9 or '越界' not in _seg9:
        note9.append('⚠️ 第 7 段缺「判定字面值越界」前端报警（数据漂移会静默少一块）')
        ok9 = False
if ok9:
    note9.append(f'渲染侧 QUAD == 生成器侧 QUADRANTS（{_gq}）✓；四象限全覆盖 ✓')
    note9.append('截断写法已清零（每类 <details> 全量展开）✓；字面值越界前端报警在位 ✓')
print(f"{'✅' if ok9 else '❌'} [9/10] 第 7 段象限字面值一致性 + 全量展开：{'通过' if ok9 else '未通过'}")
for n in note9:
    print(f'      {n}')

# ── [10/10] 富文本白名单渲染（agent 手写内容的 <b>/dk-* 须放行）────────────
#   2026-09-18 立：ai_synthesis 各字段由本机 agent 手写，含 <b> 强调与
#   <span class="dk-*"> 语义色；此前渲染侧统一 esc() 转义 → 页面上直接显示
#   字面「<b>…</b>」文字（用户报「V3 线上有大量 <b>  </b>」）。
#   治本 = review/patch_v3_richtext.py 注入 rich()（白名单放行，其余仍转义）。
note10 = []
ok10 = True
_RICH_FILES = ['review_v3/index.html', 'review_v3/index_hide89.html',
               'deploy/review_v3/index.html', 'deploy/review_v3/index_hide89.html']
_RICH_MARK = 'V3-RICHTEXT-BEGIN'
_RICH_OLD = ['esc(title)', 'esc(lead)', 'esc(rest)', 'esc(firstSentence)',
             'esc(t.desc)', 'esc(t.event || t.text || t.desc', "esc(r.desc || '')",
             'h += \'<div class="dr-note">· \' + esc(t) + \'</div>\';']
for _p in _RICH_FILES:
    if not os.path.exists(_p):
        note10.append(f'⚠️ 缺副本 {_p}')
        ok10 = False
        continue
    _s = open(_p, encoding='utf-8').read()
    if _RICH_MARK not in _s:
        note10.append(f'⚠️ {_p} 缺 rich 定义块（{_RICH_MARK}）→ 内容里的 <b> 会显示成字面标签')
        ok10 = False
        continue
    _nrich = len(re.findall(r'\brich\(', _s))
    if _nrich < 12:
        note10.append(f'⚠️ {_p} rich( 调用点仅 {_nrich}（< 12），内容标签仍会被转义')
        ok10 = False
    _hit = [o for o in _RICH_OLD if o in _s]
    if _hit:
        note10.append(f'⚠️ {_p} 残留未改写的 esc() 内容调用点：{_hit}')
        ok10 = False
# 内容侧断言：ai_synthesis 含 <b> 时渲染侧必须已放行
try:
    import json as _json10
    _syn10 = _json10.load(open('output/v3_reasoning_latest.json', encoding='utf-8')).get('ai_synthesis', {})
    _nb10 = str(_syn10).count('<b>')
    if _nb10 and not ok10:
        note10.append(f'⚠️ ai_synthesis 含 {_nb10} 个 <b>，但渲染侧未放行 → 必然显示字面标签')
except Exception:
    pass
if ok10:
    note10.append('4 份副本 rich 定义 + 调用点齐备（≥12）✓；旧 esc() 内容调用点已清零 ✓')
    note10.append('ai_synthesis 的 <b> / dk-* span 按白名单渲染，其余（含 <script>）仍转义 ✓')
print(f"{'✅' if ok10 else '❌'} [10/10] 富文本白名单渲染（agent 内容不被转义）：{'通过' if ok10 else '未通过'}")
for n in note10:
    print(f'      {n}')

# ── 总结 ────────────────────────────────────────────────────────────────
all_ok = (ok1 and ok2 and ok3 and ok4 and ok5 and ok6 and ok7 and ok8 and ok9 and ok10)
print(f"\n{'✅ 全部通过' if all_ok else '❌ V3 存在守卫项未通过，修复后重跑'}")
sys.exit(0 if all_ok else 1)
