# HashSpring：现状与待办

- 仓库：xiangzhang3/hashspring（公开）
- 线上域名：https://www.hashspring.com（裸域 301 到 www）
- 基线日期：2026-12-22（UTC+8）。来源：`../framework/framework-v1.md` 第 5.1 节、`../reports/baseline-2026-12-22.md`、`../framework/trial-*.md`。
- 状态说明：本文件记录基线时的状态；修复进展请在「进展记录」中追加，不覆盖基线。

## 定位

全球加密资讯 / 快讯 / 分析，en、zh、fil 三种语言。

## 基线数据

- 脚本试跑（11:45）：PASS 28，WARN 2，FAIL 1，INFO 4，MANUAL 3。另加查 /en/analysis、/zh/analysis。
- GSC：资源 sc-domain:hashspring.com（siteOwner）。sitemap.xml 在 GSC 最后读取于 2026-05-05。近 90 天（2026-09-23 至 12-21）0 点击、26 次展示；过去一年 22 点击、2,381 次展示。
- GSC URL 检查：/en、/zh 首页「已提交并编入索引」，最后抓取 2026-10-09；/en/analysis「已抓取 - 尚未编入索引」；/en/flashnews「Google 无法识别此网址」；抽查的旧 flash 页「被 noindex 标记排除」。
- 已具备：robots 声明 sitemap 和 news-sitemap；IndexNow key 文件可访问且内容匹配；放行搜索型和 AI 搜索型爬虫；RSS 三种语言各 30 条（11:28 后）。

## 待办（框架 5.1）

| 优先级 | 问题 | 框架层 | 依据 | 状态 |
|---|---|---|---|---|
| P0 | 公开仓库脚本中硬编码 Supabase 密钥（scripts/seo_push.py、scripts/insert_btc_cycle_article.py、scripts/deploy_2026_04_13.sh）。需轮换并改为从环境变量读取 | 安全（L1 前置） | 基线报告 | 待处理；轮换需 Johnason 确认 |
| P0 | 数据源不稳定：11:23 前后 sitemap、news-sitemap、RSS、列表页拿不到文章，11:28 后快讯恢复，analysis 仍不可用 | L1 / L5 | 基线报告 | 待排查 |
| P0 | /en/analysis 停在「Analysis articles are loading」，状态码 200；analysis 详情页显示「temporarily unavailable」且 200、可索引（软故障页） | L1 | 基线报告；脚本 F17 | 待修复：故障时返回 503 或 noindex |
| P1 | llms.txt 返回 500 | L4 | 基线报告；脚本 G05 | 待修复 |
| P1 | sitemap 没有 analysis 文章（只有 3 个 analysis 列表页） | L1 | 基线报告；脚本 F18 | 待修复 |
| P1 | GSC 中 sitemap 最后读取于 2026-05-05，修复后重新提交 | L2 | 基线报告 | 需 Johnason 确认后提交 |
| P2（观察） | news-sitemap 的 hreflang：11:23 只有 3 条首页记录时 alternate 指向错误；11:28 后的 150 条 flash 记录正确 | L3 | 抓取样本；脚本 C06 当前 0 个不一致 | 观察数据源为空时是否再出错 |
| P2 | seo_push.py 注释称 IndexNow 覆盖 Google，并调用已停用的 google.com/ping、bing.com/ping | L2 | 基线报告、仓库脚本 | 待修正 |
| P2 | http://hashspring.com 需 2 次换主机跳转才到 www | L1 | 脚本 F02 | 待排期 |
| P2 | Organization sameAs 只有 X | L4 | 基线报告、脚本 G04 | 待排期 |
| P1 | Bing Webmaster、百度资源平台验证与提交状态未核实 | L2 | 基线报告只查了 GSC | 待核实 |

## 推进位置

框架 5.2 的第 1、2 步，是当前第一个推进的站点（12:32 起，进行中）。仓库改动走 PR。

## 进展记录

- 2026-12-22 12:32：Johnason 认可框架，开始从 HashSpring 推进。
- 2026-12-22 12:40：PR #3 已开，待审阅：https://github.com/xiangzhang3/hashspring/pull/3 。包含 analysis 故障返回 503+noindex、sitemap 补 analysis 文章、llms.txt 修复、news-sitemap hreflang、Supabase 重试、规范主机跳转、移除停用的 ping。
- 2026-12-22 12:41：main 当前文件已无硬编码密钥（PR #2 于 11:25 合入），但 git 历史仍有，仍需轮换。线上 /api/health 为 503，数据库返回 401（service key 已配置，anon key 未配置）。/llms.txt 仍 500，/en/analysis 仍 200 且显示加载中。线上数据库密钥问题需要在 Vercel 环境变量中修复，代码 PR 本身不能解决 401。
- 2026-12-22 14:13：按 Johnason 要求合并 PR #3（merge commit `ca5660f`），Vercel 生产部署 READY。
- 2026-12-22 14:14–14:16 线上复查：llms.txt 200；analysis 页面 503 + noindex；sitemap.xml 503（数据库仍 401，PR 设计为库不可用时返回 503）；news-sitemap 200；裸域 307 到 www。数据库密钥问题仍未解决。

