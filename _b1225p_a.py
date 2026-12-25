# -*- coding: utf-8 -*-
"""2026-12-25 盘前版（08:40 档）：头部注释 + 0 / 0.5 / 2 / 3 / 4 段新建 HTML 片段。"""

H = '<div class="dr-h" data-version="preopen-0840" data-review-date="2026-12-24" data-for-date="2026-12-25">'
N = '<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px">'
N6 = '<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:6px">'
TAG = '<div class="dr-tag" style="margin-top:0px">'
TAG10 = '<div class="dr-tag" style="margin-top:10px">'

HEADER = """<!-- ═══════════════════════════════════════════════════════════════════════
  老站盘前推演 · 2026-12-25（周五）盘前版（08:40 档） · data-version=preopen-0840
  ── 口径 ──
  数据日 = 2026-12-24（周四，A股完整收盘）｜指引日 = 2026-12-25（周五，当日）
  A股 = 12/24 完整收盘｜美股 = 12/24 完整收盘（半日市，提前 3 小时收；12/25 圣诞休市）｜亚太 = 12/25 早盘实时（08:46 取；韩国休市）｜港股 = 12/24 收盘
  ── 本版判定 ──
  方向 = 中性（维持）｜置信度 = 中（维持）｜开盘 = 平开震荡（−0.2%~+0.3%，3,576–3,595）
  仓位 = 20%–40%（维持）｜风险 = 中（维持）｜三情景 = A 30% / B 45% / C 25%（上一版 A35 / B45 / C20）
  四象限 = 本版 共振 2 / 背离 5 / 暗线 7 / 双冷 17
  ── 上一版 ──
  上一版 = 12/24 收盘版（22:15 档，数据日 12/24）：方向「中性」｜置信度「中」｜开盘「平开震荡」｜仓位 20%–40%｜风险「中」｜三情景 A35 / B45 / C20
  上一版 共振 2 席 · 背离 2 席 · 暗线 7 席 · 双冷 20 席（本版 共振 2 席 · 背离 5 席 · 暗线 7 席 · 双冷 17 席）
  ── 口径变更 ──
  隔夜外锚由「12/23 完整收盘（道 +0.65% / 标普 +0.82% / 纳 +1.14%，存储 +1.41% / 光通信 +2.78%）」推进为「12/24 完整收盘（半日市）」：
    道 50,539.15（+0.86%）/ 标普 7,430.93（+0.71%）/ 纳 25,187.15（+0.63%）；NVDA 141.83（+0.72%）、TSLA 393.52（−0.13%）；
    存储四线均值 −1.11%（MU 760.19 −1.41 / SNDK 87.46 +0.17 / WDC 359.77 −0.79 / SKHY 124.43 −2.40）；
    光通信四线均值 −1.58%（COHR 257.40 −1.65 / LITE 632.33 −1.81 / AAOI 32.19 −0.46 / MRVL 160.61 −2.41）；
    医疗 10 只 +1.19%（10/10 涨，CRL +2.14 最强 / ICLR +0.34 最弱）；纳斯达克中国金龙指数 +2.03%~+3%；VIX 盘中一度触及 10/14 以来最低
  今晨亚太（08:46 取）：日经 60,469.66 −0.24%（低开 0.20%）；韩国 12/25 圣诞休市（12/24 收 KOSPI 5,246.43 +0.44%、SK하이닉스 1,175,000 −0.17%、삼성전자 183,900 +1.71%）
  语料窗口由 12/24 单日 299 条扩至 12/24+12/25 两日 559 条（12/24 273 + 12/25 286，热榜门槛仍为窗口内 16 条）→ 四象限 背离 +3（有色 / 食品饮料 / 石油石化 由双冷转背离）、双冷 −3，资金 31 席 flow_yi 逐席零变化（flow_date 12-24）
  宏观增量：初请 18.1 万（12-24 21:30）、核心 PCE 环比 +0.2%（12-24 06:00 财经早餐）、日本 12 月东京核心 CPI 3.1%（预期 3.2）、日本 11 月失业率 2.5%；国内 12/25 央行 2,000 亿元 MLF、工行 + 农行 2,600 亿定增落地、潘功胜与吴清会谈（中央汇金类「平准基金」功能）
  ── 上一版四象限 ──
  上一版 共振 2 / 背离 2 / 暗线 7 / 双冷 20（12/24 22:15 收盘版，语料窗口 12/24 单日 299 条）
  ── 结论变更 ──
  方向维持「中性」、置信度维持「中」、开盘维持「平开震荡」（3,576–3,595）、仓位维持 20%–40%、风险维持「中」；
  三情景由 A35 / B45 / C20 改为 A30 / B45 / C25 —— 外锚由「硬件链修复」转为「指数涨、硬件跌」的背离，共振 A 两席（电子 / 计算机）的外部锚由顺风转逆风
  ── 口径缺口 ──
  VIX 15.68 为 12-23 CBOE 结算（12/24 CBOE 源再次 Connection reset，沿用继承值）；美债 10Y 5.03% / 30Y 5.42%（12-23 行）；
  日历轨 CPI 同比龄 15 天 / 核心 CPI 15 天 / 非农 21 天 / 零售 38 天；投喂 12/24 0 件、12/25 0 件（如实 feed_count 0）；港股 12/24 收盘（恒生 22,697.41 +0.46% / 恒生科技 3,621.78 +0.81%），12/25–26 休市
  ── 生成 ──
  2026-12-25 09:xx（08:40 盘前推演档；本页所有数值均现场读取产物，四象限 = cross_analysis 12-25 08:47 盘前重算 本版 共振 2 / 背离 5 / 暗线 7 / 双冷 17）
-->
"""

