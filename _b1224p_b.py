# -*- coding: utf-8 -*-
"""2026-12-24 盘前版（08:40 档）：4 / 5 / 5.5 / 6 段 新建 HTML 片段。"""
from _b1224p_a import H, N, N6, TAG, TAG10, CARD, W

S4 = '<!-- 4 重点宏观 -->' + H + '4 · 重点宏观（日历轨最新（as_of 2026-12-24 08:52）：核心 CPI 2.9%（龄 14 天）/ 非农 −0.6 万（龄 20 天）/ ADP 周度 0.47 万（龄 2 天）/ 核心 PCE 3.4%（11 月年率，龄 1 天，创三年新高）/ Q3 实际 GDP 终值 4.3%（龄 1 天）/ 零售 0.0%（龄 8 天）/ ISM 制造 55.4（龄 23 天）· 今夜 21:30 初请 18.1 · 中国侧 11 月 CPI +0.6% / 制造业 PMI 49.4 / LPR 1Y 3.00% · 今晨事件：CME 1 月加息 25bp 概率 85%（3 月累计 50bp 64.3%）/ 特朗普抨击美联储加息「荒谬」/ 中信证券「金价底部渐明」）</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n' + \
'  ' + TAG + '① 美国日历轨（主源 = 百度经济日历，含公布日 / 预期 / 前值；「龄」= 距 2026-12-24 的天数）</div>\n' + \
'  <div class="dr-scroll" style="font-size:12.5px">\n' + \
'  <table class="dr-tbl"><thead><tr><th>指标</th><th>最新值</th><th>预期 / 前值</th><th>公布日</th><th>龄</th><th>口径</th></tr></thead><tbody>\n' + \
'  <tr><td><div class="dr-wrap">核心 CPI（年率，未季调）</div></td><td><div class="dr-wrap"><b>2.9%</b></div></td><td><div class="dr-wrap">2.9 / 2.6</div></td><td><div class="dr-wrap">2026-12-10</div></td><td><div class="dr-wrap">14 天</div></td><td><div class="dr-wrap">日历轨，is_fresh=false</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">非农就业变动（11 月）</div></td><td><div class="dr-wrap"><b class="dk-caution">−0.6 万</b></div></td><td><div class="dr-wrap">9.0 / 14.4</div></td><td><div class="dr-wrap">2026-12-04</div></td><td><div class="dr-wrap">20 天</div></td><td><div class="dr-wrap">日历轨，is_fresh=false</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">ADP 就业（周度，截至 12-05）</div></td><td><div class="dr-wrap"><b>0.47 万</b></div></td><td><div class="dr-wrap">— / 0.13</div></td><td><div class="dr-wrap">2026-12-22</div></td><td><div class="dr-wrap">2 天</div></td><td><div class="dr-wrap">日历轨，is_fresh=true</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">核心 PCE（11 月年率）</div></td><td><div class="dr-wrap"><b class="dk-caution">3.4%</b></div></td><td><div class="dr-wrap">3.4 / 3.3</div></td><td><div class="dr-wrap">2026-12-23</div></td><td><div class="dr-wrap">1 天</div></td><td><div class="dr-wrap">日历轨，is_fresh=true（创三年新高）</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">核心 PCE（Q3 年化季率终值）</div></td><td><div class="dr-wrap"><b>2.6%</b></div></td><td><div class="dr-wrap">2.5 / 2.5</div></td><td><div class="dr-wrap">2026-12-23</div></td><td><div class="dr-wrap">1 天</div></td><td><div class="dr-wrap">日历轨，is_fresh=true</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">实际 GDP 终值（Q3 环比折年）</div></td><td><div class="dr-wrap"><b>4.3%</b></div></td><td><div class="dr-wrap">4.3 / 4.3</div></td><td><div class="dr-wrap">2026-12-23</div></td><td><div class="dr-wrap">1 天</div></td><td><div class="dr-wrap">日历轨，is_fresh=true</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">零售销售（11 月月率）</div></td><td><div class="dr-wrap"><b>0.0%</b></div></td><td><div class="dr-wrap">0.0 / 0.2</div></td><td><div class="dr-wrap">2026-12-16</div></td><td><div class="dr-wrap">8 天</div></td><td><div class="dr-wrap">日历轨，is_fresh=true</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">ISM 制造业（11 月）</div></td><td><div class="dr-wrap"><b>55.4</b></div></td><td><div class="dr-wrap">55.0 / 55.5</div></td><td><div class="dr-wrap">2026-12-01</div></td><td><div class="dr-wrap">23 天</div></td><td><div class="dr-wrap">日历轨，is_fresh=false</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">CPI 同比（登记行）</div></td><td><div class="dr-wrap"><b>3.7%</b></div></td><td><div class="dr-wrap">3.7 / —</div></td><td><div class="dr-wrap">2026-12-10</div></td><td><div class="dr-wrap">14 天</div></td><td><div class="dr-wrap">news_backfill（新闻抽取登记行，非日历实体）</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">初请失业金（截至 12-19）</div></td><td><div class="dr-wrap"><b>18.1 万</b></div></td><td><div class="dr-wrap">— / 18.1</div></td><td><div class="dr-wrap">2026-12-24 21:30</div></td><td><div class="dr-wrap">0 天</div></td><td><div class="dr-wrap">今夜，A股收盘后（4 周均值 18.1）</div></td></tr>\n' + \
'  </tbody></table></div>\n' + \
'  ' + N6 + '<b class="dk-caution">缺口如实：</b>日历轨 核心 CPI（14 天）、非农（20 天）、ISM（23 天）is_fresh=false，stale 名单含 CPI / 非农 / 初请失业金 / 耐用品订单 / 美国 GDP / 美债收益率 / GDP；CPI 同比 3.7% 为新闻抽取登记行（news_backfill），与 CPI 同比 2.9%（日历轨，实际为 10 月核心 CPI 年率）不是同一指标，两者并列展示、不做合并。</div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n' + \
'  ' + TAG + '② 新闻轨（12/23 晚 → 12/24 早间，近 7 日窗口）</div>\n' + \
'  ' + N + '<b class="dk-main">通胀端（昨夜 21:30 落地）：</b>美国 11 月核心 PCE 同比 <b class="dk-caution">3.4%</b>（预期 3.4 / 前值 3.3，<b>创三年新高</b>）、环比 <b>+0.2%</b> 符合预期；Q3 核心 PCE 年化终值 2.6%（预期 2.5）；Q3 实际 GDP 终值 <b class="dk-up">4.3%</b>（预期 4.3）。数据落地后 CME「美联储观察」（07:01）：明年 1 月维持利率不变 15%、<b class="dk-caution">加息 25bp 概率 85%</b>；到明年 3 月维持不变 3.7%、累计加息 25bp 32%、<b class="dk-caution">累计加息 50bp 64.3%</b>。</div>\n' + \
'  ' + N + '<b class="dk-main">政治压力端：</b>特朗普 07:38 / 08:42 连发表态称「美国最大的问题不是中国，而是美联储及其荒谬的加息政策」，并签署农业法案、指示开展联邦层面的「白领工作外包」全面审查（06:07 / 07:50）。<b class="dk-caution">读法：通胀创三年新高 + 1 月加息概率 85% 是硬约束；白宫对美联储的公开施压属于政治噪声，不改变利率路径定价。</b></div>\n' + \
'  ' + N + '<b class="dk-main">利率与贵金属：</b>美债 10Y 5.02% / 30Y 5.41%（12-22 沿用，本期未刷新）；COMEX 黄金期货收涨 0.95% 报 3,641.4 美元/盎司（06:00，核心 PCE 公布后先跳水后收回）；中信证券 08:15「金价底部渐明，重视黄金板块配置」。<b class="dk-caution">映射：实际利率高位 + 加息预期升温 → 成长股估值端继续受压（12/23 科创50 −2.67%、创业板 −2.52% 已反映）；黄金股在 A股属有色（12-23 −10.78 亿，背离），利好与资金不同步。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n' + \
'  ' + TAG + '③ 中国侧（日历轨）</div>\n' + \
'  <div class="dr-scroll" style="font-size:12.5px">\n' + \
'  <table class="dr-tbl"><thead><tr><th>指标</th><th>最新值</th><th>时间</th></tr></thead><tbody>\n' + \
'  <tr><td><div class="dr-wrap">制造业 PMI</div></td><td><div class="dr-wrap"><b class="dk-caution">49.4</b>（非制造业 49.7）</div></td><td><div class="dr-wrap">2026 年 11 月</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">CPI 同比</div></td><td><div class="dr-wrap"><b>+0.6%</b>（环比 −0.2%）</div></td><td><div class="dr-wrap">2026 年 11 月</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">GDP 同比</div></td><td><div class="dr-wrap"><b>+4.6%</b>（Q1–Q3 累计，绝对值 1,071,071.2 亿元）</div></td><td><div class="dr-wrap">2026 年第 1–3 季度</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">LPR</div></td><td><div class="dr-wrap"><b>1Y 3.00% / 5Y 3.50%</b></div></td><td><div class="dr-wrap">2026-12-21</div></td></tr>\n' + \
'  </tbody></table></div>\n' + \
'  ' + N6 + '<b class="dk-main">内部宏观「双下」延续：</b>制造业 49.4、非制造业 49.7 均低于荣枯线，CPI +0.6% 低通胀（环比 −0.2%），GDP 累计 +4.6%，LPR 连续持平 —— 外部「核心 PCE 3.4% + 1 月加息 85%」与内部「低通胀 + 弱修复」的错位未变。A股 12/23 资金给出的答案是<b>继续买「低估值 + 内需确定」而非成长</b>：石油石化 +1.88 亿（L4）、交运 +2.25 亿（L3）、美容护理 +1.75 亿（L2）、医药 +0.04 亿（L2）；但食品饮料（−0.47 亿）、银行（−7.15 亿）已转流出，防御线内部也在收缩。<b class="dk-caution">→ 这是本版把仓位只给到 10%–20% 的宏观依据。</b></div>\n' + \
'</div>\n'

