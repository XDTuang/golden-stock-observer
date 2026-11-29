# 每日复盘推演 SOP（标准作业流程）

> 适用：任何会话（本机 / 手机端）收到「推演」「盘前推演」「22:00 盘中推演」「收盘复盘」指令时执行。
> 固化日期：2026-09-03　工作目录：`/Users/samt/golden_stock_observer`

## 步骤 0 · 前置同步（每次推演必做）

```bash
bash review/sync_feed_before_review.sh
```

作用：
1. `git pull` 拉取仓库最新（拿到浏览器 / 手机端投喂的新素材与推演请求）
   - 工作区有未提交改动时会跳过 pull（正常，推演结束统一提交时会 rebase）
2. 归档 `feed/inbox/` 新投喂（`feed_archive.py` → `feed/archive/YYYY-MM-DD/`，自动更新 `feed_index.json`）
   - 🔴 **归档后必跑脱敏守卫**：`python3 review/check_feed_desensitize.py`（红灯 → `--fix` 掩码 → **复扫全绿**才可入库/推送）
3. 读取 `commands/pending/` 的推演请求备注并归档到 `commands/done/`

> 🔴 **脱敏红线（2026-11-12 用户拍板 · 强化）**：**私域聊天（群聊 / 私聊 / 星球）归档中，一切可识别人物的信息一律脱敏**，
> 不止「发送者昵称」——还包括**被 @ 提及或正文提到的第三方人名/微信 ID**、**群昵称**、**手机号**、**个人邮箱**，
> 以及**本机绝对路径**（`/Users/<用户名>/…` 会泄漏账号名与目录结构，一律省略或改相对路径）。
> 统一泛称：`群友` / `群友A…Z` / `某大V` / `某经济学家` / `超级专家` / `对话方`；机构邮箱（`research@` / `service@`）可保留。
> 判别口径不变：**公开赛事/榜单中的选手昵称可原样保留**；来自私聊/群聊的一律脱敏。**存量发现即清理**（守卫可 `--fix`）。
> 守卫：`review/check_feed_desensitize.py`（6 类判定：署名 / 微信ID / 本机路径 / 手机号 / 个人邮箱 / @提及；`--fix` 掩码、`--limit N` 取样例）

> 说明：投喂以**本机 agent 处理为主**，浏览器投喂是突发补充；手机端推演命令一天 ≤5 次。
> 因此**不做常驻轮询**，只在推演时按需跑一次即可。

## 步骤 0.5 · 数据源健康（**2026-11-29 新增 · 防「静默变慢→超时」**）

```bash
python3 review/check_datasource_health.py     # 0=全绿 / 1=有硬错
```

> 🔴 **为什么要有这一步**：腾讯 fqkline 有**两个可互换域名**（`web.ifzq.gtimg.cn` / `proxy.finance.qq.com`），
> 二者会**互相反转**（2026-07 是 web 被 WAF 拦成 501，2026-11-29 反过来是 proxy 稳定 501）。
> 主源写错时**不会报错、不会空白**：每只股票多吃一次失败再兜底，全市场 800 只的抓取时间成倍拉长，
> → 22:00/22:15 档撞上 **90 分钟硬超时**（`Run timed out`）→ 复盘静默停更。
>
> 判据：C1 主源必须 200 且末日期 ≥ `market.json` 的 `date`；C2 备用域名允许 501 但必须**可达**（不能超时）。
> 红灯处置：把两个域名在 `fetch_pool.py` / `fetch_index_kline.py` / `gate_scan.py` / `review_fetch_price_pool.py`
> 里的**主备顺序对调**（4 个文件同名变量改一处即生效），改完重跑本探针确认 C1 转 200。

## 步骤 0.6 · 构建信息窗口（**2026-09-16 新增 · 窗口契约唯一权威**）

```bash
python3 review/build_window.py --session preopen   # 盘前（span = [T+1 … 今天]）
python3 review/build_window.py --session close     # 收盘（基准日 = 今天；行情未到位会自动回退）
python3 review/build_window.py --at "2026-09-21 08:50" --dry-run   # 模拟跨周末/长假剧本
```

用户口径（本轮拍板）：
- **次日推演 = 前一收盘日（T）的全部信息 + 当天盘前增量** → 投喂 / 新闻按 **`display_days`**（`[T] ∪ span`）累积；
- **跨周末 = 周五收盘 + 周六 + 周日 + 周一盘前** → `span = [T+1 … for_date]` 逐日历日、**连续无洞**；
- **span 用北京口径**：「美东 T 日收盘」归入北京 **T+1 到达日**。

三层结构：`carry`（承接层 = T 那份收盘复盘结论）∪ `base`（基准层 = T 收盘全套）∪ `delta`（增量层 = span 内全部产出）。

产物（**双写** root + `deploy/output/`，V3 线上读 deploy）：`window_latest.json` / `window_<for_date>.json` / `window_summary.md`。

> 🔴 `for_date` / `span` **一律由脚本产出，禁手写**；缺口（`missing`）非空时必须可见（页面「信息窗口」卡片），禁静默。

## 步骤 0.7 · mahoro 信息流（**2026-11-13 改造 · 正文入私有库 + digest 供推演**）

**红线分层（替代原「原文一律不入库」）**

| 层 | 内容 | 落点 | 能否上 public |
|---|---|---|---|
| L0 | 聚合读数（篇数 / 字数 / 源分布 / 板块命中计数） | `analysis.html` 现有段落 | ✅ 可以 |
| L1 | 标题 / 机器标签 / 改写提要 | **仅本地 digest** | ❌ 不可（标题即可反查原文） |
| L2 | 正文 / 附件解析 / author / url | **仅本地 sqlite** | ❌ 绝对不可 |
| L3 | 冷备 | **private 仓（只收 slices gz + manifest）** | ❌ 私有仓，非 Pages |

**每日链路（顺序即依赖；ingest/digest 必须放在 recheck 之前）**
```bash
python3 feed/mahoro_ingest.py                    # 增量入库（默认最近 2 日；~30s）
python3 feed/build_mahoro_digest.py --session preopen           # ≤60KB → digest/latest_preopen.md
python3 feed/build_mahoro_digest.py --session close --compact    # ≤28KB → latest_close.md
python3 feed/mahoro_backup.py --push             # slices+manifest → private 仓
python3 review/check_mahoro_store.py --quick     # C2 预算 / C3 三方条数
```

**推演读取契约（硬约束）**
- 只读 `~/Library/Application Support/goldenstock/mahoro_store/digest/latest_{preopen|close}.md`；
- **禁整篇读 `feed_mahoro/` 原文、禁把 digest 复制进 `analysis.html` / `output/` / `deploy/`**（会变成公开）；
- 需细节 → `python3 feed/mahoro_query.py --id <iid> --bytes 2400`（单篇 ≤3KB 片段），**一次不超过 3 篇**；
- 全量正文**禁止**进推演上下文（实测 1,224 篇 = 1.14M token = 窗口 380%）。

**判据**：`check_mahoro_store.py --quick` exit 0；`--isolation` 四检 0 命中；`--isolation --selftest` **必须报红**（防守卫恒真）。

## 步骤 1 · 抓数据

| 推演类型 | 抓什么 | 注意 |
|---|---|---|
| 盘前版（09:05） | 昨夜美股收盘（akshare `stock_us_daily`）+ 今早亚太开盘（新浪 znb 日韩 + fengle 韩存储双雄） | A股 9:30 前**禁跑全量** `fetch_daily_review_market.py`（会把 A股/商品/汇率刷成开盘前状态），只更新 `us_kline` + `asia` |
| 盘中版（22:00） | 美股盘中 1h（gtimg）+ ADP/NFP 预期 | 产物要标注「盘中 1h」+ 风险声明，不是收盘价 |
| 收盘复盘（15:00 后） | A股收盘 + 龙虎榜 + 板块资金流 | 可跑全量 |

写入 `data/daily_review/market.json`，**改完同步 deploy 副本**。

## 步骤 2 · 读素材

- 当日归档：`feed/archive/YYYY-MM-DD/F*.txt`（`F{YYYYMMDD}-{当日序号:03d}`）
- 前一日归档（仍在线参考）
- 用 `Read` 工具**实际读取**图片/PDF（模型具备视觉能力，禁止靠文件名推断）

## 步骤 3 · 改写 analysis.html 段落

需要更新的段落：

