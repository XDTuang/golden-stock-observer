#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-04 盘前版 analysis.html 构建（分段精确替换 · 幂等可重放）"""
import json, re, sys, io
P = 'data/daily_review/analysis.html'
s = open(P, encoding='utf-8-sig').read()
orig_len = len(s)

DR = 'data-version="preopen-0840" data-review-date="2026-12-04" data-for-date="2026-12-04"'
ca = json.load(open('output/cross_analysis.json'))
Q = ca['summary']
QA, QB, QC, QD = Q['共振'], Q['背离'], Q['暗线'], Q['双冷']
TOT_NEWS = sum(x['news_count'] for x in ca['items'])
TOT_FLOW = sum(x['flow_yi'] for x in ca['items'])


def rep(s, start, end, new):
    i = s.find(start)
    j = s.find(end, i + len(start))
    assert i >= 0, 'start not found: ' + start[:40]
    assert j > i, 'end not found: ' + end[:40]
    return s[:i] + new + s[j:]


# ── 头部版本注释 ─────────────────────────────────────────
HEADER = '''<!--
  ═══════════════════════════════════════════════════════════════════
  每日复盘 · 2026-12-04（周五）盘前版（08:40 档）· 数据日 2026-12-03（周三）· 指引日 2026-12-04（周五）
  ═══════════════════════════════════════════════════════════════════
  本版数据口径（逐项可核）：
    · A股    = 2026-12-03 完整收盘（上证 3,664.02 −0.10% / 深成 11,035.20 −0.25% / 创业板 2,464.51 −0.80% /
               科创50 1,383.20 −1.04% / 北证50 879.50 −0.06% / 沪深300 4,059.93 −0.40% / 中证500 6,594.31 +0.33%）
    · 美股   = 2026-12-03 完整收盘（道 51,156.87 −0.20% / 标普 7,405.98 +0.06% / 纳 24,773.02 +0.34% /
               存储四线 4/4 涨 均值 +6.74% / 光通信三线 3/3 涨 均值 +3.21% / 费半代理 +4.35% / NVDA −0.76% /
               医疗 10 只 −0.36%）；本版开盘前已落定，为 12/04 的正式外部锚
    · 亚太   = 2026-12-04 早盘实时（08:43 抓取：日经 62,023.32 +0.67% / KOSPI 5,656.09 +2.50%；
               韩存储 09:43 KST：海力士 1,415,000 +5.83% / 三星 208,750 +3.86%）；港股为 12-03 收盘
               （恒生 22,536.62 −0.56% / 恒科 3,517.81 −0.64%），12/04 港股未开盘
    · 商品   = 2026-12-03（现货金 3,745.19 +2.31% / COMEX 3,772.23 +2.52% / WTI 85.21 −2.04% / 布伦特 93.46 −1.96%）；
               人民币中间价 6.7052；碳酸锂主连 88,520
    · 美债   = 12-03 收盘 10Y 5.0744% / 30Y 5.4151% / 2Y 4.8581%（新闻轨披露，乐股源侧仍停 12-02）
    · VIX    = 18.38（CBOE 12-02 结算，−4.57%）；12-03 结算跨零点（T+1 04:15）未入板
    · 板块K线 = 申万宏源 2026-12-03（lag=0）；7.1b 段技术面以此为准
    · 广度/情绪 = realtime.json 2026-12-03 22:16 收盘重算（涨 2,973 / 跌 1,473 / 平 159 / 涨跌比 2.02 /
               涨停 101 / 跌停 22 / 主力 −229.36 亿 / 情绪分 45「震荡分化」/ L2 仓位 [40,60]）；
               成交 16,282.7 亿（指数口径：沪 7,287.2 + 深 8,995.5，前值 18,182.8 → 缩量 1,900.1 亿 / −10.45%）
    · 板块技术 = L4 0 / L3 1（基础化工）/ L2 5 / L1 25；趋势 上行 1 / 下跌反弹 11 / 下跌破位 19
  四象限以 output/cross_analysis.json（generated_at 2026-12-04 08:37 / date 2026-12-04 / data_date 2026-12-03 /
  flow_date 2026-12-03 / session preopen）现场现算为准：
    · 本版 共振 A = 1 / 背离 B = 6 / 暗线 C = 5 / 双冷 D = 19
    · 上一版：共振 1 / 背离 2 / 暗线 5 / 双冷 23（12/03 收盘版 22:15，仅作历史引用、非当前值）
    · 迁移主因 = 语料窗口由「12/03 单日 306 条」扩为「12/03 + 12/04 共 402 条」（+31.4%），
      资金列 31 席逐项零变化（两版同为 −238.49 亿、6 进 25 出）⇒ 纯语料侧扩容，
      计算机/军工/银行/电力设备四席跨过「日均 8 条」热度门槛，由双冷转背离。
  「其他专家持股参考（非本人）」标的一律只给客观技术读数，不含任何加减仓建议。
  凡引用上一版的方向 / 开盘档 / 仓位 / 象限数字，一律标注「上一版」，不作为当前值。
  运维纪律（推送范围 / 授权 / 协作约定）不入本文件。
-->

'''
s = s[:s.find('<!--\n  ═══')] + HEADER + s[s.find('<!-- 0 结论先行 -->'):]

