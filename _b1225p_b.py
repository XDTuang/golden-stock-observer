# -*- coding: utf-8 -*-
"""2026-12-25 盘前版（08:40 档）：1 / 1.1 / 1.2 / 5 / 5.5 / 6 段。"""
import io
import os

from tool import secure_io

BASE = os.path.dirname(os.path.abspath(__file__))


def L(p):
    return secure_io.load_json_any(os.path.join(BASE, p))


ca = L("output/cross_analysis.json")
st = L("output/sector_tech.json")
sf = L("output/sector_flow.json")
nt = L("output/national_team_etf.json")

H = '<div class="dr-h" data-version="preopen-0840" data-review-date="2026-12-24" data-for-date="2026-12-25">'
N = '<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:4px">'
N6 = '<div class="dr-note" style="font-size:12.5px;line-height:1.72;margin-top:6px">'
TAG = '<div class="dr-tag" style="margin-top:0px">'
TAG10 = '<div class="dr-tag" style="margin-top:10px">'
QS = {"共振": "共振 A", "背离": "背离 B", "暗线": "暗线 C", "双冷": "双冷 D"}
QV = {"共振": "dk-up", "背离": "dk-caution", "暗线": "dk-neutral", "双冷": "dk-dn"}

tech_map = {x["sector"]: x for x in st["items"]}
ca_items = sorted(ca["items"], key=lambda x: -x["flow_yi"])

# ── 1 段：申万一级资金流向表（31 席，按净流入降序，现场生成）──
rows = []
for it in ca_items:
    name = it["sector"]
    tx = tech_map.get(name, {})
    t = tx.get("tech", {})
    lvl = tx.get("level", "—")
    close = t.get("close")
    chg = t.get("chg_pct")
    ema20 = t.get("ema20")
    ab = t.get("above_ema20")
    sign = "&lt;" if (close is not None and ema20 is not None and close < ema20) else ("&gt;" if close is not None and ema20 is not None else "")
    flow = it["flow_yi"]
    fcls = "dk-up" if flow > 0 else "dk-dn"
    fsign = "+" if flow > 0 else "−"
    pct = tx.get("flow_pct", 0.0)
    v = it["verdict"]
    rows.append(
        '<tr><td><div class="dr-wrap">%s</div></td>'
        '<td><div class="dr-wrap"><b class="%s">%s%.2f</b></div></td>'
        '<td><div class="dr-wrap">%.1f</div></td>'
        '<td><div class="dr-wrap">%s（%s %+.2f%%，%s EMA20 %s）</div></td>'
        '<td><div class="dr-wrap">%d 条 → <b class="%s">%s</b></div></td></tr>'
        % (
            name, fcls, fsign, abs(flow), pct, lvl,
            "{:,.2f}".format(close) if close is not None else "—",
            chg if chg is not None else 0.0,
            sign, "{:,.2f}".format(ema20) if ema20 is not None else "—",
            it["news_count"], QV[v], QS[v],
        )
    )
TBL_FLOW = "\n  ".join(rows)

# 大类合计
sm = sf["history"]["2026-12-24"]["summary"]
cat = {k: round(v / 1e8, 2) for k, v in sm["category_nets"].items()}
cat_order = ["大制造", "大科技", "其他", "大消费", "资源周期", "大金融", "基建公用", "农林综合"]
cat_txt = "、".join(
    '%s <b class="%s">%s%.2f 亿</b>' % (k, "dk-up" if cat[k] > 0 else "dk-dn", "+" if cat[k] > 0 else "−", abs(cat[k]))
    for k in cat_order if k in cat
)
# 国家队 ETF 连续净流入交易日数
h = nt["history"]
streak = 0
for k in sorted(h.keys(), reverse=True):
    if h[k]["summary"]["total_main_net_flow"] > 0:
        streak += 1
    else:
        break
nts = h["2026-12-24"]["summary"]
c14 = {k: round(v / 1e8, 2) for k, v in nts["category_nets"].items()}
nt_order = ["科创50", "中证1000", "创业板", "沪深300", "中证500", "深证100", "上证180", "上证50"]
nt_cat_txt = "、".join(
    '%s <b class="%s">%s%.2f 亿</b>' % (k, "dk-up" if c14[k] > 0 else "dk-dn", "+" if c14[k] > 0 else "−", abs(c14[k]))
    for k in nt_order if k in c14
)