| 段 | 内容 | 关键点 |
|---|---|---|
| 0 | 结论先行速览卡 | 🚨 必须带 `data-preopen` 等属性（防 JS 覆盖） |
| 0.5 | 深度判读 + 四象限 | 需含 2×2 grid（自检第 3 项）。🔴 **象限数字必须现场读 `output/cross_analysis.json` 计算，禁沿用上一版**（2026-09-29 立）—— 该文件**每天重算，且云端 workflow 可能白天抢跑**，抄旧数字会造成「页面说的 ≠ 数据是的」。写完跑 `python3 review/check_narrative_consistency.py`（红灯可 `--fix` 机械修） |
| 1 | 昨日 A 股走势总结 | 每日滚动（指数 / 量能 / 资金流向 / 4~5 条结构特征） |
| 1.1 | 当日 TOP10 | 🚨 标题日期必须写「**最新交易日**」而非硬编码日期（数据由 JS 从 `top10_history.json` 动态加载；写死日期会每天显示过期） |
| 1.2 | 当日金钻（三重门控合并去重） | 🚨 **纯动态渲染**：HTML 只留容器 `<div id="drTblDiamond"></div>`，标题固定「1.2 · 当日金钻 · 三重门控合并去重（动态）」；数据全部由 `drLoadDiamond()` 从 `gate_data.json`（门控 + `chan` 缠论明细）JOIN `valuation_band` / `institutional_flow` / `golden_diamond_history` 渲染。**禁止在 HTML 内写死金钻数据，禁止回退为「三个门控分类」分表版式**（与 V3 独立版 1.2 段同构；改动日期 2026-09-10）。⚠️ 自包含 `<style>` **必须保留** `.dr-scroll{overflow-x:auto}` + `.dr-scroll td,.dr-scroll th{white-space:nowrap}`（该 style 注入晚于 index.html，缺失会导致 12 列表格被 `.dr-tbl td` 的 `white-space:normal` 覆盖而严重折行） |
| 1.3 | 引擎观测池 🆕 | **纯动态渲染（2026-09-23 新增）**：HTML 只留 `<div id="drObsMeta">` + `<div id="drTblObs">`，数据由 `drLoadObs()` 从 `output/obs_deduce_latest.json`（`derive_obs.py` 引擎日更）渲染 10 列（股票/板块/收盘/涨跌/MA5偏离/5日/量比/形态/趋势/开盘标签）。**agent 不手写本段**；三情景推演（机制路径+概率）仍归 7.2 段 agent 手写，两段分工不重叠。⚠️ `drLoadObs()` 必须置于 `/* ═══ NEWS-POOL-BEGIN ═══ */` 管理块**之外**（插进块内会让 `patch_news_pool --check` 报块不一致）|
| 3 | 隔夜美股双日表 | 🚨 **硬编码**，必须手动滚动到最新双日 |
| 4 | 重点宏观 | 🚨 **硬编码，必须每日滚动**（2026-09-11 补入清单）：① 中国段（最新国内数据，无新数据须显式标注）② 海外段（美债收益率 / 加息概率 / 油价 / 贵金属）③ **今日事件日历**（必须是**当天**日期，禁留前一日事件） |
| 5 | 重点科技 | 🚨 **硬编码，必须每日滚动**（2026-09-11 补入清单）：存储 / 半导体、光通信 / CPO、AI 应用 / 海外巨头、能源资源 **4 线**，每线数据须取**最近一个美股收盘日**，禁留前一日预判 |
| 5.5 | 产业链/景气度评估 | 🚨 **硬编码，必须每日滚动**（2026-09-11 补入清单）：存储 / 光通信 / 油运 / 金刚石 / 消费 **5 线**，每线须含「**今日观察要点**」（当日口径的观察/风控语，禁留前一日「9/xx 竞价看…」式预判） |
| 7.1 | K3 产业信号验证 | 主题 / 验证 / 内容 三列表。🔴 **每行「内容」格的最后一句结论句必须带 `class="k3c k3c-{go\|cond\|risk\|verify}"` 语义色**（2026-09-11 起）：手写裸文本后跑 `python3 build_k3_conclusions.py` 自动上色。详见「步骤 3.6」 |
| 7.2 | 重点观测股推演 | 🔴 **禁止手写，改由脚本生成**（2026-09-11 改造）：`python3 build_obs_section.py` → 分层 L1/L2 + 原生 `<details>` 纯 CSS 折叠卡。L1 全池关键位从 `obs_deduce_latest.json` **机械计算**（零人工估计、日期自动滚动）；L2 重点票三情景由 agent 写 `output/obs_scenarios.json`。**红线**：L1 触发线=纯客观表述（无动作词）；L2 动作列固定「推测专家操作」口径 + 段首红线声明。详见「步骤 3.5」 |
| 7.3 | 次日开盘指引 | 🚨 标题必须含「K3」+ 周几特征（防覆盖成「7 ·」） |
| 9 | 来源 | 更新素材份数 |

> 🔴 **国家队 ETF 引用口径（2026-11-02 立）**：0 段 / 7.4 段 / V3 提到国家队 ETF 资金时，统一写「国家队 ETF 主力净流入/流出 **N 亿** · 连续 **M 日**（数据源 `output/national_team_etf.json`）」；**不得只写「国家队护盘/撤出」这类无数字的定性**。若引「净流出」类，同时给趋势方向（trend_5d/10d，判据同 `fetch_realtime.py` 的 R5「国家队撤出」）。
>
> 🔴 **R5「国家队撤出」→ 7.3 段反向依据联动（2026-11-02 立）**：R5 是 `fetch_realtime.py` 机械算出的资金维风险信号（`national_team_etf.json` 最新日 `trend_5d < -50 亿` 时触发，实时盯盘 L5 风险雷达已自动显示）。**复盘页落点 = 7.3 段「K3 次日开盘指引」的「反向依据」**（与正向依据③「国家队托底」并排成对称项）：R5 触发时，7.3 段反向依据**必须**挂出「国家队 ETF 5 日累计净流出 N 亿（< -50 亿）→ 政策托底减弱 → 次日偏弱概率略升（弱信号·参考）」，数值与 L5 风险雷达同源；同时 1 段「复盘日走势总结」的国家队 ETF 资金流描述须**如实写净流出**（含 5 日/10 日趋势），不得只写净流入。由 `check_analysis_style.py [13/13]` 守卫兜底。

## 步骤 3.5 · 生成 7.2 段（脚本，非手写）

```bash
cd /Users/samt/golden_stock_observer
python3 build_obs_section.py --data-date 2026-09-10   # 🔴 建议显式指定数据日（见下）
python3 build_obs_section.py --dry-run                # 只出片段 output/obs_section.html，不改页面
python3 build_obs_section.py --data-date <T> --panel-only  # 只产 V3 配对载荷 obs_panel.json（不动页面）
```

🔴 **本脚本同时产出 V3 第 6 段的配对载荷 `output/obs_panel.json`（+ deploy 副本）**（2026-09-11 方案 A）：
`{data_date, for_date, scen_data_date, obs_source, items, picks}` —— items 取自「本次运行**实际用的那份**观测池快照」（可能是 `--data-date` 指定的历史文件），picks 取自 `obs_scenarios.picks`，**由同一次运行配对**。
V3 只读这一个文件 → L1 与 L2 的数据日**必然一致**，不会再出现「卡片上是 9/11 的收盘价、情景里是 9/10 的价位」。
`obs_source` 字段记录实际用的快照路径，可溯源。产出后必须让 V3 重新生成（步骤 3.7）。

🔴 **数据日锚定（2026-09-11 补 · 实测踩到）**：脚本默认读 `output/obs_deduce_latest.json`，但该文件**永远是最新交易日**——而盘前推演页面用的是**上一交易日**数据。例：9/11 盘前页面口径为 9/10 收盘，但 16:40 的 `com.goldenstock.backtest` 调度已把 `obs_deduce_latest` 刷成 **9/11**，此时不带参数运行会让 L1 关键位与页面其他段落**数据日错位**。故：
- 盘前推演 → **必须** `--data-date <上一交易日>`（从 `data/daily_review_history/<T>/obs_deduce_auto_<T>.json` 读）
- 脚本会校验 `obs_scenarios.json` 的 `data_date` 与观测池 `date`：**不一致直接报错退出**（防用错数据日），可用 `--allow-mismatch` 强制但会导致 L1/L2 口径不一致
- 7.2 段标题内的「数据日 YYYY-MM-DD 收盘」由脚本按实际数据源自动写入，**不要手改**

**分层结构（用户 2026-09-11 拍板）**

| 层 | 覆盖 | 内容 | 产出方式 |
|---|---|---|---|
| **L2** | 重点 5–8 只 | 三情景（A/B/C）+ 概率 + 机制路径 + 推测专家操作 | agent 写 `output/obs_scenarios.json` |
| **L1** | 全池（当前 32 只） | 支撑 MA5/MA10、压力 high10、结构位 low10、MA5 偏离、5 日、量比 + 客观触发线 | **脚本机械计算**，零人工估计 |

**L2 选票四象限**（沿用现有样本，可调）：① A股持仓 ∩ 观测池 ② 强势核心（MA5 偏离最低的多头）③ 超买风险（MA5 偏离最大）④ 事件负向最明确 ⑤ 弱势代表（空头 + 跌幅最大）。

**关键实现约束**
- 交互 = 原生 `<details>` + 纯 CSS：`analysis.html` 经 `ana.innerHTML = t` 注入后 `<script>` **不执行**，但 `<style>` 会被 `drScopeInjectedStyles` 作用域化后生效 → 纯 CSS 是唯一零 JS 依赖的可行路径。
- 样式块以 `/* OBS-FOLD-CSS v1` 为标记**整块替换**（可安全迭代脚本）；`.obs-*` 类名全局作用域，改名前先 grep 主站是否已占用 `obs-` 前缀。
- 7.2 段边界锚点：`<!-- 7.2 重点观测股` → `<!-- 7.3 次日开盘指引`（= 7.2 的**下一段**）。
  🔴 **2026-09-11 修正**：段落顺序已重排为 **7.1 → 7.2 → 7.3 → 7.4**（原错排为 `7.2 → 7.4 → 7.3`，而 `END_ANCHOR` 迁就了错误顺序、把它固化）。
  **顺序与锚点必须同时改**，否则切片会吃掉错内容；守卫 `check_analysis_style.py [11/12]` 校验。
- ⚠️ **跳过此步 → 7.2 段回退为手写静态大表**（脚本产出不参与其他 rebuild 流程，必须显式调用）。

## 步骤 3.6 · 7.1 段结论句语义色（脚本上色，非手写）

```bash
cd /Users/samt/golden_stock_observer
python3 build_k3_conclusions.py            # 生成 + 替换 root 与 deploy 副本（幂等，可反复跑）
python3 build_k3_conclusions.py --dry-run  # 只报告分类结果，不写文件
```

**背景（2026-09-11 用户反馈）**：7.1 每行「内容」格最后一句是结论句，原先只用 `<b>` 加粗 → 不够醒目，且无法区分四种不同性质的结论。

**四类语义色（与第二列 `dr-up`/`dr-caution`/`dr-dn` 色系呼应）**

| 类名 | 语义 | 颜色 | 呼应第二列 | 典型句式 |
|---|---|---|---|---|
| `k3c-go` | 可执行·相对占优 | 红 | ✅ 真共振 | 「…可作为…」「…可低吸…」 |
| `k3c-cond` | 有条件·待确认 | 橙 | ⚠️ | 「但…」「…尚需…」「…未确认」 |
| `k3c-risk` | 风险·回避 | 绿 | ❌ 伪共振 | 「不追高/不补仓/不接刀」「…承压」「…不成立」 |
| `k3c-verify` | 待验证变量·方法论 | 蓝 | （跨行） | 「验证变量：…」「需以…验证」 |

