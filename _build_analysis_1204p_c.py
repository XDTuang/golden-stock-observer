#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-04 盘前版 · 第三段（6/7.1/7.3/7.4/8/9）→ 落盘 analysis.html"""
import json

P = 'data/daily_review/_stage2.html'
s = open(P, encoding='utf-8-sig').read()
ca = json.load(open('output/cross_analysis.json'))
Q = ca['summary']
QA, QB, QC, QD = Q['共振'], Q['背离'], Q['暗线'], Q['双冷']
DR = 'data-version="preopen-0840" data-review-date="2026-12-04" data-for-date="2026-12-04"'


def rep(s, start, end, new):
    i = s.find(start)
    j = s.find(end, i + len(start))
    assert i >= 0, 'start: ' + start[:40]
    assert j > i, 'end: ' + end[:40]
    return s[:i] + new + s[j:]


# ── 6 新闻整合 ─────────────────────────────────────────
SEC6 = f'''<!-- 6 新闻整合 --><div class="dr-h" {DR}>6 · 新闻整合（公开源自动刷新 · 本版窗口：<b>2026-12-04 单日 281 条</b> · 标签分布：科技 53 / 产业 31 / 宏观 27 / 政策 26 / 美股映射 18 / 持仓 2）</div>
<div class="dr-card" style="margin-top:4px">
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>语料规模与来源：</b><code>daily_news_latest.json</code> generated_at <b>2026-12-04 08:35</b>、共 <b>281 条</b>；分源：东财全球 200 / 富途全球 50 / 新浪全球 20 / 同花顺全球 20 / 财经早餐 6 / 央视联播 0。<b class="dk-caution">标签结构与 12/03（306 条）相比：科技 35→53、美股映射 6→18 明显上升，宏观 28→27 / 政策 23→26 基本持平 —— 增量几乎全在「科技 + 外盘映射」，与「存储链隔夜暴动」的素材结构一致。</b></div>
<div class="dr-tag" style="margin-top:0px">① 外盘：存储与光通信是本轮新闻主轴</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-up">美股三大指数收盘涨跌不一，量子计算、光通信、存储板块大涨</b>（05:00 / 07:01 两条）；<b class="dk-up">存储板块盘中涨幅持续扩大，闪迪涨超 11%</b>（00:13）；<b class="dk-up">高盛上调美光评级至「买入」</b>（21:56）；<b class="dk-up">铠侠、三星等五大 NAND 厂商在最底层器件技术上罕见联手</b>（00:12）；<b>日本芯片股上涨：铠侠 +7.3%、爱德万测试 +4.3%、瑞萨 +3.7%</b>（08:30）；<b>三星 SDS 涨 15%，六个月最大涨幅</b>（08:08）。</div>
<div class="dr-tag" style="margin-top:10px">② 算力与监管</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-caution">英伟达</b>：特朗普称「如果什么都没发现，就应该结束对英伟达的调查」（03:25）、「共和党人应该做任何他们认为合适的事」（05:49）；黄仁勋出席参议院听证会，称董事会重视继任计划、不指定继承人（00:37）；公司向部分员工发放一次性股票奖励、归属期缩短至两年（07:12）。<b class="dk-caution">另有「黄仁勋被指双标」的报道（08:30）与「复职时获员工欢呼、股价重挫拖累士气」（08:18）—— 舆情仍偏负面。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>政策与产业：</b>白宫 AI 工作组要求前沿实验室年底前聘请外部安全审计机构（08:16）；Meta 推出 Muse Charm AI 随身设备（299 美元）并考虑开发类手机设备（07:45 / 08:23）；特斯拉与英特尔洽谈 AI 芯片制造合作（07:36）；国金证券称端侧 AI 2027 年迎量产（08:26）；中信建投称煤价维持高位、2027 年沿海电价弹性大（08:17）。</div>
<div class="dr-tag" style="margin-top:10px">③ 宏观与流动性</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-up">央行今日开展 8,000 亿元买断式逆回购</b>（02:26 / 00:04 两条）；<b class="dk-caution">美联储 12 月加息 25bp 概率 91.9%</b>（06:07）；特朗普再呼吁降息（03:58）；<b>美债价格在非农前夜冲高回落</b>（04:55，10Y 收 5.0744%、30Y 5.4151%）；美联储隔夜逆回购使用规模 9.4 亿美元（05:11）；<b>今日 21:30 美国 11 月非农 + 失业率</b>（06:00 财历预告）。</div>
<div class="dr-tag" style="margin-top:10px">④ 语料质量与投喂说明</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>常规投喂归档：<code>feed/archive/2026-12-04/_index.json</code> feed_count = 0、<code>feed/archive/2026-12-03/_index.json</code> feed_count = 0</b>（<b>与 <code>feed/archive/feed_index.json</code> 对账一致，非抓取失败</b>；两日均无独立投喂批次）。<b class="dk-caution">会话内已按窗口逐日核查归档目录，实际无 F 件可读，故本版结论全部建立在「公开新闻池 281 条 + 本机行情/资金/技术产物」之上，未引用任何投喂语料 —— 这一点必须在 9 段同步声明，避免读者误以为有投喂增量。</b></div>
</div>
'''