# ── 0 结论先行 ────────────────────────────────────────────
SEC0 = f'''<!-- 0 结论先行 --><div class="dr-h" {DR}>0 · 结论先行（速览卡 · <b>12/04 周五 盘前版</b> · 数据日 <b class="dk-up">12/03（周三）</b> · A股 <b class="dk-up">12/03 完整收盘〔基准〕</b> · 美股 <b class="dk-up">12/03 完整收盘〔新锚，已落定〕</b> · 亚太 <b class="dk-up">12/04 早盘实时 08:43</b> · 指引 <b>12/04（周五）</b>）</div>
<div class="dr-card" style="margin-top:4px" data-preopen="1" data-agent="preopen">
<div class="dr-tag" style="margin-top:0px">① 一句话结论</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-main">外部存储链全面点火，今日的考题不是「涨不涨」，而是「高开接不接得住」—— 方向上调一档，仓位只加 5pct。</b>隔夜美股指数平淡（道 <b class="dk-caution">−0.20%</b> / 标普 <b class="dk-up">+0.06%</b> / 纳 <b class="dk-up">+0.34%</b>），但结构极端分化：<b class="dk-up">存储四线 4/4 涨、均值 +6.74%</b>（SNDK <b class="dk-up">+12.27%</b> / MU <b class="dk-up">+5.78%</b> / SKHY ADR <b class="dk-up">+6.88%</b> / WDC <b class="dk-up">+2.04%</b>）、<b class="dk-up">光通信三线 3/3 涨、均值 +3.21%</b>、<b class="dk-up">费半代理 +4.35%</b>。</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-up">亚太今晨没有回吐，这一点比涨幅更重要：</b>KOSPI <b class="dk-up">+2.50%</b>、海力士正股 <b class="dk-up">+5.83%</b>（09:43 KST，较 08:35 的 +5.42% 继续抬升）、三星 <b class="dk-up">+3.86%</b>、日经 <b class="dk-up">+0.67%</b>；日本芯片股同步（铠侠 <b class="dk-up">+7.3%</b>、爱德万 <b class="dk-up">+4.3%</b>）。<b class="dk-main">强度排序 = 海力士 &gt; 三星 &gt; KOSPI &gt; 日经 —— 与 11/10、11/12 两次「按 AI 硬件纯度回吐」的排序完全同构，方向却相反，说明这一轮是「按纯度买入」。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-risk">但 A股 的内部账本昨天刚被打坏：</b>12/03 电子一级净流出 <b class="dk-risk">86.47 亿</b>（31 席最大流出）、两市缩量 <b class="dk-risk">10.45%</b>、情绪分 <b class="dk-risk">45（震荡分化）</b>、主力 <b class="dk-risk">−229.36 亿</b>。<b class="dk-caution">⇒ 「外部 +6.7% 的存储」对上一个「内部 −86 亿的电子」，最可能的形态是高开、然后看资金是否回流 —— 这正是本版把开盘档定为「高开回吐压力」而非「高开延续」的全部理由。</b></div>
<div class="dr-tag" style="margin-top:10px">② 四条硬读数</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-up">A · 外部锚是「价格 + 评级 + 亚太」三重确认，不是单点反弹：</b>SNDK <b class="dk-up">+12.27%</b>（12/02 −4.05%，一日反包三倍）、MU <b class="dk-up">+5.78%</b> 且 <b>高盛同日上调美光评级至「买入」</b>（目标价下调至 1,100 美元，属「评级升、目标降」的分歧式上调）、费半代理 <b class="dk-up">+4.35%</b>，叠加今晨韩日存储链续强。<b class="dk-main">⇒ 这不再是「情绪修复」，而是「价格数据（DRAM 连 10 月新高）+ 卖方评级 + 亚太正股」三处同向。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-caution">B · 监管尾部风险边际缓解，但没解除：</b>特朗普 12/04 03:25 表示「如果什么都没发现，就应该结束对英伟达的调查」；黄仁勋已出席参议院听证会。<b>NVDA 日内一度跌超 3%、尾盘收窄至 <b class="dk-risk">−0.76%</b></b>。<b class="dk-caution">⇒ 从「拆分风险」回到「调查风险」，是降级而非出清，故本版不给 NVDA 链溢价。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-up">C · 流动性有明确托底：</b>央行 <b class="dk-up">12/04 开展 8,000 亿元买断式逆回购</b>（12/03 17:01 公告），叠加 11 月 PMI 双破 50（制造业 49.4 / 非制造业 49.7）后的政策预期。<b class="dk-main">⇒ 但 8,000 亿是「资金面」不是「情绪面」，历史经验是「跌幅收窄」而非「趋势反转」。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-caution">D · 今夜 21:30 美国 11 月非农是本版唯一的「未定价变量」：</b>预期 <b>9.0 万</b>、前值 <b>16.5 万</b>；11 月 ADP 已降至 <b>7.6 万</b>（预期 8.0 / 前值 8.6），初请 <b>18.1 万</b>（预期 19.5）显示裁员未失控。<b class="dk-caution">CME 12 月加息 25bp 概率 <b>91.9%</b>（12/04 06:07）—— 加息已被充分定价，故非农的杀伤力在「就业崩塌」而非「就业强」。</b></div>
<div class="dr-tag" style="margin-top:10px">③ 本版判定（跨页同值：老站 / V3 / feed_review 三处一致）</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>方向</b> <b class="dk-main">中性偏多</b>（上一版「中性」，上调一档）· <b>置信度</b> <b class="dk-caution">中</b> · <b>开盘档（12/04）</b> <b class="dk-caution">高开回吐压力</b> · <b>仓位</b> <b class="dk-main">25%–35%</b>（上一版 20%–30%，<b class="dk-up">上调 5pct</b>）· <b>风险</b> <b class="dk-risk">中高</b> · <b>四象限</b> <b>本版 1 / 6 / 5 / 19</b>（上一版 1 / 2 / 5 / 23）。</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-caution">为什么只上调一档、只加 5pct</b>：① 资金侧没有任何改善 —— 31 席 <b class="dk-risk">−238.49 亿</b>两版逐项同值，电子 −86.47 亿是当日最大流出；② 情绪 45 属「震荡分化」下沿，缩量 10.45% 意味着承接盘薄；③ 今夜非农在前，任何重仓都在为「未知数据」付期权费。<b class="dk-main">⇒ 上调的是「方向」（外部锚已确认），不调的是「节奏」（内部资金未确认）。</b></div>
</div>


'''