S5 = '<!-- 5 重点科技 -->' + H + '5 · 重点科技（12/24 早间语料 282 条 · 科技 36 / 产业 43 / 政策 42 / 宏观 35 / 美股映射 1 / 持仓 1 · 五条主线（六张卡）：光通信中际旭创紧急电话会安抚 / 存储 SK海力士 100 亿美元基金与 DDR5 −16% / 芯片管制法案博弈 / 油价 WTI 80.98 −3.99% 与石油石化 L4 / 电网设备进口限制 / 医药来凯 FDA 与 ETF 增医药）</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n' + \
'  ' + TAG + '① 光通信：中际旭创紧急电话会「未看到砍单」（12/24 语料最大增量）</div>\n' + \
'  ' + N + '07:46 / 07:47 / 08:05 多条：「中际旭创：公司在手订单充裕，个别客户调整指引不代表整个行业需求大幅下降」、「未看到有客户调整或砍单已下订单的情况」（股价创年内新低后紧急电话会）；08:08「2027 年实际出货量预期将继续保持较快增长」；08:09「2027 年下半年 NPO、XPO、2.4T 等新产品将逐步放量」「2027 年资本开支计划尚未最终确定，预计仍将进一步扩充产能」；08:13「预期客户将在 2028 年进一步加大 NPO 部署力度」；早间另有「对中际旭创依赖升温、头顶大额商誉，迈时光电闯关创业板」（08:14）。<b class="dk-main">外部锚：</b>美股 12/23 光通信四线均值 <b class="dk-up">+2.78%</b>（COHR +5.27 / AAOI +2.18 / MRVL +1.89 / LITE +1.76），为隔夜最强硬件分支。<b class="dk-caution">读法：「紧急安抚 + 外盘收红」给了高开理由，但 12/23 申万通信 −3.98%（4,146.04）、资金 −79.39 亿、距 EMA20 4,540.79 仍有 8.7% 空间 —— 本版把它定义为「高开兑现盘」，不追高。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n' + \
'  ' + TAG + '② 存储：SK海力士 100 亿美元产业基金 vs DDR5 现货价 −16%</div>\n' + \
'  ' + N + '06:41 / 06:47 / 07:10：「SK海力士将于 2027 年向新成立的人工智能及芯片基金投资 13.4 万亿韩元（约 100 亿美元）现金」；07:42「TrendForce：DDR5 内存芯片现货价较 12 月初大跌 16%，NAND 闪存价格初现触底迹象」。<b class="dk-main">外部锚：</b>美股 12/23 存储四线均值 <b class="dk-up">+1.41%</b>（WDC +3.16 / SKHY +1.72 / SNDK +1.13 / MU −0.37）；今晨 08:52 SK하이닉스 <b class="dk-up">1,180,000（+0.25%）</b>、삼성전자 182,200（+0.77%）。<b class="dk-caution">读法：海外存储股价止跌 + 韩国产业基金是中期利好，但 DDR5 现货 −16% 是当下的价格现实；A股 12/23 电子 −120.74 亿（31 席流出第一）、申万电子 −3.13% —— 反弹只配「观察」，不配「加仓」。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n' + \
'  ' + TAG + '③ 芯片管制博弈：特朗普倾向否决管制法案 / 大摩警告设备冲击</div>\n' + \
'  ' + N + '06:24「特朗普暗示倾向否决芯片管制法案：担心引发严重贸易战」；05:58「特朗普：最先进的芯片留给美国，其他好的芯片出口世界」；06:36「大摩警告美国芯片出口管制新法案或冲击半导体设备行业，特朗普最终决定成市场关注焦点」；08:48「AI 开始从零设计芯片，业内称 AI4Chip 是中国解除算力瓶颈的关键」；08:43「4 只半导体股同日公告获 ETF 继续加仓」；08:22「硅谷投资大佬逆势加仓英伟达和 CoreWeave」。<b class="dk-main">外部锚：</b>12/23 NVDA <b class="dk-up">140.81（+4.36%）</b>、TSLA 394.02（+0.47%），纳指 <b class="dk-up">+1.14%</b>。<b class="dk-caution">读法：政策方向若转向宽松，对 A股半导体设备 / 算力是估值修复的边际利好；但 12/23 计算机 −45.07 亿（背离）、通信 −79.39 亿，语料端热（72 / 54 条）而资金端冷，属「有利好、无承接」，按 7.1 ⑦⑧ 维持风险档。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n' + \
'  ' + TAG + '④ 能源：油价大跌 —— 石油石化 L4 的隔夜反向压力</div>\n' + \
'  ' + N + '03:36「WTI 原油期货结算价报 81.29 美元/桶，下跌 3.05 美元」；02:30「上期所原油期货夜盘收跌 4.41%，报 572 元/桶」；06:27「华尔街集体看空 2027 年油价：全球油市迎『海湾复产潮』」；00:32「利好元旦出行：国内成品油价或迎年内第八降」。<b class="dk-main">A股侧事实：</b>12/23 WTI <b class="dk-risk">80.98（−3.99%）</b>、布伦特 88.04（−3.61%）；而申万石油石化 12/23 <b class="dk-up">+0.89%</b>（2,605.40）、资金 <b class="dk-up">+1.88 亿</b>（分位 96.7）、技术 <b>L4</b>、语料 31 条（15.5 条/日，窗口最热之一）。<b class="dk-caution">读法：L4 是 12/23 收盘数据，隔夜油价 −4% 尚未定价 —— 今日该方向若高开即为叙事与价格背离，只做观察、不追；一旦跌破 EMA20 2,562.16 直接降回「待验证」。对下游（航空 / 物流 / 化工成本）是成本利好，交通运输 L3 的持续性因此得到加强。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n' + \
'  ' + TAG + '⑤ 电网设备进口限制（电力设备 / 公用事业双冷延续）</div>\n' + \
'  ' + N + '05:58 / 07:14 / 07:15「美国拟建立针对外国制造电网设备的审查机制 / 禁止进口部分电网设备」；08:28「俄铝：JSC 同意向本集团成员公司提供连接电网服务」。<b class="dk-main">A股侧事实：</b>12/23 电力设备 <b class="dk-dn">−22.28 亿</b>（双冷，指数 −1.62%、6,552.42 < EMA20 6,740.29）、公用事业 <b class="dk-dn">−16.93 亿</b>（双冷，指数 −0.46%、2,361.51 < EMA20 2,390.90）。<b class="dk-caution">读法：出口受限对国内电网设备厂商是负面增量，但两席语料未过热（电力设备 13 条 / 公用事业 6 条），且资金已先流出 → 维持双冷 D，不因消息参与。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n' + \
'  ' + TAG + '⑥ 医药：来凯医药 LAE123 获 FDA 批准 / 主动 ETF 增医药</div>\n' + \
'  ' + N + '08:41 / 08:12「来凯医药：LAE123 新药临床试验已获美国 FDA 批准」；08:01「德琪医药－Ｂ：触发向优时比收取 2,000 万美元 ATG-201 近期里程碑付款」；08:12「主动 ETF 满月调仓图谱：超八成产品持仓生变，减金融、增医药成主要动向」；隔夜美股医疗 10 只 <b class="dk-neutral">+0.20%</b>（7 涨 3 跌，CRL +1.25 最强 / MEDP −0.37 最弱）。<b class="dk-main">A股侧事实：</b>12/23 医药生物 <b class="dk-up">+0.04 亿</b>（分位 90，L2 暗线，指数 −1.12%、7,199.69 < EMA20 7,255.47，语料 8 条）。<b class="dk-caution">读法：资金刚由负转正（+0.04 亿，仅象征意义），技术仍在 EMA20 下方；消息面持续给正向催化，属「暗线待验证」—— 观察是否连续 2 日净流入。</b></div>\n' + \
'</div>\n'