i6 = s.find('<!-- 6 新闻整合 -->')
i71 = s.rfind('<div class="dr-h"', 0, s.find('7.1 · K3'))
assert i6 > 0 and i71 > i6, (i6, i71)
s = s[:i6] + SEC6 + '\n' + s[i71:]

# ── 7.1 K3 ─────────────────────────────────────────────
SEC71 = f'''<div class="dr-h" {DR}>7.1 · K3 产业信号验证（A股 <b class="dk-up">12/03 完整收盘</b> + 美股 <b class="dk-up">12/03 完整收盘</b> + 亚太 <b class="dk-up">12/04 早盘 08:43</b> · 七条主线逐条对账）</div>
<div class="dr-card" style="margin-top:4px">
<div class="dr-scroll"><div class="k3c-legend">结论色标：<i class="l-go">可执行·相对占优</i><i class="l-cond">有条件·待确认</i><i class="l-risk">风险·回避</i><i class="l-verify">待验证变量·方法论</i></div>
  <table class="dr-tbl"><thead><tr><th>主线</th><th>证据（12/03 收盘 + 12/04 早盘）</th><th>结论</th></tr></thead><tbody><tr><td><b>存储 / 半导体</b></td><td><div class="dr-wrap">美股存储四线 <b class="dk-up">4/4 涨 均值 +6.74%</b>（SNDK +12.27 / SKHY +6.88 / MU +5.78 / WDC +2.04）；高盛上调美光至买入；费半代理 <b class="dk-up">+4.35%</b>；今晨海力士 <b class="dk-up">+5.83%</b>、铠侠 <b class="dk-up">+7.3%</b>；但 A股 电子 12/03 <b class="dk-risk">−86.47 亿</b>（全市场最大流出）</div></td><td><span class="k3c k3c-cond"><b>有条件参与：外部三重确认成立，但必须「10:30 前电子资金转正 + 一线领涨」双条件同时满足；缺一不进</b></span></td></tr><tr><td><b>光模块 / 光芯片</b></td><td><div class="dr-wrap">LITE <b class="dk-up">+4.31%</b>（连续两日新高）、COHR <b class="dk-up">+3.61%</b>、AAOI <b class="dk-up">+1.70%</b>，均值 <b class="dk-up">+3.21%</b>；MRVL <b class="dk-up">+4.89%</b>；A股 12/03 一线新易盛 −3.53%、二线光迅 +6.76%（偏离 MA5 +17.2%）</div></td><td><span class="k3c k3c-cond"><b>有条件观察：今日看轮动方向 —— 一线领涨为健康、二线再领涨为最后一棒；二线不追</b></span></td></tr><tr><td><b>化工新材料</b></td><td><div class="dr-wrap">基础化工 <b class="dk-up">+20.28 亿</b>（31 席最大流入）、化学制品 +17.41、电子化学品 +13.34；国资委特种化工集团（12/02）；唯一 <b>L3</b> 技术档位；但语料仅 4 条 → 暗线 C</div></td><td><span class="k3c k3c-go"><b>可作为首选观察方向：唯一「政策+资金+技术」三重确认；判据是龙头二板，只做龙头不做补涨</b></span></td></tr><tr><td><b>贵金属 / 有色</b></td><td><div class="dr-wrap">现货金 3,745.19 <b class="dk-up">+2.31%</b>、COMEX <b class="dk-up">+2.52%</b>；12/04 08:15 报 3,740 上方（+0.16%，<b class="dk-caution">高位横盘</b>）；有色 <b class="dk-up">+8.92 亿</b>（四象限唯一共振）</div></td><td><span class="k3c k3c-cond"><b>有条件参与：金价不续攻则只剩「不跌」逻辑；以金价为唯一跟踪变量，不跟个股技术面</b></span></td></tr><tr><td><b>国产算力 / 昇腾</b></td><td><div class="dr-wrap">NVDA <b class="dk-caution">−0.76%</b>（日内 −3% 后收窄）；特朗普称或结束调查；黄仁勋谈继任计划；计算机一级 12/03 <b class="dk-risk">−13.14 亿</b>（语料 61 条 → 背离 B）</div></td><td><span class="k3c k3c-risk"><b>风险回避：监管由「拆分」降级为「调查」但未出清，且板块资金连续为负；不做多、不做空</b></span></td></tr><tr><td><b>创新药 / CXO</b></td><td><div class="dr-wrap">美股医疗 10 只 <b class="dk-caution">−0.36%</b>（3/10 涨，最强 WST +0.34、最弱 LLY −1.39）—— 12/02 的 +2.63% 已回吐；A股 医药生物 <b class="dk-risk">−10.03 亿</b>（4 条语料 → 双冷）</div></td><td><span class="k3c k3c-risk"><b>风险回避：外部支撑一夜消失且内部资金未转正，「外部强、内部弱」的错位已不成立，改为双弱</b></span></td></tr><tr><td><b>流动性与风格</b></td><td><div class="dr-wrap">央行 12/04 投放 <b class="dk-up">8,000 亿</b>买断式逆回购；两市 12/03 缩量 <b class="dk-risk">−10.45%</b>、情绪 45、主力 −229.36 亿；10Y 美债 5.0744%、CME 12 月加息 91.9%</div></td><td><span class="k3c k3c-verify"><b>待验证变量：8,000 亿能否把「缩量分化」扭成「放量修复」，是今日高开能否站住 3,690 的胜负手</b></span></td></tr></tbody></table></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-main">七条线的横向结论：</b>1 条可执行（化工新材料）、3 条有条件（存储/半导体、光模块、贵金属）、2 条回避（国产算力、创新药）、1 条待验证（流动性）。<b class="dk-caution">与 12/03 版相比，「可执行 : 回避」由 1:2 改善为 1:2（回避名单换血：存储从回避升至有条件、创新药由待确认降至回避）。</b>这不是全面转好，而是「风险从硬件转向应用/医药」的结构性换位。</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>与上一版（12/03 收盘 7.1）的对照：</b>上一版给存储「风险回避：不参与、不做空，等跌不动的量能特征」，今日外部直接给出 <b class="dk-up">+6.74%</b> 的答案 —— <b class="dk-up">「不做空」这一半是对的，「不参与」这一半需要按条件修正</b>。<b class="dk-main">⇒ 本版把存储从「回避」上调为「有条件参与」，条件写成可执行的日内双校验（资金转正 + 一线领涨），以避免再次「用最低仓位持有最强主线」。</b></div>
</div>
'''