S1 = '<!-- 1 当日 A 股走势总结 -->' + H + '1 · 当日 A 股走势总结（A股 <b class="dk-main">12/24 完整收盘〔结算价，数据日〕</b> · 五大指数 + 广度 + 资金三维 · 缩量窄幅普涨、科创50 +1.35% 领涨、大制造与大科技净流入、防御线失血）</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '① 五大指数（12/24 收盘）</div>\n' + \
'  <div class="dr-scroll" style="font-size:12.5px">\n  <table class="dr-tbl"><thead><tr><th>指数</th><th>收盘</th><th>涨跌幅</th><th>开 / 高 / 低</th><th>成交额</th><th>备注</th></tr></thead><tbody>\n' + \
'  <tr><td><div class="dr-wrap">上证指数</div></td><td><div class="dr-wrap"><b>3,583.72</b></div></td><td><div class="dr-wrap"><b class="dk-up">+0.14%</b></div></td><td><div class="dr-wrap">3,578.35 / 3,586.27 / 3,568.09</div></td><td><div class="dr-wrap">5,403.7 亿</div></td><td><div class="dr-wrap">振幅仅 <b>0.51%</b>（18.18 点），平开、收在日内高位</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">深证成指</div></td><td><div class="dr-wrap"><b>10,478.06</b></div></td><td><div class="dr-wrap"><b class="dk-up">+0.39%</b></div></td><td><div class="dr-wrap">10,480.32 / 10,556.88 / 10,439.16</div></td><td><div class="dr-wrap">6,579.0 亿</div></td><td><div class="dr-wrap">低点高于 12/23 收盘，日内强势震荡</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">创业板指</div></td><td><div class="dr-wrap"><b>2,238.04</b></div></td><td><div class="dr-wrap"><b class="dk-up">+0.48%</b></div></td><td><div class="dr-wrap">2,238.53 / 2,259.64 / 2,224.06</div></td><td><div class="dr-wrap">2,975.6 亿</div></td><td><div class="dr-wrap">收复 2,238，仍低于 12/22 收盘 2,288 一线</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">科创50</div></td><td><div class="dr-wrap"><b>1,263.06</b></div></td><td><div class="dr-wrap"><b class="dk-up">+1.35%</b></div></td><td><div class="dr-wrap">1,249.40 / 1,266.48 / 1,233.85</div></td><td><div class="dr-wrap">730.7 亿</div></td><td><div class="dr-wrap">五大指里涨幅第一，硬科技修复最好的指数</div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">北证50</div></td><td><div class="dr-wrap"><b>796.15</b></div></td><td><div class="dr-wrap"><b class="dk-up">+1.83%</b></div></td><td><div class="dr-wrap">784.57 / 801.88 / 782.54</div></td><td><div class="dr-wrap">77.0 亿</div></td><td><div class="dr-wrap">小盘情绪修复最强，12/23 为 −2.84%</div></td></tr>\n' + \
'  </tbody></table></div>\n' + \
'  ' + N + '<b class="dk-main">量能与广度：</b>沪深合计成交 <b class="dk-caution">11,982.7 亿</b>（沪 5,403.7 + 深 6,579.0），较 12/23 的 13,110.2 亿 <b class="dk-caution">−8.6%</b>（连续第 2 日缩量，12/23 为 −8.58%）；上涨 <b>2,239</b> / 下跌 2,144 / 平盘 223，涨跌比 <b>1.04</b>（12/23 为 0.16）；涨停 <b class="dk-up">68</b>（前值 40）/ 跌停 <b class="dk-up">39</b>（前值 55）；情绪 <b>43「震荡分化」</b>（前值 11「恐慌下跌」），L2 仓位带 [40,60]；全市场主力 <b class="dk-dn">−30.65 亿</b>（12/23 为 −408.3 亿量级）。</div>\n' + \
'  ' + N + '<b class="dk-main">→ 一句话：</b>指数窄幅、广度回到 1 以上、情绪由恐慌回到震荡 —— 但成交两连缩、主力仍净流出，属「杀跌衰竭 + 结构性回流」的弱修复，不是放量反转。</div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '② 申万一级资金流向（flow_date 2026-12-24 · 31/31 席位 · 合计 −16.05 亿 · 9 进 22 出）</div>\n' + \
'  <div class="dr-scroll" style="font-size:12.5px">\n  <table class="dr-tbl"><thead><tr><th>席位</th><th>净流入（亿）</th><th>分位</th><th>板块技术（12-24）</th><th>语料（12/24+12/25）→ 四象限</th></tr></thead><tbody>\n  ' + TBL_FLOW + '\n  </tbody></table></div>\n' + \
'  ' + N + '<b class="dk-main">大类合计：</b>' + cat_txt + '。③ <b>国家队 ETF（12-24）</b>：宽基 ETF 主力净流入 <b class="dk-up">+50.99 亿</b>（21 只，12 进 9 出；连续第 <b>' + str(streak) + '</b> 个交易日净流入（自 12-04 起）；5 日 +316.22 亿 / 10 日 +482.68 亿 / 月内 +635.30 亿；信号「强烈买入」）；分指数 —— ' + nt_cat_txt + '；昨日 ETF 整体净流入 <b class="dk-up">207.33 亿</b>（同花顺 08:18，股票型 +67.45 / 宽基型 +83.73）；两市融资余额 <b class="dk-dn">−7.19 亿</b>（08:46，合计 21,773.26 亿）。<b class="dk-caution">结构由「护沪深300」转为「托科创50 / 中证1000 / 创业板」，单日总量较 12-23 的 +133.68 亿缩 62%。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '③ 板块技术分层（data_date 12-24 · 生成 22:03）与四象限（12-25 08:47 盘前重算）</div>\n' + \
'  ' + N + '<b class="dk-main">L4 = 0 席；L3 = 1 席（计算机）；L2 = 8 席；L1 = 22 席。</b>趋势分布：趋势向上 <b>1 席</b>（银行，收 4,458.97 −0.26%，仍 &gt; EMA20 4,419.46，区间位置 72.5）、下跌反弹 8 席（机械设备、汽车、家用电器、食品饮料、交通运输、煤炭、石油石化等）、下跌 22 席。L2 名单（8 席）：机械设备、汽车、电子、医药生物、传媒、美容护理、轻工制造、钢铁；L1 中权重靠前的净流出链：电力设备（6,550.47，−0.03%，&lt; EMA20 6,722.21）、通信（4,159.74，+0.33%，&lt; EMA20 4,504.50，区间位置 3.1 —— 近 20 日低位）、有色金属（6,020.84）、国防军工（1,380.52）。<b class="dk-caution">⇒ 技术分层为「L4 0 席 + L3 1 席 + L2 8 席」，修复扩散但无领涨；四象限由 12-24 收盘版 共振 2 / 背离 2 / 暗线 7 / 双冷 20 变为本版 共振 2 / 背离 5 / 暗线 7 / 双冷 17（语料窗口 12/24+12/25 559 条，迁移为纯语料侧）。</b></div>\n' + \
'</div>\n'


