# 三站对外传播（推特等社媒）优先级检查

- 检查时间：2026-12-23 08:25–08:32（北京时间）。全部只读。
- 没有对外发布、没有向搜索引擎提交、没有改仓库或部署、没有发帖或私信。报告不含任何密钥值。
- 原始抓取文件：`/workspace/seogeo-reports/distribution-check-2026-12-23/`
- GSC 日期按太平洋时间；GA 时区：HashSpring 为 America/Los_Angeles，TapeSift 和 Tradingzz 为 Asia/Shanghai。

## 一、结论

**推荐 HashSpring 作为推特等社媒对外传播的主站。**

理由（都来自本次检查）：
1. **有持续更新、可分享的内容。** HashSpring 是三站中唯一的资讯媒体。首页 /en 列出 30 条快讯链接，页面显示的相对时间为 18 分钟到 2 小时前；news-sitemap 有 150 条快讯 URL（en、zh、fil 各 50 条）；三种语言的 RSS 各 30 条。另外两站没有这种按小时更新的内容流。
2. **分享基础设施最完整。** 首页和快讯详情页都有 og:title、og:image（1200×630，HTTP 200）、twitter:site=@hashspring；快讯详情页自带 X、Telegram、Facebook、LinkedIn 分享按钮。仓库里还有按标题生成 1200×630 卡片的 `/api/og`（实测 200，image/png），但目前页面没有使用它。
3. **三站中唯一出现过搜索和 AI 来源访问。** GA 过去一年：google organic 118 次会话（13 位用户），bing organic 6 次，chatgpt.com 共 4 次（ai-assistant 3 次、referral 1 次），copilot.com 2 次。TapeSift、Tradingzz 过去一年没有任何搜索或 AI 来源。
4. **已声明官方 X 账号。** 页面和 llms.txt 链接 twitter.com/hashspring，twitter:site 为 @hashspring。

HashSpring 传播前要先解决的问题：
- **数据库仍不可用。** /api/health 返回 503，数据库 401（service key 已配置，anon key 未配置）；sitemap.xml 503；/en、/zh、/fil 的 analysis 列表和抽查的 analysis 详情页都是 503 + noindex；/rss.xml 返回 500。深度分析内容目前不能作为分享落地页。
- **X 账号基本是空的。** @hashspring 显示名「哈希」，粉丝 1，帖子 0，简介为空，资料页没有链接。
- **快讯卡片偏弱。** 快讯详情页 twitter:card 是 `summary`（小图），不是 `summary_large_image`；所有页面共用同一张品牌图 og-image.png，卡片上看不到新闻标题。
- **时间标记不可信。** news-sitemap 的 150 条 publication_date 全部相同（本次抓取时刻 2026-12-23T00:31:21Z 左右）；三种语言 RSS 各自 30 条的 pubDate 也全部相同。结构化数据 datePublished 同样等于请求时刻。
- **内容属性。** 抽查的快讯详情页写明「Content reproduced as-is」，来源是第三方（样本来源 TheDefiant），正文可见约 301 个词。适合做「快讯 + 链接」传播，原创观点要靠 analysis，而 analysis 目前 503。
- 标题重复品牌名：「… | HashSpring | HashSpring」。/en/about 的 title 和 og:title 是「Market | HashSpring」。