**分类为关键词规则**（`RULES` 顺序敏感：verify → risk → go → cond 兜底），脚本会打印**每一行的判定依据**；有新语气未覆盖时打印 ⚠️「未匹配」清单，此时需人工在 `analysis.html` 里直接指定 class 后重跑。

**关键实现约束**
- 结论句定位 = 每行第 3 个 `<td>` 内**最后一个 `<b>…</b>`**（统计已验证 11/11 成立）。脚本保留 `<b>` 只加外层 `<span>` → 即使 CSS 失效也仍是加粗，不会退化。
- 样式块以 `/* K3C-CONCLUSION-CSS v1` 为标记**整块替换**（可安全迭代脚本）；`.k3c*` 为类选择器，**不受** `drScopeInjectedStyles` 裸标签改写影响。
- 图例 `.k3c-legend` 必须插在 `<table>` **之前**（放 `<table>` 内会被浏览器 foster-parent 移出）。
- 两主题自适应：底色 in default（浅色）`.13~.15` / `@media (prefers-color-scheme:dark)` `.16~.17`；字色与色条用 `var(--red/orange/green/blue)`（这 4 个变量在暗色分支未重定义，两主题同值）。
- `review/check_analysis_style.py` 已加 **[8/12] 守卫**：7.1 段每一数据行都带 `k3c-*` + CSS 块=1 + 图例=1，任一不满足即 ❌ 并提示跑本脚本。
- ⚠️ **跳过此步 → 7.1 段结论句退回「只有加粗」的旧观感**（用户明确反馈过的问题）。

## 步骤 3.7 · 生成 V3 第 6 段观测股（脚本，非手写）

```bash
cd /Users/samt/golden_stock_observer
python3 build_v3_obs_section.py           # 生成 + 写 review_v3/index.html + 同步其余三副本
python3 build_v3_obs_section.py --check   # 只校验漂移（不一致退 1），不写盘
python3 build_v3_obs_section.py --no-sync # 只改根 index，不同步副本
```

🔴 **本脚本是 V3 第 6 段那段 JS 的唯一权威来源** —— 手工编辑该段会被整块覆盖
（2026-09-11 实测踩到：先手工加日期标注、再跑脚本 → 被回退）。
要改展示逻辑 → 改脚本内的 `NEW_JS`，然后重跑本脚本。
`check_v3_style.py [8/9]` 内置了「生成链反查」（调用 `--check`），手工改过段内容会立刻红灯。

**数据源（2026-09-11 方案 A · 用户拍板）**
- **主源 = 步骤 3.5 产出的配对载荷 `../output/obs_panel.json`**（第 5 段映射分析 + 第 6 段观测股共 2 处引用）
  → L1 与 L2 的数据日**必然一致**，数据条右侧显示「配对载荷 ✓」。
- 回退 = 分别读 `obs_deduce_latest.json` + `obs_scenarios.json`（旧行为），页面会显式告警「回退源（未配对）」。
  🔴 出现回退 = 载荷没产出或没推送 → 先跑 `python3 build_obs_section.py --data-date <T> --panel-only`，再重跑本脚本。

**关键实现约束**
- 样式块用**显式起止标记** `/* OBS-FOLD-CSS v3-1 ·` … `/* /OBS-FOLD-CSS v3-1 */` 整块替换。
  🔴 **禁用 `find('}\n')` 这类模糊收尾锚点** —— 块尾之后是 `</style>` 再是 JS，会越过 `</style>` 一直吃到 JS 的大括号、删掉大段代码。
- 段标题 layer 文案用**正则整体替换**（`HDR_RE`），禁用整串硬编码 —— 同 `rebuild_html.py` 的 title 教训。
- 情景文本含 `<b>` 富文本 → 必须走 `obsRich()`（**先整体转义再放行白名单标签**），不得原样注入。
- 验收判据：`#v3Obs` 内 `details.obs-fold` 数 = **L2 只数 + 池内只数**（如 7 + 32 = 39）。
- ⚠️ **跳过此步 + 改了分析 → 线上 V3 仍是旧版**；本脚本不参与 `update_data.sh`，必须显式调用。

## 步骤 3.8 · 板块技术研判 7.1b 段（脚本，非手写 · 2026-09-17 新增）

```bash
cd /Users/samt/golden_stock_observer
python3 review/build_sector_tech.py              # 拉申万指数 K 线 → 分级 + 三维 → JSON + 注入 7.1b 段
python3 review/build_sector_tech.py --no-fetch   # 只用本地 K 线缓存（离线自检，含注入）
python3 review/build_sector_tech.py --no-html    # 只出 JSON，不注入页面
python3 review/build_sector_tech.py --dry-run    # 🔴 真·不落盘（既不写 JSON 也不注入）；只想「刷新数据不动页面」用 --no-html
python3 review/check_sector_tech.py              # 守卫（价格单调性 / 7.1b 段在位 / 副本 md5）
```

**做什么**：把「共振」从**布尔四象限**升级为**四档置信度**，并对 L4/L3 补**量价 / 压力位 / 支撑位**三维。

| 档位 | 判据（脚本为唯一权威） |
|---|---|
| **L4 核心共振** | 资金分位 ≥80 **且** 连续 ≥2 日净流入（或**反转首日**分位 ≥95）**且** 热度日均达标 **且** 未破 EMA20 |
| L3 强共振 | 资金分位 ≥60 且热度达标（或 L4 的资金条件），且未破 EMA20 |
| L2 弱共振 | 四象限为共振/暗线但未达门槛，或**技术面降档**（跌破 EMA20） |
| L1 观察 | 背离 / 双冷，或资金净流出 |

**趋势四态**（`trend`）：`趋势向上`（EMA 7/7 ≥5 且站上 EMA20）｜`上升回踩`（≥5 但破 EMA20）｜`下跌反弹`（<5 但站上 EMA20）｜`下跌破位`。
🔴 **技术面是「否决项」**：跌破 EMA20 即降档，不因资金分位高而豁免（技术破位优先于资金面论证）。

**数据源**：`ak.index_hist_sw(symbol=<申万一级代码>, period="day")` —— 申万一级指数日 K，31/31 可用，
分类与 `cross_analysis` / `sector_flow` **完全同源**。替代方案（东财 BK `push2his`）在部分网络环境不可达，不采用。

**产物**：`output/sector_tech.json`（双写 deploy）｜`output/sector_kline_cache.json`（31 板块 × 300 根，可再生产物，**不入库**）｜analysis.html 的 7.1b 段。

**关键实现约束**
- 7.1b 段插在 `<!-- 7.2 重点观测股` **之前** —— 该锚点是 `build_obs_section.py` 的 START_ANCHOR，
  其替换区间为 `[7.2, 7.3)`，故插在 7.2 之前**不在**区间内，两者互不覆盖。
- 一律用**显式起止标记**（`SECTOR-TECH-BEGIN/END`、`SECTOR-TECH-CSS v1`），禁宽正则定位（铁律 30）。
- 手写 7.1b 会在下次注入被覆盖 → 改展示形式请改 `render_section()` / `render_css()`。
- 段落顺序守卫已扩展：`check_analysis_style.py [11/12]` 期望序列 = **7.1 → 7.1b → 7.2 → 7.3 → 7.4**。
- 新增 `st-*` 类必须同时在 analysis.html 的 `<style>` 内有定义（`[9/12]` 未定义类守卫）。

### 🔴 K 线新鲜度时序（2026-09-30 立规 · 必读）

**上游不是「当日盘后即时发布」**：申万宏源官网指数日 K 由**上游按自身节奏**发布 —— 实测 **T+1**，且**节假日前后可积压数日**。
2026-09-30 实证：9/29 全天四次运行（08:32 / 10:00 / 18:05 / 22:31）与 9/30 08:55 的源末条**都停在 9/24**，
直到 9/30 **午间**才一次性补出 **9/28 + 9/29 两行**。⇒ `data_date`（= `cross_analysis.flow_date`，最近已收盘交易日）
与 `kline_last_date` **天然可能错位**，这**不是本链漏抓**。

🔴 **判据（唯一正确口径）**：判断「是否该重抓」要比较 **缓存末条 vs 源末条**，
**不是** 源末条 vs `data_date`（后者只能说明「上游滞后」，推不出「抓取无意义」）。
`build_sector_tech.py` 的预探跳过逻辑已按此修正：仅当 `源末条 < data_date` **且** `缓存末条 >= 源末条` 才跳过
（旧判据只看前者 ⇒ 缓存落后于源时仍跳过，把旧缓存**永久锁死**，属「有值但永远旧」家族）。

**滞后处置**：
1. 跑 `python review/check_sector_tech.py` —— 新增 **[10]** 项会在 `kline_last_date < data_date` 时**探源 1 次**（正常态零开销）：
   · 源已前进（**红灯**）→ **先** `python review/build_sector_tech.py` 刷新后复跑守卫（源已前进时它会逐只抓取）
   · 源亦未发布（黄字）→ 属**上游发布时序**，**不阻断发布**，但页面对应段落须显式披露
   · 探测失败（黄字）→ 须写明原因，**禁静默**
2. 段落披露必须给**源名 + 落后交易日数** —— 产物 `output/sector_tech.json` 的 `kline_lag` 字段
   （`trading_days` / `calendar_days` / `source` / `reason`），由 `market_calendar` 判交易日口径。
   🔴 **禁只写「当日 K 线尚未出」**（会让人以为「再等一会儿就有」，实际是上游 T+1 且可积压）。
3. 🔴 **K 线补齐会改变技术面结论**（9/28+9/29 两根阴线补齐后：电子 L3 → L2、房地产 → L4）⇒
   刷新后**必须同步正文**中引用档位/口径的位置，共三类表述必查：
   `L3 仅…`｜`kline_last_date = …`｜`技术面为 X 口径 / 技术面读数实为 …`，
   并重跑 `check_analysis_style.py` + `check_narrative_consistency.py`（+ `patch_dk_css --check`）。