S0 = H + '0 · 结论先行（速览卡 · <b class="dk-main">12/25 周五 盘前版（08:40 档）</b> · 数据日 <b class="dk-main">12/24（周四）</b> · A股 <b class="dk-main">12/24 完整收盘〔结算价〕</b> · 美股 <b class="dk-caution">12/24 完整收盘〔半日市·昨夜〕</b> · 亚太 <b class="dk-up">12/25 早盘实时（08:46 取）</b> · 指引 <b>2026/12/25（周五）</b>）</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px" data-preopen="1" data-agent="preopen">\n' + \
'  ' + TAG + '① 一句话结论</div>\n' + \
'  ' + N + '<b class="dk-main">12/25 是「外盘指数续涨、AI 硬件回落、内盘缩量修复」的对冲日：</b>隔夜美股 12/24 半日市收涨（道 <b class="dk-up">+0.86%</b> / 标普 <b class="dk-up">+0.71%</b> / 纳 <b class="dk-up">+0.63%</b>，NVDA <b class="dk-up">+0.72%</b>），医疗 10 只 <b class="dk-up">+1.19%</b>（10/10 涨）、金龙指数 <b class="dk-up">+2.03%~+3%</b>、VIX 盘中触及 10/14 以来最低；但存储四线 <b class="dk-dn">−1.11%</b>（SKHY −2.40 / MU −1.41）、光通信四线 <b class="dk-dn">−1.58%</b>（MRVL −2.41 / LITE −1.81）收跌，恰是 A股 12/24 两席共振（电子 / 计算机）的外部锚。今晨亚太日经 <b class="dk-dn">60,469.66（−0.24%）</b>低开，韩国圣诞休市；12/25 美股休市 → 今夜无新外锚。A股 12/24 缩量普涨（上证 <b class="dk-up">3,583.72（+0.14%）</b>、科创50 <b class="dk-up">+1.35%</b>、涨停 <b>68</b> / 跌停 39、情绪 <b class="dk-caution">43「震荡分化」</b>、31 席 <b class="dk-dn">−16.05 亿</b> 9 进 22 出、大制造 <b class="dk-up">+38.00 亿</b> / 大科技 <b class="dk-up">+29.75 亿</b>、国家队 ETF <b class="dk-up">+50.99 亿</b> 连续第 15 个交易日），但成交 <b class="dk-dn">11,982.7 亿（−8.6%）</b>两连缩。<b class="dk-caution">⇒ 外盘给指数不给硬件、内盘缩量修复 ⇒ 维持「中性 + 平开震荡（3,576–3,595）」，三情景 A 30 / B 45 / C 25。</b></div>\n\n' + \
'  ' + TAG10 + '② 四条硬读数（本档结构）</div>\n' + \
'  ' + N + '<b class="dk-main">A · 指数（A股 12/24 完整收盘）：</b>上证 <b class="dk-up">3,583.72（+0.14%）</b>（开 3,578.35 / 高 3,586.27 / 低 3,568.09）、深成 <b class="dk-up">10,478.06（+0.39%）</b>、创业板 <b class="dk-up">2,238.04（+0.48%）</b>、科创50 <b class="dk-up">1,263.06（+1.35%）</b>、北证50 <b class="dk-up">796.15（+1.83%）</b>；成交 <b>11,982.7 亿</b>（沪 5,403.7 + 深 6,579.0，较 12/23 −8.6%）；上涨 2,239 / 下跌 2,144 / 平 223（涨跌比 1.04）；涨停 <b>68</b>（前值 40）/ 跌停 <b>39</b>（前值 55）；情绪 <b class="dk-caution">43「震荡分化」</b>（前值 11「恐慌下跌」）；全市场主力 <b class="dk-dn">−30.65 亿</b>。</div>\n' + \
'  ' + N + '<b class="dk-main">B · 资金（12-24 · 31 席 9 进 22 出）：</b>合计 <b class="dk-dn">−16.05 亿</b>（前值 −437.08 亿）；流入 —— 机械设备 <b class="dk-up">+31.74</b>（分位 100）、汽车 <b class="dk-up">+31.22</b>（96.7）、电子 <b class="dk-up">+19.64</b>（93.3）、计算机 <b class="dk-up">+13.07</b>（90.0）、医药生物 +4.90、传媒 +2.28、美容护理 +1.48、轻工制造 +1.29、钢铁 +0.14；流出 —— 家用电器 −19.23、电力设备 −18.44、有色金属 −9.94、食品饮料 −9.46、银行 −8.20、农林牧渔 −7.47、交通运输 −7.34、国防军工 −6.51、通信 −5.24；大类 大制造 +38.00 / 大科技 +29.75，大消费 −29.58 / 资源周期 −19.15 / 大金融 −14.33 / 基建公用 −14.08。国家队 ETF <b class="dk-up">+50.99 亿</b>（21 只，12 进 9 出；连续第 15 个交易日；5 日 +316.22 / 10 日 +482.68 / 月内 +635.30 亿）；昨日 ETF 整体净流入 <b class="dk-up">207.33 亿</b>（同花顺 08:18），两市融资余额 <b class="dk-dn">−7.19 亿</b>（08:46）。</div>\n' + \
'  ' + N + '<b class="dk-main">C · 隔夜美股 12/24 完整收盘（半日市，提前 3 小时收）：</b>道 <b class="dk-up">50,539.15（+0.86%）</b> / 标普 <b class="dk-up">7,430.93（+0.71%）</b> / 纳 <b class="dk-up">25,187.15（+0.63%）</b>；NVDA <b class="dk-up">141.83（+0.72%）</b>、TSLA 393.52（−0.13%）；存储四线 <b class="dk-dn">−1.11%</b>（SNDK +0.17 / WDC −0.79 / MU −1.41 / SKHY −2.40）；光通信四线 <b class="dk-dn">−1.58%</b>（AAOI −0.46 / COHR −1.65 / LITE −1.81 / MRVL −2.41）；医疗 10 只 <b class="dk-up">+1.19%</b>（<b>10/10 涨</b>，最强 CRL +2.14 / 最弱 ICLR +0.34）；VIX 盘中一度触及 10/14 以来最低；12/25 美股休市。</div>\n' + \
'  ' + N + '<b class="dk-main">D · 亚太与商品（12/25 早盘 / 12-24）+ 宏观：</b>日经225 <b class="dk-dn">60,469.66（−0.24%）</b>（08:46 取，低开 0.20%）；韩国 12/25 圣诞休市（12/24 收 KOSPI 5,246.43 +0.44%、SK하이닉스 1,175,000 −0.17%、삼성전자 183,900 +1.71%）；港股 12/24 恒生 22,697.41（+0.46%）/ 恒生科技 3,621.78（+0.81%）；商品 12-24 现货金 3,639.65（+0.43%）/ COMEX 3,656.31（+1.04%）/ WTI 80.73（−0.69%，结算 80.93）/ 布伦特 87.91（−0.61%）/ 碳酸锂 86,680 / 人民币中间价 6.704。宏观：初请 18.1 万（12-24 21:30，4 周均值 18.1）、核心 PCE 环比 +0.2%（12-24）；日本 12 月东京核心 CPI 3.1%（预期 3.2）、11 月失业率 2.5%（07:30）；国内 12/25 央行 2,000 亿元 MLF、工行 + 农行 2,600 亿定增落地（发行价均高于市价）、潘功胜与吴清会谈（中央汇金类「平准基金」功能）。</div>\n\n' + \
'  ' + TAG10 + '③ 本版判定</div>\n' + \
'  ' + N + '<b class="dk-main">方向：中性（维持） · 置信度：中（维持） · 开盘：平开震荡（−0.2%~+0.3%，3,576–3,595） · 仓位：20%–40%（维持） · 风险：中（维持） · 三情景：A 30% / B 45% / C 25%（上一版 A35 / B45 / C20） · 四象限 本版 共振 2 / 背离 5 / 暗线 7 / 双冷 17。</b> 为什么维持「中性」：① 外盘指数续涨（道 +0.86%，两连涨）、医疗 10 只 +1.19% 全红、金龙 +2.03%~+3%、VIX 处低位；② 12/24 内盘修复成立 —— 涨停 68 / 跌停 39、情绪 43、31 席 −16.05 亿（9 进 22 出）、大制造 +38.00 / 大科技 +29.75 亿净流入、国家队 ETF 连续第 15 个交易日 +50.99 亿；③ 但隔夜存储 −1.11%、光通信 −1.58% 收跌，恰是共振 A 两席（电子 / 计算机）的外部锚；日经 −0.24% 低开；12/25 美股休市使今夜无新锚；④ 成交 −8.6% 两连缩、主力仍净流出 −30.65 亿。 为什么不上调：缩量 + 硬件外锚转逆风 + 跨周末（周五）与美股休市叠加。 为什么不下调：外盘指数与医疗、金龙均强，情绪 43 未恶化，9 席资金为正（机械 / 汽车 / 电子 / 计算机居前）。</div>\n' + \
'  ' + N + '<b class="dk-main">四象限本版的读法：</b>共振 2 席 = <b>电子</b>（语料 52 条 / +19.64 亿 / L2）、<b>计算机</b>（53 条 / +13.07 亿 / 唯一 L3）；背离 5 席 = <b>有色金属</b>（20 条 / −9.94 亿）、<b>食品饮料</b>（24 条 / −9.46 亿）、<b>银行</b>（28 条 / −8.20 亿 / 唯一趋势向上 L1）、<b>国防军工</b>（39 条 / −6.51 亿）、<b>石油石化</b>（17 条 / −2.04 亿）；暗线 7 席 = 机械设备（12 条 / +31.74 亿）、汽车（15 条 / +31.22 亿）、医药生物（9 条 / +4.90 亿）、传媒（13 条 / +2.28 亿）、美容护理（0 条 / +1.48 亿）、轻工制造（0 条 / +1.29 亿）、钢铁（3 条 / +0.14 亿）；双冷 17 席。 与上一版差异（本版 共振 2 / 背离 5 / 暗线 7 / 双冷 17 对 上一版 共振 2 / 背离 2 / 暗线 7 / 双冷 20）<b>纯语料侧</b>：31 席 flow_yi 逐席零变化，窗口由 12/24 单日 299 条扩至 12/24+12/25 两日 559 条，有色 10→20 / 食品饮料 8→24 / 石油石化 10→17 跨过 16 条门槛（双冷→背离），<b>不得读作资金转向</b>。</div>\n' + \
'  ' + N + '<b class="dk-main">12/25（周五）四个关键验证点：</b>① <b>3,586.27 / 3,595</b> 与 <b>3,568.09</b> —— 站上 3,586.27（12/24 高）且量能回补看 3,600；失守 3,568.09（12/24 低）则 C 情景启动（下看 3,544）；② <b>电子 / 计算机资金能否连续第 2 日净流入</b> —— 12/24 为 +19.64 / +13.07 亿，若转负则共振 A 只维持一日；③ <b>国家队 ETF 第 10 日</b> —— 单日强度已由 +133.68 降至 +50.99 亿，若转负则托底边际失效；④ <b>量能与尾部</b> —— 成交能否回 12,000 亿以上、跌停能否收敛至 ≤30（12/24 39 家）、涨停能否维持 ≥60（12/24 68 家）。一级证伪线 <b>3,568.09</b>，二级证伪线 <b>3,544</b>。</div>\n' + \
'</div>\n'