S55 = '<!-- 5.5 产业链 / 景气度 -->' + H + '5.5 · 产业链 / 景气度（六条线 · 每条含「12/24 观察要点」· 板块资金 / 技术锚 12-23 收盘 + 12/24 早间产业语料）</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n' + \
'  <div class="dr-scroll" style="font-size:12.5px">\n' + \
'  <table class="dr-tbl"><thead><tr><th>产业链</th><th>最新景气 / 价格信号</th><th>对应板块（12-23）</th><th>12/24 观察要点</th></tr></thead><tbody>\n' + \
'  <tr><td><div class="dr-wrap"><b>光通信 / 光模块</b></div></td><td><div class="dr-wrap">中际旭创 07:46–08:13 五连回复：在手订单充裕 / 未看到砍单 / 2027 出货较快增长 / NPO·XPO·2.4T 2027H2 放量 / 客户 2028 加大 NPO；美股光通信四线 <b class="dk-up">+2.78%</b>（COHR +5.27）</div></td><td><div class="dr-wrap">通信 <b class="dk-dn">−79.39 亿</b>（背离，18 条语料），收 4,146.04（−3.98%，&lt; EMA20 4,540.79）</div></td><td><div class="dr-wrap">高开 +1.5%~+3% 后 30 分钟不创新低 + 资金流出收窄 ≤20 亿才降档；否则视为兑现盘</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap"><b>存储 / 半导体</b></div></td><td><div class="dr-wrap">SK海力士 2027 年投 13.4 万亿韩元（约 100 亿美元）设 AI 及芯片基金（06:41）；TrendForce：DDR5 现货较 12 月初 <b class="dk-risk">−16%</b>、NAND 初现触底（07:42）；美股存储四线 <b class="dk-up">+1.41%</b>（WDC +3.16）</div></td><td><div class="dr-wrap">电子 <b class="dk-dn">−120.74 亿</b>（背离，31 席流出第一），收 5,980.29（−3.13%，&lt; EMA20 6,384.01）</div></td><td><div class="dr-wrap">高开 +1%~+2.5% 即减仓区；守 5,589.77（60 日低）才谈企稳，现货 −16% 未止跌前不参与</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap"><b>石油石化 / 油服</b></div></td><td><div class="dr-wrap">WTI 结算 81.29（−3.05 美元，03:36）/ 上期所原油夜盘 −4.41%（02:30）/ 华尔街集体看空 2027 油价（06:27）/ 国内成品油或年内第八降（00:32）；12/23 收盘 WTI 80.98 <b class="dk-risk">−3.99%</b></div></td><td><div class="dr-wrap">石油石化 <b class="dk-up">+1.88 亿</b>（<b>共振 A · L4</b>，31 条语料 15.5 条/日），收 2,605.40（+0.89%，&gt; EMA20 2,562.16，反转首日）</div></td><td><div class="dr-wrap"><b>本版唯一 L4 遭遇隔夜 −4% 油价</b>：高开不追；守 2,562.16 且资金续入才维持，破线即降「待验证」</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap"><b>创新药 / 医药</b></div></td><td><div class="dr-wrap">来凯医药 LAE123 获 FDA 临床批准（08:41）/ 德琪医药 2,000 万美元里程碑（08:01）/ 主动 ETF 增医药（08:12）；美股医疗 10 只 +0.20%</div></td><td><div class="dr-wrap">医药生物 <b class="dk-up">+0.04 亿</b>（L2 暗线，8 条语料），收 7,199.69（−1.12%，&lt; EMA20 7,255.47）</div></td><td><div class="dr-wrap">资金转正仅象征；收复 7,255.47 且连续 2 日净流入才升「有条件」</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap"><b>交通运输 / 出行</b></div></td><td><div class="dr-wrap">国内成品油价或迎年内第八降（利好航空 / 物流成本）；「元旦出行」预期；12/23 交运语料仅 2 条</div></td><td><div class="dr-wrap">交通运输 <b class="dk-up">+2.25 亿</b>（<b>L3 暗线</b>，分位 100、连续 4 日净流入），收 2,090.72（+0.36%，&gt; EMA20 2,065.61）</div></td><td><div class="dr-wrap">「钱到话未到」：语料需回升过门槛；守 2,065.61 为前提，成本下降是中期加分项</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap"><b>美容护理 / 消费</b></div></td><td><div class="dr-wrap">语料 0 条（窗口无覆盖）；12/23 申万美容护理 −1.75%</div></td><td><div class="dr-wrap">美容护理 <b class="dk-up">+1.75 亿</b>（L2 暗线，分位 93.3、<b>连续 20 日净流入</b>），收 3,068.09（&lt; EMA20 3,138.96）</div></td><td><div class="dr-wrap">资金连续 20 日 vs 技术破位：收复 3,138.96 前只做左侧观察，单票 ≤5%</div></td></tr>\n' + \
'  </tbody></table></div>\n' + \
'</div>\n'