> ⚠️ **跳过此步**：7.1b 段仍是上一数据日的技术研判（页面会显示旧数据日，不报错）。
> ⚠️ **K 线滞后 ≠ 故障**：`kline_last_date < data_date` 时页面会显式披露「源名 + 落后 N 个交易日」；
> 只有当**源已前进而缓存未跟上**时才是本链问题（由 `check_sector_tech [10]` 判红）。

## 步骤 4 · 更新 feed_review

`output/feed_review_latest.json`：
- `feeds`：当日全部素材（从 `feed_index.json` 取，带 digest）
- `ai_synthesis`：`conclusion_first` / `theme_resonance` / `holding_map` / `t1_radar` / `risks`
- 🚨 **数据契约**：`holding_map.theme_aligned/caution/us` 必须是**字符串数组**（前端 `chips()` 硬编码，dict 会显示 `[object Object]`）；`theme_resonance` 每项需 `weight` + `related_stocks`（否则显示 `[]`）

写三处：`output/` + `output/feed_review_YYYY-MM-DD.json` + `deploy/output/`

## 步骤 5 · 防坑检查（逐项确认）

**排版（design token 体系）**
- 语义色 class：`dk-main`（红）/ `dk-caution`（橙）/ `dk-risk`（红加粗）/ `dk-data`（蓝）/ `dk-neutral`（灰）/ `dk-dn`（绿·跌）
- 🆕 **7.1 段结论句语义色**（2026-09-11）：`k3c-go`（红·可执行）/ `k3c-cond`（橙·有条件）/ `k3c-risk`（绿·回避）/ `k3c-verify`（蓝·待验证）— 见「步骤 3.6」
- 🆕 **未定义类 = 静默无色**（2026-09-11 自检教训）：实测 `dk-dn`(13 处)、`dr-caution`(4 处)、`dr-wrap`(54 处) 在 HTML 中被使用但**全站无 CSS 定义** → 这些标记完全不起作用，用户看到的只是普通文字。**新增 class 时必须在 `analysis.html` 自包含 `<style>` 内同步补定义**，`[9/9]` 守卫会红灯提示。
- 字号统一 12.5px（占比需 >80%）
- 表格：`.dr-tbl td` 默认换行（三处 index CSS 已治本），长文本 td 加 `dr-wrap`

**防 JS 覆盖**
- 0 段：`data-preopen` 属性存在 → `drDeriveSections` 会跳过
- 7.3 段：标题含「K3」/ 周几 + 正文含「大势预判 / 主线策略 / 回避清单」→ 跳过改写
- 1.2 段：容器 `id="drTblDiamond"` 存在 + 标题含「三重门控合并去重」→ 内容由 `drLoadDiamond()` 渲染，HTML 内**不得**出现金钻股票行（防写死数据与分表版式回退）

**7.2 段（分层折叠卡 · 2026-09-11 改造）**
- 跑完 `build_obs_section.py` 后，自检行须显示 `折叠卡 = L1 全池 32 只 + L2 重点 N 只`（当前 39），数量不符会打 ✗
- `analysis.html` 内 `/* OBS-FOLD-CSS v1` 出现次数须 **= 1**（>1 = 样式块重复插入，说明标记查找失效）
- root 与 deploy 副本须逐字节一致（脚本已自动同步，异常时手动 `cp`）
- 红线：L2 动作列表头固定「推测专家操作」，段首红线声明（不构成对读者的建议）须在
- 场景数据滞后检查：`obs_scenarios.json` 的 `data_date` 须与 `obs_deduce_latest.json` 的 `date` 一致，脚本会在不一致时打 ⚠

**7.1 段（结论句语义色 · 2026-09-11 改造）**
- 跑完 `build_k3_conclusions.py` 后，自检行须显示 `数据行 = 已上色`（当前 11/11），不等会打 ⚠️ 未匹配清单
- `analysis.html` 内 `/* K3C-CONCLUSION-CSS v1` 出现次数须 **= 1**，`class="k3c-legend"` 须 **= 1**
- 自带 `[8/8]` 守卫已覆盖以上三项，直接跑 `python3 review/check_analysis_style.py` 即可

**注入样式作用域化（2026-09-10 治本）**
- `analysis.html` 自包含 `<style>` 里的 `body{padding:20px;max-width:980px}` / `:root{...}` / `h2,h3,h4` / `code` / `b,strong` 等**越界规则**，经 `renderDailyReview()` 的 `ana.innerHTML = t` 注入后会**全局生效** → 曾把整站限宽 980px（`.main` 的 1480px 沦为死代码）并覆盖主站配色变量与字体。
- 现状：`index.html` 的 `drScopeInjectedStyles(ana)` 在注入后自动把这些规则作用域化到 `#drAnalysis`（body/html 丢弃、`:root`→`#drAnalysis`、裸标签加前缀、`.dr-*` 类规则保留）。**analysis.html 无需修改**——其中的 `body{max-width:980px}` 是为 file:// 独立打开的限宽阅读体验而保留。
- 自检 `[7/11]` 守卫三份 index 是否保留该调用；重构 `renderDailyReview()` 时若丢失调用，整站会再次变窄。

**双写同步（防回退）**
```bash
cp data/daily_review/analysis.html deploy/data/daily_review/analysis.html
cp data/daily_review/market.json  deploy/data/daily_review/market.json
# index.html ×3：index.html / index_template.html / deploy/index.html
```
> 🔴 任何只改 `index.html` 不反向同步 `index_template.html` 的改动，都会被 `update_data.sh` 重建时覆盖回退。

**自检**
```bash
python3 review/check_analysis_style.py     # 老站排版：必须全过（[0] BOM + [9/12] 未定义类 + [10/12] 空转引用 + [11/12] 段落顺序/段号 + [12/12] 静态容器 loader）
python3 review/check_v3_style.py           # V3 独立版 10 项：四副本一致性 + 语义色 + 兜底 + [10/10] 富文本白名单 rich（必须全过）
python3 review/check_market_json.py        # 数据完整性：us_kline 不得有 null close + 「美股医疗 10 只」静默丢失守卫（必须 ✅）
python3 review/check_macro_freshness.py    # 🆕 宏观日志时效（2026-09-18 增）：日历轨（百度经济日历）须含「CPI 同比」「非农」+ 各指标龄期合规（月频 ≤40 天 / 周频 ≤14 天）+ 新闻轨 ≤7 天 + stale 自洽 + 根↔deploy 双写一致（必须 ✅）
python3 review/check_index_render.py       # 老站 index 渲染守卫（2026-09-18 增 · 2026-09-22 扩至 9 项）：td 禁挂 .dr-tag + 防御 CSS + 富文本白名单 rich 在位 + 🔴 注入器 JS_BLOCK ≡ 线上 JS + 三处 md5 一致 + 交叉验证表列宽 + 🆕 **[7] rich() 行为级测试（Node 真跑 17 向量 × 老站/V3）** + 🆕 **[8] .dk-* 语义色 7 类齐备且取值同源 + [8b] 无未加 :not 守卫的容器 color 规则** + 🆕 **[9] agent 字段不得走裸 esc()**（必须 ✅）
python3 review/check_review_dates.py       # 归档命名：文件名=复盘日 & for_date=下一交易日（必须 ✅）
python3 review/check_sector_tech.py        # 板块技术研判（2026-09-17 增）：价格单调性 support<现价<resistance + L4/L3 必带具体价位 + 档位/趋势字面值 ⊆ 权威集合 + 7.1b 段与 CSS 在位（各 1 次）+ 根/deploy md5（必须 ✅）
python3 review/build_us_medical.py --check # 3 段末尾「美股医疗/CXO 映射」块在位（🔴 3 段重写后必跑）
python3 review/patch_news_pool.py --check  # 新闻池块 5 副本一致
python3 review/patch_v3_richtext.py --check # V3 rich 白名单块 4 副本一致
python3 review/patch_dk_css.py --check     # 🆕 dk-* 语义色：老站 3 块承载 / V3 4 独立承载，7 条规则逐字同源（2026-09-22 增）
python3 review/check_touzid_panel.py       # 🆕 主页三块面板（市场温度计 / 全市场估值趋势 / CBOE VIX）（2026-09-23 增）：
                                           #   [1] 块解析**行为级**（--thermo-only --vix-only 必须两块都跑）
                                           #   [2] 温度计新鲜度 + history/snapshot 与顶层 date 自洽 + 升序
                                           #   [3] VIX 锚自洽 + 与 CBOE 官方报价精确交叉校验（官方不可达时退回 us_kline 容差判据）
                                           #   [4] root ↔ deploy 双写一致
python3 review/selftest_index_render.py    # 🆕 上面那道守卫的**反向自检**（11 场景必须全红后还原转绿）。改守卫后必跑 —— 只验「正向通过」发现不了守卫早已失效
python3 review/selftest_touzid_panel.py    # 🆕 touzid 面板守卫的反向自检（6 场景：块解析退回 elif / 温度计滞后与不自洽 / VIX 兜底失效与锚错 / deploy 漂移）
python3 review/check_narrative_consistency.py  # 🆕 **叙述 ↔ 数据一致性**（2026-09-29 增 · 第十四道）：
                                           #   [1] 四象限「共振 A / 背离 B / 暗线 C / 双冷 D」的**全式 + 斜杠简写**两种写法，
                                           #       其中判为「当前值」者必须逐项 == output/cross_analysis.json 实际分布；
                                           #       「前版 / 由 …」类历史引用自动豁免；多处当前值不容许不同源；无法分类者按失败处理
                                           #   [2] 归因句（迁移主因）位置提示（语义层由 agent 复核，脚本不代改）
                                           #   [3] 同时校验 analysis.html 的 BOM 与 root↔deploy 一致
                                           #   `--fix` 可**一条命令**机械修数字（全式 + 简写，历史引用不动，双站同步写入）
                                           #   🆕 反向自检 = `review/selftest_narrative_consistency.py`（10 场景，**沙箱式**不动正式文件）
```