S05 = H + '0.5 · 深度判读（三件事必须讲清：上一版（12/24 收盘版 22:15 档）给今日的指引「隔夜后是否仍成立」、隔夜 12/24 美股完整收盘「确认了什么 / 新增什么」、四象限「由上一版 共振 2 / 背离 2 / 暗线 7 / 双冷 20 变为 本版 共振 2 / 背离 5 / 暗线 7 / 双冷 17」意味着什么）</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '① 上一版（12/24 收盘版 22:15 档，数据日 12/24）给今日的指引 —— 方向维持、外锚换挡</div>\n' + \
'  ' + N + '<b class="dk-up">✓ 仍成立：</b>方向「中性」+ 仓位 20%–40% + 开盘区间 3,576–3,595 —— 隔夜外盘指数续涨（道 +0.86%）与医疗 +1.19%（10/10 涨）、金龙 +2.03%~+3% 承接了「外盘偏暖」的前提；同时存储/光通信收跌又把「不给中性偏多」约束住。<b>✓ 上一版「外锚断档两日」的前提已被事实替换：</b>12/24 完整收盘已入账（不再断档），12/25 休市使今夜无新锚。</div>\n' + \
'  ' + N + '<b class="dk-caution">✗ 需修正两项：</b>① 外锚性质 —— 上一版以「12/23 硬件链修复（存储 +1.41% / 光通信 +2.78%）」为外锚，本版 12/24 收盘改为「指数涨、硬件跌」（存储 −1.11% / 光通信 −1.58%），共振 A 两席（电子 / 计算机）外部锚由顺风转逆风；② 三情景 A 35% → 30%、C 20% → 25%（B 45% 不变）。</div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '② 隔夜 12/24 美股完整收盘（半日市）确认了什么、新增什么（两变一不变）</div>\n' + \
'  ' + N + '<b class="dk-main">变 1（指数与 AI 硬件分化）：</b>道 <b class="dk-up">+0.86%</b> / 标普 <b class="dk-up">+0.71%</b> / 纳 <b class="dk-up">+0.63%</b> 三线收涨、NVDA <b class="dk-up">+0.72%</b>（141.83）未跟随走弱；但存储四线 <b class="dk-dn">−1.11%</b>（SKHY −2.40 / MU −1.41 / WDC −0.79 / SNDK +0.17）、光通信四线 <b class="dk-dn">−1.58%</b>（MRVL −2.41 / LITE −1.81 / COHR −1.65 / AAOI −0.46）收跌。对照 12/23：存储 +1.41% → −1.11%、光通信 +2.78% → −1.58%，修复仅维持一日。</div>\n' + \
'  ' + N + '<b class="dk-main">变 2（医疗成为最强 + 中概走强）：</b>医疗 10 只 <b class="dk-up">+1.19%</b>（<b>10/10 涨</b>，CRL +2.14 最强 / ICLR +0.34 最弱）、纳斯达克中国金龙指数 <b class="dk-up">+2.03%~+3%</b>、VIX 盘中一度触及 <b>10/14 以来最低</b>、富时 A50 期指夜盘 −0.02%。</div>\n' + \
'  ' + N + '<b class="dk-main">不变（三件）：</b>① 美联储 1 月加息 25bp 概率仍 85%（东财 07:05）；② 12/25 美股圣诞休市 → 今夜无新外锚；③ 存储链价格压制未解除（DDR5 现货价弱势、纽约州数据中心监管条例暂停新项目审批 08:36）。</div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '③ 四象限（上一版 共振 2 / 背离 2 / 暗线 7 / 双冷 20 → 本版 共振 2 / 背离 5 / 暗线 7 / 双冷 17）意味着什么</div>\n' + \
'  ' + N + '<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:6px">\n' + \
'    <div><div class="dr-tag" style="margin-top:0px">共振 A（资金 + 热度双高）</div><div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-up">本版 共振 A = 2 席</b>（上一版 共振 A = 2 席）：<b>电子</b>（52 条 / +19.64 亿 / 分位 93.3 / L2，收 6,046.40 +1.11%，仍在 EMA20 6,351.85 下方，区间位置 12.5）、<b>计算机</b>（53 条 / +13.07 亿 / 分位 90.0 / <b>唯一 L3</b>，收 4,020.04 +1.61% > EMA20 3,997.26，区间位置 55.8，量比 0.89 缩量上涨）。⇒ 两席不变，但外部锚（存储 −1.11% / 光通信 −1.58%）由顺风转逆风，且电子技术仍在 EMA20 下方。</div></div>\n' + \
'    <div><div class="dr-tag" style="margin-top:0px">背离 B（热度高 / 资金不入）</div><div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-caution">本版 背离 B = 5 席</b>（上一版 背离 B = 2 席）：<b>有色金属</b>（20 条 / −9.94 亿）、<b>食品饮料</b>（24 条 / −9.46 亿）、<b>银行</b>（28 条 / −8.20 亿 / 唯一趋势向上 L1）、<b>国防军工</b>（39 条 / −6.51 亿）、<b>石油石化</b>（17 条 / −2.04 亿）。⇒ +3 席全部来自语料跨过 16 条门槛（有色 10→20、食品饮料 8→24、石油石化 10→17），五席资金均为负 ⇒ 典型「话多钱少」。</div></div>\n' + \
'    <div><div class="dr-tag" style="margin-top:0px">暗线 C（无热 / 资金正）</div><div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-neutral">本版 暗线 C = 7 席</b>（上一版 暗线 C = 7 席）：机械设备（12 条 / +31.74 亿 / 分位 100 / L2）、汽车（15 条 / +31.22 亿 / 96.7 / L2）、医药生物（9 条 / +4.90 亿 / 86.7 / L2）、传媒（13 条 / +2.28 亿 / L2）、美容护理（0 条 / +1.48 亿 / L2）、轻工制造（0 条 / +1.29 亿 / L2）、钢铁（3 条 / +0.14 亿 / L2）。⇒ 七席资金合计 +73.05 亿，其中机械 + 汽车 +62.96 亿；语料均未过 16 条门槛，仍属「资金先行、叙事未到」。</div></div>\n' + \
'    <div><div class="dr-tag" style="margin-top:0px">双冷 D（无热 / 资金负）</div><div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px"><b class="dk-dn">本版 双冷 D = 17 席</b>（上一版 双冷 D = 20 席）：家用电器 −19.23、电力设备 −18.44、农林牧渔 −7.47、交通运输 −7.34、通信 −5.24、煤炭 −4.65、社会服务、商贸零售、房地产、非银金融 −2.73、基础化工、环保、建筑材料、公用事业、建筑装饰、综合、纺织服饰。⇒ 减少的 3 席（有色 / 食品饮料 / 石油石化）全部升为背离 B，资金未变（仍为负）。</div></div>\n' + \
'  </div></div>\n' + \
'  ' + N6 + '<b class="dk-caution">迁移主因（本版必写）：纯语料侧，非资金转向。</b>① 资金侧：flow_date 仍为 12-24，31 席 flow_yi 逐席零变化（合计 −16.05 亿，9 进 22 出）；② 语料侧：窗口由 12/24 单日 299 条扩至 12/24+12/25 两日 559 条（12/24 273 + 12/25 286，日均门槛 8 条 → 等价 16 条），有色金属 10→20、食品饮料 8→24、石油石化 10→17 跨过门槛，三席由双冷 D 升背离 B；③ 净效果：共振 0、背离 +3、暗线 0、双冷 −3 —— 三席资金合计 −21.44 亿。⇒ <b>不得读作资金回流或情绪回暖；背离 5 席「话多钱少」，只列回避区，不构成机会。</b></div>\n' + \
'  ' + N + '<b class="dk-main">正确的用法：</b>共振（热 + 资金进）= 主线候选（电子守 5,990 / 计算机守 3,997.26，但两者的外部锚隔夜转逆风，只留观察仓）；背离（热 + 资金出）= 回避区（有色 / 食品饮料 / 银行 / 国防军工 / 石油石化）；暗线（无热 + 资金进）= 机械 / 汽车可列观察（资金分位 100 / 96.7），其余五席只作记录；双冷 = 不参与。四象限只用于「资金 × 热度」的横截面定位，不能替代 7.1 的四维（资金 / 语料 / 价格 / 外部锚）逐条验证，更不能作为加仓依据。</div>\n' + \
'</div>\n'

