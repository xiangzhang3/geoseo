# 自有 SEO / GEO 模型与框架 v1（草案）

起草时间：2026-12-22（UTC+8）。适用对象：我们正在开发的各个产品站点，当前三个：HashSpring（www.hashspring.com，加密资讯）、TapeSift（tapesift.com，跨市场行情与新闻观察工具）、Tradingzz（tradingzz.com，AI 策略交易平台）。

依据材料：
- 市场 skills 调研与三站基线报告：/workspace/seogeo-reports/baseline-2026-12-22.md
- 候选 skills 本地克隆：/workspace/seogeo-skills-research/（只借鉴检查思路，没有复制文件；tigerless-labs/seo-ops 无许可证，同样只借鉴思路）
- 本框架配套：检查清单 checklist-v1.md，只读检查脚本 seogeo_check.py，三站试跑结果 trial-*.md / trial-*.json

版本说明：v1 是草案，等 Johnason 看过后定稿；之后按实际执行结果迭代（v1.1、v2…）。

---

## 0. 一页看懂

- **核心目标**：尽快把各产品的信息提交出去，让 Google、Bing、百度、IndexNow 覆盖的引擎，以及 ChatGPT、Perplexity 等 AI 搜索收录并引用。
- **基本原则：先能被抓到，再提交，再优化内容，最后看数据迭代。** 页面本身有故障时去提交，只会让搜索引擎看到故障页。
- **六层模型**：L1 收录基础 → L2 提交与推送 → L3 内容与结构 → L4 GEO / AI 引用 → L5 监测与迭代；L6 多站点关系横跨各层。
- **三站推进顺序**：先修 HashSpring（数据源不稳定、analysis 软故障页、llms.txt 500、公开仓库泄露密钥），再做 TapeSift（内页服务端正文少），再做 Tradingzz（robots 未声明 sitemap、sitemap 无 lastmod、/share 与 /strategies 重复），然后三站统一做提交，最后做轻度绑定和 GEO 内容。
- **需要人工确认的动作**：任何对外提交（GSC、Bing、IndexNow、百度）、任何仓库改动和上线、任何密钥轮换。

---

## 1. 目标与指标

### 1.1 目标

1. **被收录**：每个应收录的页面都能被搜索引擎发现、抓取并编入索引。
2. **被看见**：在搜索结果中获得展示和点击。
3. **被 AI 引用**：在 ChatGPT 搜索、Perplexity、Copilot、Google AI 概览，以及中文 AI 产品（如豆包、DeepSeek、Kimi）的回答中被引用或提及。
4. **可复制**：每个新产品都能按同一套流程从零做到被收录，不需要每次重新摸索。

### 1.2 指标

| 层级 | 指标 | 数据来源 | 说明 |
|---|---|---|---|
| 收录 | sitemap 中 URL 数、GSC「已编入索引」状态（抽查 URL 检查） | sitemap 抓取、GSC URL 检查（只读） | GSC sitemap 列表里的 indexed 字段已不可靠，以 URL 检查为准 |
| 收录 | 关键页面最后抓取时间 | GSC URL 检查 | 长时间未被重新抓取说明发现或质量有问题 |
| 展示 | 展示次数、平均排名、查询词 | GSC 搜索效果（只读） | 按站点、按页面类型看 |
| 点击 | 点击次数、点击率 | GSC 搜索效果 | 标题和描述优化的主要观察指标 |
| 流量 | 自然搜索访问、来自 AI 产品的引荐访问 | GA（如已接入） | AI 引荐可按来源域名识别，如 chatgpt.com、perplexity.ai |
| AI 引用 | 固定问题集下品牌或页面被引用的次数 | 人工或半自动抽样提问，记录截图与日期 | 结果有波动，按周比较趋势，不看单次 |
| 技术健康 | 只读检查脚本的 FAIL/WARN 数 | seogeo_check.py | 每日简报的回归对比项 |
| 提交 | 每次提交的时间、渠道、URL 数、返回结果 | 提交记录表（见 4.2） | 只记录经过确认后实际执行的提交 |

三站基线（来自 2026-12-22 基线报告，GSC 只读）：
- HashSpring：近 90 天（2026-09-23 至 12-21）0 点击、26 次展示；过去一年 22 点击、2,381 次展示；sitemap 在 GSC 最后读取于 2026-05-05。
- TapeSift：sitemap 于 2026-12-21 22:47 提交，71 个 URL；过去一年几乎没有展示。
- Tradingzz：sitemap 于 2026-12-21 10:13 提交，132 个 URL；2026-12-07 至 12-20 共 86 次展示、0 点击。