i71 = s.rfind('<div class="dr-h"', 0, s.find('7.1 · K3'))
j71 = s.find('<!-- ═══ 7.1b SECTOR-TECH-BEGIN')
assert i71 > 0 and j71 > i71
s = s[:i71] + SEC71 + s[j71:]
# ── 7.3 次日开盘指引 ────────────────────────────────────
SEC73 = f'''<!-- 7.3 次日开盘指引 --><div class="dr-h" {DR}>7.3 · 次日开盘指引（<b>12/04 周五</b> · K3 剧本三情景 · 基准 = 12/03 收盘 3,664.02 · 外部锚 = <b class="dk-up">12/03 美股完整收盘（已落定）</b> + 12/04 亚太早盘 08:43 · 增量变量 = 央行 8,000 亿今日落地 + 今夜 21:30 非农）</div>
<div class="dr-card" style="margin-top:4px">
<div class="dr-tag" style="margin-top:0px">基准与增量</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>基准：</b>上证 <b>3,664.02</b>（−0.10%），日内高 3,673.76 / 低 3,649.47；指数口径成交 16,282.7 亿（缩量 10.45%）；主力 −229.36 亿；情绪 45「震荡分化」。<b>外部锚：</b>存储四线 +6.74%、光通信三线 +3.21%、费半代理 +4.35%、NVDA −0.76%；亚太今晨 KOSPI +2.50%、海力士 +5.83%、无回吐。</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-up">今日增量（三条，按确定性排序）：</b>① <b>央行 8,000 亿买断式逆回购今日执行</b>（已公告，确定性最高，托底资金面）；② <b>外部存储链暴动后的补涨压力</b>（已落定，方向确定但幅度不定）；③ <b>今夜 21:30 美国 11 月非农</b>（预期 9.0 万 / 前值 16.5 万）—— <b class="dk-caution">盘前定价不到，属尾部变量，故今日的仓位决策必须在「非农前」完成，不留隔夜重仓扩张</b>。</div>
<div class="dr-tag" style="margin-top:10px">三情景（概率与触发条件）</div>
<div class="dr-scroll"><table class="dr-tbl"><thead><tr><th>情景</th><th>概率</th><th>上证区间</th><th>触发条件与应对</th></tr></thead><tbody><tr><td><b class="dk-up">A 高开延续</b></td><td class="num"><b>30%</b></td><td class="num"><b class="dk-up">&gt;3,690（+0.71%）</b></td><td><div class="dr-wrap">存储/半导体 10:30 前资金转正 + 化工龙头二板 + 半日成交 &gt;8,500 亿三者至少两成立；<b class="dk-main">应对：只做存储一线与化工龙头，不追二线补涨，仓位上限仍 35%</b></div></td></tr><tr><td><b class="dk-caution">B 高开回吐</b></td><td class="num"><b class="dk-main">45%</b></td><td class="num"><b class="dk-caution">3,655–3,690</b></td><td><div class="dr-wrap">高开触及 3,673–3,690 后无量回落，电子冲高回落、化工二板失败；<b class="dk-main">应对：本版主情景。不加仓、不追高，10:30 前不做任何买入决策；持仓者不动</b></div></td></tr><tr><td><b class="dk-risk">C 高开低走</b></td><td class="num"><b>25%</b></td><td class="num"><b class="dk-risk">&lt;3,655（−0.25%）</b></td><td><div class="dr-wrap">高开后 30 分钟内即跌回 3,655 下方、且电子资金半日流出 &gt;40 亿；<b class="dk-risk">应对：下一支撑 3,620（12/01 收盘下方缺口区），仓位降至 15%–20%，当日不做任何补仓</b></div></td></tr></tbody></table></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>开盘档判定：<span class="dk-caution">高开回吐压力</span></b>（<code>OPEN_DIR</code> 白名单 flat→strong 类间的「冲高回落」口径）。依据：① 外部存储链 +6.74% 的幅度足以支撑高开 0.6%–1.2%（3,686–3,708）；② 但 A股 电子昨日 −86.47 亿、情绪 45、缩量 10.45%，承接盘薄；③ 8,000 亿投放是资金面而非情绪面；④ <b class="dk-caution">今夜非农在前，机构不会在上午做方向性加仓</b>。<b class="dk-main">⇒ 高开概率大于延续概率，这是「高开回吐压力」而非「高开延续」的定义式差别。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-main">量能阈值（比点位更重要）：</b>半日成交（11:30）低于 <b>7,500 亿</b> → 视为「高开无量」，无论涨跌都不加仓，且把 30% 以上仓位视为风险；半日 <b>8,500 亿</b> 以上且指数收在 3,680 上方 → 视为「8,000 亿转化为增量」，可把仓位上限从 35% 提到 40%（即规则带下沿）。<b class="dk-caution">⚠️ 阈值与 12/03 缩量 10.45% 挂钩，若上午缩量继续扩大，阈值同步下修 300 亿。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-caution">两条证伪线（触及即降回「中性」）：</b>① 恒生科技 09:30 后不能转正（12/03 已 −0.64%）⇒ 说明资金只是「行业性」而非「区域性」流入；② 电子 10:30 资金仍为净流出 ⇒ 说明外部利好未被内部筹码接受，高开属「出货窗口」。</div>
</div>
<!-- 7.4 操作预案 -->'''
s = rep(s, '<!-- 7.3 次日开盘指引 -->', '<!-- 7.4 操作预案 -->', SEC73)