- 2026-12-23 08:25–08:32 对外传播检查：推荐 HashSpring 作为推特等社媒传播主站。首页持续更新快讯，分享设置最全，过去一年 GA 有搜索和 AI 来源访问，并已声明 @hashspring。传播前仍需处理：数据库 401 导致 sitemap.xml、analysis 503，/rss.xml 500；@hashspring 显示名「哈希」、1 个粉丝、0 条帖子、简介为空；快讯详情 twitter:card 为 summary，各页共用品牌图；news-sitemap 和 RSS 时间戳都是抓取时刻。详见 reports/distribution-check-2026-12-23.md。

- 2026-12-23 09:05：在 GSC 重新提交 news-sitemap.xml，随后已下载，web 和 news 各 150 个 URL，错误 0。sitemap.xml 仍是 503，没有提交。

- 2026-12-24 11:52–12:19 恢复后复查与 GSC 提交核对（时间均为北京时间）：
  - 线上：/api/health 200（数据库 connected），sitemap.xml 200，共 4,554 个 URL（en/zh/fil analysis 各 1,001，en/zh/fil flash 各 500，其余为列表、分类和静态页）；news-sitemap.xml 200，45 个 URL，全部是 /en/flash/；/en/analysis 200，index, follow，canonical 自引用；/llms.txt 200；sitemap-archive/index.xml 200，含 35 个子 sitemap。
  - 快讯详情：sitemap 中 1,500 个 /flash/ URL 全量检查，11:53 和 12:19 两次都是 1,500/1,500 返回 200，robots 为 index, follow。news-sitemap 中 45 个 URL 12:17 全量检查全部 200，且都包含在 sitemap 的 flash URL 中。早上简报记录的快讯详情 404 已恢复。
  - GSC（sc-domain:hashspring.com）：sitemap.xml 已不再是 2026-05-05 的旧记录。最后提交 2026-12-24 11:48:03，最后读取 11:48:04，已处理完成，错误 0，警告 0，已发现 4,554 个 URL。同一时段还有：sitemap-archive/index.xml 11:47:22 提交（已发现 50,679），news-sitemap.xml 11:48:36 提交（web 和 news 各 45），sitemap-archive/analysis-0.xml 11:50:10 提交（1,500），sitemap-archive/flash-0.xml 11:50:34 提交（1,500），均为错误 0。这些提交不是本轮操作，提交来源未核实。
  - 本轮 11:57 尝试再次提交 sitemap.xml，审批卡超时未获批准，提交没有执行。按要求没有再次请求。由于 11:48 的提交已成功且读取正常，目标已经达成。
  - 其他发现：/rss.xml 和 /feed.xml 返回 500；/{en,zh,fil}/feed.xml 为 200，各 50 条。news-sitemap 只有 45 条且只有英文，12-23 GSC 记录为 150 条。news-sitemap 发布时间是否为真实发布时间、传播相关问题（@hashspring 资料、twitter:card）本轮未处理。
  - 未做：对外发帖，Bing、IndexNow、百度提交，密钥轮换，合并 PR #1、#5，TapeSift 和 Tradingzz 改动。