> 🔴 **门禁清单以本节为准（当前 = 十四道）**。任一道红灯 → 先修再谈推送，**不带伤推送**。
> `check_sector_tech.py` 反向测试 10 场景（5 类产物 + 5 类页面呈现）全部按预期拦截；
> `check_macro_freshness.py` / `build_us_medical.py --check` / `check_index_render.py` 亦均通过反向测试；
> 🆕 `check_index_render.py` 的 [7]/[8]/[8b]/[9] 反向自检已固化为 `review/selftest_index_render.py`（11/11）。
> 🆕 `check_touzid_panel.py` 的反向自检 = `review/selftest_touzid_panel.py`（6/6，含归因正确性）。
> 🆕 `check_narrative_consistency.py` 的反向自检 = `review/selftest_narrative_consistency.py`（10/10；
>   **与另两个 selftest 不同，它在 `/tmp` 沙箱内构造副本、不触碰正式文件** → 可在任意时刻安全运行）。
>
> 🔴 **为什么加第十四道（2026-09-29 两次踩坑）**：四象限分布是**手写叙述**（非脚本生成），
> 而数据侧 `cross_analysis.json` **每天会被重算、且云端 workflow 也可能在白天抢跑**（本次 10:21 即被抢跑一轮）。
> 数据一变、页面不动 → **「页面说的」和「数据是的」不是一回事**，不报错、不空白。
> 一天内出现两次：① 资金列 9/24→9/28 推进（4/6/5/16 → 2/8/5/16）；② 云端新闻池扩容
> 306→584 条导致热度抬升（2/8/5/16 → 1/11/6/13）。⇒ 本道门禁把「页面 == 数据」从
> **靠 agent 记性**升级为**脚本强制**，并让修复也只剩一条命令。
>
> 🆕 **touzid 面板口径（2026-09-23 立）**：主页「市场温度计 + 全市场估值趋势」同读 `market_thermometer.json`，
> 「CBOE VIX 恐慌指数」读 `vix_panel.json`。🔴 **盘前缺口补跑那条 `--thermo-only --vix-only` 曾因
> `if VIX_ONLY / elif THERMO_ONLY` 链式判断而只跑 VIX、温度计被静默跳过**（云端链与盘前都中招）→
> 已改 `_resolve_blocks()` 独立生效，并用 `--list-blocks` 做**行为级**验证。
> 判据纪律：这类「有值但永远旧」的缺陷**只比对日期抓不住** → 守卫必须跑代码（参照 `rich()` 行为级测试）。

## 🆕 第十五道：夜间上线守卫（2026-11-26 增 · **非阻断 · 只报告**）

```bash
python3 review/check_night_push.py            # 判定「上一交易日」的收盘推演是否真的到了 origin/main
python3 review/check_night_push.py --date 2026-11-24   # 指定复盘日（补发核对 / 反向测试）
python3 review/check_night_push.py --json     # 机读（退出码 0 已上线 / 1 未上线 / 2 无法判定）

> 🔴 **退出码 2 的两个来源**：① 密钥/解密/解析失败；② **本地 git 被占用（08:40 档正在推）导致
> `origin/main` 影子可能滞后** —— 此时即使判出「不符」也**只报 2、不报 1**，避免在推演档写窗口内误报。
> 判据纪律：**宁可少报，不可误报**（误报会让用户对告警脱敏，比不报更糟）。
```

**为什么单独一道、且刻意不进 `run_gates.sh`**：它判的是**昨天**的结果。塞进发布链会出现
「昨天没推 → 阻断今天补发」的死循环（2026-11-26 就是这种局面：11-25 夜间两档空跑，早间在补发）。
它的正确位置是**晨间告警**（已并入 08:50「云端自动任务失败晨报」），不是发布闸门。

**判据（真跑代码，读 origin/main 的「解密后内容」）**
1. `output/v3_reasoning_latest.json.enc` → `data_date == 上一交易日` 且 `for_date == 其下一交易日`
2. `data/daily_review/analysis.html.enc` → 段内 `data-review-date` **唯一值 == 上一交易日**（且 ≥10 处）
3. 软提示：V3 `generated` 早于复盘日 15:00 → 疑似旧版被重加密顶上来

> 🔴 **为什么不能用「远端最近有没有提交这些文件」判**：云端 CI 凌晨会把产物**重新加密提交**
> （`--encrypt` 每次 nonce 都变）→ **无新数据也会产生提交**，按提交名 / 文件 mtime 判必然假绿。
> 这与铁律 22「生成日 ≠ 数据日」是同一家族，只有**解密后读字段**才判得准。
>
> 🔴 **为什么加这道（2026-11-25 事故）**：22:00 与 22:15 两档**触发了但空跑** ——
> `automations.run.finished` 有记录、无 error/warn、`/tmp/*.out` 止于 19:30、
> `find -newermt 20:00 ! -newermt 次日09:00` **零文件变动** → 本地零待推提交，远端只剩云端 CI。
> 既有两道自检都盖不住它：**21:40 健康自检跑在 22:15 之前**，**08:50 晨报原只看 GitHub Actions**。
>
> 🔴 **本机解释器坑（写脚本时踩到）**：本机 `python3` **没有 cryptography**，脚本需自动 re-exec 到
> `$PY`。判「是否已在替代解释器里」**不能用 realpath 比对** —— `envs/default/bin/python` 是
> **指向同一 3.13 二进制的 symlink**，realpath 相同 → 会误判「同一个解释器」而放弃重跑（静默失败）。
> 正确做法 = **env 标记防重入**（`DDB_PY_REEXEC`）。
> VIX 另有 CBOE 官方延时报价兜底（CSV 发布滞后约 1 日），**仅在美东 16:15 结算后**才把报价当收盘写入。
> 🆕 **温度计频率口径（2026-09-23 修）**：`market_thermometer.history` **分指标口径** —— PE/PB/国债 = **月频**（乐咕月序列 + 当月滚动点，~62 点），破净率 = **日频**（乐咕 REST 日序列，2005 起，已并入 ~1200 点）。
> 前端 `renderThermoChart` 按 `hist.filter(h => h[metric] != null)` 过滤，故日频行（仅带 date/below_net_ratio 两键）对其他指标不可见。
> 页面标题已显式标注「破净率日频，其余月频」；⚠️ **全A PE/PB 日频无免费源**（akshare 乐咕系列全为月序列），勿据标题误判全部日频。
>
> 🆕 **富文本契约（2026-09-22）**：`ai_synthesis` 等 **agent 手写字段必须走 `rich()`**（白名单：`<b|i|br>`、
> `<b|i|span class="dk-*">`，单双引号均可；实体解一层）。机器数据（日期/价格/代码/枚举）仍走 `esc()`。
> 白名单实现有**三处权威源**（改任一 → 必须同步其源并跑 `check_index_render [7]`）：
> ① 老站 = `inject_feed_review.py` 的 `JS_BLOCK`（改完**必须跑注入器**同步 3 份 index）；
> ② V3「AI 综合推演/结论」= `review/patch_v3_richtext.py` 的 `BLOCK`（「比对后替换」，跑一次同步 4 副本）；
> ③ 🆕 **V3 6 段「重点观测股推演」= `build_v3_obs_section.py` 内的 `obsRich()`**（独立渲染器，跑一次同步 4 副本）。
> 🔴 ②③ 是两套**并存**的渲染器 —— 只修其中一套 = 另一套照旧报障（2026-09-22 实测：先修 ①②，
> 用户随即报「V3 也出现」，根因正是漏掉的 ③）。
> `check_index_render [7]` 现对**三套实现**各跑同一组 17 个向量（含 4 个注入向量）。
> 新增 agent 字段渲染点时，若用 `esc()` → 该字段里的标签会以**字面文字**显示（页面不报错，只是难看）。
>> 🆕 **2026-09-18 · 老站 index 渲染两处修复（用户报障）**
> **① 字面 `<b>` 标签**：老站「AI 综合推演」各块显示字面 `<b>…</b>`。
> 根因 = `drLoadFeedReview`（由 `inject_feed_review.py` 注入）对 agent 手写的 `ai_synthesis`
> 内容统一走 `esc()`，而内容含 **102 处 `<b>`**（V3 已于当日早些时候修复，**老站这条路径漏修** ——
> 教训：修「富文本被转义」必须**同时覆盖老站 index 与 V3 两条渲染路径**）。
> 治本 = 在函数内注入 `rich()`（白名单放行 b/i/br/span.dk-*，其余含 `<script>` 仍转义，**无 XSS 面**），
> 13 处 agent 内容调用点 `esc → rich`；机器数据（日期/价格/代码/枚举/股票名）仍走 `esc()`。
> **② 表格列宽崩溃**：`<td class="dr-tag">` 撞上 analysis.html 注入的 `.dr-tag{display:inline-block}`
> → td **脱离表格布局**（实测：判定列被压到 40px、含义列 left 与判定列**重叠**、表头声明 735px 与实际 66px 脱节）。
> 治本 = ① 去掉 td 上的 `.dr-tag`（改内联色）② 加防御 `.dr-tbl td.dr-tag{display:table-cell;…}`
> ③ 列宽微调（判定 70→88px / 净流 96→108px）。
> **③ 🔴 过程中踩的大坑（已立守卫）**：`inject_feed_review.py` 的 JS 注入原是「已存在则跳过」，
> 我先把它改成「比对后替换」——结果**用注入器里的旧版 JS（14429 字符）覆盖了线上新版（24707 字符）**，
> 丢失类型防御 / 子块隔离 / drCrossSlot 分离等改进。
> **根因：注入器长期滞后于线上，而「跳过」逻辑意外保护了这些改进。**
> 治本 = 先用 index.html 的**现行 JS** 更新注入器 JS_BLOCK（消除滞后），再做改造；
> 并立守卫 `check_index_render.py [4/6]` **断言「注入器 JS_BLOCK ≡ 线上 JS 区间」**（反向测试通过）。
> **推论：凡把注入器从「跳过」改为「替换」前，必须先做一次一致性对账。**
>
> 🆕 **2026-09-18 · 宏观日志「信息过期不自更新」修复（用户报障）**
> **症状**：4 段「美国宏观（新闻源抽取）」长期显示 8/13 的「7月CPI」与 7/3 的「6月非农」。
> **根因**：新闻源 `stock_info_cjzc_em`（财经早餐）返回 **400 条历史**（时间回溯至 2025-01-23），
> 抽取侧**无时间窗** → 命中最早的条目 → 「有值但永远旧」的静默冻结；而 9/11 公布的 8 月 CPI（3.4%）、
> 9/4 公布的 8 月非农（16.2 万）全被漏掉。
> **治本**：`fetch_daily_macro.py` 重构为三轨 ——
> **轨A（主源）** = `news_economic_baidu` 百度经济日历，按**公布日**逐日拉取，得「事件/公布/预期/前值/重要性」；
> 窗口策略：先拉近 7 天，关键月频指标（CPI 同比 / 非农）**未全部命中**则自动回看至多 30 天（实测 15 天命中，耗时 15–20 秒）；
> **轨B（兜底）** = 新闻抽取，强制时间窗（7 天）+ 时间倒序 + **证据质量门**（句子须含数字且含指标关键词，杜绝「非农命中却给出无关证据」）；
> **轨C** = 每条带 `release_date`/`days_ago`/`is_fresh`，前端显示「M/D 公布 · N 天前」（>10 天橙色 / >30 天绿色），窗口内无命中则列入 `stale` 并显式标注「无更新」，**不拿旧闻充数**。
> **配套**：前端渲染由 `inject_daily_auto_blocks.py` 统一注入（三处 index），三处 `fetch` 均加 `?_=` + `Date.now()` **缓存穿透**（防浏览器/CDN 缓存旧 JSON —— 本次实测中本地预览确实读到了缓存）。
> **踩坑**：① `inject_daily_auto_blocks.py` 的 JS 注入原为「已存在则跳过」→ 改 JS 后**静默不生效**，已改为「比对后替换」；② 日历正则须用 `(?!.*核心)` 排除，否则「CPI 同比」会取到核心 CPI 值；③ 回看判据原为「任一关键指标命中即停」→ 导致 CPI 命中后漏掉非农，已改为 `all(...)`。