S2 = '<!-- 2 日韩股市与商品利率 -->' + H + '2 · 日韩股市与商品利率（亚太 <b class="dk-main">12/25 早盘实时（08:46 取）· 韩国休市</b> · 商品 <b class="dk-main">12/24</b> · 利率 <b>12/23 行</b> · VIX <b class="dk-caution">12/23 结算（继承值）</b>）</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '① 日韩股市（12/25 早盘 / 12/24 收盘）</div>\n' + \
'  <div class="dr-scroll" style="font-size:12.5px">\n  <table class="dr-tbl"><thead><tr><th>标的</th><th>收盘</th><th>涨跌幅</th><th>读数</th></tr></thead><tbody>\n' + \
'  <tr><td><div class="dr-wrap">日经225</div></td><td><div class="dr-wrap"><b>60,469.66</b></div></td><td><div class="dr-wrap"><b class="dk-dn">−0.24%</b></div></td><td><div class="dr-wrap">12/25 早盘（08:46 取），低开 0.20%，圣诞后小幅走弱</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">KOSPI</div></td><td><div class="dr-wrap"><b>5,246.43</b></div></td><td><div class="dr-wrap"><b class="dk-up">+0.44%</b></div></td><td><div class="dr-wrap">12/24 收盘（韩国 12/25 圣诞休市）</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">SK하이닉스</div></td><td><div class="dr-wrap"><b>1,175,000</b></div></td><td><div class="dr-wrap"><b class="dk-dn">−0.17%</b></div></td><td><div class="dr-wrap">12/24 收盘（休市）；存储龙头隔夜 ADR SKHY −2.40%</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">삼성전자</div></td><td><div class="dr-wrap"><b>183,900</b></div></td><td><div class="dr-wrap"><b class="dk-up">+1.71%</b></div></td><td><div class="dr-wrap">12/24 收盘（休市）</div></td></tr>\n' + \
'  </tbody></table></div>\n' + \
'  ' + N6 + '<b class="dk-caution">读法：</b>12/25 亚太缺韩国锚（圣诞休市），仅日经早盘低开走弱（−0.24%）；结合隔夜美股「指数涨、存储 −1.11%、光通信 −1.58%」，外锚对 A股 硬件链（电子 / 计算机）由顺风转为逆风，对指数与医疗方向仍偏暖。韩国 12/24 收盘 SK하이닉스 −0.17% 已对 12/23 美股存储 +1.41% 只做「半传导」，12/25 休市使韩存储链无当日信号。</div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '② 商品与汇率（12-24）</div>\n' + \
'  <div class="dr-scroll" style="font-size:12.5px">\n  <table class="dr-tbl"><thead><tr><th>品种</th><th>最新</th><th>涨跌幅</th><th>日期</th><th>备注</th></tr></thead><tbody>\n' + \
'  <tr><td><div class="dr-wrap">现货黄金</div></td><td><div class="dr-wrap"><b>3,639.65</b></div></td><td><div class="dr-wrap"><b class="dk-up">+0.43%</b></div></td><td><div class="dr-wrap">12-24</div></td><td><div class="dr-wrap">站稳 3,600 上方；现货黄金一度站上 3,660（07:00）</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">COMEX 黄金</div></td><td><div class="dr-wrap"><b>3,656.31</b></div></td><td><div class="dr-wrap"><b class="dk-up">+1.04%</b></div></td><td><div class="dr-wrap">12-24</div></td><td><div class="dr-wrap">涨幅大于现货，期现价差走阔</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">WTI 原油</div></td><td><div class="dr-wrap"><b>80.73</b></div></td><td><div class="dr-wrap"><b class="dk-dn">−0.69%</b></div></td><td><div class="dr-wrap">12-24</div></td><td><div class="dr-wrap">结算 80.93（02:32）；21:43 日内跌 1%</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">布伦特</div></td><td><div class="dr-wrap"><b>87.91</b></div></td><td><div class="dr-wrap"><b class="dk-dn">−0.61%</b></div></td><td><div class="dr-wrap">12-24</div></td><td><div class="dr-wrap">连续第 2 日下跌（12/23 −3.61%）</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">碳酸锂</div></td><td><div class="dr-wrap"><b>86,680</b></div></td><td><div class="dr-wrap"><b class="dk-neutral">—</b></div></td><td><div class="dr-wrap">12-24</div></td><td><div class="dr-wrap">较 12/23 的 90,220 回落 3.9%</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">人民币中间价</div></td><td><div class="dr-wrap"><b>6.704</b></div></td><td><div class="dr-wrap"><b class="dk-neutral">—</b></div></td><td><div class="dr-wrap">12-24</div></td><td><div class="dr-wrap">在岸收盘 6.68139（16:30 前值）</div></td></tr>\n' + \
'  </tbody></table></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '③ 收益率与波动率（缺口显式标注）</div>\n' + \
'  ' + N + '<b>10Y 美债 5.03% / 30Y 5.42%（12-23 行，12/24 未更新）</b>；<b class="dk-caution">VIX 15.68（12-23 CBOE 结算，源失败继承；前值 17.35，−1.67 / −9.63%）</b>。新闻轨：东财 00:03「美国恐慌指数 VIX 跌至 10 月 14 日以来最低」、21:07 富途「VIX 一度触及 11 月 23 日以来最低水平」；日本利率 —— 20 年期日债 3.65%（+0.5bp）、30 年期 3.995%（+1bp）（08:26–08:40），东京核心 CPI 3.1% 强化日本央行加息预期。⇒ 波动率处低位意味着 12/25 的外生风险定价偏低，一旦出现负面催化（如芯片管制签署落地、数据中心监管扩围），波动率回升弹性偏大。</div>\n' + \
'</div>\n'