- 2026-12-24 13:07–13:30 卡点排查与两项修复（时间均为北京时间）：
  - 远端核对：geoseo 远端已有 31eec7b（12:55），其中 sites/hashspring.md 和 process/2026-12-24-操作过程.md 与上一轮本地稿逐字一致，本轮在其后追加，没有覆盖。
  - 线上 13:07：/api/health、sitemap.xml、news-sitemap.xml、/en/analysis、robots.txt、llms.txt 均 200；sitemap 4,554 个 URL。/rss.xml、/feed.xml 为 500；/{en,zh,fil}/feed.xml 为 200，各 50 条。news-sitemap 48 个 URL：/en/flash/ 46、/zh/flash/ 2，没有 fil。上一轮记录为 45 个、全部英文；SEOGEO中心转述的复查为 46 个（英文 45、中文 1）。条数随新快讯变化。
  - news-sitemap 原因：产品仓库 58bf550（11:41）改了 news-sitemap，只收录「该语言有译文正文或摘要」的版本，并去掉了 xhtml hreflang。抽查列表页链接的 30 条近 48 小时快讯，zh 标题全部已是中文，但只有 2 条进了 news-sitemap 的 zh；这些 zh 页面正文多为英文原文摘录，标题中文、正文英文。fil 页面标题与英文相同。三种语言的快讯详情都在 sitemap.xml 中（近 48 小时抽查 30/30）。
  - 时间戳：news-sitemap 的 publication_date 与详情页 JSON-LD datePublished 逐条一致（48/48），最新一条 12:27，不是抓取时刻。三种语言 feed 的 pubDate 和 lastBuildDate 也是文章时间，最新 12:27。12-23 记录的「时间戳是抓取时刻」已不成立（旧版在回退数据时用当前时间，58bf550 已去掉该回退）。
  - GSC（只读）：sitemap.xml 最后提交 11:48:03、读取 11:48:04，错误 0，4,554 个 URL；news-sitemap.xml 11:48:36 提交，web 和 news 各 45，错误 0。URL 检查：/en、/zh、/fil 首页和 /zh/flashnews、/en/category/sol 已编入索引，最后抓取在 10-04 至 10-11；/en/analysis「已抓取 - 尚未编入索引」，最后抓取 07-09 18:13；/en/flashnews 和抽查的 3 条新快讯详情、2 条新 analysis 详情为「Google 无法识别此网址」；两条旧快讯详情仍为「被 noindex 标记排除」，最后抓取分别是 11-01 和 10-05，但线上现在是 index, follow。近 90 天（09-23 至 12-23）点击 0、展示 26；12 月每日展示均为 0。
  - 修复：产品仓库 main 提交 4042f14（13:24 推送），Vercel 部署成功。内容：middleware 把 /rss.xml 和 /feed.xml 301 到 /en/feed.xml；快讯详情页 twitter:card 改为 summary_large_image，og:image 和 twitter:image 改为按标题生成的 /api/og?type=flash 图片（与 analysis 页同一生成器，中英文标题均能正常渲染）。本地构建通过。
  - 上线后 13:25 核验：/rss.xml、/feed.xml 首次响应 301，跟随到 /en/feed.xml 为 200，application/rss+xml。/api/health、sitemap.xml（4,554）、news-sitemap.xml、/en/analysis、robots.txt、llms.txt、三种语言 feed 均 200。news-sitemap 此时 50 个 URL：en 46、zh 4、fil 0。sitemap 中 1,500 个快讯详情全量检查全部 200；news-sitemap 50 个全部 200。抽查 13 个快讯详情（en/zh/fil），twitter:card 均为 summary_large_image，图片指向 /api/og 且返回 200，robots 为 index, follow。
  - 仍存在：/foo.xml 这类无语言前缀的未知 .xml/.json 路径返回 500（应为 404）；fil 快讯页内容与英文相同但仍可索引，并在 hreflang 中声明为 fil；zh 快讯页正文多为英文；Bing、百度状态未核实；公开仓库历史中的 Supabase 密钥仍需轮换（需确认）。
  - 传播资料（只记录，未对外发帖）：@hashspring 显示名、简介、粉丝和帖子问题本轮未复查。
  - 未做：对外发帖；GSC、Bing、IndexNow、百度提交；密钥轮换；合并 PR #1、#5；TapeSift 和 Tradingzz 改动。