> 🔴 **2026-09-16 · 按日归档的日期口径（用户拍板：文件名按复盘日，指引日为下一交易日）**
> **规则**：归档件文件名日期 = **复盘日 = `data_date`**（该份复盘在复的那一天）；**`for_date`（指引日）= 复盘日的下一交易日**。
> **背景**：`feed_review_*.json` 与 `v3_reasoning_*.json` 是「按日归档」产物，页面只读各自的 `*_latest.json` →
>   命名漂移不影响功能，但历史检索与回测会**对不上号**。实测混用三种命名法（按 `data_date` / 按 `for_date` / 按生成日），
>   且 **`for_date` 全仓没有任何生成脚本产出**（一直靠 agent 手写）→ 必然漂移。
> **治本**：① `feed/daily_feed_review.py` 自产 `for_date`（`market_calendar.next_trading_day(d + 1天)`，跳过周末/节假日）；
>   ② 新增守卫 `review/check_review_dates.py`（校验文件名=复盘日 & `for_date`=下一交易日 & `latest` 对齐；
>   `--fix` 归一，重名冲突保留 `generated_at` 更晚者、另一份移入 `_backups/date_rename_*/`）；
>   ③ 两个技能（`daily-reasoning` / `v3-daily-review`）已写入该规则。
> ⚠️ **`next_trading_day(d)` 是「不早于 d」语义** → 取「下一交易日」必须 `next_trading_day(d + 1天)`，否则会返回它自己。
> ⚠️ 归一化脚本的重命名必须走**虚拟文件系统**（`occupied` 集合）而非 `os.path.exists` —— 否则 `--dry-run` 会因
>   「尚未真正移动」而误判冲突，清单与实际执行结果不一致（本轮即在 dry-run 中抓到一次「把正确命名件当失败方」的颠倒 bug）。

> 🔴 **2026-09-11（晚）· 7.x 段落顺序与段号复发 bug（用户报「7 段排在 7.4 后、7.3 未见」）**
> 两个都**有前科**，必须机器化守卫：
> ① **段落顺序错**：`analysis.html` 的 7.x 一直是 `7.1 → 7.2 → 7.4 → 7.3`（e545530 起 7 个版本全如此），
> 而 `build_obs_section.py` 的 `END_ANCHOR` 还写着 `"<!-- 7.4 操作预案"` —— **迁就了错误顺序**、把它固化。
> **已重排为 `7.1 → 7.2 → 7.3 → 7.4`**，`END_ANCHOR` 同步改为 `"<!-- 7.3 次日开盘指引"`（7.2 的下一段）。
> 🔴 **两者必须同时改**，否则切片边界会吃掉错内容。
> ② **段号被 JS 抹掉**：`drDeriveSections` 里 `h7.textContent = '7 · 次日开盘指引（…）'` 硬编码**裸段号**，
> 把 7.3 覆盖成「7 ·」。该行曾在 `229a20a` 修为 `'7.3 · '`，但 `0070ddd` 重构时**基于旧副本编辑 → 静默回退**
> （与铁律 9 注入器快照回退同源）。**治本 = 不再写死段号**，改为从原标题提取 7.x 前缀（兜底 7.3），抗内容变化与重构覆盖。
> > 修法要点：改这类「JS 覆盖标题」的代码时，**永远从原文提取段号**（`match(/^(7\.\d+)/)`），不要硬编码 —— 硬编码必被下次重构带走。
> ③ **新增守卫 `[11/11]`**：校验 ① 7.x 顺序（必须 7.1/7.2/7.3/7.4 各一段且升序）；② 5 个文件不得出现裸段号硬编码
> （`textContent = '7 · ` 形式）。已反向测试：顺序颠倒 → 红灯退出码 1；插回裸段号 → 红灯退出码 1。
> ⚠️ **`analysis.html` 由 agent 每日手写**：新写时 7.x 段必须按 `7.1 → 7.2 → 7.3 → 7.4` 排列，否则 `[11/11]` 红灯。

> 🔴 **2026-09-11 自检发现（已治本，留档防复发）**
> ① **`rebuild_html.py` title 版本号拼接 bug**：原实现 `html.replace('兜金观测 — 量化信号池 v', '…v' + today)`
> 用**不含版本号的旧串**做替换，模板里已有 `v2026-08-29` → 生成 `v2026-09-092026-08-29`（线上实测污染）。
> 已改为正则 `re.sub(r'(…信号池 v)[\d\-]*', …)` 整体吃掉旧版本号 + 命中数必须 =1 否则中止。
> **新增 title 后需检查版本号只有一处、格式为 `vYYYY-MM-DD`。**
> ② **`index_hide89.html` 双份漂移**：`review_v3/index_hide89.html` 与 `deploy/review_v3/index_hide89.html`
> 语义相同（均 = index.html 的同内容副本，不含隐藏 8/9 段逻辑），但本地 deploy 侧曾落后线上 1 个版本
> （86801 vs 88533 字节，停在 2026-09-08 的旧实现：`num()` 无兜底 → 全页卡「加载中…」；缠论列读 obs_deduce → 全空）。
> SOP 推送清单里仍列着它 → **一旦推送即把线上正确版回退成旧 bug 版**。
> 治本：V3 视为**四副本同内容结构**，`check_v3_style.py [1/9]` 强制四份逐字节一致；改动后必须 `cp` 到其余三份。

> 🔴 **2026-09-11 下午 · 空转容器清理（用户授权「空转容器可清理」）**
> 主题 = 静默失效第 2 类「**JS 引用无容器**」：页面不报错、不崩溃，只是功能永不生效。
> **清理清单（共 10 个容器 + 2 个函数）**：
> | 对象 | 位置 | 证据 | 处置 |
> |---|---|---|---|
> | `drTblA` / `drTblH` / `drTblUs` | `drFillTables()` 内 3 行 | 容器只在 `data/daily_review_history/` 历史归档，当前 analysis.html 已无 | 删 3 行；**保留 `drTblHK`**（容器仍在，函数整体保留） |
> | `drTblObs` | `drLoadObserveStocks()` | 函数首行 `if (!box) return` 即退出 → 整函数（含标题日期动态化）死代码 | 删函数 + 调用（`drNextBizDay` 另有 2 处使用，保留） |
> | `drCmdBtn` | `drCmdModalInit()` | 依赖的按钮不存在；其写入目标 `commands/pending/` 目录已废弃 | 删注释块 + 61 行函数 + 调用 |
> | `allGrid` | 全局 `renderAll()` | 无 `data-tab="all"` 按钮触发，且**无 null 守卫**（定时炸弹型） | **加守卫**，保留函数（「全部」tab 是否永久废弃交用户决定） |
> | `drTblAsia` / `drTblComm` / `drAsiaNote` | `analysis.html` 静态 HTML | 零 JS 引用 → 内含的「日韩数据加载中…」「商品利率数据加载中…」**永久残留** | 删容器（`drAsiaTable` 要找的含 KOSPI 的 `table.dr-tbl` 在 analysis.html 中本就不存在，该函数早已静默 return） |
> **未动（有引用方，非遗留）**：`drNewsPool`（`review/build_share_html.py` 引用）、`drBacktestBody`/`drMacroBody`/`drNewsBody` 等 6 个（`inject_daily_auto_blocks.py` 注入）、`drCmdModal`（JS 动态创建）。
> **防呆**：新增 `check_analysis_style.py [10/12]` 空转引用守卫 —— 孤儿 id 允许存在，但**每个引用点必须有空值守卫**，无守卫即红灯退出码 1（已反向测试）。
> ⚠️ **analysis.html 是 agent 每日手写的**：生成时**不要再写**上述已删除的占位容器（尤其 `<div id="drTblAsia">日韩数据加载中…</div>` 这类，写了就是永久残留）。