---

## 2. 分层模型

### L1 收录基础（能不能被抓到、看到的是不是正确内容）

| 检查项 | 通过标准 | 脚本编号 |
|---|---|---|
| 首页与关键页状态码 | 200 | F01、F12 |
| 主机规范化 | http/https、www/裸域在 ≤1 次换主机跳转后到规范主机 | F02 |
| robots.txt | 可访问，不封首页和应收录页面 | F03、F13 |
| 可索引 | 应收录页面没有 noindex（meta 或 X-Robots-Tag） | F04、F14 |
| canonical | 存在、自引用、在规范主机 | F05、F15 |
| 服务端正文 | 原始 HTML 中有正文，不依赖 JS 才能看到内容 | F06、F16 |
| 404 处理 | 不存在的地址返回 404/410 | F07 |
| 软故障页 | 故障或「加载中」页面不能以 200 + index 返回，应返回 503 或 noindex | F17 |
| sitemap | 可访问，覆盖所有应收录内容类型，URL 在规范主机，同一文件内不重复 | F08、F10、F11、F18 |
| lastmod | 有且真实反映更新时间 | F09 |

### L2 提交与推送（让搜索引擎尽快知道）

| 渠道 | 覆盖 | 做法 | 注意 |
|---|---|---|---|
| Google Search Console | Google（也是 Google AI 概览的来源） | 验证资源，提交 sitemap，对重点 URL 用「请求编入索引」 | Google 不支持 IndexNow；2023 年起 sitemap ping 接口已停用，不要再用 google.com/ping |
| Bing Webmaster Tools | Bing、Copilot、ChatGPT 搜索的重要来源之一 | 验证站点（可从 GSC 导入），提交 sitemap | 可查看 Bing 的 AI 表现报告（如后台提供） |
| IndexNow | Bing、Yandex、Naver、Seznam 等 | 在站点根目录放 key 文件，内容更新后推送变更 URL | 需要 key 文件可访问；Google 不参与 |
| 百度搜索资源平台 | 百度 | 验证站点，用普通收录的 API 推送、sitemap 或手动提交 | 面向中文用户的站点优先；需要百度账号 |
| RSS/Atom | 订阅者、部分聚合器 | 保持 feed 有内容、可访问 | 辅助发现渠道 |

原则：
- **提交前先过 L1。** 提交的 URL 必须返回 200、可索引、canonical 自引用、有服务端正文。
- 提交是对外动作，每次都要先确认（见第 7 节）。
- 记录每次提交：时间、站点、渠道、URL 数、返回码。

### L3 内容与结构

- 标题唯一、准确描述页面；有 meta description（C01、C02）。
- 每页一个 H1，层级清楚（C03）。
- 内链：重要页面能从首页或列表页通过链接到达；相关内容之间互链（C04）。
- 结构化数据：JSON-LD 可解析，类型与页面相符（资讯用 NewsArticle，列表用 ItemList/CollectionPage，面包屑用 BreadcrumbList）（C07）。
- 多语言：每种语言有独立 URL；hreflang 互相指向且语言与路径一致；有 x-default（C05、C06）。
- 重复页面：同一内容的多个 URL（如分享页与正式页）只保留一个可索引版本，其余用 canonical 指向正式页或 noindex。

### L4 GEO / AI 引用

- **AI 搜索爬虫可访问**：robots.txt 放行 OAI-SearchBot、ChatGPT-User、PerplexityBot、Claude-SearchBot 等；CDN/WAF 不拦截（G01、G03）。AI 训练型爬虫（GPTBot、ClaudeBot、Google-Extended、Bytespider 等）是否放行是单独的策略选择（G02）。
- **llms.txt**：可选的站点说明文件，便于 AI 了解站点结构和口径；要可访问、内容准确（G05）。
- **可引用的内容结构**（G06，人工判断）：
  - 页面开头用一两句说明「这是什么、给谁用、数据截至何时」；
  - 用问答式小标题；
  - 关键数据用表格，并标注时间和来源；
  - 写清方法论、局限和风险提示（金融类尤其重要）。
- **品牌实体**：每站有 Organization，写 sameAs 指向各自官方账号；品牌名、描述在站点、llms.txt、社交账号间保持一致（G04）。
- **外部提及**：官方账号、社区、媒体报道中对品牌的一致描述，有助于 AI 识别实体。

### L5 监测与迭代

- **每日简报**（已设置：工作日 9:00 左右，北京时间）：
  1. 跑只读检查脚本，和前一天结果对比，列出新增或消失的 FAIL/WARN；
  2. 读取 GSC 只读数据：收录抽查、展示、点击；
  3. 列出当天建议推进的 1 到 3 件事，并标明是否需要确认。