- 2026-12-24 16:13–16:26 仓库分工、404 修复、价格与快讯正文梳理（时间均为北京时间）：
  - 分工：xiangzhang3/hashspring 只维护正式产品开发、修复和部署；xiangzhang3/geoseo 只维护 SEO/GEO 运营记录与复盘。HashSpring 产品代码以 hashspring 最新 main 为准，避免旧版本覆盖新功能。本次只追加运营记录，没有改产品代码。
  - 基准：hashspring main `11c0639`，16:13:15 合入 [PR #6](https://github.com/xiangzhang3/hashspring/pull/6)，生产部署 16:13:55。geoseo 写入前仍是 `0bdc815`（14:28）。草稿 PR #5、PR #1 仍未合并。
  - 16:13 的 404 修复：未知根路径 `.xml`/`.json` 原先被当成语言首页并返回 500；不存在的快讯详情原先在 loading 开始后以 200 返回。修复后未知文件和不存在的快讯详情返回 404。改动文件：`src/app/[locale]/flash/[id]/page.tsx`、`src/app/[locale]/page.tsx`、`src/lib/i18n.ts`、`src/middleware.ts`。此前 `4042f14` 的 feed 跳转和按文章分享图仍在这一版里。
  - 下午价格数据梳理（只梳理，未修复）：16:19 行情条约 BTC $76,003，跌 0.06%；行情表约 $74,567，涨 0.39%。同一时段 Binance 现货约 $47,963，涨 1.39%；CoinGecko 约 $47,952，涨 1.45%。站内价格约高 56% 到 59%，方向也相反。同页热门榜 BTC $47,870，接近当时市价。16:23 再查：`/api/prices?type=simple` 仍返回 bitcoin usd 76003，24h 约 -0.063%，`x-price-fresh: true`，`x-vercel-cache: MISS`；`type=markets` 仍返回 74567，`last_updated` 为 2026-11-10T07:00:56Z（北京时间 11 月 10 日 15:00），缓存 MISS。Binance BTCUSDT 最新价约 48057.49，涨 1.580%；CoinGecko 约 48006，涨约 1.588%。原始 HTML 行情条是「—」，价格由前端再请求填入。三种语言首页、行情页和快讯详情的行情条都受影响。旧数据不只是 CDN 缓存。上游为何持续返回 11 月数据，尚未确认。
  - 快讯正文质量（只梳理，未优化）：`/zh/flash/over-70-of-surveyed-korean-banks-brokers-eye-stablecoin-deal-0d26f8de` 返回 200。中文正文只有一句，约 35 字：「韓國銀行調查還發現約40%的受訪者計劃增加在加密貨幣交易所的股權投資。」页面同时出现「原文摘录」「簡訊 · 更多細節請參閱原始報導」和「内容为原文全文摘录」，说法不一致。NewsArticle 的 articleBody 长度为 0。英文同一条正文约 130 个字符。抽查 9 条快讯，都是标题加一段摘要。部分中文正文仍是英文，有一条显示「全文同步中」。9 条菲律宾语正文都与英文相同。入库时 RSS 摘要超过 180 个字符会截断；58bf550 之后的较长简报每次最多 6 条，原文不够长则跳过。
  - 其他未修：`/en/about` 标题为 Market，`/zh/about` 为「行情」，`/fil/about` 为 Merkado；`/fil/trending` 标题和 H1 是中文；html 没有 lang；`/zh` 以繁体为主，但「热门」「实时」是简体；`/zh` 首页部分分析标题仍是英文。
  - 最新版本 19 项回归检查：在本对话、geoseo、hashspring 的 PR #6 说明和近期提交中，没有找到名为「19 项」的既有结果。下面不是那份 19 项结果，不能当作它的替代结论。
  - 16:23–16:24 针对当前线上版本 `11c0639` 新做的状态码抽查，共 24 项，24 项符合预期：`/api/health`、`/sitemap.xml`、`/news-sitemap.xml`、`/robots.txt`、`/llms.txt`、`/en`、`/zh`、`/fil`、`/en/flashnews`、`/zh/flashnews`、`/en/analysis`、`/{en,zh,fil}/feed.xml`、指定中文快讯详情为 200；`/rss.xml`、`/feed.xml` 为 301 到 `/en/feed.xml`；`/foo.xml`、`/foo.json`、不存在的 en/zh/fil 快讯、不存在的 analysis、不存在的普通页为 404。sitemap 4,554 个 URL。news-sitemap 93 个 URL：en 50、zh 40、fil 3。这次抽查不覆盖价格是否新鲜，也不覆盖快讯正文是否完整。
  - 精简待办：见下方「2026-12-24 16:26 精简待办」。

### 2026-12-24 16:26 精简待办

| 优先级 | 事项 | 状态 |
|---|---|---|
| P0 | 统一全站右侧行情与行情页价格，修复 `/api/prices` 返回的 11 月旧价，并停止把旧数据标成 fresh | 未修 |
| P0 | 全站第三方稿件按原文信息量生成摘要，中文至少 200 字，统一「摘录 / 全文」标注；articleBody 不要为空 | 未修，只做了梳理 |
| P1 | 修正 about、fil trending 的错位标题 | 未修；草稿 PR #5 相关，是否合并待定 |
| P1 | 补 html lang；统一 `/zh` 繁简；处理中文正文仍为英文、菲律宾语正文与英文相同的页面 | 未修 |
| P1 | 观察 GSC 对新快讯、analysis、flashnews 的收录变化 | 待观察 |
| 需确认 | Bing、IndexNow、百度提交；对外发帖；公开历史中的 Supabase 密钥轮换 | 未做 |
| 不做 | 不改 TapeSift、Tradingzz；不把 geoseo 当作产品代码基准 | 保持 |

### P0 验收范围（待开发）

- 行情一致性。首页、快讯、分析详情右栏与行情页使用同一价格来源、计价币种和刷新规则。按同币种、同一时间戳核对 API 与页面显示，统一舍入。过期时标示更新时间和延迟，无法取得有效报价时显示暂不可用。
- 全站 AI 摘要。[比特币快讯样例](https://www.hashspring.com/zh/flash/bitcoin-coils-in-a-tight-triangle-after-its-plunge-from-6000-588723a5) 仅用于回归。覆盖所有语言、第三方来源、新稿及历史存量。中文详情正文至少 200 字，标题、来源和模板不计。短稿以约 200 字为目标，长稿按有效信息量增加篇幅，保留事件、关键数字、背景、影响与不确定性。其他语言按相当信息量本地化。列表可展示短预览，详情展示完整摘要。
- 若仅有 RSS 片段，优先获取可用原文。证据不足则标记待补全并重试，禁止编造或重复凑字。历史稿保留原 URL、首发时间及人工编辑内容。分来源、语种和原文长度抽检，统计不足 200 字的中文稿并列明原因。
- 补录此前 19 项回归结果，均符合预期。包括中英文首页、健康接口、4 条历史快讯、3 份地图、3 个每日简报、4 个 RSS 入口及 2 个无效地址。与另一次 24 项抽查分开记录，均未验收行情和摘要质量。


- 2026-12-24 16:34–16:38 hashspring.com媒体 核对，供 GPT 那边抓取（时间均为北京时间）：
  - 结论：12 月 23 日 01:08 反馈的快讯 404 已修好。修复在 xiangzhang3/hashspring 的 main，当前基准仍是 `11c0639`（16:13 合并 PR #6，16:13:55 生产部署）。这条 404 本身不需要这边再改产品代码。
  - 指定链接 https://www.hashspring.com/zh/flash/anthropic-has-a-new-top-ranked-claude-so-why-did-i-7023ffbc ：16:34 返回 200，约 1.5 秒。标题和 H1 为「Claude 跑分領先，Anthropic 股價當日仍收跌」，robots 为 index, follow，正文在服务器 HTML 中。对应英文页 200，标题为「Claude benchmark gains and a weaker trading session for Anthropic」。`/api/flash-news?slug=anthropic-has-a-new-top-ranked-claude-so-why-did-i-7023ffbc&locale=zh` 返回 200，正文约 120 字。
  - 首页点进去的快讯详情：中文 4 条、英文 2 条、菲律宾语 1 条均为 200，标题正常，index, follow。抽查中文分析 `/zh/analysis/bitcoin-traders-cling-to-hedges-down-to-35000-as-106-billion-expiry-nears-7863fc` 为 200，但标题仍是英文。
  - 不存在的快讯 `/zh/flash/this-page-should-not-exist-deadbeef` 返回 404。`/foo.xml` 返回 404。
  - `/api/health` 200，数据库 connected。`/sitemap.xml` 200，4,554 个 URL（快讯 1,500，分析 3,000）。`/news-sitemap.xml` 200，94 个 URL。`/sitemap-archive/index.xml` 200，35 个子 sitemap。robots.txt 声明这三份 sitemap，且不禁止 `/_next/`。`/rss.xml`、`/feed.xml` 为 301 到 `/en/feed.xml`。
  - GitHub：PR #4（TASK-065）已于 2026-12-24 11:05 合并。其后有恢复旧快讯链接、旧链接先查找再判断 404 的提交。PR #6 已于 16:13 合并。草稿 PR #5、仍打开的 PR #1 未合并。
  - 补充：这条已能打开的指定快讯，不在 sitemap.xml、news-sitemap.xml，也不在归档 sitemap 的任何一个分片里。页面本身正常，只是站点地图没有收录这条旧链接。
  - 仍未收尾，且不是这条 404 复发：待办总表 TASK-065 仍为「待办」，进展停在 12 月 23 日，本轮没有改待办总表。草稿 PR #5 未合并。公开历史中的 Supabase 密钥是否已轮换，从外部看不出来。GSC 今天约 11:48 已提交 sitemap，错误 0；2026-12-01 至 12-23 每日搜索展示仍为 0。
  - 与下午记录一致、仍未修：16:38 `/api/prices?type=simple` 的 bitcoin usd 仍为 76003，并带 `x-price-fresh: true`。指定快讯接口正文约 120 字，未达到中文详情至少 200 字的验收要求。
  - 未做：没有改产品代码，没有合并 PR，没有改待办总表，没有提交搜索引擎，没有轮换密钥。


- 2026-12-24 20:00–20:05 把最新 HashSpring 更新提交到 Google（时间均为北京时间）：
  - 产品基准已不是 16:13 的 `11c0639`。20:00 核对 hashspring main 为 `fe6d362`，18:56 合并 PR #7，生产部署 18:56:44。其后还有作者页。`e0c962a`（16:47）包含按时间戳校验的行情。
  - 20:00 线上：`/api/health`、`/sitemap.xml`、`/news-sitemap.xml`、`/robots.txt`、`/llms.txt`、`/en`、`/zh`、`/en/feed.xml` 均为 200。sitemap.xml 仍为 4,554 个 URL，不含作者页。news-sitemap 94 个 URL：en 51、zh 40、fil 3，94 个全部 200，抽查 robots 为 index, follow。
  - 作者页在 `/sitemap/0.xml`，该文件 200，468 个 URL，其中作者页 405 个（en/zh/fil 各 135）。405 个作者页全部 200，没有 noindex。robots.txt 没有声明 `/sitemap/0.xml`。
  - 价格复查：`/api/prices?type=simple` 与 `type=markets` 的 BTC 均为 48263，markets 更新时间为 2026-12-24T11:59:54Z（北京时间 19:59:54）。CoinGecko 约 48270。下午记录的 11 月旧价这次没有再出现。
  - GSC 提交前：sitemap.xml 上次提交 18:59:58，已读取，错误 0，4,554 个 URL。news-sitemap.xml 上次提交 11:48:36，记录仍是 45 个 URL。`/sitemap/0.xml` 此前未提交。
  - 20:04 向 GSC `sc-domain:hashspring.com` 提交三份：`/sitemap/0.xml`、`/news-sitemap.xml`、`/sitemap.xml`，接口均返回 204。随后核对：`/sitemap/0.xml` 20:04:41 已读取，错误 0，468 个 URL。news-sitemap 20:04:49 已读取，错误 0，web 和 news 各 94。sitemap.xml 20:04:55 已读取，错误 0，4,554 个 URL。
  - 未做：Bing、IndexNow、百度提交；对外发帖；产品代码修改；密钥轮换。抓取新闻的定时任务代码里，新写入的英文和中文快讯会推 IndexNow，本轮没有核对它今天是否实际成功，也没有手动调用。

### 2026-12-24 · 执行清单同步

[85 项执行清单](./hashspring-todo.md)覆盖 10 个模块。[第 56 项](./hashspring-todo.md#languages)包含网站及移动 App 的九语言匹配规则。开发完成、生产部署和验收通过分别记录。

- 2026-12-24 20:08 至 2026-12-25 00:27 收录、sitemap 与裸域跳转（时间均为北京时间）：
  - 20:08 Johnason 同意 Bing、IndexNow、百度都推送。20:09 IndexNow 推送 4,974 个 URL，接口返回 200。其中包括 405 个作者页、news-sitemap 里的快讯，以及 sitemap.xml 里的页面。IndexNow 会通知 Bing 等，不通知 Google。Bing 站长工具停在登录选择，三份 sitemap 没有在 Bing 站长提交。20:10 Johnason 说「百度先算了」，并说「等等吧」。百度没有提交，后续提交暂停。
  - 23:26 Johnason 批准：先对少数重点页请求编入索引；然后把不带 www 的 307 改成 301 或 308；再整理站点地图重复，并把 /sitemap/0.xml 写进 robots.txt。内部链接以后再做。不删除菲律宾语。
  - 23:43 在 Search Console 网页对五个页面点了请求编入索引。Google 均回复 Indexing requested，网址已加入优先抓取队列。请求被接受不等于已经收录。请求前：三篇 Atlas 文章（zh、en、fil）均为「Google 无法识别此网址」；https://www.hashspring.com/zh/author/atlas 为已发现、尚未编入索引，来自 /sitemap/0.xml；https://www.hashspring.com/en/analysis 为已抓取、尚未编入索引，上次抓取 2026-07-09。没有提交 sitemap，没有请求其他网址。
  - PR https://github.com/xiangzhang3/hashspring/pull/14 已合并。squash 提交 cafe61f37364a48db721d81cd27d906c7fe8a1df，合并时间 2026-12-24 23:58。生产部署 23:59。改动：robots.txt 增加 Sitemap: https://www.hashspring.com/sitemap/0.xml；归档 sitemap 与 sitemap.xml 去重。代码里的应用层裸域跳转改成 308，但线上裸域 HTTPS 跳转实际由 Vercel 域名设置决定。
  - 2026-12-25 00:01 线上：robots.txt 已含 /sitemap/0.xml。sitemap.xml 200，4,554 个 URL。/sitemap/0.xml 200，468 个 URL。归档 200，46,560 个唯一 URL。归档与 sitemap.xml 重复为 0。并集 51,534。三个空的归档子文件仍返回 200：flash-24、analysis-8、analysis-9。Atlas 文章、/zh/author/atlas、/en/analysis、/fil 均为 200。当时 https://hashspring.com/ 和 /zh 仍是 307 转到 www。http://hashspring.com/ 是 308 到 https。www 首页是 301 到 /en。
  - 00:07 Johnason 确认把 Vercel 上 hashspring.com 跳到 www.hashspring.com 的状态码从 307 改成 308。改之前接口读到 redirect 为 www.hashspring.com，redirectStatusCode 为空，平台默认 307。在 Vercel 项目域名设置里，只把状态码从 307 Temporary Redirect 改成 308 Permanent Redirect。跳转目标仍是 www.hashspring.com。没有改 DNS。后台仍显示 DNS Change Recommended，未处理。
  - 00:23 和 00:27 线上核验：Vercel 接口显示 hashspring.com 跳到 www.hashspring.com，redirectStatusCode 为 308。https://hashspring.com/ 返回 308，Location 为 https://www.hashspring.com/。https://hashspring.com/zh 返回 308，Location 为 https://www.hashspring.com/zh。https://hashspring.com/zh?foo=bar 返回 308，Location 为 https://www.hashspring.com/zh?foo=bar，查询参数保留。http://hashspring.com/ 仍是 308，到 https://hashspring.com/。https://www.hashspring.com/ 仍是 301，到 /en。robots.txt 200，仍列出 sitemap.xml、news-sitemap.xml、sitemap-archive/index.xml、/sitemap/0.xml。sitemap.xml、/sitemap/0.xml、sitemap-archive/index.xml 均为 200。
  - 00:27 复查五个重点页：三篇 Atlas 文章（zh、en、fil）仍是「Google 无法识别此网址」。https://www.hashspring.com/zh/author/atlas 已提交且已编入索引，上次抓取 2026-12-24T15:41:57Z，即北京时间 23:41:57；Google 选用的规范网址就是该页；发现来源包含 /sitemap/0.xml。https://www.hashspring.com/en/analysis 已提交且已编入索引，上次抓取 2026-12-24T15:43:37Z，即北京时间 23:43:37；Google 选用的规范网址就是该页。
  - 未做：没有删除菲律宾语。没有做内部链接。没有改 DNS。没有提交百度。没有在 Bing 站长提交 sitemap。没有对外发帖。没有改 TapeSift 和 Tradingzz。没有轮换密钥。
  - 过程记录：`process/2026-12-24-操作过程.md`、`process/2026-12-25-操作过程.md`。

## 2026-12-25 21:55–22:00 今日作者稿提交搜索引擎

- 21:55 Johnason 要求：文章发布后，必须 hashspring.com媒体 和 HashSpring SEO/GEO 都确认，才算发布成功。SEO/GEO 要主动向搜索引擎提交相关文章链接。编辑部显示已发布，不算发布成功。
- 22:00 前线上核对 8 篇中文作者稿，全部 HTTP 200，robots 为 index, follow，canonical 指向自身，标题与编辑部给出的标题一致，并且都在 sitemap.xml 中，lastmod 为 2026-12-25。sitemap.xml 返回 200。
- 8 篇中文网址：
  1. https://www.hashspring.com/zh/analysis/tokenized-equities-nine-issuers-most-listings-not-largest-samir
  2. https://www.hashspring.com/zh/analysis/christmas-bitcoin-breaks-50000-ethan-tan
  3. https://www.hashspring.com/zh/analysis/tokenized-equities-nvidia-two-tokens-where-funds-concentrate-minjun
  4. https://www.hashspring.com/zh/analysis/binance-monitoring-tag-eight-tokens-90-days-narin-chai
  5. https://www.hashspring.com/zh/analysis/anthropic-ant-large-short-closes-207m-samir
  6. https://www.hashspring.com/zh/analysis/bitcoin-ethereum-seven-day-lead-daily-ethan-tan
  7. https://www.hashspring.com/zh/analysis/bitcoin-two-moves-two-days-one-reason-not-enough-research
  8. https://www.hashspring.com/zh/analysis/anthropic-ant-43-large-short-addresses-samir
- 22:00:13 将这 8 个中文网址提交 IndexNow，接口返回 HTTP 200。IndexNow 通知 Bing 等，不通知 Google。
- 22:00:32 Google Search Console 重新提交 https://www.hashspring.com/sitemap.xml，接口返回 204。随后读取：lastSubmitted 为 2026-12-25T14:00:32.969Z，即北京时间 22:00:32；isPending 为 true；lastDownloaded 仍为 2026-12-25T10:34:49.979Z，即北京时间 18:34:49；错误 0；记录提交数 4554。sitemap.xml 同时列出这些文章的英文和菲律宾语地址。本次没有单独向 IndexNow 提交译文地址。
- 提交前 Google URL 检查：8 篇中文页都是「Google 无法识别此网址」。提交成功不等于已经收录。
- 译文：第 1 篇和第 3 篇英文页有英文标题和英文正文。其余 6 篇英文页标题为 English translation pending。8 篇菲律宾语页标题仍是中文，正文以中文为主。这些译文没有当作已发布链接单独提交。
- 没有看到 hashspring.com媒体 对这 8 篇的发布确认。因此这 8 篇还不能算发布成功。
- Layla Noor「阿联酋加密产品限制的四套规则」未上线，sitemap.xml 中没有 layla 地址，没有提交。
- 没有提交百度。没有在 Bing 站长工具提交 sitemap。没有对外发帖。没有改产品仓库。没有删除菲律宾语。

## 2026-12-27 13:31–15:34 Min-jun Kim 年度盘点提交搜索引擎

- 中文页和英文页线上均为 HTTP 200，robots 为 index, follow，canonical 指向自身，都在 sitemap.xml 中，lastmod 为 2026-12-27。
- 中文：https://www.hashspring.com/zh/analysis/2026-crypto-theft-record-year-review-min-jun-kim
- 英文：https://www.hashspring.com/en/analysis/2026-crypto-theft-record-year-review-min-jun-kim 。标题和正文为英文。
- 菲律宾语页返回 200，但标题和正文是英文，没有单独提交 IndexNow。
- 提交前 Google 对中英文两页都显示「Google 无法识别此网址」。
- 13:33:20 向 IndexNow 提交 10 个网址，返回 HTTP 200。包括这篇的中文页、英文页，以及 2026-12-25 八篇作者稿的英文页。这 8 个英文页当时复核为英文正文，此前没有单独提交。
- 15:34:37 向 Google Search Console 重新提交 sitemap.xml，返回 204。记录为待读取。上次读取仍是北京时间 2026-12-27 06:02:54。错误 0。提交成功不等于已经收录。
- 没有提交百度。没有在 Bing 站长工具提交 sitemap。
- 过程记录：`process/2026-12-27-操作过程.md`。

## 2026-12-29 18:49–19:22 数据核对

- 只读核对。线上重点页和四份 sitemap 均为 200。不带 www 的地址仍是 308。
- `sitemap.xml` 仍是 4,554 个网址。`news-sitemap.xml` 从 784 增到 970，其中菲律宾语从 20 变成 0。
- Google 在 2026-12-29 13:11:48 再次读取 `sitemap.xml`，错误 0。
- 年度盘点和 Layla 的中英文页，仍是「Google 无法识别此网址」。
- 搜索仍是 3 次点击、23 次展示。
- 2026-12-27 18:00 之后新上线 analysis 19 篇、快讯 561 条。已检查的新分析页 Google 不认识。
- 本次没有提交。过程记录：`process/2026-12-29-操作过程.md`。

## 2026-12-29 19:48–19:51 年度盘点 15 篇提交搜索引擎

- 2026-12-29 的 15 篇年度盘点，中文和英文共 30 个网址。19:48:48 核对：全部 HTTP 200，robots 为 index, follow，canonical 指向自身，都在 sitemap.xml 中。
- 15 个英文页标题和正文为英文。第 14 篇英文页已是英文。
- 15 个菲律宾语对应页为 HTTP 200，标题和正文是英文，没有单独提交。
- `/api/health` 和 `sitemap.xml` 为 HTTP 200。`sitemap.xml` 有 4,554 个网址。
- 提交前 30 个网址在 Google 均为「Google 无法识别此网址」。
- 19:50:50 向 IndexNow 提交 30 个中英文网址，返回 HTTP 200，正文为空。
- 19:51:35 向 Google Search Console 重新提交 sitemap.xml，返回 204。随后为待读取，上次读取仍是 2026-12-29 13:11:48，错误 0。
- 没有提交百度。没有在 Bing 站长工具提交。没有请求编入索引。
- 提交成功不等于已经收录。过程记录：`process/2026-12-29-年度盘点提交.md`。
- 19:53 再看：Google 已在 19:51:36 重新读取 `sitemap.xml`，isPending 为 false，错误 0。读取 sitemap 不等于文章页已经收录。