> 🔴 **2026-09-15 修正：上表把 `drNewsPool` 列为「未动（有引用方）」是误判**
> `review/build_share_html.py` 对它的引用是**清洗正则**（生成静态 PDF 版时把该区块替换为占位说明），
> **不是渲染方** —— 判「是否有主」必须看**是否有 loader 往容器里写内容**，不能只看字符串是否被引用。
> 实测后果：① 段 6 `#drNewsPool` 在 `daily_review_tab_snippet.js` 中零引用 → 恒显「新闻池自动加载中…」；
> ② 同族第二例 段 8 `#drSelfCheck` 零引用 → 恒显「自检扫描中…」，而段内说明却自述
> 「本表由 JS 自动扫描各 JSON 的 date 字段实时生成，不再手工维护」。
> **已修**：新增 `drLoadNewsPool()`（读 `output/daily_news_latest.json`，按自带 tags 分组 ——
> 宏观/科技/政策/产业/美股映射/持仓，每组默认 6 条、余量 `<details>` 折叠，未打标签的走「最新快讯」，
> 每条带来源 + 时间 + 原文链接）与 `drLoadSelfCheck()`（对齐 V3 8.5 段口径：16 个数据源 × 复盘日比对，
> 源日期 ≥ 复盘日即 ✅；`backtest_daily` T+1 豁免、`realtime` 盘中源豁免）。
> 两函数均挂入 `renderDailyReview()` 渲染链；**改 JS 必须同步两处快照**：
> `daily_review_tab_snippet.js`（权威源）与 `inject_daily_review_tab.py` 内置兜底，再跑 `inject_daily_review_tab.py` 重注入三处 index。

> **防呆（2026-09-15 增）**：`check_analysis_style.py [12/12]` 静态容器 loader 守卫 ——
> `analysis.html` 里的 `dr*` 静态容器必须 ① 有 `getElementById` 引用 ② 其所在函数在渲染链里被调用
> （函数名出现 ≥2 次 = 定义 + 调用）。与 `[10/12]` **互为反向**：`[10/12]` 防「JS 引用无容器」，
> `[12/12]` 防「容器无 JS 引用（空转恒显占位）」。已做三场景反向测试（无引用 / 有定义无调用 → FAIL；
> 定义 + 挂载 → PASS）。
> 🔴 **数据日纪律（同日同族第 6 例）**：`fetch_touzid_data.py` 的 `build_valuation_band()` 与
> `build_institutional_flow()` 原用 `datetime.date.today()`（生成日）作 `date` → 估值带停在 9/11
> 却始终自述最新。已改用 `_data_date_str()`（判据与 `fetch_sector_flow.py` / `fetch_national_team_etf.py` 一致：
> 交易日且已过 15:00 → 当日；否则 → 上一交易日）。

> 🔴 **全站语义色板（2026-09-11 统一 · 用户授权自行裁决）**
> `dk-risk` 由**红**改**绿**：其标注内容全是跌向/利空（低开偏弱、杀跌、补跌、杀估值、外盘收跌），
> 按 A 股「涨红跌绿」惯例应为绿；此前与 7.1 段 `k3c-risk`(绿)、第二列 `dr-dn`(绿) **同名不同色**，同一语义两种颜色。
> **统一后色板**（老站 `analysis.html` 与 V3 `review_v3/index.html` 一致）：
> 红 `--red` = 看多/主线/可执行（`dk-main`/`k3c-go`）｜ 橙 `--orange` = 观察/有条件（`dk-caution`/`k3c-cond`）
> ｜ 绿 `--green` = 利空/回避/风险/跌（`dk-risk`/`k3c-risk`/`dk-dn`/`dr-dn`）｜ 蓝 `--blue` = 数据/方法论（`dk-data`/`k3c-verify`）｜ 灰 `--text-muted` = 中性。

> 🔴 **2026-09-10 事故**：`us_kline.us_sox.latest.close = null` → V3 页 `renderUsDual`
> 直接 `.toLocaleString()` 抛 TypeError → `main()` reject → **全页永久卡「加载中…」**（老站不受影响）。
> 双治本：① V3 页新增 `num()` 空值兜底 + `main()` 逐段 try/catch 隔离（单段失败不再拖垮全页）；
> ② 新增 `review/check_market_json.py` 门禁，market.json 每次更新后必跑。
> 新增 `us_kline` 标的时必须同时给 `prev.close` 与 `latest.close`；
> 若只有 `latest.close` 与 `prev.chg_pct`，可用 `prev.close = latest.close / (1 + chg_pct/100)` 反推。

**浏览器实测**：本地 `http://127.0.0.1:8080/`（deploy 为根）→ 登录 → 每日复盘 → 检查：
- 0 段速览卡 / 7.3 标题未被覆盖
- 表格 0 溢出、`[object Object]` = 0、`undefined` = 0

**V3 页实测**：`http://127.0.0.1:8080/review_v3/` → 检查：
- **无任何「加载中…」残留**（全站渲染完成的唯一判据）
- 0 段「推演开盘」显示 agent 结论（非规则打分回退）
- 控制台无 `[V3] 段渲染失败` 报错
- 🆕 **结论卡按性质着色**（2026-09-11 改造）：`ai_synthesis.conclusion_first` 的每个 `【标题】正文` 块由 `renderConclusion()`
  按标题关键词分类 → 左侧色条 + 标题色 + 首句加粗（`rc-risk` **绿** / `rc-main` 红 / `rc-caution` 橙 / `rc-data` 蓝 / 无匹配则金）。
  > 🔴 2026-09-11 色板统一：`dk-risk` 由红改绿（= 利空/回避/风险），与老站 7.1 的 `k3c-risk`(绿) 一致；详见上方「全站语义色板」。
  分类规则在 `renderConclusion` 内的 `RC` 数组（顺序敏感：risk → caution → data → main 兜底）。
- 🆕 **6 段「重点观测股推演」为分层折叠卡**（2026-09-11 改造，展示方式对齐老站 7.2 段）：
  `#v3Obs` 下应有 **L2 · 重点票完整情景推演**（源 `obs_scenarios.json`，展开 = 入选理由 + 关键位条 + 四列情景表）
  与 **L1 · 全池关键位总览**（源 `obs_deduce_latest.json`，32 只网格）。
  验收判据：`#v3Obs` 内 `details.obs-fold` 数 = **L2 只数 + 池内只数**（如 7 + 32 = 39）；
  `.obs-list` 内 = L2 数、`.obs-grid` 内 = 池内只数；`table.obs-stbl` 数 = L2 数、每表 3 行；
  🔴 **两个段标题的数据日必须一致**（都来自配对载荷 `obs_panel.json`），数据条右侧显示「**配对载荷 ✓**」；
  若显示「回退源（未配对）」或出现橙色告警 → 说明 `obs_panel.json` 未产出/未推送，跑
  `python3 build_obs_section.py --data-date <上一交易日> --panel-only` 后重跑 `build_v3_obs_section.py`。
  同时**第 5 段「重点观测股的映射分析」也已改读配对载荷**：其标题与 chips 里的日期应是**实际数据日**（如 `09-10`），
  🔴 **不得出现硬编码的 `9-8`**（该串曾写死 3 天，数据滚到 9/10 后仍显示 9-8）。

**V3 副本与代码规则（2026-09-11 立）**
- V3 是**四副本同内容**结构：`review_v3/index.html` / `review_v3/index_hide89.html` /
  `deploy/review_v3/index.html` / `deploy/review_v3/index_hide89.html`。
  改任一份后**必须 `cp review_v3/index.html` 到其余三份**，否则 `[1/8]` 红灯（且推送旧副本 = 线上回退）。
- V3 固定暗色主题（无 `prefers-color-scheme` 分支），语义色变量与老站同名（`--red/--orange/--blue/--green`）。
- 文本归一化必须用 `asArr` / `asText`（白名单含 `event`）/ `asTxt` 三件套，渲染一律 `esc(asTxt(x))`；
  **禁用** `esc(asText(x) || x)`（对象会变 `[object Object]`）——`[4/8]` 守卫会红灯。
- 🔴 **6 段观测股的 JS 由 `build_v3_obs_section.py` 拥有**（唯一权威来源，2026-09-11 立）。
  手工编辑该段会被脚本整块覆盖（实测踩过：先手工加日期标注、再跑脚本 → 被回退）。
  要改展示逻辑 → 改脚本内的 `NEW_JS` 然后 `python3 build_v3_obs_section.py`。
  脚本幂等（CSS 用显式起止标记 `/* OBS-FOLD-CSS v3-1 ·` … `/* /OBS-FOLD-CSS v3-1 */` 整块替换，
  **禁用 `find('}\n')` 这类模糊收尾锚点** —— 会误抓后方 JS 的括号吃掉整段代码）。
  漂移自检：`python3 build_v3_obs_section.py --check`（不一致则退出码 1）；`[8/8]` 守卫已内置该反查。

## 步骤 5.9 · 传输层加固（git 网络重试 · 2026-09-29 实测立规）

🔴 **背景**：2026-09-29 22:50 实测本机到 GitHub 的 **SSH(22) 通道不稳定** ——
`git ls-remote git@github.com:XDTuang/…` 10 次里 **3 次** 报 `git@github.com: Permission denied (publickey).`；
证书本身没问题（`ssh -T` 可成功、连打时多数成功、`~/.ssh/config` 的 `IdentityFile` 正确）
→ **属通道抖动，不是配置错误**。同刻对照：**HTTPS(443) 通道 10/10 全通**；
**SSH over 443（`ssh.github.com:443`）0/5 不通**（该备选**勿用**）。
⇒ 单次 `fetch`/`push` 有可观概率失败 → **凡 git 远端操作一律带退避重试**：

1. `git fetch` / `git push` / `git ls-remote` 失败时（尤其报 `Permission denied (publickey)`、`Connection reset`、超时）
   → **退避 3 秒后重试，同一条命令内循环，至多 3 次**（🔴 禁并发、禁高频轰击）。