# ── 1.1 / 1.2：数据日仍为 12-24（收盘 17:52 快照），从旧页原样保留并替换版本号 ──
def _slices():
    old = io.open(os.path.join(BASE, "data/daily_review/analysis.html"), encoding="utf-8-sig").read()
    i11 = old.find("<!-- 1.1 当日 TOP10 -->")
    i12 = old.find("<!-- 1.2 当日金钻 -->")
    i2 = old.find("<!-- 2 日韩股市与商品利率 -->")
    s11 = old[i11:i12].strip().replace('data-version="close-2240"', 'data-version="preopen-0840"')
    s12 = old[i12:i2].strip().replace('data-version="close-2240"', 'data-version="preopen-0840"')
    return s11, s12


S11, S12 = _slices()

# ── 5 重点科技 ──
S5 = '<!-- 5 重点科技 -->' + H + '5 · 重点科技（语料窗口 <b>12/24 + 12/25 559 条</b>（12/24 273 + 12/25 286）· 宏观 45 / 政策 72 / 科技 61 / 产业 55 / 美股映射 2 / 持仓 1 · 五条主线：算力与光模块扩产（台积电 97% + CDU 样机）/ 半导体设备与出口管制（芯片管制法案将签 + 无烟煤 100% 关税）/ 机器人场景验证与降温并存 / AI 制药与创新药（美股医疗 10/10 涨）/ 跨年流动性与平准基金）</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '① 算力 · 光模块 · 服务器（语料最密集的一条链）</div>\n  ' + N + '① <b>领益智造：子公司东莞立敏达完成基于谷歌 2MW 标准 CDU 样机研发并交付 CoolX 运行测试</b>（08:37 / 08:45，东莞石排基地）—— 液冷 / 电源侧进入北美 CSP 验证；② <b>台积电整体产能利用率升至 97%，2/3/5nm 制程几乎没有余量</b>（08:02，AI 数据中心扩张带动）；③ 东方证券：MiniMax 牵手 EDA 厂商进军芯片设计，AI 赋能芯片设计提速（08:36/08:39）；④ 致远互联与海光信息签署战略合作协议（08:18）；⑤ AI 硅光集成芯片龙头今日上市（08:23 打新早知道）；⑥ 隔夜美股半日市：<b>存储板块走高</b>（闪迪涨超 3%、美光涨超 1%，22:37）、<b>光通信股盘初普跌</b>（迈威尔 / 康宁 / Coherent / AAOI 跌超 1%，22:34）；⑦ 承 12/24：中电联 11 月算力中心用电指数 276.7（+22.3%）、汇绿生态 100 万支光模块三期、方正科技 1.6T PCB 批量、行云科技 3.52 亿元服务器合同。<b class="dk-caution">⇒ 与 A股 12/24 的对应：计算机 +13.07 亿（分位 90、唯一 L3、语料 53 条 → 共振 A）、电子 +19.64 亿（语料 52 条 → 共振 A）、通信 −5.24 亿（语料 13 条未过 16 条门槛 → 双冷 D）。产业侧消息仍在「光模块 / CDU / 1.6T / 先进制程满载」，但隔夜美股存储 −1.11% / 光通信 −1.58% 收跌，且纽约州《负责任数据中心开发法》把大型数据中心新项目审批暂停延长至明年（08:36）。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '② 半导体设备与材料 · 出口管制</div>\n  ' + N + '① <b>特朗普称不会否决芯片管制法案：「可能引发诸多问题，但我会签」</b>（07:38，国会本周一致通过的全面出口管制措施）；② <b>特朗普签署文件，对无烟煤进口征收 100% 关税</b>（08:08）；③ <b>日本经产省获 7.06 万亿日元预算（约 440 亿美元）创历史新高</b>（08:37），重点投向 AI 与半导体；④ 日本计划五年投入 3,700 亿日元（约 23 亿美元）在太平洋偏远岛屿推进稀土海底泥开发（08:29）；⑤ 日本内阁批准 2027 财年 9,370 亿美元创纪录预算（08:35）；⑥ 承 12/24：光力科技划片设备满产、珂玛科技收购沈阳晶润 66.69%、长电科技 XDFOI 导入生产、电子布 4 → 16 元/米（警惕产能结构性过热）。<b class="dk-caution">⇒ 半导体链的景气证据从「价格（电子布 +300%）」向「设备满产 + 台积电 97%」传导；但出口管制法案即将签署 + 美股存储 / 光模块收跌，使 A股 电子（仍在 EMA20 下方 4.8%）的外部锚由顺风转逆风。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '③ 机器人 · 汽车链（场景验证 vs 题材降温）</div>\n  ' + N + '① <b>人形机器人企业加力推动场景验证</b>（07:27）—— 工信部口径 2026 上半年整机产量超 4 万台、全年有望突破 10 万台；② 复盘文《去年春晚之后，机器人走了多远？》（07:12）提示题材波动；③ 优必选 × 茉莉奶白具身智能茶饮旗舰店将于 12/28 开业（01:30）；④ 粤宏远 A 澄清金旺达仅通过机器人部件企业间接供货（22:36）；⑤ 承 12/24：万向钱潮「2026 年机器人业务营收占比不超过 1%」、嘉美包装澄清不涉机器人、恒锋工具谐波减速器刀具验证、工信部 / 财政部新能源汽车政府采购需求标准（2026 年版）；⑥ 泓毅股份披露汽车被动安全件客户（奇瑞 / 零跑 / 极狐 / 远程 / VinFast，23:56）。<b class="dk-main">⇒ 反差仍在：题材端「场景验证 + 产量口径」偏积极，资金端汽车 <b class="dk-up">+31.22 亿</b>（分位 96.7）、机械设备 <b class="dk-up">+31.74 亿</b>（分位 100）是 12/24 净流入前二，但语料 15 / 12 条仍未过 16 条门槛 → 暗线 C，只观察不追高。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '④ AI 制药 · 创新药 · 医疗（外锚最强）</div>\n  ' + N + '① <b>隔夜美股医疗 10 只 +1.19%（10/10 全涨）</b>：CRL +2.14 / IQV +1.60 / MEDP +1.55 / LLY +1.55 / WST +1.25 / DHR +1.20 / TMO +1.18 / RGEN +0.70 / LH +0.41 / ICLR +0.34 —— 12/24 外锚里唯一全红的方向；② 医保目录谈判药报销超 13.5 亿人次、为群众减负 1.4 万亿元（12/24 国新办）；③ 承 12/24：AI 制药近 20 家 A 股布局、药监局批准 2 款创新药、复旦张江 DLL3 ADC 授权、步长制药 BC923 获批 I 期临床。<b class="dk-caution">⇒ 对应 A股 医药生物 +4.90 亿（分位 86.7，L2 暗线，语料 9 条未过门槛，收 7,237.00 仍 &lt; EMA20 7,253.71）：外锚确定性最高，但资金仅小幅流入、语料未成热 —→ 列「待验证」，收复 7,253.71 才升级。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '⑤ 跨年流动性 · 平准基金 · 政策</div>\n  ' + N + '① <b>央行今日（12/25）开展 2,000 亿元 MLF 操作</b>（12/24 17:26 预告）；② <b>工行、农行合计 2,600 亿元定增落地，发行价双双高于市价</b>（07:00，工行 8.83 元 / 农行 7.53 元）；③ <b>潘功胜与吴清举行会谈，讨论进一步优化中央汇金公司类「平准基金」功能</b>（02:14）；④ 沪深交易所优化 REITs 发行交易机制（04:22）；⑤ 昨日 ETF 整体净流入 <b class="dk-up">207.33 亿</b>（08:18）；⑥ 两市融资余额 <b class="dk-dn">−7.19 亿</b>（08:46）；⑦ 寒潮 + 低库存 + 供需偏紧，北方港 5500K 动力煤<b>涨破 1,100 元</b>（08:16 / 21:10）；⑧ 中信建投：多家基金上报股债恒定比例指数，固收+谱系扩容（07:59）；⑨ 印度与欧盟正式签署自贸协定（07:45）；⑩ 巴克莱 / 白电观点：中信证券建议 2027 关注白电龙头中期成长性与盈利修复弹性（08:20）。<b class="dk-main">⇒ 政策面在跨年窗口继续「给量（MLF 2,000 亿）+ 给资金结构（汇金类平准基金）+ 给定调」，但 12/24 市场仍以缩量回应（成交 −8.6%），落地到资金行为存在滞后。</b></div>\n' + \
'</div>\n'