S3 = '<!-- 3 隔夜美股复盘 -->' + H + '3 · 隔夜美股复盘（<b>12/24 完整收盘〔半日市，提前 3 小时收；12/25 休市〕</b> · 指数续涨 + AI 硬件回落 + 医疗最强 · 医疗 CXO 映射见本段末表）</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '① 三大指数与权重（12/24 完整收盘）</div>\n' + \
'  <div class="dr-scroll" style="font-size:12.5px">\n  <table class="dr-tbl"><thead><tr><th>标的</th><th>收盘</th><th>涨跌幅</th><th>读数</th></tr></thead><tbody>\n' + \
'  <tr><td><div class="dr-wrap">道琼斯</div></td><td><div class="dr-wrap"><b>50,539.15</b></div></td><td><div class="dr-wrap"><b class="dk-up">+0.86%</b></div></td><td><div class="dr-wrap">三大指里最强，站上 50,500</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">标普500</div></td><td><div class="dr-wrap"><b>7,430.93</b></div></td><td><div class="dr-wrap"><b class="dk-up">+0.71%</b></div></td><td><div class="dr-wrap">涨幅居中</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">纳斯达克</div></td><td><div class="dr-wrap"><b>25,187.15</b></div></td><td><div class="dr-wrap"><b class="dk-up">+0.63%</b></div></td><td><div class="dr-wrap">三大指里最弱（科技权重拖累）</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">NVDA</div></td><td><div class="dr-wrap"><b>141.83</b></div></td><td><div class="dr-wrap"><b class="dk-up">+0.72%</b></div></td><td><div class="dr-wrap">AI 算力龙头收涨，未跟随存储 / 光模块走弱</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">TSLA</div></td><td><div class="dr-wrap"><b>393.52</b></div></td><td><div class="dr-wrap"><b class="dk-dn">−0.13%</b></div></td><td><div class="dr-wrap">微跌</div></td></tr>\n' + \
'  </tbody></table></div>\n' + \
'  ' + N + '<b class="dk-main">→ 一句话：</b>12/24 美股为「指数普涨、AI 硬件回落、医疗最强」的结构日（道 +0.86% > 标普 +0.71% > 纳 +0.63%），NVDA +0.72% 撑住算力龙头，但存储 −1.11% / 光通信 −1.58% 把 12/23 的修复回吐；<b class="dk-caution">12/25 美股休市 → 今夜无新锚，下一个完整外锚为 12/28（下周一）。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '② 硬件链四线（12/24 完整收盘）</div>\n' + \
'  <div class="dr-scroll" style="font-size:12.5px">\n  <table class="dr-tbl"><thead><tr><th>链条</th><th>均值</th><th>成分读数</th></tr></thead><tbody>\n' + \
'  <tr><td><div class="dr-wrap">存储四线</div></td><td><div class="dr-wrap"><b class="dk-dn">−1.11%</b></div></td><td><div class="dr-wrap">SNDK +0.17% / WDC −0.79% / MU −1.41% / SKHY −2.40%</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">光通信四线</div></td><td><div class="dr-wrap"><b class="dk-dn">−1.58%</b></div></td><td><div class="dr-wrap">AAOI −0.46% / COHR −1.65% / LITE −1.81% / MRVL −2.41%</div></td></tr>\n' + \
'  </tbody></table></div>\n' + \
'  ' + N6 + '<b class="dk-main">读法：</b>存储与光通信由 12/23 的 +1.41% / +2.78% 转为 −1.11% / −1.58%，硬件链修复仅维持一日；对应 A股 12/24 电子 +19.64 亿、计算机 +13.07 亿转共振 A，<b class="dk-caution">但 12/25 外部锚已转为逆风</b>；通信 12/24 仍 −5.24 亿（双冷 D）。板块内部分化：NVDA +0.72% 与医疗 +1.19% 走强，说明这不是全面 risk-off，而是 AI 硬件内部（存储 / 光模块）的定点回吐。</div>\n' + \
'</div>\n'