# ── 7.4 操作预案 ────────────────────────────────────────
SEC74 = f'''<!-- 7.4 操作预案 --><div class="dr-h" {DR}>7.4 · 操作预案（<b class="dk-up">盘前版 · 基于 12/03 A股 完整收盘 + 12/03 美股完整收盘 + 12/04 亚太早盘</b> · 覆盖 12/04 全天 · 不含任何加减仓建议，仅列条件式纪律）</div>
<div class="dr-card" style="margin-top:4px">
<div class="dr-tag" style="margin-top:0px">① 仓位与总纪律</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>总仓位：<span class="dk-main">25%–35%</span></b>（上一版 20%–30%，<b class="dk-up">上调 5pct</b>）。<b class="dk-caution">规则带对照：</b>情绪 45「震荡分化」对应 <code>realtime.L2</code> 区间 <b>[40, 60]</b>，本版 25%–35% <b class="dk-risk">仍低于规则带下限 5pct</b>。偏离理由（须显式记录）：① 31 席资金 −238.49 亿、主力 −229.36 亿，撤离幅度未修复；② 今日 21:30 非农属未定价事件；③ 10Y 美债 5.0744%、CME 12 月加息 91.9%，贴现率未让步。<b class="dk-main">⇒ 上调 5pct 是对「外部锚确认」的回应，保留 5pct 缺口是对「内部资金未确认 + 非农未落地」的保留；若今日半日成交 &gt;8,500 亿且电子资金转正，立即回归规则带下沿 40%。</b></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-risk">三条硬纪律：</b>① 单票 ≤10%、单一板块集中度 ≤30%；② <b>竞价即高开 &gt;3% 的标的一律不在 09:30–10:00 建仓</b>（高开回吐场景下，首 30 分钟的成交价是全天最差区间）；③ 上证跌破 <b class="dk-risk">3,655</b> 且电子半日资金流出 &gt;40 亿 ⇒ 当日仓位强制降至 15%–20%，不做任何补仓。</div>
<div class="dr-tag" style="margin-top:10px">② 分层操作（按证据强度，不按板块热度）</div>
<div class="dr-scroll"><table class="dr-tbl"><thead><tr><th>层级</th><th>方向</th><th>执行条件（if-then）</th><th>失效信号</th></tr></thead><tbody><tr><td><b class="dk-up">第一层<br>可执行</b></td><td><div class="dr-wrap">化工新材料（中国特种化工主题）<br>对应：基础化工 +20.28 亿 / 唯一 L3 档位</div></td><td><div class="dr-wrap"><b>if</b> 龙头（北化股份 / 江南化工）竞价涨幅 ≥3% 且 10:00 前封板 → <b>then</b> 只做已涨停龙头，仓位 ≤10%，不参与补涨股</div></td><td><div class="dr-wrap">龙头竞价翻绿 / 二板失败 / 板块资金由 +20 亿转负</div></td></tr><tr><td><b class="dk-caution">第二层<br>有条件</b></td><td><div class="dr-wrap">存储 / 半导体（外部三重确认）<br>对应：电子 −86.47 亿待修复</div></td><td><div class="dr-wrap"><b>if</b> 电子 10:30 前资金转正 <b>且</b> 一线（如存储模组/设备龙头）领涨 → <b>then</b> 参与 ≤10%，只做有实单的一线；<b>不满足任一条件则全天不参与</b></div></td><td><div class="dr-wrap">电子半日仍净流出 / 高开后 30 分钟回吐过半 / NVDA 链反向拖累</div></td></tr><tr><td><b class="dk-caution">第二层<br>有条件</b></td><td><div class="dr-wrap">贵金属 / 有色（唯一共振象限）<br>对应：有色 +8.92 亿</div></td><td><div class="dr-wrap"><b>if</b> 现货金站稳 3,740 且 A股 贵金属不低开 → <b>then</b> 参与 ≤5%，以金价为唯一跟踪变量</div></td><td><div class="dr-wrap">金价回落至 3,700 下方 / 高位横盘超过 3 日不破前高</div></td></tr><tr><td><b class="dk-risk">回避层</b></td><td><div class="dr-wrap">国产算力/算力租赁、创新药/CXO、光模块二线、AI 应用</div></td><td><div class="dr-wrap"><b>if</b> 已持有 → <b>then</b> 不加仓、不摊薄；新资金<b>禁入</b>。光模块二线（偏离 MA5 +17.2%）更是「不追、不接」</div></td><td><div class="dr-wrap">算力：监管未出清；创新药：外部支撑一夜消失；二线：位置透支</div></td></tr></tbody></table></div>
<div class="dr-tag" style="margin-top:10px">③ 盯盘时间表（12/04）</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>09:15–09:25 竞价：</b>看三组 —— ① 化工龙头（北化股份/江南化工）封单；② 存储/半导体一线的高开幅度（&gt;3% 即为「一次性定价」）；③ 光模块一线（新易盛）与二线（光迅）的相对强弱。<b>09:30–10:00：</b>不做建仓（高开区间成交价最差）。<b>10:30：</b>看电子资金是否转正、半日成交是否 &gt;7,500 亿 —— 两者决定是否把仓位提到 35%。<b>13:30：</b>看化工二板是否成立、恒生科技是否转正。<b>14:30：</b>看主力资金是否收窄至 −100 亿内。<b>21:30：</b>美国 11 月非农（预期 9.0 万）—— <b class="dk-caution">非农前不留扩张仓位</b>。</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-risk">免责：</b>本页为量化研究与复盘记录，不构成投资建议。「其他专家持股参考（非本人）」相关标的一律只给客观技术读数，不含任何加减仓建议。<b class="dk-caution">本版数据截至 2026-12-04 08:43（A股为 12/03 完整收盘，美股为 12/03 完整收盘，亚太为 12/04 早盘实时），12/04 开盘后行情变化不在本版覆盖范围内。</b></div>
</div>
<!-- 8 数据自检 -->'''
s = rep(s, '<!-- 7.4 操作预案 -->', '<!-- 8 数据自检 -->', SEC74)