# ── 5.5 产业链 / 景气度 ──
S55 = '<!-- 5.5 产业链 / 景气度 -->' + H + '5.5 · 产业链 / 景气度（六条线 · 每条含「12/25 观察要点」· 板块资金 / 技术锚 <b>12-24 收盘</b> + 语料窗口 12/24+12/25 559 条 · 外锚 <b>12/24 美股半日市收盘</b>）</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '① 光模块 / 算力（通信 L1 双冷 D · 计算机 L3 共振 A）</div>\n  ' + N + '景气证据：台积电产能利用率 97%（2/3/5nm 几乎无余量）、领益智造立敏达谷歌 2MW 标准 CDU 样机交付 CoolX、MiniMax 牵手 EDA、致远互联 × 海光、12/24 算力中心用电指数 276.7（+22.3%）/ 100 万支光模块三期 / 1.6T PCB / 3.52 亿服务器订单。资金：计算机 <b class="dk-up">+13.07 亿</b>（分位 90）、电子 <b class="dk-up">+19.64 亿</b>、通信 <b class="dk-dn">−5.24 亿</b>。技术：计算机 4,020.04 &gt; EMA20 3,997.26（L3，压力 4,070.89 / 支撑 3,960.80）；通信 4,159.74 &lt; EMA20 4,504.50、区间位置 3.1。外锚：美股 12/24 光通信四线 −1.58%、存储四线 −1.11%（盘初光通信普跌、盘中存储走高）。<b class="dk-caution">12/25 观察要点：计算机能否守住 3,997.26 并放量突破 4,070.89（上方 EMA60）—— 唯一 L3 的成色今日验；通信能否把 −5.24 亿收窄至转正并收复 4,504.50 —— 两者都需放量，缩量仅维持观察。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '② 存储 / 半导体（电子 L2 共振 A · 但技术 &lt; EMA20 · 外锚转逆风）</div>\n  ' + N + '外锚：美股 12/24 存储四线均值 <b class="dk-dn">−1.11%</b>（SNDK +0.17 / WDC −0.79 / MU −1.41 / SKHY −2.40）；盘初存储板块一度走高（闪迪 +3% / 美光 +1%，22:37）、尾盘收跌；韩国 12/25 圣诞休市（12/24 SK하이닉스 −0.17%、삼성전자 +1.71%）。产业：台积电 97%、光力科技划片设备满产、珂玛科技收购石英零部件、电子布 4 → 16 元/米（警惕产能过热）、长电科技 XDFOI；特朗普称不会否决芯片管制法案（07:38）。资金 / 技术：电子 <b class="dk-up">+19.64 亿</b>（分位 93.3，语料 52 条）→ 共振 A，但收 6,046.40 仍 &lt; EMA20 6,351.85（区间位置 12.5、量比 0.68 缩量）。<b class="dk-caution">12/25 观察要点：电子需守 5,990 一线且资金连续第 2 日净流入才恢复「有条件」；DDR5 现货价压制未解除；外锚已由 12/23 的顺风转为逆风，破 5,589.77 即整链回避。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '③ 机械设备 / 汽车零部件（双暗线 C · 12/24 净流入前二）</div>\n  ' + N + '资金：机械设备 <b class="dk-up">+31.74 亿</b>（分位 100、31 席第一）、汽车 <b class="dk-up">+31.22 亿</b>（分位 96.7；汽车零部件子板块 +32.22 亿、底盘与发动机系统 +22.63 亿）；语料 12 / 15 条（未过 16 条门槛）→ 暗线 C。技术：机械设备 1,785.88 +2.42%（刚站上 EMA20 1,785.18，压力 1,825.19 / 1,856.34 / EMA60 1,881.13）、汽车 5,891.70 +2.26%（&gt; EMA20 5,755.28，压力 EMA60 5,908.63）。产业：人形机器人上半年产量超 4 万台、全年有望破 10 万台（07:27）；新能源汽车政府采购需求标准（2026 版）；万向钱潮机器人占比 &lt;1%；宇通客车入 TOP10。<b class="dk-caution">12/25 观察要点：机械 / 汽车资金能否连续第 2 日净流入（12/24 属分位 100 / 96.7 的极值首日，容易一日游）；机械守 1,785.18、汽车守 5,755.28。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '④ 电力设备 / 光伏储能（12/24 最大流出 · 双冷 D）</div>\n  ' + N + '资金：电力设备 <b class="dk-dn">−18.44 亿</b>（分位 3.3，31 席流出第二；语料 12 条 → 双冷 D）；技术：6,550.47 −0.03%，&lt; EMA20 6,722.21（L1 下跌，区间位置 14.0）。产业：ST国晟光伏子公司无订单停产后未恢复、永太科技解除 20 万吨电解液项目投资协议、穗恒运 A 拟投宁夏独立储能电站、陕建股份中标 12.94 亿光伏耦合树脂项目；12/25 无新增光伏 / 储能政策。<b class="dk-caution">12/25 观察要点：电力设备已连续多日出现在流出前列，需看到「大额项目中标 + 资金转正」同时出现才考虑观察；破 6,200.47（近 20 日低）则整链回避。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '⑤ 石油石化（语料跨门槛 → 12/25 四象限 背离 B · 资金仍为负）</div>\n  ' + N + '资金：石油石化 <b class="dk-dn">−2.04 亿</b>（分位 53.3）；语料由 12-24 的 10 条增至 12/24+12/25 的 17 条（跨过 16 条门槛）→ 四象限由双冷 D 升为 <b>背离 B</b>（热而资金不入）；板块技术仍为 L1（2,568.16 −1.43%，勉强守 EMA20 2,562.73，区间位置 30.2，下跌反弹）。商品：WTI <b class="dk-dn">80.73（−0.69%）</b>（结算 80.93，上期所原油夜盘 −0.72%）、布伦特 87.91（−0.61%）；特朗普对无烟煤进口加征 100% 关税（08:08）、寒潮低库存推动动力煤破 1,100 元（煤炭 −4.65 亿仍双冷）。<b class="dk-caution">12/25 观察要点：WTI 能否守 80 美元、石油石化能否守住 2,562.73（EMA20）—— 语料升温但资金仍为负，背离 B 只列回避区，不作为机会。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '⑥ 医药 / 创新药 / 消费医疗（医药 L2 暗线 C · 美股医疗 10/10 涨）</div>\n  ' + N + '资金：医药生物 <b class="dk-up">+4.90 亿</b>（分位 86.7，语料 9 条未过门槛 → 暗线 C）、美容护理 <b class="dk-up">+1.48 亿</b>（分位 80.0，语料 0 条，L2 暗线 C）；技术：医药 7,237.00 +0.52%（&lt; EMA20 7,253.71，区间位置 34.8）、美容护理 3,055.29 −0.42%（&lt; EMA20 3,130.99）。产业：医保目录谈判药报销超 13.5 亿人次 / 减负 1.4 万亿元、2 款创新药获批、AI 制药近 20 家 A 股布局、复旦张江 DLL3 ADC、步长制药 BC923 获批临床。外锚：美股 12/24 医疗 10 只 <b class="dk-up">+1.19%</b>（10/10 全涨，CRL +2.14 最强 / ICLR +0.34 最弱）。<b class="dk-caution">12/25 观察要点：医药需收复 7,253.71（EMA20）才能把「暗线」升级为「有条件」；美容护理语料 0 条纯资金驱动，守 2,870.36（近 20 日低）。</b></div>\n' + \
'</div>\n'