s = rep(s, '<!-- 0 结论先行 -->', '<!-- 0.5 深度判读 -->', SEC0)

# ── 0.5 深度判读 ─────────────────────────────────────────
SEC05 = f'''<!-- 0.5 深度判读 --><div class="dr-h" {DR}>0.5 · 深度判读（三件事必须讲清：上一版指引的「对与错」、今日「变了什么」、四象限「由上一版 1/2/5/23 变为本版 {QA}/{QB}/{QC}/{QD} 意味着什么」）</div>
<div class="dr-card" style="margin-top:4px">
<div class="dr-tag" style="margin-top:0px">① 上一版（12/03 收盘版 22:15）的裁决 —— 诚实记录</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>上一版给的是：</b>「中性 / <b>中</b>置信度 / 12/04 开盘档 <b>平开偏弱</b> / 仓位 <b>20%–30%</b> / 风险 中高 / 四象限 <b>上一版 1 / 2 / 5 / 23</b>」，三情景为 A 25% &gt;3,675 / B 50% 3,650–3,675 / C 25% &lt;3,650。<b class="dk-risk">❌ 开盘档已被今夜外部直接推翻：</b>上一版给「平开偏弱」的依据是「NVDA 盘前 −4% + 主力 −229 亿惯性」，而 NVDA 尾盘收窄至 <b>−0.76%</b>、存储四线 <b>4/4 涨 +6.74%</b>、亚太今晨无回吐 —— <b>前提全部消失</b>。<b class="dk-main">⇒ 本版据此把开盘档上修两档至「高开回吐压力」，并显式撤回上一版的低开假设。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-up">✅ 上一版做对的两件事：</b>① 把「金钻 3 只全部失守 MA5」写进仓位纪律（今日仍适用，见 7.4）；② 把「央行 8,000 亿 = 资金面而非情绪面」定性清楚 —— 今日盘前正是这条判据在起作用（流动性托底，但不构成追涨理由）。<b class="dk-caution">⚠️ 半对半错的一条：</b>上一版判断「化工是唯一三重确认的主线、明日看二板」，方向对；但它把化工摆在「第一层可执行」的同时把仓位压到 20%–30%，<b>等于用最低仓位持有最强主线</b> —— 本版把这个矛盾显式化：仓位上调的 5pct 优先给「电子/存储的修复」，化工仍按「一日定价、三日分化」处理。</div>
<div class="dr-tag" style="margin-top:10px">② 今日变了什么（三条，按重要性）</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-up">① 存储链从「连续回吐」转为「单日暴力反包」，且全球同步：</b>12/02 存储四线 0/4 涨、均值 −2.95%（SNDK −4.05 / WDC −4.16），12/03 直接 <b class="dk-up">4/4 涨、均值 +6.74%</b>（SNDK <b class="dk-up">+12.27</b> / SKHY <b class="dk-up">+6.88</b> / MU <b class="dk-up">+5.78</b> / WDC <b class="dk-up">+2.04</b>）；今晨韩存储正股继续（海力士 <b class="dk-up">+5.83%</b>）、日本芯片股（铠侠 <b class="dk-up">+7.3%</b>）。<b class="dk-main">⇒ 这是「价格数据 + 卖方评级 + 亚太正股」三重同向，性质从「情绪修复」升级为「景气确认」。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-caution">② 但 A股 的存储筹码昨天刚被砸穿：</b>电子 −86.47 亿（前一日 +45.96 亿，单日摆动 −132.4 亿），是全市场最大流出；同期基础化工 +20.28 亿为最大流入。<b class="dk-main">⇒ 这意味着今日电子高开的「对手盘」不是获利盘，而是昨日割肉盘的「空仓反悔」—— 这类资金特征是「开盘抢、10:30 前撤」，故 10:30 前的量能比开盘涨幅更能定性。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-caution">③ 恒生与 A股 的背离继续扩大：</b>12/03 恒生 <b class="dk-risk">−0.56%</b>、恒科 <b class="dk-risk">−0.64%</b>，连续两日弱于 A股；今日 A股 若因存储高开而港股科技不跟，则说明资金是「行业性」而非「区域性」流入。<b class="dk-main">⇒ 这是一条现成的证伪线：恒科 09:30 后若不能转正，则本版的「方向上调」应降回「中性」。</b></div>
<div class="dr-tag" style="margin-top:10px">③ 四象限迁移：由上一版 1/2/5/23 变为本版 {QA}/{QB}/{QC}/{QD} 意味着什么</div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:8px 0">
  <div style="background:var(--bg-subtle);border-radius:8px;padding:10px 12px"><div style="font-size:12.5px"><b class="dk-up">共振 A = {QA}</b>（上一版 1）</div><div style="font-size:12.5px;color:var(--text-muted);line-height:1.6">仍仅 <b>有色金属</b>（语料 31 条 / 资金 <b class="dk-up">+8.92 亿</b>）。语料由 18 条增至 31 条，资金逐项未变。</div></div>
  <div style="background:var(--bg-subtle);border-radius:8px;padding:10px 12px"><div style="font-size:12.5px"><b class="dk-risk">背离 B = {QB}</b>（上一版 2）</div><div style="font-size:12.5px;color:var(--text-muted);line-height:1.6">电子 87 条 / <b class="dk-risk">−86.47 亿</b>、计算机 61 / −13.14、汽车 37 / −9.46、军工 31 / −11.69、银行 24 / −11.53、电力设备 18 / −7.03 —— <b>后四席是新进</b>，全部因语料跨过日均 8 条门槛。</div></div>
  <div style="background:var(--bg-subtle);border-radius:8px;padding:10px 12px"><div style="font-size:12.5px"><b class="dk-caution">暗线 C = {QC}</b>（上一版 5）</div><div style="font-size:12.5px;color:var(--text-muted);line-height:1.6">基础化工 +20.28、美容护理 +2.41、非银 +2.14、综合 +1.88、房地产 +1.42。<b>席位与上一版完全相同</b>。</div></div>
  <div style="background:var(--bg-subtle);border-radius:8px;padding:10px 12px"><div style="font-size:12.5px"><b class="dk-neutral">双冷 D = {QD}</b>（上一版 23）</div><div style="font-size:12.5px;color:var(--text-muted);line-height:1.6">23 → {QD} 席，减少的 4 席即上述「双冷转背离」。<b>减的是「没故事」，不是「来了钱」</b>。</div></div>
</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-main">迁移主因（必须与上一版区分）：上一版写的是「资金列整体翻负，31 席由 18 进 13 出变为 6 进 25 出」；本版恰恰相反 —— 资金列 31 席逐项<b>零变化</b>（两版同为 −238.49 亿、6 进 25 出），变的是语料窗口由 12/03 单日 306 条扩为 12/03+12/04 共 402 条（+31.4%）。</b><b>两种成因性质完全不同：前者是「真金白银撤出」，后者是「新闻池扩容导致的热度抬升」。故本版不得据此上调电子仓位，象限变化只能读作「关注度回归」，不能读作「资金回补」。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-caution">必须点明的一处口径陷阱：</b>电子语料 32 → 87 条（日均 16 → 43.5 条），增幅 172%，是全部 31 席最大。<b>但这 87 条几乎全是「存储暴涨 / 费半 +4.35% / 高盛上调美光」的隔夜报道，属「外部映射型语料」而非「A股 内生型语料」。</b>本轮窗口（{ca.get('news_window_days')} 日）内 A股 电子自身只有昨日 −86.47 亿这一条硬读数。<b class="dk-main">⇒ 结论：电子的「背离 B」标签今日信息量很低 —— 它是被外部新闻抬进门槛的，真正的资金验证要等今日盘中。</b></div>
</div>
<!-- 1 当日A股走势 -->'''