# ── 8 数据自检 ─────────────────────────────────────────
SEC8 = f'''<!-- 8 数据自检 --><div class="dr-h" {DR}>8 · 数据自检（<b class="dk-up">盘前版</b> · 生成于 2026-12-04 08:4x · 口径与缺口逐项列明）</div>
<div class="dr-card" style="margin-top:4px">
<div class="dr-scroll"><table class="dr-tbl"><thead><tr><th>项目</th><th>状态</th><th>说明</th></tr></thead><tbody><tr><td>A股基准</td><td><b class="dk-up">12/03 完整收盘</b></td><td><div class="dr-wrap"><code>market.json</code> date=2026-12-03 · <code>updated_at 08:43</code>（盘前局部更新，A股/港股/商品/汇率字段未动）；七只宽基 + 七只观察股均为 12/03 收盘价</div></td></tr><tr><td>成交额</td><td><b class="dk-caution">双口径并列</b></td><td><div class="dr-wrap">指数口径 <b>16,282.7 亿</b>（沪 7,287.2 + 深 8,995.5，前值 18,182.8 → 缩量 −10.45%）；个股加总口径 <b>13,711.3 亿</b>（realtime L0）。<b class="dk-caution">两口径并列披露、不混比</b></div></td></tr><tr><td>美股基准</td><td><b class="dk-up">12/03 完整收盘</b></td><td><div class="dr-wrap">道 51,156.87 / 标普 7,405.98 / 纳 24,773.02；<code>us_kline</code> 23 只 latest=12-03、prev=12-02，无 null；<code>quotes.us_*</code> 23/23 已滚动至 12/03 收盘口径（本源 <b class="dk-up">已落定，非盘前估计</b>）</div></td></tr><tr><td>亚太 / 港股</td><td><b class="dk-up">12/04 早盘 08:43</b></td><td><div class="dr-wrap">日经 62,023.32 +0.67% / KOSPI 5,656.09 +2.50%（新浪 znb）；海力士 1,415,000 +5.83%（09:43 KST）/ 三星 208,750 +3.86%（stock.fengle.me，NAVER）；<b class="dk-caution">港股为 12/03 收盘（12/04 未开盘）</b></div></td></tr><tr><td>板块资金</td><td><b class="dk-up">12/03（当日）</b></td><td><div class="dr-wrap"><code>cross_analysis.json</code> date=2026-12-04 / data_date=12-03 / session=preopen / <b>flow_date=12-03</b> / flow_raw_latest=12-03 / is_weekend_copy=false；31 席合计 <b class="dk-risk">−238.49 亿</b>（6 进 25 出）；四象限 <b>本版 {QA} / {QB} / {QC} / {QD}</b>；语料 402 条（12/03 + 12/04 两日窗口）</div></td></tr><tr><td>板块技术</td><td><b class="dk-up">12/03 K 线（lag=0）</b></td><td><div class="dr-wrap"><code>sector_tech.json</code> data_date=12-03 / <b>kline_last_date=12-03</b> / flow_date=12-03；分级 L4=0 / L3=1（基础化工）/ L2=5 / L1=25；趋势 上行 1 / 下跌反弹 11 / 下跌破位 19</div></td></tr><tr><td>实时盘</td><td><b class="dk-up">12/03 22:16 收盘重算</b></td><td><div class="dr-wrap"><code>realtime.json</code> meta.updated_at=2026-12-03 22:16:02 / data_date=12-03 / market_status=closed；涨 2,973 / 跌 1,473 / 平 159 / 涨停 101 / 跌停 22 / 主力 −229.36 亿 / 情绪 45</div></td></tr><tr><td>新闻语料</td><td><b class="dk-up">12/04 08:35</b></td><td><div class="dr-wrap"><code>daily_news_latest.json</code> 281 条（covered_days=['2026-12-04']），分源 6 家（东财 200 / 富途 50 / 新浪 20 / 同花顺 20 / 财经早餐 6 / 央视 0）；标签 科技 53 / 产业 31 / 宏观 27 / 政策 26 / 美股映射 18 / 持仓 2</div></td></tr><tr><td>投喂归档</td><td><b>0 件（两日）</b></td><td><div class="dr-wrap"><code>feed/archive/2026-12-03/_index.json</code> 与 <code>2026-12-04/_index.json</code> 均 feed_count=0；已按 <code>window_latest.json</code> 的 display_days（12-03 / 12-04）逐日核查目录，<b>实际无 F 件</b>，与 <code>feed_index.json</code> 对账一致</div></td></tr><tr><td>宏观</td><td><b class="dk-up">12/04 08:35</b></td><td><div class="dr-wrap"><code>daily_macro_latest.json</code> date=12-04；日历轨 45 天回看、8 类指标在位；<b class="dk-caution">10 月 CPI 同比源侧未发布（登记公布日 11-10、值栏为空）；非农/失业率今夜 21:30 公布属「未到数」</b></div></td></tr><tr><td>美债 / VIX</td><td><b class="dk-caution">源侧口径不一</b></td><td><div class="dr-wrap">10Y 5.0744% / 30Y 5.4151%（<b>新闻轨 12-03 收盘</b>）；乐股源侧仍停 12-02（5.07 / 5.42）。VIX <b>18.38</b> 为 CBOE <b>12-02 结算</b>，12-03 结算跨零点（T+1 04:15）未入板 —— <b>不含非农风险溢价</b></div></td></tr><tr><td>V3 / 扩展</td><td><b class="dk-up">preopen 双写</b></td><td><div class="dr-wrap"><code>v3_reasoning_latest.json</code>（mode=preopen）+ 按日归档 <code>v3_reasoning_2026-12-03.json</code> + <code>review_v3/preopen_ext.json</code>（errors=0）/ <code>global_ext.json</code> 均已刷新，deploy 侧同名副本一致</div></td></tr><tr><td>已知缺口</td><td><b class="dk-caution">4 项</b></td><td><div class="dr-wrap">① <b>美国 10 月 CPI 同比源侧无值</b>（akshare + 百度日历 45 天回看均空），如实留空未估算；② <b>VIX 停在 12-02</b>（跨零点时序，非故障）；③ <b>乐股美债源侧仍 12-02</b>，已用新闻轨 12-03 数值替代并标注；④ <b>投喂两日均 0 件</b>（如实记录，非抓取失败）</div></td></tr></tbody></table></div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-main">口径承诺：</b>本页「板块资金」= 申万一级主力净额（<code>sector_flow.json</code>，flow_date=12-03）；「主力」= 全市场主力净额（<code>realtime.json</code> L1，12/03 22:16 收盘重算）——<b>两者口径不同、不可混读</b>（12/03 分别为 −238.49 亿与 −229.36 亿）；成交额一律标注口径。<b class="dk-caution">凡源侧缺失（CPI、VIX 跨零点、美债源侧滞后）均显式标注，未以旧值充当日值。</b></div>
</div>
<!-- 9 来源 -->'''
s = rep(s, '<!-- 8 数据自检 -->', '<!-- 9 来源 -->', SEC8)