S4 = '<!-- 4 重点宏观 -->' + H + '4 · 重点宏观（日历轨最新（as_of 2026-12-24 22:02）：初请 18.1 万（12/24 21:30，龄 1 天）/ 核心 PCE 环比 +0.2%（12-24 06:00 财经早餐）/ ADP 周度 0.47 万（12-22，龄 3 天）/ CPI 3.7%（12-10，龄 15 天）/ 核心 CPI 2.9%（龄 15 天）/ 非农 −0.6 万（12-04，龄 21 天）/ 零售 0.2%（11-17，龄 38 天）· 中国侧 11 月 CPI +0.6% / 制造业 PMI 49.4 / LPR 1Y 3.00% · <b class="dk-caution">今日事件（12/25）：央行 2,000 亿元 MLF 操作 / 美股圣诞休市 / 日本 12 月东京核心 CPI 3.1%</b>）</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '① 美国经济日历轨（主源 百度经济日历 · 窗口 7 日 / 回看 45 日 · 源失败日已按登记行兜底）</div>\n' + \
'  <div class="dr-scroll" style="font-size:12.5px">\n  <table class="dr-tbl"><thead><tr><th>指标</th><th>最新值</th><th>预期 / 前值</th><th>公布日</th><th>龄期</th><th>状态</th></tr></thead><tbody>\n' + \
'  <tr><td><div class="dr-wrap">初请失业金（12/19 当周，季调）</div></td><td><div class="dr-wrap"><b>18.1 万</b></div></td><td><div class="dr-wrap">— / 18.1 万</div></td><td><div class="dr-wrap">2026-12-24 21:30</div></td><td><div class="dr-wrap">1 天</div></td><td><div class="dr-wrap">与前值持平（4 周均值 18.1）</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">核心 PCE 环比（11 月）</div></td><td><div class="dr-wrap"><b>+0.2%</b></div></td><td><div class="dr-wrap">符合预期 / —</div></td><td><div class="dr-wrap">2026-12-24 06:00（财经早餐）</div></td><td><div class="dr-wrap">1 天</div></td><td><div class="dr-wrap">新闻抽取指标（calendar 轨未返回）</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">ADP 就业（周度，截至 12/5）</div></td><td><div class="dr-wrap"><b>+0.47 万</b></div></td><td><div class="dr-wrap">— / 0.13 万</div></td><td><div class="dr-wrap">2026-12-22 21:15</div></td><td><div class="dr-wrap">3 天</div></td><td><div class="dr-wrap">fresh</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">CPI 同比（11 月，未季调）</div></td><td><div class="dr-wrap"><b>3.7%</b></div></td><td><div class="dr-wrap">3.7% / —</div></td><td><div class="dr-wrap">2026-12-10 21:30</div></td><td><div class="dr-wrap">15 天</div></td><td><div class="dr-wrap">news_backfill 登记行</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">核心 CPI 同比（10 月）</div></td><td><div class="dr-wrap"><b>2.9%</b></div></td><td><div class="dr-wrap">2.9% / 2.6%</div></td><td><div class="dr-wrap">2026-12-10 21:30</div></td><td><div class="dr-wrap">15 天</div></td><td><div class="dr-wrap">同上</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">非农就业（11 月，季调）</div></td><td><div class="dr-wrap"><b>−0.6 万</b></div></td><td><div class="dr-wrap">9.0 万 / 14.4 万</div></td><td><div class="dr-wrap">2026-12-04 21:30</div></td><td><div class="dr-wrap">21 天</div></td><td><div class="dr-wrap">大幅低于预期与前值</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">零售销售（10 月）</div></td><td><div class="dr-wrap"><b>0.2%</b></div></td><td><div class="dr-wrap">0.2% / 0.8%</div></td><td><div class="dr-wrap">2026-11-17 21:30</div></td><td><div class="dr-wrap">38 天</div></td><td><div class="dr-wrap">核心零售 0.6%</div></td></tr>\n' + \
'  </tbody></table></div>\n' + \
'  ' + N + '<b class="dk-caution">日历轨缺口（如实标注）：</b>stale 名单 7 项 —— CPI / 非农 / 初请失业金 / 耐用品订单 / 美国 GDP / 美债收益率 / GDP；百度经济日历 12-23、12-17、12-16、12-08、12-01、11-25、11-18、11-13 多日 HTTPError 失败，12/23 晚的核心 PCE 同比 3.4%、Q3 实际 GDP 终值等行在日历轨中不可见，本页不做跨口径换算。</div>\n' + \
'  ' + N + '<b class="dk-main">海外央行与政策（新闻轨 12/25）：</b>美联储观察：明年 1 月加息 25bp 概率 <b class="dk-caution">85%</b>（07:05 / 06:26）；日本 12 月东京核心 CPI <b>3.1%</b>（预期 3.2%、前值 2.9%）、11 月失业率 2.5%、求才求职比 1.2 —— 强化日本央行近期加息预期；特朗普称「将在几周内决定是否对古巴采取军事行动」、称不会否决芯片管制法案并称今晚审阅签署；纽约州出台更严格的数据中心监管条例、新项目审批暂停延长至明年（08:36）；美国拟长期向欧出口天然气填补俄气缺口。</div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '② 中国侧（最新公布值）</div>\n' + \
'  <div class="dr-scroll" style="font-size:12.5px">\n  <table class="dr-tbl"><thead><tr><th>指标</th><th>最新值</th><th>口径 / 期间</th><th>读数</th></tr></thead><tbody>\n' + \
'  <tr><td><div class="dr-wrap">制造业 PMI</div></td><td><div class="dr-wrap"><b>49.4</b></div></td><td><div class="dr-wrap">2026 年 11 月</div></td><td><div class="dr-wrap">连续处于荣枯线下方</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">CPI 同比</div></td><td><div class="dr-wrap"><b>+0.6%</b></div></td><td><div class="dr-wrap">2026 年 11 月</div></td><td><div class="dr-wrap">环比 −0.2%，低通胀延续</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">LPR 1Y / 5Y</div></td><td><div class="dr-wrap"><b>3.00% / 3.50%</b></div></td><td><div class="dr-wrap">2026-12-21</div></td><td><div class="dr-wrap">连续持平</div></td></tr>\n' + \
'  </tbody></table></div>\n' + \
'  ' + N + '<b class="dk-main">12/25 国内政策与流动性增量：</b>① 央行今日开展 <b>2,000 亿元 MLF 操作</b>（12/24 17:26 预告，跨年流动性投放）；② 工行、农行合计 <b>2,600 亿元定增落地</b>（07:00，发行价双双高于市价）；③ 潘功胜与吴清会谈，讨论进一步优化中央汇金公司类「平准基金」功能（02:14）；④ 沪深交易所优化 REITs 发行交易机制（04:22）；⑤ 国资委「十五五」重大工程 +「六张网」加大投资（12/24 20:36）；⑥ 财政部 / 工信部新能源汽车政府采购需求标准（2026 年版）；⑦ 央媒《浙江宣传》「搞好股市也是捂好千家万户的钱袋子」（07:35）。⇒ 政策面在跨年窗口继续「给量 + 给定调」，但 12/24 市场仍以缩量回应（成交 −8.6%），落地到资金行为存在滞后。</div>\n' + \
'</div>\n'