s = rep(s, '<!-- 0.5 深度判读 -->', '<!-- 1 当日A股走势 -->', SEC05)

# ── 1 当日 A股走势 ───────────────────────────────────────
SEC1 = f'''<!-- 1 当日A股走势 --><div class="dr-h" {DR}>1 · 基准日 A 股走势（<b>2026-12-03 周三 完整收盘</b> · 低开缩量 · 化工接棒存储失血 · 作为 12/04 的定价基准）</div>
<div class="dr-card" style="margin-top:4px">
<div class="dr-scroll"><table class="dr-tbl"><thead><tr><th>时段</th><th>上证</th><th>事件</th></tr></thead><tbody><tr><td><b>09:30 开盘</b></td><td class="num"><b class="dk-caution">3,657.99（−0.27%）</b></td><td><div class="dr-wrap">低开，落在上一版（12/03 盘前）「平开偏强」区间之下；承接 12/02 尾盘 15 分钟回吐</div></td></tr><tr><td><b>09:30–10:15</b></td><td class="num">探至 <b class="dk-risk">3,649.47（−0.50%）</b></td><td><div class="dr-wrap">早盘杀跌，科创50 同步走弱；此阶段主力净流出最快</div></td></tr><tr><td><b>10:15–13:30</b></td><td class="num">冲高 <b class="dk-up">3,673.76（+0.16%）</b></td><td><div class="dr-wrap">化工（<b class="dk-up">+2.13%</b>）与贵金属（<b class="dk-up">+6.01%</b>）带动指数翻红；<b class="dk-caution">但未触及 3,686</b></div></td></tr><tr><td><b>13:30–15:00</b></td><td class="num">回落收 <b class="dk-caution">3,664.02（−0.10%）</b></td><td><div class="dr-wrap">午后电子/计算机再度走弱，尾盘小幅拉回，收在日内中位偏上</div></td></tr></tbody></table></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-main">分时结构的三点判读（对今日仍有指导意义）：</b>① <b>低开即最低区</b> —— 3,649.47 出现在开盘 45 分钟内、全日未再下破，说明 3,650 一带有承接；② <b>冲高不过前高</b> —— 最高 3,673.76，多头未取得定价权；③ <b>尾盘拉回一半</b> —— 从低点回收 14.55 点，收在日内振幅 60% 位置，属「弱平衡」而非「破位」。<b class="dk-main">⇒ 今日（12/04）若高开，第一道考题就是能否站上 3,673.76（昨日高点），第二道是 3,686。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-caution">指数分化揭示的结构：</b>中证500 <b class="dk-up">+0.33%</b> 与沪深300 <b class="dk-caution">−0.40%</b> 裂口 <b>0.73pct</b>；创业板 <b class="dk-caution">−0.80%</b>、科创50 <b class="dk-risk">−1.04%</b> 最弱。<b>创业板盘中最高 2,503.83（+0.78%）一度翻红，尾盘全额回吐并收在当日最低附近（低 2,455.04）—— 最典型的「冲高失败」分时。</b><b class="dk-main">⇒ 今日若存储链带动创业板高开，必须复核昨天这个「冲高失败」的形态是否被修复，否则同一剧本会重演。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>成交与广度：</b>指数口径 <b>16,282.7 亿</b>（沪 7,287.2 + 深 8,995.5），较前值 18,182.8 亿 <b class="dk-risk">缩量 1,900.1 亿（−10.45%）</b>；涨 <b class="dk-up">2,973</b> / 跌 <b class="dk-risk">1,473</b> / 平 159（比 <b class="dk-up">2.02</b>）、涨停 <b class="dk-up">101</b> / 跌停 22、主力 <b class="dk-risk">−229.36 亿</b>、情绪 <b class="dk-risk">45（震荡分化）</b>。<b class="dk-caution">口径提示：成交额取指数口径（沪+深）；个股加总口径（13,711.3 亿）单列，两者不可混比。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-main">一句话总结基准日：</b>指数被权重（沪深300 −0.40%）拖住，题材靠政策（化工涨停潮）与避险（黄金）撑住，资金总量缩了一成。<b>「跌得不深、但也没钱进来」—— 这是今日高开之后能否延续的原始约束条件。</b></div>
</div>
<!-- 1.1 当日 TOP10 -->'''
s = rep(s, '<!-- 1 当日A股走势 -->', '<!-- 1.1 当日 TOP10 -->', SEC1)