S6 = '<!-- 6 新闻整合 -->' + H + '6 · 新闻整合（公开源自动刷新 · 本版窗口：<b class="dk-main">12/23 收盘 304 条 + 12/24 早间 282 条 = 586 条</b> · 分源 6 家 · 三条主线 = 通胀黏性与加息预期（核心 PCE 3.4% 三年新高 / 1 月加息 85% / 特朗普抨击美联储）/ 硬件链隔夜修复与晨间安抚（美股光通信 +2.78% / 存储 +1.41% / 中际旭创「未砍单」/ SK海力士 100 亿美元基金）/ 能源与电网政策（WTI −3.99% / 美国拟限制进口外国电网设备））</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n' + \
'  ' + TAG + '① 分源与标签分布（机械统计，不含人工筛选；统计口径 = 12/24 早间抓取 282 条）</div>\n' + \
'  <div class="dr-scroll" style="font-size:12.5px">\n' + \
'  <table class="dr-tbl"><thead><tr><th>来源</th><th>条数</th><th>标签</th><th>条数</th></tr></thead><tbody>\n' + \
'  <tr><td><div class="dr-wrap">东财全球</div></td><td><div class="dr-wrap">199</div></td><td><div class="dr-wrap">政策</div></td><td><div class="dr-wrap"><b>42</b></div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">富途全球</div></td><td><div class="dr-wrap">43</div></td><td><div class="dr-wrap">产业</div></td><td><div class="dr-wrap"><b>43</b></div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">新浪全球</div></td><td><div class="dr-wrap">20</div></td><td><div class="dr-wrap">科技</div></td><td><div class="dr-wrap"><b>36</b></div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">同花顺全球</div></td><td><div class="dr-wrap">14</div></td><td><div class="dr-wrap">宏观</div></td><td><div class="dr-wrap"><b>35</b></div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">财经早餐</div></td><td><div class="dr-wrap">6</div></td><td><div class="dr-wrap">美股映射 / 持仓</div></td><td><div class="dr-wrap">1 / 1</div></td></tr>\n' + \
'  </tbody></table></div>\n' + \
'  ' + N6 + '<b class="dk-caution">口径提示：</b>分源条数合计 <b>282 条</b>（东财 199 + 富途 43 + 新浪 20 + 同花顺 14 + 财经早餐 6）；标签为多标签计分（不互斥），政策 42 / 产业 43 / 科技 36 / 宏观 35 / 美股映射 1 / 持仓 1。<b>本版语料窗口 12/23–12/24 共 586 条</b>（12/23 304 + 12/24 282），为 cross_analysis 四象限的语料口径（热度门槛 16 条 / 窗口 = 8 条 / 日）。</div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n' + \
'  ' + TAG + '② 三条主线（12/23 晚间 → 12/24 早间）</div>\n' + \
'  ' + N + '<b class="dk-main">主线 1 · 通胀黏性 + 加息预期（隔夜最重要增量）。</b>12/23 21:30 美国 11 月核心 PCE 同比 <b class="dk-caution">3.4%（预期 3.4 / 前值 3.3，创三年新高）</b>、环比 +0.2%；Q3 实际 GDP 终值 4.3%；核心 PCE Q3 终值 2.6%。CME（07:01）：1 月加息 25bp 概率 <b class="dk-caution">85%</b>、3 月累计加息 50bp 概率 <b class="dk-caution">64.3%</b>；特朗普连续发声抨击美联储「荒谬的加息政策」（07:38 / 08:42）。<b class="dk-caution">映射：房租 / 服务通胀黏性使「高利率更久」成为基准情形，A股成长端（创业板 −2.52%、科创50 −2.67%）估值压制未解除 → 仅利于低估值资源 / 交运 / 医药。</b></div>\n' + \
'  ' + N + '<b class="dk-main">主线 2 · 硬件链隔夜修复 + 晨间安抚。</b>美股 12/23：纳指 <b class="dk-up">+1.14%</b>、标普 +0.82%、道 +0.65%；NVDA <b class="dk-up">+4.36%</b>（140.81）、光通信四线 <b class="dk-up">+2.78%</b>、存储四线 <b class="dk-up">+1.41%</b>。今晨：中际旭创 07:46–08:13 连发「在手订单充裕 / 未看到砍单 / 2027 出货较快」；SK海力士 100 亿美元 AI 及芯片基金（06:41）；08:43「4 只半导体股获 ETF 加仓」；08:22「硅谷投资大佬逆势加仓英伟达和 CoreWeave」。反向：TrendForce DDR5 现货较 12 月初 <b class="dk-risk">−16%</b>（07:42）；A股 12/23 电子 <b class="dk-dn">−120.74 亿</b>、通信 −79.39 亿。<b class="dk-caution">读法：外盘修复是「超跌反弹」而非「趋势反转」——高开是减仓窗口，不是加仓窗口。</b></div>\n' + \
'  ' + N + '<b class="dk-main">主线 3 · 能源与电网政策（油价大跌 / 进口限制）。</b>WTI 结算 <b class="dk-risk">81.29（−3.05 美元）</b>（03:36）、上期所原油夜盘 −4.41%（02:30）、华尔街集体看空 2027 油价（06:27）、国内成品油或年内第八降（00:32）；美国拟建立外国电网设备审查机制 / 禁止进口部分电网设备（05:58 / 07:14 / 07:15）。A股侧：石油石化 12/23 <b class="dk-up">+1.88 亿</b>（L4，唯一 L4）、交运 +2.25 亿（L3，油价跌利好成本）、电力设备 −22.28 亿 / 公用事业 −16.93 亿（双冷）。<b class="dk-caution">读法：油价跌对交运是延续性利好，对石油石化 L4 是直接逆风 —— 隔夜计价后的 L4 有效性必须在开盘后重新验证。</b></div>\n' + \
'</div>\n'