- **回归检查**：每次上线后跑一次脚本，确认没有引入新问题（如新页面 noindex、sitemap 变空）。
- **稳定性**：对数据驱动的页面（资讯列表、行情、策略快照）在一天内多次抽查，避免爬虫在故障时段看到空页面。
- **周度**：比较一周的展示、点击趋势；按固定问题集抽查 AI 引用情况。

### L6 多站点关系（轻度绑定原则）

**建议：轻度绑定，不做强绑定。**

可以做：
- 保留现有页脚互链，保持 follow；链接直接指向对方的规范地址，不经过跳转。
- 在相关内容处加少量上下文链接（例如资讯中的交易策略话题链到 Tradingzz 对应策略页）。
- 各站补全自己的 Organization 与 sameAs。
- 只有在确认三站同一运营主体、且品牌口径允许时，才在 Organization 中声明 parentOrganization 或 affiliation。Tradingzz 的 llms.txt 写明「independent brand」，需要先确认口径。

不要做：
- 跨域 canonical；
- 批量互发软文、隐藏链接、站群式导流；
- 三站之间互相复制内容。

---

## 3. 优先级规则

| 级别 | 定义 | 例子 | 处理时限建议 |
|---|---|---|---|
| **P0** | 阻止收录、让搜索引擎看到错误内容，或安全问题 | 首页非 200、noindex、robots 封禁、服务端无正文、软故障页返回 200、AI 搜索爬虫被拦截、跨域 canonical、密钥泄露 | 当天处理 |
| **P1** | 影响收录效率、提交或 AI 理解 | sitemap 缺内容、robots 未声明 sitemap、canonical 不自引用、llms.txt 报错、缺 Organization、跳转链过长 | 本周处理 |
| **P2** | 优化项 | lastmod、H1 层级、OG 标签、llms.txt 内容完善、互链小修 | 排期处理 |

同一级别内，先处理影响页面多的问题，再处理单页问题；先处理流量或重要性高的站点。

---

## 4. 标准操作流程：一个产品从零到被收录

### 阶段 0：登记（新产品接入时）
- [ ] 记录产品名、正式域名、规范主机（www 或裸域）、仓库、部署平台、语言版本、主要内容类型。
- [ ] 确认 GSC、Bing Webmaster、百度资源平台是否已验证。
- [ ] 跑一次 seogeo_check.py，保存为该产品的基线。

### 阶段 1：收录基础（L1）
- [ ] 首页和关键页返回 200；主机统一。
- [ ] robots.txt 正确，声明 sitemap。
- [ ] 应收录页面没有 noindex；canonical 自引用。
- [ ] 服务端 HTML 有正文和内链。
- [ ] 故障时返回正确状态码，不返回 200 的故障页。
- [ ] sitemap 覆盖全部应收录内容类型，带真实 lastmod。
- [ ] 脚本中 L1 没有 P0 级 FAIL。

### 阶段 2：提交与推送（L2）
- [ ] 准备提交清单：渠道、URL 或 sitemap、预期影响。
- [ ] **提交 Johnason 确认。**
- [ ] 确认后执行：GSC 提交 sitemap；Bing Webmaster 提交 sitemap；配置并推送 IndexNow；按需做百度提交。
- [ ] 记录提交结果。

### 阶段 3：内容与结构（L3）
- [ ] 标题、描述、H1、内链。
- [ ] 结构化数据。
- [ ] 多语言 hreflang。
- [ ] 处理重复页面。

### 阶段 4：GEO / AI 引用（L4）
- [ ] AI 搜索爬虫放行。
- [ ] llms.txt 可访问、内容准确。
- [ ] 核心页面改成可引用结构。
- [ ] Organization 与 sameAs。
- [ ] 建立固定 AI 问题集，记录基线。

### 阶段 5：监测与迭代（L5）
- [ ] 纳入每日简报。
- [ ] 上线后回归检查。
- [ ] 每周复盘指标，更新问题清单和优先级。
- [ ] 把有效做法写回本框架。

---

## 5. 三站当前问题映射与推进顺序

以下问题来自 2026-12-22 基线报告，并用本框架脚本复核。脚本结果见第 8 节。

### 5.1 问题映射