# ── 2 亚太与商品利率 ─────────────────────────────────────
SEC2 = f'''<!-- 2 亚太与商品利率 --><div class="dr-h" {DR}>2 · 亚太与商品利率（日韩 = <b class="dk-up">12/04 早盘实时 08:43</b>；港股 = <b>12/03 收盘（12/04 未开盘）</b>；商品 / 汇率 = <b>12/03</b>；美债 = <b class="dk-up">12/03 收盘（新闻轨披露）</b>）</div>
<div class="dr-card" style="margin-top:4px">
<div class="dr-scroll"><table class="dr-tbl"><thead><tr><th>品种</th><th>读数</th><th>涨跌幅</th><th>判读</th></tr></thead><tbody><tr><td><b>日经225</b></td><td class="num">62,023.32</td><td class="num"><b class="dk-up">+0.67%</b></td><td><div class="dr-wrap">12/04 08:43 实时；较 12/03 收盘 61,609.68 <b class="dk-up">连续第二日上行</b></div></td></tr><tr><td><b>KOSPI</b></td><td class="num">5,656.09</td><td class="num"><b class="dk-up">+2.50%</b></td><td><div class="dr-wrap"><b class="dk-up">今日全球最强主要指数</b>；12/03 已 +3.17%，两日累计 <b class="dk-up">+5.77%</b></div></td></tr><tr><td><b>SK海力士</b></td><td class="num">1,415,000</td><td class="num"><b class="dk-up">+5.83%</b></td><td><div class="dr-wrap">09:43 KST（较 08:35 的 +5.42% <b class="dk-up">继续抬升</b>）；<b>今日最重要的正背离已转正</b></div></td></tr><tr><td><b>三星电子</b></td><td class="num">208,750</td><td class="num"><b class="dk-up">+3.86%</b></td><td><div class="dr-wrap">站稳 20 万关口上方，与海力士同步</div></td></tr><tr><td><b>恒生指数</b></td><td class="num">22,536.62</td><td class="num"><b class="dk-risk">−0.56%</b></td><td><div class="dr-wrap">12/03 收盘，连续两日下跌；<b class="dk-caution">12/04 09:30 后才开盘，是今日第一条证伪线</b></div></td></tr><tr><td><b>恒生科技</b></td><td class="num">3,517.81</td><td class="num"><b class="dk-risk">−0.64%</b></td><td><div class="dr-wrap">跌破 3,520；<b>若今日不能随存储转正 ⇒ 资金属「行业性」而非「区域性」</b></div></td></tr><tr><td><b>现货黄金</b></td><td class="num">3,745.19</td><td class="num"><b class="dk-up">+2.31%</b></td><td><div class="dr-wrap">12/03 收盘；12/04 08:15 报 3,740 上方（日内 +0.16%），<b class="dk-caution">高位横盘而非续攻</b></div></td></tr><tr><td><b>COMEX 黄金</b></td><td class="num">3,772.23</td><td class="num"><b class="dk-up">+2.52%</b></td><td><div class="dr-wrap">盘中涨超 3%；与花旗下调 0–3 个月目标价至 3,700 形成对立</div></td></tr><tr><td><b>WTI 原油</b></td><td class="num">85.21</td><td class="num"><b class="dk-risk">−2.04%</b></td><td><div class="dr-wrap">回落至 85 附近，<b class="dk-up">通胀端压力边际缓解</b></div></td></tr><tr><td><b>布伦特</b></td><td class="num">93.46</td><td class="num"><b class="dk-risk">−1.96%</b></td><td><div class="dr-wrap">跌破 94，与 WTI 同步</div></td></tr><tr><td><b class="dk-up">10Y 美债</b></td><td class="num">5.0744%</td><td class="num"><b class="dk-caution">+1.21bp</b></td><td><div class="dr-wrap"><b class="dk-up">已推进至 12/03 收盘</b>（新闻轨：纽约尾盘报 5.0744%，M 形走势）；乐股源侧仍停 12-02 的 5.07%</div></td></tr><tr><td><b class="dk-up">30Y 美债</b></td><td class="num">5.4151%</td><td class="num"><b class="dk-caution">+1.06bp</b></td><td><div class="dr-wrap">30Y 同步站上 5.4%，长端仍高位锁定</div></td></tr><tr><td><b>2Y 美债</b></td><td class="num">4.8581%</td><td class="num">—</td><td><div class="dr-wrap">非农前夜大致持平，2/10 利差走阔至 <b>+21.4bp</b></div></td></tr><tr><td><b>人民币中间价</b></td><td class="num">6.7052</td><td class="num">—</td><td><div class="dr-wrap">较前值 6.7079 略升，汇率端稳定</div></td></tr><tr><td><b>碳酸锂（主连）</b></td><td class="num">88,520</td><td class="num">—</td><td><div class="dr-wrap">广期所主力连续，<b class="dk-caution">低位徘徊，锂链无价格弹性</b></div></td></tr><tr><td><b>VIX</b></td><td class="num">18.38</td><td class="num"><b class="dk-up">−4.57%</b></td><td><div class="dr-wrap">CBOE <b class="dk-caution">12/02 结算</b>（前值 19.26）；12/03 结算跨零点未入板；<b>18 附近属低位，未定价非农风险</b></div></td></tr></tbody></table></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-up">亚太结论（本段最重要的一句）：昨日的「最强负背离」今晨已转正。</b>12/03 是「KOSPI +3.17%、海力士 +3.18% 而 A股 电子 −86.47 亿」；今晨是「KOSPI <b class="dk-up">+2.50%</b>、海力士 <b class="dk-up">+5.83%</b>、三星 <b class="dk-up">+3.86%</b>」且<b class="dk-up">没有回吐</b>（08:35 → 09:43 海力士由 +5.42% 升至 +5.83%）。<b class="dk-main">⇒ 外部需求端不但没坏，还在加速；因此今日 A股 电子的高开属「补涨」性质，不属「跟风」。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-main">强度排序是本段的方法论增量：</b>海力士 <b class="dk-up">+5.83%</b> &gt; 三星 <b class="dk-up">+3.86%</b> &gt; KOSPI <b class="dk-up">+2.50%</b> &gt; 日经 <b class="dk-up">+0.67%</b>，与「AI 硬件纯度」严格正相关。<b class="dk-caution">11/10 与 11/12 两次同构排序给出的结论是「高开兑现」（纯度越高回吐越多）；今日方向相反、排序相同 ⇒ 这次是「纯度越高买得越多」，即真买入而非对冲。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-caution">美债是本段唯一的结构性负面：</b>10Y <b>5.0744%</b>、30Y <b>5.4151%</b>，2/10 利差走阔至 +21.4bp —— <b>「油跌价、债不跌」的组合说明长端定价的是加息预期而非通胀预期</b>；CME 12 月加息概率 <b>91.9%</b>，加息已被充分定价，但 5% 以上的 10Y 对高估值成长仍是硬约束。<b class="dk-main">⇒ 这也解释了为什么本版只上调一档方向、不给更高仓位：外部价格在涨，但贴现率没有让步。</b></div>
</div>
<!-- 3 隔夜美股复盘 -->'''
s = rep(s, '<!-- 2 亚太与商品利率 -->', '<!-- 3 隔夜美股复盘 -->', SEC2)

open('data/daily_review/_stage1.html', 'w', encoding='utf-8-sig').write(s)
print('stage1 ok', orig_len, '->', len(s))