**另外两站的角色：**
- **Tradingzz：第二顺位，作为「策略数据卡片」补充传播。** 它的 /share/* 页面有按策略生成的 1200×630 卡片（样本 Bangkok Trend Grid：纸面收益 +14.16%，最大回撤 12.30%，标注 PAPER · NOT LIVE ORDERS），是三站里唯一带具体数据的分享图。正文服务端完整（首页约 5,683 个词），GSC 近 90 天展示 90 次，是三站最高。仓库 docs/utm.md 已经约定了 X 来源的 UTM 链接。限制：只链接了 Telegram 群，没有 X 账号；首页、/strategies、策略详情页和多数内页声明了 summary_large_image，但 HTML 里没有 og:image / twitter:image；标题很长，并带快照时间；纸面收益对外传播涉及金融合规表述，需要谨慎；独立品牌，对外不提 LBank。Tradingzz 页面的信号覆盖文字里出现了「LBank Signals」，这是站内文字，传播文案不要沿用。
- **TapeSift：不适合作为推特传播入口，作为工具承接页。** 首页原始 HTML 可见约 56 个词，多数内页 37–134 个词，内容依赖 JS；og:image 是 512×512 的方形 logo，没有 twitter:card；页面没有链接任何官方 X 账号；GA 从 2026-12-21 才开始有数据，共 11 次会话，全部是直接访问或未归类；GSC 近 90 天展示 0。可以作为 HashSpring 快讯读者「去看行情和自选」的承接工具。

## 二、线上现状

### HashSpring（www.hashspring.com）

| 页面 / 文件 | HTTP | 说明 |
|---|---|---|
| / | 200（1 次跳转到 /en） | |
| /en、/zh、/fil | 200 | 服务端正文可见约 1,356、1,035、1,357 个词 |
| /en/flashnews | 200 | 可见约 1,294 个词 |
| /en/flash/pjms-…（详情） | 200 | 可见约 301 个词 |
| /zh/flash/pjms-…（详情） | 200 | 可见约 184 个词 |
| /en/market、/en/trending、/en/about、/en/category/sol | 200 | |
| /en/analysis、/zh/analysis、/fil/analysis、analysis 详情 | 503 | noindex, nofollow |
| /robots.txt | 200 | 声明 sitemap.xml 和 news-sitemap.xml |
| /sitemap.xml | 503 | 「Sitemap temporarily unavailable」 |
| /sitemap/1.xml | 200 | 空 urlset |
| /news-sitemap.xml | 200 | 150 个 loc |
| /llms.txt | 200 | 含 X: twitter.com/hashspring |
| /api/health | 503 | database 401，service key 已配置，anon key 未配置 |
| /rss.xml | 500 | |
| /en、/zh、/fil /feed.xml | 200 | 各 30 条 |
| /og-image.png | 200 | PNG 1200×630 |
| /api/og?title=… | 200 | PNG 1200×630，按标题生成，页面未引用 |
| hashspring.com/ | 200（2 次跳转到 www /en） | |

- 标题：/en「Bitcoin Cycle 2025-2026 Analysis & Real-Time Crypto News | HashSpring | HashSpring」。
- canonical：自引用（/en、/zh、/fil、flashnews、快讯详情）。
- robots meta：首页 index, follow。
- 结构化数据：首页 Organization（有 sameAs）、WebSite、SearchAction；快讯详情 NewsArticle、BreadcrumbList。
- 分享标签：
  - 首页、/zh、/fil、/en/flashnews、/en/market、快讯详情：有 og:image 和 twitter:image，指向 /og-image.png。
  - 首页等 twitter:card = summary_large_image；快讯详情 twitter:card = **summary**。
  - /en/about、/en/trending：twitter:card = summary_large_image，但**没有 og:image / twitter:image**。
- og-image.png 内容：品牌图「HASHSPRING / Crypto Intelligence / Real-time news, market data & expert analysis」，副标题颜色偏暗，不含具体新闻标题。
- 社媒链接：x.com/hashspring、twitter.com/hashspring、t.me/hashspring、discord.gg/hashspring、linkedin.com/company/hashspring。
- 首页有 LBank「Official Partner」广告位。

### TapeSift（tapesift.com）

| 页面 / 文件 | HTTP | 服务端可见词数 |
|---|---|---|
| / | 200 | 约 56 |
| /markets | 200 | 约 37 |
| /stocks | 200 | 约 134 |
| /etfs | 200 | 约 133 |
| /rwa | 200 | 约 51 |
| /news | 200 | 约 85 |
| /news/hashspring | 200 | 约 44 |
| /voices | 200 | 约 354 |
| /methodology | 200 | 约 331 |
| /charts/btc | 200 | 约 46 |
| /futures | 200 | 约 39 |
| /calendar | 200 | 约 49 |
| /app | 200 | 约 47 |
| /robots.txt | 200 | 声明 sitemap |
| /sitemap.xml | 200 | 71 个 loc，无 lastmod |
| /llms.txt | 200 | |
| /app.png（og:image） | 200 | PNG 512×512 |
| www.tapesift.com/ | 200（1 次跳转到裸域） | |

- 标题：「Crypto, US stock and ETF watchlists | TapeSift」。canonical 自引用。没有 robots meta。
- 结构化数据：只有 WebSite（内页为 WebPage/CollectionPage + WebSite）。
- 分享标签：有 og:title、og:description、og:image（https://tapesift.com/app.png），**没有 twitter:card、twitter:image**。og:image 是方形 logo，X 上即使显示也是小图。
- 社媒链接：页面上只有被引用的第三方 X 帖子（/voices），没有 TapeSift 自己的 X 账号。
- /voices 内容为第三方 X 帖子摘要，抽查日期为 2026-12-19 至 2026-12-21。
- 语言：html lang=en；README 写明九种语言包，由前端切换。

### Tradingzz（tradingzz.com）

| 页面 / 文件 | HTTP | 服务端可见词数 | og:image |
|---|---|---|---|
| / | 200 | 约 5,683 | 有，/opengraph-image（1200×630） |
| /strategies | 200 | 约 4,909 | 无 |
| /strategies/trend-grid | 200 | 约 1,030 | 无 |
| /strategies/chiangmai-1-lattice-long | 200 | 约 1,408 | 无 |
| /strategies/multi-balance-long | 200 | 约 1,451 | 无 |
| /share/trend-grid | 200 | 约 540 | 有，按策略生成 |
| /share/chiangmai-1-lattice-long | 200 | 约 533 | 有，按策略生成 |
| /signals | 200 | 约 517 | 无 |
| /copy | 200 | 约 744 | 无 |
| /about | 200 | 约 661 | 无 |
| /announcements | 200 | 约 268 | 无 |
| /waitlist | 200 | 约 277 | 无 |
| /referral | 200 | 约 574 | 无 |
| /robots.txt | 200 | 没有 Sitemap 声明 | |
| /sitemap.xml | 200 | 132 个 loc：strategies 63、share 62、其余各 1；无 lastmod | |
| /llms.txt | 200 | 写明 independent brand，列 Telegram 群 | |
| /opengraph-image、/twitter-image | 200 | PNG 1200×630 | |
| /share/trend-grid/opengraph-image | 200 | PNG 1200×630 | |
| www.tradingzz.com/ | 200（1 次跳转到裸域） | | |

- 标题示例：首页「Tradingzz paper strategy library, newest paper snapshot as of 2026-12-23 00:23:06 Asia/Shanghai (UTC+8)」。
- robots meta：index, follow。canonical 自引用；/share/* 也自引用 canonical，与 /strategies/* 重复。
- 结构化数据：Organization + WebSite；/strategies 另有 ItemList；策略详情有 WebPage。Organization 没有 sameAs。
- 分享标签：所有抽查页 twitter:card = summary_large_image，但只有首页和 /share/* 输出了图片。
- 社媒链接：只有 Telegram 群 https://t.me/+mkZ1tU0MkgszZjVh。
- 语言：English、中文、한국어、日本語。
- /announcements 共 5 条，日期都是 2026-12-18。
- 策略数据每 8 小时同步一次（仓库提交记录）。

## 三、内容是否适合对外传播

| 维度 | HashSpring | TapeSift | Tradingzz |
|---|---|---|---|
| 可分享内容页 | 快讯详情（news-sitemap 150 条）；analysis 目前 503 | 工具页、/voices 第三方观点摘要 | 62 个 /share 策略卡片页、62+ 策略详情 |
| 更新频率 | 快讯分钟级（首页显示 18 分钟至 2 小时前） | 行情实时，观点最新到 2026-12-21 | 纸面数据每 8 小时同步；公告停在 2026-12-18 |
| 语言 | en、zh、fil | 英文页面，前端九种语言 | en、zh、ko、ja |
| 受众与钩子 | 加密新闻读者；时效性快讯 | 跨市场自选用户；工具价值，缺少传播钩子 | 策略交易用户；纸面收益和回撤数字 |
| 分享按钮 | 快讯页有 X / TG / FB / LinkedIn / 复制 | 未发现 | /share 页有 Copy link、Share |
| 来源追踪 | 无 UTM 约定 | 无 | docs/utm.md 约定 utm_source=x 等，但 GA 事件不记录 UTM（文档原话） |

## 四、流量数据

### Google Search Console（只读）

| 站点 | 2026-09-23 至 12-22 点击 | 展示 | 平均排名 |
|---|---|---|---|
| HashSpring | 0 | 26 | 约 8.2 |
| TapeSift | 0 | 0 | — |
| Tradingzz | 0 | 90 | 约 17.0 |

- HashSpring 太平洋日 2026-12-09 至 12-22 每天展示都是 0。
- Tradingzz 太平洋日展示：12-09 24、12-10 5、12-11 8、12-12 2、12-13 4、12-14 0、12-15 10、12-16 4、12-17 3、12-18 4、12-19 18、12-20 4、12-21 1、12-22 3。点击全程 0。
- Tradingzz 查询词样本：zz trading 3 次展示、tradezz 2、tradingz 1、turtle binance 1、tzz-14 1、1lattice 1。
- sitemap：HashSpring sitemap.xml 在 GSC 最后下载 2026-05-05；TapeSift 提交 71 个 URL；Tradingzz 提交 132 个 URL。

### Google Analytics（只读）

过去一年（365daysAgo 至 today）会话来源：

| 站点 | 来源 | 会话 | 用户 |
|---|---|---|---|
| HashSpring | (direct) | 932 | 872 |
| HashSpring | google / organic | 118 | 13 |
| HashSpring | search.google.com / referral | 61 | 1 |
| HashSpring | vercel.com / referral | 14 | 1 |
| HashSpring | (not set) | 12 | 10 |
| HashSpring | bing / organic | 6 | 6 |
| HashSpring | chatgpt.com / ai-assistant | 3 | 1 |
| HashSpring | cn.bing.com / referral | 3 | 3 |
| HashSpring | copilot.com / referral | 2 | 1 |
| HashSpring | tapesift / referral | 2 | 2 |
| HashSpring | chatgpt.com / referral | 1 | 1 |
| HashSpring | rootdata.com / referral | 1 | 1 |
| HashSpring | scriblihelp.com / referral | 1 | 1 |
| HashSpring | serpcraft.online / referral | 1 | 1 |
| TapeSift | (direct) | 10 | 5 |
| TapeSift | (not set) | 1 | 1 |
| Tradingzz | (direct) | 126 | 81 |

- **三站过去一年的会话来源里都没有 t.co、twitter、x.com。** 带 utm_ 的落地页也是 0 条。
- GA 数据起点：HashSpring 2026-03-30，Tradingzz 2026-12-08，TapeSift 2026-12-21。
- HashSpring 近 28 天（太平洋时区）：Direct 311 次会话，Referral 7 次。
- 太平洋日 12-22 HashSpring：Direct 16 次会话，serpcraft.online 1 次，tapesift 1 次。北京日 12-22 TapeSift：Direct 7 次会话（4 位用户），Unassigned 1 次。北京日 12-22 Tradingzz：Direct 4 次会话（3 位用户）。
- 注意：Tradingzz 自有统计不记录 UTM，GA 中来源为空的访问无法区分是否来自社媒；直接访问里可能混有从 App 内打开的链接。

## 五、社媒账号

| 站点 | 页面或仓库是否链接官方 X | X 上查到的情况 |
|---|---|---|
| HashSpring | 是，twitter.com/hashspring、x.com/hashspring，twitter:site=@hashspring | @hashspring 存在，显示名「哈希」，2023-06-25 创建，粉丝 1，帖子 0，简介为空 |
| TapeSift | 否 | @Tapesift 存在，但是另一个产品（橄榄球录像剪辑工具，链接 tapesift.online），粉丝 7，与本站无关 |
| Tradingzz | 否，只链接 Telegram 群 | @TradingZz 存在，但是另一个账号（SPX 期权交易提醒，链接 hellosuckers.net），粉丝 4，与本站无关 |

只读取了公开账号资料，没有发帖、没有私信。

## 六、今天可以开始的拓展做法

### 可以直接做（不对外发布、不改线上）
1. 为 HashSpring 准备一周的 X 选题草稿：每天从快讯里挑 3–5 条有时效的新闻，写成「一句话事实 + 为什么重要 + 链接」的中英文草稿，交给 Johnason 审。
2. 设计分享卡片样式稿：用 HashSpring 已有的 /api/og 样式，把新闻标题放进 1200×630 卡片；为 Tradingzz 的 /share 卡片准备每周「纸面策略回顾」样式。只做样图，不改线上。
3. 准备 UTM 规范：HashSpring 用 `?utm_source=x&utm_medium=social&utm_campaign=<日期或栏目>`；Tradingzz 沿用仓库 docs/utm.md 的写法。注意 Tradingzz 自有统计和 GA 目前都看不到 UTM，需要确认 GA4 是否能按 session source 识别。
4. 落地页选择：HashSpring 链接到快讯详情页或 /en/flashnews，不链接目前 503 的 analysis；Tradingzz 链接到 /share/<策略>，因为只有这些页面有数据卡片。
5. 起草 @hashspring 的简介、头像和置顶帖文案，供确认。

### 需要 Johnason 确认后再做
1. 修复 HashSpring 数据库密钥（401），恢复 sitemap.xml 和 analysis，然后才能把 analysis 作为深度内容传播。密钥轮换仍待 Supabase 授权。
2. 是否启用或更换 HashSpring 官方 X 账号，以及由谁运营、每天发几条。
3. 仓库改动走 PR：快讯页 twitter:card 改为 summary_large_image；让快讯页 og:image 使用 /api/og 生成的标题卡片；修复 news-sitemap 和 RSS 的时间；/en/about、/en/trending 补 og:image；Tradingzz 首页以外的页面和策略详情页补 og:image；TapeSift 增加 1200×630 的 og:image 和 twitter:card。
4. 是否为 TapeSift、Tradingzz 开设官方 X 账号。同名账号已被他人占用，需要另选名称。
5. Tradingzz 对外传播纸面收益时的合规措辞。
6. 任何实际发帖、提交搜索引擎或部署。

### 建议节奏（确认后执行）
- HashSpring：工作日每天 3–5 条快讯帖，1 条当日汇总帖（串推）；analysis 恢复后每周 2 篇深度内容。
- Tradingzz：每周 2–3 条策略卡片帖，强调纸面记录、不承诺收益。
- TapeSift：不单独发帖，作为 HashSpring 帖子里的行情承接链接。
- 每周看一次 GA 来源中是否出现 t.co / x.com，以及 UTM 落地页。
