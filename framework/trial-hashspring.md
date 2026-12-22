# SEO/GEO 只读检查：https://www.hashspring.com

检查时间：2026-12-22 11:45 (UTC+8)；请求数：62；sitemap URL 数：219；首页原始正文约 1400 词

汇总：FAIL 1，INFO 4，MANUAL 3，PASS 28，WARN 2

## L1 收录基础

| ID | 优先级 | 检查项 | 结果 | 证据 |
|---|---|---|---|---|
| F01 | P0 | 首页返回 200 | PASS | https://www.hashspring.com → https://www.hashspring.com/en，HTTP 200，554ms，跳转 1 次 |
| F02 | P1 | http/https、www/裸域 统一到一个规范主机（≤1 跳） | WARN | http://hashspring.com/ → HTTP 200 https://www.hashspring.com/en（共 3 跳，其中换主机/协议 2 跳：http://hashspring.com/ → https://hashspring.com/ → https://www.hashspring.com/ → https://www.hashspring.com/en） |
| F03 | P0 | robots.txt 可访问且未封首页 | PASS | HTTP 200，520 字符 |
| F04 | P0 | 首页没有 noindex | PASS | meta robots='index, follow, max-video-preview:-1, max-image-preview:large, max-snippet:-1' X-Robots-Tag='（无）' |
| F05 | P0 | 首页 canonical 存在且指向规范主机 | PASS | canonical=https://www.hashspring.com/en |
| F06 | P0 | 首页服务端原始 HTML 含正文（不执行 JS） | PASS | 原始 HTML 正文约 1400 词，H1=['HashSpring Live']（阈值：≥150 PASS，50–149 WARN，<50 FAIL） |
| F07 | P1 | 不存在的地址返回 404/410（无软 404） | PASS | 随机不存在路径 → HTTP 404 |
| F08 | P0 | sitemap 可访问且含 URL | PASS | https://www.hashspring.com/sitemap.xml HTTP 200 201 个 URL，201 个有 lastmod，urlset；https://www.hashspring.com/news-sitemap.xml HTTP 200 150 个 URL，0 个有 lastmod，urlset |
| F09 | P2 | sitemap 带 lastmod（news-sitemap 不计） | PASS | 201/201 个 URL 有 lastmod |
| F18 | P2 | sitemap 路径构成（人工对照：应收录的内容类型是否都在） | INFO | flash/* 168，category/* 33，(home) 3，flashnews 3，market 3，analysis 3，about 3，trending 3 |
| F10 | P1 | sitemap 中的 URL 都在规范主机上 | PASS | 全部在 www.hashspring.com |
| F11 | P2 | 同一 sitemap 内无重复 URL | PASS | 各 sitemap 内重复数：[0, 0]（不同 sitemap 之间重复列出同一 URL 属正常，不计） |
| F12 | P0 | sitemap 抽样页面返回 200（14 个） | PASS | 全部 200 |
| F13 | P0 | sitemap 抽样页面未被 robots 禁止 | PASS | 无 |
| F14 | P1 | sitemap 抽样页面没有 noindex | PASS | 无 |
| F15 | P1 | 抽样页面 canonical 自引用 | PASS | 全部自引用 |
| F16 | P0 | 抽样页面服务端原始 HTML 含正文（≥80 词） | PASS | 全部达标 |
| F17 | P0 | 没有以 200 返回的故障/加载中页面（软故障） | WARN | https://www.hashspring.com/en/analysis（可见文字含「are loading」，约 289 词） |

## L2 提交与推送（只查前置条件）

| ID | 优先级 | 检查项 | 结果 | 证据 |
|---|---|---|---|---|
| S01 | P1 | robots.txt 声明 Sitemap | PASS | 声明：https://www.hashspring.com/sitemap.xml, https://www.hashspring.com/news-sitemap.xml |
| S02 | P1 | IndexNow key 文件可访问且内容等于 key | PASS | /hashspring2026indexnow.txt → HTTP 200，内容匹配 |
| S03 | P1 | GSC / Bing Webmaster / 百度资源平台 验证与 sitemap 提交状态 | MANUAL | 需在各平台后台或 GSC 只读接口查看；脚本不访问、不提交 |
| S04 | P2 | RSS/Atom（可选的分发与发现渠道） | INFO | https://www.hashspring.com/en/feed.xml（30 条）；https://www.hashspring.com/zh/feed.xml（30 条）；https://www.hashspring.com/fil/feed.xml（30 条） |

## L3 内容与结构

| ID | 优先级 | 检查项 | 结果 | 证据 |
|---|---|---|---|---|
| C06 | P1 | sitemap 中 hreflang alternate 的语言与目标路径语言一致 | PASS | 300 个 alternate，0 个不一致 |
| C01 | P1 | 标题唯一 | PASS | 无重复 |
| C02 | P1 | 有 meta description | PASS | 全部有 |
| C03 | P2 | 每页恰好一个 H1 | PASS | 全部恰好一个 |
| C04 | P1 | 页面有服务端内链（<a href>） | PASS | 各页内链数 最少 22 / 最多 55 |
| C05 | P1 | 首页 hreflang（多语言） | PASS | 4 个：['en', 'zh', 'fil', 'x-default'] |
| C07 | P1 | JSON-LD 结构化数据存在且可解析 | PASS | 首页 2 块，解析错误 0；全站抽样出现的类型：['BreadcrumbList', 'CollectionPage', 'ImageObject', 'ListItem', 'NewsArticle', 'Organization', 'SearchAction', 'WebPage', 'WebSite'] |

## L4 GEO / AI 引用

| ID | 优先级 | 检查项 | 结果 | 证据 |
|---|---|---|---|---|
| G04 | P1 | Organization 实体与 sameAs | PASS | 首页 Organization 1 个，sameAs=['https://twitter.com/hashspring'] |
| G01 | P0 | robots.txt 放行搜索型与 AI 搜索型爬虫 | PASS | 全部放行：Googlebot, Bingbot, Baiduspider, OAI-SearchBot, ChatGPT-User, PerplexityBot, Claude-SearchBot |
| G02 | P2 | robots.txt 对 AI 训练型爬虫的态度（策略选择，非对错） | INFO | 全部放行；训练型爬虫是否放行由你们决定，不影响 AI 搜索引用 |
| G03 | P0 | 用爬虫 UA 请求首页未被拦截（WAF/CDN 层） | PASS | Googlebot:200 Bingbot:200 Baiduspider:200 OAI-SearchBot:200 ChatGPT-User:200 PerplexityBot:200 Claude-SearchBot:200 GPTBot:200 ClaudeBot:200 Bytespider:200（伪造 UA 探测，仅供参考） |
| G05 | P1 | llms.txt 存在且为文本 | FAIL | HTTP 500（服务器错误） |
| G06 | P1 | 可引用内容结构（定义句、问答式小标题、表格、数据与日期、来源） | MANUAL | 需人工抽看核心页面；脚本不判断内容质量 |

## L5 监测与迭代

| ID | 优先级 | 检查项 | 结果 | 证据 |
|---|---|---|---|---|
| M01 | P1 | GSC 收录、展示、点击；GA 自然搜索与 AI 引荐流量 | MANUAL | 需 GSC/GA 只读数据，脚本不获取 |

## L6 多站点关系

| ID | 优先级 | 检查项 | 结果 | 证据 |
|---|---|---|---|---|
| X01 | P2 | 指向兄弟站点的链接 | INFO | https://tapesift.com/（出现于 15 个抽样页，follow，0 跳）；https://tradingzz.com/（出现于 15 个抽样页，follow，0 跳） |
| X02 | P0 | 没有跨域 canonical（禁止强绑定） | PASS | 首页 canonical 在本站 |
