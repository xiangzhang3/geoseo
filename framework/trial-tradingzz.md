# SEO/GEO 只读检查：https://tradingzz.com

检查时间：2026-12-22 11:47 (UTC+8)；请求数：44；sitemap URL 数：132；首页原始正文约 5932 词

汇总：INFO 5，MANUAL 3，PASS 24，WARN 5

## L1 收录基础

| ID | 优先级 | 检查项 | 结果 | 证据 |
|---|---|---|---|---|
| F01 | P0 | 首页返回 200 | PASS | https://tradingzz.com → https://tradingzz.com，HTTP 200，332ms，跳转 0 次 |
| F02 | P1 | http/https、www/裸域 统一到一个规范主机（≤1 跳） | WARN | http://www.tradingzz.com/ → HTTP 200 https://tradingzz.com/（共 2 跳，其中换主机/协议 2 跳：http://www.tradingzz.com/ → https://www.tradingzz.com/ → https://tradingzz.com/） |
| F03 | P0 | robots.txt 可访问且未封首页 | PASS | HTTP 200，40 字符 |
| F04 | P0 | 首页没有 noindex | PASS | meta robots='index, follow' X-Robots-Tag='（无）' |
| F05 | P0 | 首页 canonical 存在且指向规范主机 | PASS | canonical=https://tradingzz.com |
| F06 | P0 | 首页服务端原始 HTML 含正文（不执行 JS） | PASS | 原始 HTML 正文约 5932 词，H1=['Copy a strategy. Stop it whenever you want.']（阈值：≥150 PASS，50–149 WARN，<50 FAIL） |
| F07 | P1 | 不存在的地址返回 404/410（无软 404） | PASS | 随机不存在路径 → HTTP 404 |
| F08 | P0 | sitemap 可访问且含 URL | PASS | https://tradingzz.com/sitemap.xml HTTP 200 132 个 URL，0 个有 lastmod，urlset |
| F09 | P2 | sitemap 带 lastmod（news-sitemap 不计） | WARN | 0/132 个 URL 有 lastmod |
| F18 | P2 | sitemap 路径构成（人工对照：应收录的内容类型是否都在） | INFO | strategies/* 62，share/* 62，(home) 1，about 1，strategies 1，signals 1，copy 1，waitlist 1，referral 1，announcements 1 |
| F10 | P1 | sitemap 中的 URL 都在规范主机上 | PASS | 全部在 tradingzz.com |
| F11 | P2 | 同一 sitemap 内无重复 URL | PASS | 各 sitemap 内重复数：[0]（不同 sitemap 之间重复列出同一 URL 属正常，不计） |
| F12 | P0 | sitemap 抽样页面返回 200（12 个） | PASS | 全部 200 |
| F13 | P0 | sitemap 抽样页面未被 robots 禁止 | PASS | 无 |
| F14 | P1 | sitemap 抽样页面没有 noindex | PASS | 无 |
| F15 | P1 | 抽样页面 canonical 自引用 | PASS | 全部自引用 |
| F16 | P0 | 抽样页面服务端原始 HTML 含正文（≥80 词） | PASS | 全部达标 |
| F17 | P0 | 没有以 200 返回的故障/加载中页面（软故障） | PASS | 未发现 |

## L2 提交与推送（只查前置条件）

| ID | 优先级 | 检查项 | 结果 | 证据 |
|---|---|---|---|---|
| S01 | P1 | robots.txt 声明 Sitemap | WARN | robots.txt 中没有 Sitemap 行 |
| S02 | P2 | IndexNow key 文件 | INFO | 未提供 --indexnow-key，未检查 |
| S03 | P1 | GSC / Bing Webmaster / 百度资源平台 验证与 sitemap 提交状态 | MANUAL | 需在各平台后台或 GSC 只读接口查看；脚本不访问、不提交 |
| S04 | P2 | RSS/Atom（可选的分发与发现渠道） | INFO | 未发现 RSS/Atom |

## L3 内容与结构

| ID | 优先级 | 检查项 | 结果 | 证据 |
|---|---|---|---|---|
| C01 | P1 | 标题唯一 | PASS | 无重复 |
| C02 | P1 | 有 meta description | PASS | 全部有 |
| C03 | P2 | 每页恰好一个 H1 | PASS | 全部恰好一个 |
| C04 | P1 | 页面有服务端内链（<a href>） | PASS | 各页内链数 最少 18 / 最多 275 |
| C05 | P2 | 首页 hreflang（多语言） | INFO | 首页没有 hreflang；html lang=en |
| C07 | P1 | JSON-LD 结构化数据存在且可解析 | PASS | 首页 1 块，解析错误 0；全站抽样出现的类型：['Organization', 'WebPage', 'WebSite'] |

## L4 GEO / AI 引用

| ID | 优先级 | 检查项 | 结果 | 证据 |
|---|---|---|---|---|
| G04 | P1 | Organization 实体与 sameAs | WARN | 首页 Organization 1 个，sameAs=无 |
| G01 | P0 | robots.txt 放行搜索型与 AI 搜索型爬虫 | PASS | 全部放行：Googlebot, Bingbot, Baiduspider, OAI-SearchBot, ChatGPT-User, PerplexityBot, Claude-SearchBot |
| G02 | P2 | robots.txt 对 AI 训练型爬虫的态度（策略选择，非对错） | INFO | 全部放行；训练型爬虫是否放行由你们决定，不影响 AI 搜索引用 |
| G03 | P0 | 用爬虫 UA 请求首页未被拦截（WAF/CDN 层） | PASS | Googlebot:200 Bingbot:200 Baiduspider:200 OAI-SearchBot:200 ChatGPT-User:200 PerplexityBot:200 Claude-SearchBot:200 GPTBot:200 ClaudeBot:200 Bytespider:200（伪造 UA 探测，仅供参考） |
| G05 | P2 | llms.txt 存在且为文本 | PASS | HTTP 200，2548 字符，开头：# Tradingzz |
| G06 | P1 | 可引用内容结构（定义句、问答式小标题、表格、数据与日期、来源） | MANUAL | 需人工抽看核心页面；脚本不判断内容质量 |

## L5 监测与迭代

| ID | 优先级 | 检查项 | 结果 | 证据 |
|---|---|---|---|---|
| M01 | P1 | GSC 收录、展示、点击；GA 自然搜索与 AI 引荐流量 | MANUAL | 需 GSC/GA 只读数据，脚本不获取 |

## L6 多站点关系

| ID | 优先级 | 检查项 | 结果 | 证据 |
|---|---|---|---|---|
| X01 | P2 | 指向兄弟站点的链接 | WARN | https://tapesift.com/（出现于 13 个抽样页，follow，0 跳）；https://hashspring.com/（出现于 13 个抽样页，follow，2 跳）；有跳转：['https://hashspring.com/ → 2 跳到 https://www.hashspring.com/en'] |
| X02 | P0 | 没有跨域 canonical（禁止强绑定） | PASS | 首页 canonical 在本站 |