2. 3 次仍失败 → **改用 HTTPS 通道只读验证**：
   `git ls-remote https://github.com/XDTuang/golden-stock-observer.git main`
   · **能返回 sha** → 证明「网络通、SSH 认证抖动」→ **本档标注「推送未完成（SSH 抖动，已重试 3 次）」并停止**，
     不要反复重试、不要改 remote、**不要动凭据**；留给下一档（夜间 22:15 / 早间哨兵）或人工处理。
   · **也失败** → 按「数据源不可达」处理（记录并跳过，报告标 ⚠️ 并写明源名）。
3. 🔴 **禁**在链路内临时执行 `git remote set-url`、`git config credential.*`、改 `~/.ssh/*`
   —— 凭据与 remote 的变更**只由用户人工执行**。
4. 判定「推送是否成功」**不要只看退出码**：`push` 报错后仍可能已推成功 →
   以 `git ls-remote origin main` 的 sha 与本地 `git rev-parse HEAD` 比对为**唯一权威**（`review/verify_push.py --git` 亦据此）。

## 步骤 5.10 · 陈旧 index.lock 的处置（2026-09-30 实测立规 · 必做）

🔴 **症状**（2026-09-30 07:53 实测）：
· `git status` / `git add` 报 `warning: unable to unlink '.git/index.lock': Operation not permitted`
· 随后**所有写操作失败**：`fatal: Unable to create '.git/index.lock': File exists. Another git process seems to be running…`
⇒ **一个 0 字节的陈旧锁就能让本档 commit / push 全线失败** —— 当日若不清掉，08:30 数据档与 08:40 推演档都会被挡住、
**页面当天不更新**。这是「静默失效家族」第 N 例：**症状像「有别的 git 进程」，实则只是残留文件**。

**根因**：`git status` 会刷新索引（写 index）→ 创建 `.git/index.lock` → 该次 `unlink` 偶发 `EPERM`
（实测**非必现**；沙箱 / 文件监视 / 同步守护进程均可触发）→ 残留锁把后续写操作全部堵死。

**处置（每次 git 写操作前必须执行，且必须复验）**：
```
python3 -c "
import os,glob
for p in ['.git/index.lock','.git/rebase-merge']+glob.glob('.git/*.lock'):
    if os.path.exists(p):
        try: os.remove(p); print('cleared',p)
        except Exception as e: print('FAIL',p,type(e).__name__)
print('lock exists?', os.path.exists('.git/index.lock'))"
```
· 🔴 **清锁后必须复验**输出 `lock exists? False`，再执行 `git add` / `git commit` / `git rebase`。
· 🔴 **若 `os.remove` 也失败**（极罕见）→ 退回 `mv .git/index.lock /tmp/index.lock.$(date +%s)`（rename 只走父目录写权限，通常可行）；
  仍失败 → **停止本档并报用户**，**不要**用 `git checkout` / `reset --hard` 之类更重的动作去绕。
· 🔴 **`git add` 报 `File exists` 一律先按本节清锁**，不要怀疑真的「有另一个 git 进程在跑」（本机实测该提示全是陈旧锁）。
· 🔴 **另查工作区探针残留**：调试用 `.probe_*.txt` / `.gso_probe_*.txt` 等临时文件**必须 `rm -f`** ——
  否则会被 `git add -A` 带进提交（2026-09-30 实测残留 1 个，已清理）。

## 步骤 5.11 · 早间链路哨兵统一判据（2026-09-30 立 · 4 档共用）

哨兵 4 档（08:45 / 09:15 / 09:50 / 10:20）**统一调用**：
```
bash review/sentinel_check.sh
```
**首行 token 即判据结论**（该脚本是判据的**唯一实现**：只读、不改仓库；唯一副作用 = 清理自己 `git status` 可能留下的陈旧 `index.lock`）：

| token | 含义 | 哨兵动作 |
|---|---|---|
| `NONTRADE` | 周末（**法定节假日须 agent 自判**） | 一行「非交易日，跳过」后结束 |
| `RUNNING` | 早档位正在跑 / git 被占用 | 一行输出后退出，**不改文件、不碰 git** |
| `NOT_DONE` | 三处产物任一未晚于今日 08:15 | 按全流程补跑（含版本语义降级：≥09:50 须标「盘中版」） |
| 🆕 `DONE_UNPUSHED` | 产物已就绪但**未推送** | **只执行「发布」**（清锁 → add → commit -F → rebase → push → verify_push），**不重做推演** |
| `DONE_PUSHED` | 产物就绪且已推送 | 一行输出后结束 |

🔴 **为什么必须加 `DONE_UNPUSHED`**：原判据只看三处产物的 mtime —— 一旦出现「产物写完、推送失败」，
页面会**静默停在旧版**，而哨兵报「已完成」、无人知晓（2026-09-30 实测确认该缺口）。

🔴 **本脚本是判据的机器可读唯一来源**：后续改判据（加检查项 / 改阈值 / 改窗口）**只改脚本，不动 4 份 prompt 的逻辑**
（prompt 只负责按 token 分支）→ 从根本上消除「4 副本不同步」。

## 步骤 6 · 提交推送

> ✅ **2026-09-18 勘误（本节旧表述已作废）**：以**完整权限**（沙箱外）执行时，
> `git add` / `git commit` / `git rebase` / `git push` **全部可用且不留锁**；
> 旧结论「沙箱下会被阻塞、需交用户终端执行」**仅在沙箱内成立**。
> ⇒ 🔴 **自动化档一律自行完成发布**，不要因本节旧表述而放弃 `push`。
> 🔴 若遇 `index.lock`：按 **步骤 5.10** 清锁并复验（`lock exists? False` 后再写），**不要**误判为「有别的 git 进程在跑」。

```zsh
cd /Users/samt/golden_stock_observer && rm -f .git/index.lock && git add -A data/ feed/ review/ commands/ index.html index_template.html && git add -f deploy/data/daily_review/analysis.html deploy/data/daily_review/market.json deploy/output/feed_review_latest.json deploy/output/feed_review_YYYY-MM-DD.json deploy/index.html && git commit -m "..." && git pull --rebase origin main && git push origin main
```

> V3 相关改动（**四副本同内容**：`review_v3/index.html` + `review_v3/index_hide89.html` + `deploy/review_v3/` 同名两份）
> 若不在 `review/` 下，需显式逐个点名（新增文件每个都要带 `-f`）：
> `git add review_v3/index.html review_v3/index_hide89.html && git add -f deploy/review_v3/index.html deploy/review_v3/index_hide89.html`
> ⚠️ 2026-09-11 教训：**漏掉 `deploy/review_v3/index_hide89.html` 会留下旧版**，下次推送即回退线上正确版。
> 推送前先跑 `python3 review/check_v3_style.py`（`[1/9]` 四副本一致性必须通过）。
>
> 🔴 **V3 线上读 `deploy/output/`**（Pages 从 `deploy/` 发布）：6 段依赖
> `deploy/output/obs_deduce_latest.json`（L1）与 **`deploy/output/obs_scenarios.json`（L2，2026-09-11 起）**。
> `deploy/output/obs_scenarios.json` 此前**从未入库** → 线上 V3 只能出 L1（已降级不报错）。
> 推送时两者都要点名（`output/` 被 ignore 但已跟踪，`-f` 显式加）：
> `git add -f output/obs_deduce_latest.json output/obs_scenarios.json output/obs_panel.json \`
> `  deploy/output/obs_deduce_latest.json deploy/output/obs_scenarios.json deploy/output/obs_panel.json`
> （`obs_panel.json` = 配对载荷，第 5/6 段的主源；**三个 json 缺任一都会让线上 V3 回退或降级**）

> 🔴 **`output/` 绝不能放进 `git add -A`**（2026-09-03/09-04 连续两次踩坑）：
> `output/` 在 `.gitignore` 里，显式 `git add -A output/` 会打印
> "The following paths are ignored by one of your .gitignore files: output" 并**以非 0 退出**，
> 导致 `&&` 链中断、commit 根本没执行（表现：看似跑过命令但线上没更新）。
> 正确做法：`-A` 只带未被忽略的目录（data/ feed/ review/ commands/），
> `output` 与 `deploy` 下的文件**逐个点名 + `-f`**（它们虽被 ignore 但已跟踪，点名即可加）。
>
> `deploy/` 与 `output/` 都被 `.gitignore` 忽略，`git add` 必须加 `-f`。

推送后校验：
```bash
python3 review/verify_push.py --git    # git 协议，无 rate limit
```

## 关键原则

- 推演产物是「分析」不是「执行」——**必须用户手动授权才推送上线**
- 09:05 与 22:00 框架相同，抓取数据不同
- 19:00–21:30 推演窗口已作废（捕获不到美股盘中数据）
- 22:00 版美股是盘中数据，须标注「盘中 1h」+ 风险声明

### 工程防线（2026-09-16 新增，血泪）

- **同一文件禁止并行多处 Edit**：两次 Edit 同时基于同一快照 → **后写覆盖前写，且两次都返回 success**
  （本轮 `build_news_section.py` 的 `days = …` 被静默吞掉，直到跑崩才暴露）。
  改法：串行 Edit，或直接写一次性脚本整体改。
- **禁止用 `.*?\n\}\n` 之类的宽正则定位代码块**：新代码内部一旦出现 `\n}\n`（如新增的
  `drMoreNews` 函数）就会**提前截断**，替换只覆盖前半段且不再幂等。
  改法：**显式块标记** `/* ═══ NEWS-POOL-BEGIN ═══ */ … /* ═══ NEWS-POOL-END ═══ */` +
  幂等补丁脚本。范本：`review/patch_news_pool.py`（源 `review/news_pool_block.js`，覆盖 5 处副本），
  校验 `python3 review/patch_news_pool.py --check`。
- **`output/` 下的产物改了必须 `cp` 到 `deploy/output/`**（V3 线上以 deploy 为根）；本轮新增产物
  `daily_news_window.json` / `window_latest.json` / `window_<for_date>.json` 尤须同步。