# ── 9 来源 ─────────────────────────────────────────────
SEC9 = f'''<!-- 9 来源 --><div class="dr-h" {DR}>9 · 来源与口径（<b>盘前版</b> · 素材 281 条 + 投喂 0 件 + 数据 9 类）</div>
<div class="dr-card" style="margin-top:4px">
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>市场数据：</b>腾讯 gtimg（A股指数 / 美股报价 / 商品 / 汇率）· akshare（美股双日 K）· 新浪 znb（日经 / KOSPI）· stock.fengle.me（韩股个股，NAVER 实时）· 新浪 DINIW / fx_s（美元指数 / USDJPY / BTC）· CBOE（VIX 结算）· 东财 push2test（板块资金流，经 <code>em_http.py</code> 统一节流）。</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>新闻与宏观：</b>东财全球 / 富途全球 / 新浪全球 / 同花顺全球 / 财经早餐（共 <b>281 条</b>，12/04 单日）；百度经济日历（美国指标，45 天回看）· 新闻轨补抓（美债收益率 / CME 概率）· 国家统计局（PMI / CPI / GDP）· 全国银行间同业拆借中心（LPR）· 中国人民银行公开市场公告（8,000 亿买断式逆回购）。</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>本机产物：</b><code>market.json</code>（12-03 收盘 + 12-04 08:43 盘前局部更新）· <code>cross_analysis.json</code>（session=preopen / data_date 12-03 / 四象限 {QA}-{QB}-{QC}-{QD}）· <code>sector_tech.json</code>（12-03，lag=0）· <code>sector_flow.json</code>（flow_date 12-03，<b>stale_days=0</b>）· <code>realtime.json</code>（12-03 22:16 closed）· <code>obs_deduce_latest.json</code> + <code>obs_scenarios.json</code>（观测池 32 只 / 情景 6 只）· <code>golden_diamond.json</code>（3 只）· <code>signals.json</code>（800 只扫描池）。</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b>规则与门禁：</b><code>review/REVIEW_SOP.md</code>（盘前模式）· skill <code>daily-reasoning</code>（老站）· skill <code>v3-daily-review</code>（V3）· <code>realtime.L2.rules</code>（情绪 45 → 规则区间 [40,60]，本版取 25%–35%，<b>低于规则带下限 5pct</b>，理由见 7.4）· <code>review_v3/backtest_v3.py</code> 的 <code>OPEN_DIR</code> 白名单（<code>open_call = 高开回吐压力</code> 属其中一项）· 十四道门禁。</div>
<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-risk">免责声明：</b>本页为量化研究与复盘记录，不构成投资建议。「其他专家持股参考（非本人）」相关标的一律只给客观技术读数，不含任何加减仓建议。<b class="dk-caution">本版数据截至 2026-12-04 08:43（A股为 12/03 完整收盘，美股为 12/03 完整收盘，亚太为 12/04 早盘实时），12/04 开盘后行情变化不在本版覆盖范围内。</b></div>
</div>
'''
i9 = s.find('<!-- 9 来源 -->')
s = s[:i9] + SEC9

# 统一 data-version / review-date（1.1 / 1.2 / 7.2 等未重写段落）
s = s.replace('data-version="close-2215" data-review-date="2026-12-03"',
              'data-version="preopen-0840" data-review-date="2026-12-04"')

open('data/daily_review/analysis.html', 'w', encoding='utf-8-sig').write(s)
print('final ok ->', len(s))