# ── 6 新闻整合 ──
S6 = '<!-- 6 新闻整合 -->' + H + '6 · 新闻整合（公开源自动刷新 · 本版窗口：<b class="dk-main">12/24 + 12/25 两日 559 条</b>（12/24 273 + 12/25 286）· 三条主线 = 圣诞休市与「指数涨、硬件跌」外锚换挡 / 跨年流动性与平准基金 / 产业景气（台积电 97% · CDU 样机）与管制、监管收紧（芯片管制法案将签 · 纽约州数据中心审批暂停 · 无烟煤 100% 关税）并存）</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '① 分源与标签分布（机械统计，不含人工筛选；统计口径 = 12/24+12/25 去重 559 条，generated 08:47）</div>\n' + \
'  <div class="dr-scroll" style="font-size:12.5px">\n  <table class="dr-tbl"><thead><tr><th>来源（12/25 · 286 条）</th><th>条数</th><th>标签（两日 · 多标签）</th><th>条数</th></tr></thead><tbody>\n' + \
'  <tr><td><div class="dr-wrap">东财全球</div></td><td><div class="dr-wrap">200</div></td><td><div class="dr-wrap">政策</div></td><td><div class="dr-wrap"><b>72</b></div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">富途全球</div></td><td><div class="dr-wrap">45</div></td><td><div class="dr-wrap">科技</div></td><td><div class="dr-wrap"><b>61</b></div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">新浪全球</div></td><td><div class="dr-wrap">20</div></td><td><div class="dr-wrap">产业</div></td><td><div class="dr-wrap"><b>55</b></div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">同花顺全球</div></td><td><div class="dr-wrap">15</div></td><td><div class="dr-wrap">宏观</div></td><td><div class="dr-wrap"><b>45</b></div></td></tr>\n' + \
'  <tr><td><div class="dr-wrap">财经早餐</div></td><td><div class="dr-wrap">6</div></td><td><div class="dr-wrap">美股映射 / 持仓</div></td><td><div class="dr-wrap">2 / 1</div></td></tr>\n' + \
'  </tbody></table></div>\n' + \
'  ' + N6 + '<b class="dk-caution">口径提示：</b>滚动池 3,945 条 → 窗口内（12/24+12/25）去重 <b>559 条</b>（12/24 273 + 12/25 286；未去重原始 585 = 299 + 286）；标签为多标签计分（不互斥），政策 72 / 科技 61 / 产业 55 / 宏观 45 / 美股映射 2 / 持仓 1（持仓为「长鑫科技居 2026 融资净买入 TOP10 首位」）。<b>本页引用语料仅作情绪与主题计量，不构成对个股的判断依据。</b></div>\n' + \
'</div>\n\n' + \
'<div class="dr-card" style="margin-top:4px">\n  ' + TAG + '② 三条主线（12/24 + 12/25 早间）</div>\n  ' + N + '<b class="dk-main">主线 1 · 外锚换挡：指数续涨、AI 硬件回落、医疗最强（12/24 半日市）。</b>12/24 美股提前 3 小时收：道 <b class="dk-up">+0.86%</b> / 标普 <b class="dk-up">+0.71%</b> / 纳 <b class="dk-up">+0.63%</b>，NVDA <b class="dk-up">141.83（+0.72%）</b>、TSLA 393.52（−0.13%）；但存储四线均值 <b class="dk-dn">−1.11%</b>、光通信四线 <b class="dk-dn">−1.58%</b>（22:37 存储板块盘初走高、22:34 光通信盘初普跌），金龙指数 <b class="dk-up">+2.03%</b>（盘中一度 +3%），VIX 一度触及 10/14 以来最低（15 附近，日内 −4%）。<b class="dk-caution">⇒ 12/25 A股 面对的是「指数与医疗、中概偏暖 + 硬件链转逆风」的分裂外锚；12/25 美股休市（圣诞），今夜无新锚，下一个完整外锚为 12/28（周一）。</b></div>\n' + \
'  ' + N + '<b class="dk-main">主线 2 · 跨年流动性与平准基金（国内增量最实的一条）。</b>央行今日开展 <b>2,000 亿元 MLF</b>（12/24 17:26 预告）；<b>工行、农行合计 2,600 亿元定增落地，发行价双双高于市价</b>（07:00）；<b>潘功胜与吴清会谈讨论进一步优化中央汇金公司类「平准基金」功能</b>（02:14）；沪深交易所优化 REITs 发行交易机制（04:22）；昨日 ETF 整体净流入 <b>207.33 亿</b>（08:18，股票型 +67.45 / 宽基型 +83.73），国家队 ETF 12-24 <b>+50.99 亿</b>（连续第 ' + str(streak) + ' 个交易日）；两市融资余额 <b>−7.19 亿</b>；中信建投称多家基金上报股债恒定比例指数。<b class="dk-main">⇒ 与 12/24 资金流一致：大制造 +38.00 亿、大科技 +29.75 亿 净流入，政策指向的「MLF + 汇金 + 大行定增」属托底端而非进攻端，故本版不开「政策反攻」档。</b></div>\n' + \
'  ' + N + '<b class="dk-main">主线 3 · 景气与收紧并存。</b>景气：台积电产能利用率 <b>97%</b>（2/3/5nm 几乎无余量，08:02）、领益智造子公司立敏达谷歌 2MW 标准 CDU 样机交付 CoolX（08:37）、日本经产省 7.06 万亿日元预算投 AI / 半导体（08:37）、人形机器人上半年产量超 4 万台（07:27）、寒潮 + 低库存推动动力煤破 1,100 元（08:16）、医保谈判药报销 13.5 亿人次 / 减负 1.4 万亿元。收紧：特朗普称不会否决芯片管制法案（07:38）、对无烟煤进口加征 100% 关税（08:08）、纽约州《负责任数据中心开发法》新项目审批暂停延长至明年（08:36）、日本东京核心 CPI 3.1% 强化日央行加息预期（07:30）并推动 20Y / 30Y 日债收益率升至 3.65% / 3.995%。<b class="dk-caution">⇒ 产业叙事处「先进制程 / 液冷 / 算力」偏多、「出口管制 / 数据中心审批 / 题材澄清」偏空的分化状态，与 7.1 的「计算机有条件；电子、机械、汽车、医药待验证；银行、军工、通信风险」一致。</b></div>\n' + \
'</div>\n'