| 站点 | 问题 | 框架层 | 优先级 | 依据 |
|---|---|---|---|---|
| HashSpring | 公开仓库脚本中硬编码 Supabase 密钥 | 安全（L1 前置） | P0 | 基线报告 |
| HashSpring | 数据源不稳定：11:23 前后 sitemap、news-sitemap、RSS、列表页拿不到文章 | L1 / L5 | P0 | 基线报告 |
| HashSpring | /en/analysis 停在「Analysis articles are loading」，状态码 200 | L1 | P0 | 基线报告；脚本 F17 复核时仍检出 |
| HashSpring | llms.txt 返回 500 | L4 | P1 | 基线报告；脚本 G05 复核时仍为 500 |
| HashSpring | sitemap 没有 analysis 文章（只有 3 个 analysis 列表页） | L1 | P1 | 基线报告；复核 sitemap 构成仍无 analysis 详情页 |
| HashSpring | GSC 中 sitemap 最后读取于 2026-05-05，需修复后重新提交 | L2 | P1 | 基线报告 |
| HashSpring | news-sitemap 的 hreflang：11:23 只有 3 条首页记录时 alternate 指向错误；11:28 后的 150 条 flash 记录 alternate 正确 | L3 | P2（观察） | 保存的抓取样本；脚本 C06 当前 0 个不一致。需确认数据源为空时是否会再生成错误记录 |
| HashSpring | seo_push.py 注释称 IndexNow 覆盖 Google，并调用已停用的 google.com/ping、bing.com/ping | L2 | P2 | 基线报告、仓库脚本 |
| HashSpring | http://hashspring.com 需 2 次换主机跳转才到 www | L1 | P2 | 脚本 F02 |
| HashSpring | Organization sameAs 只有 X | L4 | P2 | 基线报告、脚本 G04 |
| TapeSift | 首页和多数内页原始 HTML 正文很少，内容依赖 JS | L1 | P0 | 基线报告；脚本 F06、F16 |
| TapeSift | /stocks、/methodology、/news 在 GSC 为「已发现 - 尚未编入索引」 | L1 / L2 | P1 | 基线报告 |
| TapeSift | 没有 Organization 结构化数据 | L4 | P1 | 基线报告、脚本 G04 |
| TapeSift | sitemap 无 lastmod | L1 | P2 | 脚本 F09 |
| TapeSift | http://www.tapesift.com 需 2 跳 | L1 | P2 | 脚本 F02 |
| Tradingzz | /share/* 与 /strategies/* 内容重复，/share 也被编入索引 | L3 | P1 | 基线报告；复核 /share 页仍自引用 canonical 且 index |
| Tradingzz | robots.txt 未声明 Sitemap | L2 | P1 | 基线报告、脚本 S01 |
| Tradingzz | sitemap 无 lastmod | L1 | P2 | 基线报告、脚本 F09 |
| Tradingzz | Organization 没有 sameAs | L4 | P2 | 脚本 G04 |
| Tradingzz | 页脚链到 https://hashspring.com/，需 2 跳 | L6 | P2 | 基线报告、脚本 X01 |
| Tradingzz | http://www.tradingzz.com 需 2 跳 | L1 | P2 | 脚本 F02 |
| 三站 | Bing Webmaster、百度资源平台的验证与提交状态未核实 | L2 | P1 | 基线报告只查了 GSC |

### 5.2 推进顺序

1. **HashSpring 安全与稳定性（P0）**
   - 轮换泄露的 Supabase 密钥，改为从环境变量读取（需确认）。
   - 排查数据源不稳定。
   - analysis 故障时返回 503 或 noindex，不返回 200 的「加载中」页面。
2. **HashSpring 收录修复（P1）**
   - 修复 llms.txt 500。
   - sitemap 补 analysis 文章。
   - 观察 news-sitemap 在数据源为空时的 hreflang。
   - 修复后在 GSC 重新提交 sitemap（需确认）。
3. **TapeSift 服务端正文（P0/P1）**
   - 给首页和主要内页（markets、stocks、news、charts 等）增加服务端正文和内链。
   - 补 Organization。
   - 之后再看 GSC 中「已发现 - 尚未编入索引」的页面是否转为已收录。
4. **Tradingzz 小修（P1/P2）**
   - robots.txt 加 Sitemap 声明。
   - sitemap 补 lastmod。
   - /share/* 的 canonical 指向对应 /strategies/*，或设为 noindex，并从 sitemap 移除。
5. **三站统一提交（L2，需确认）**
   - 核实 Bing Webmaster 和百度资源平台状态。
   - 准备 IndexNow key（HashSpring 已有 key 文件）。
   - 汇总一份提交清单，确认后执行。
6. **GEO 与轻度绑定（L4、L6）**
   - 各站补 sameAs。
   - 核心页面改为可引用结构。
   - 互链改为直达规范地址。
   - 确认品牌口径后决定是否声明主体关系。
7. **沉淀**：把执行结果写回框架，形成新产品接入模板。

所有仓库改动都先出 PR 或改动方案，经确认后合并上线。

---

## 6. 每日简报与框架的对应

每日简报按六层组织，便于和前一天比较：

1. **总览**：三站脚本 FAIL/WARN 数及变化。
2. **L1/L4 技术检查**：新增或已修复的问题。
3. **L2 提交**：昨天是否有经确认的提交，结果如何。
4. **L5 数据**：GSC 展示、点击、收录抽查的变化。
5. **今日建议**：1 到 3 件事，标明优先级和是否需要确认。

---

## 7. 需要人工确认的动作

| 动作 | 为什么要确认 | 执行前准备 |
|---|---|---|
| GSC 提交 sitemap、请求编入索引 | 对外提交 | 列出站点、sitemap 地址、原因 |
| Bing Webmaster 提交 | 对外提交 | 同上 |
| IndexNow 推送 | 对外提交 | 列出 URL 数和 key 文件状态 |
| 百度资源平台提交或 API 推送 | 对外提交 | 列出 URL 和方式 |
| 修改仓库代码（robots、sitemap、canonical、页面渲染等） | 改变线上产品 | 出 PR 或改动方案，说明影响 |
| 合并上线、部署 | 改变线上产品 | 说明上线内容和回滚方式 |
| 轮换或更换密钥、修改环境变量 | 影响服务和安全 | 说明涉及的服务和步骤 |
| 在站点之间增加主体关系声明 | 涉及品牌与法务口径 | 说明声明内容和口径 |
| 对外发布内容、社交账号发帖 | 对外发布 | 提供文案 |

只读动作不需要确认：抓取公开页面、运行只读检查脚本、读取 GSC 只读数据。

---

## 8. 配套工具与本次试跑

### 8.1 只读检查脚本 seogeo_check.py

- 自写，Python 标准库，零依赖。只发 GET 请求，不提交任何内容。
- 用法：python3 seogeo_check.py 域名 [--sample 12] [--siblings a.com,b.com] [--indexnow-key KEY] [--paths /en/analysis] [--out 前缀]
- 输出 Markdown 和 JSON，按六层列出每项的 PASS / WARN / FAIL / INFO / MANUAL 和证据。JSON 可用于每日对比。
- 借鉴思路（未复制代码）：带证据的收录基础检查、区分搜索型与训练型 AI 爬虫、用爬虫 UA 探测拦截、软 404 探测、sitemap 抽样。
- 局限：
  - 伪造爬虫 UA 的探测只能说明服务器对该 UA 字符串的响应，真实抓取以各平台后台为准。
  - 抽样检查，不遍历全站。
  - 内容质量和 GSC/GA 数据需要人工或连接器补充（标记为 MANUAL）。
  - 词数是粗略估算。

### 8.2 三站试跑结果

三站只读试跑，2026-12-22 11:45–11:47（UTC+8）：

| 站点 | PASS | WARN | FAIL | INFO | MANUAL | 非 PASS 的主要问题 |
|---|---|---|---|---|---|---|
| HashSpring（另加查 /en/analysis、/zh/analysis） | 28 | 2 | 1 | 4 | 3 | llms.txt 500（FAIL）；/en/analysis 可见「are loading」（WARN）；http://hashspring.com 需 2 次换主机跳转（WARN）；sitemap 中 analysis 只有 3 个列表页（F18） |
| TapeSift | 23 | 5 | 1 | 5 | 3 | 首页原始正文约 46 词（FAIL）；抽样 11 个内页正文偏少（WARN）；无 Organization（WARN）；sitemap 无 lastmod（WARN）；http://www 需 2 跳（WARN）；链到 https://www.hashspring.com/ 需 1 跳（WARN） |
| Tradingzz | 24 | 5 | 0 | 5 | 3 | robots 未声明 sitemap（WARN）；sitemap 无 lastmod（WARN）；Organization 无 sameAs（WARN）；http://www 需 2 跳（WARN）；页脚链到 https://hashspring.com/ 需 2 跳（WARN）；sitemap 中 strategies/* 与 share/* 各 62 个（F18） |

三站的 robots 都放行搜索型和 AI 搜索型爬虫，用爬虫 UA 请求首页都返回 200。HashSpring 的 IndexNow key 文件可访问且内容匹配。

---

## 9. 后续迭代方向

- 接入 GSC 只读数据，自动生成每日对比。
- 增加 Bing Webmaster 数据（需要授权）。
- 建立三站 AI 问题集和引用记录表。
- 把框架整理成可复用的内部 skill（需确认后再安装）。
