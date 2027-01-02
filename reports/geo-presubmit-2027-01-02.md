# 提交前只读 GEO 检查（2027-01-02）

时间均为北京时间（UTC+8）。检查时间：2027-01-02 12:49–12:53。

## 依据

- 2027-01-02 12:47–12:48，Johnason 回复「根据你的建议，可以」，随后「执行」。
- 确认的建议：把 geo-doctor 这类只读检查加到提交前。检查页面返回 200、原始页面有正文、AI 搜索爬虫没被挡住、llms.txt 和网站内容一致，然后再提交。这一步不改页面。
- 本次只做读取。没有改任何产品站点或产品仓库，没有向 Google、Bing、IndexNow 或百度提交任何内容，也没有改 Yakpik。

## 检查方法

- 用 curl 和 Node 的 fetch 请求首页、robots.txt、sitemap.xml、llms.txt，逐跳记录跳转和最终状态。
- 原始 HTML 不执行 JavaScript。去掉 script、style、noscript、svg、template 和标签后，统计可见文字的字符数、英文词数和汉字数，并摘录片段。
- 解析 robots.txt，判断 GPTBot、OAI-SearchBot、ChatGPT-User、ClaudeBot、PerplexityBot、Google-Extended、Bytespider、Baiduspider 对首页路径是否被允许。
- 用上述 8 个爬虫的 User-Agent 字符串请求首页，记录状态码。这是伪造的标识，只说明服务器对这个字符串的响应，不能证明真实的 AI 爬虫来过。
- 读取 llms.txt，核对标题和品牌，逐个请求其中列出的网址，并检查是否提到兄弟站点。
- 另外用 geo-doctor 3.4（inspect-site.mjs，只发 GET）跑了一遍，结果与上述检查一致。原始证据在本地 `/workspace/seogeo-reports/geo-presubmit-2027-01-02/`。

## 1. 首页、robots.txt、sitemap.xml、llms.txt 状态

| 域名 | 首页 | robots.txt | sitemap.xml | llms.txt |
|---|---|---|---|---|
| www.hashspring.com | 301 → /en，最终 200 | 200 | 200，4,554 个 loc | 200，text/plain |
| tapesift.com | 200，无跳转 | 200 | 200，71 个 loc | 200，text/plain |
| tradingzz.com | 200，无跳转 | 200 | 200，132 个 loc | 200，text/plain |
| yakpik.com | 200，无跳转 | 200 | 200，15,972 个 loc | 200，text/plain |
| yakpik.ai | 200，无跳转 | 200 | 200，16,304 个 loc | 200，text/plain |

HashSpring 根路径 301 跳到 /en 是原有的语言跳转，最终页面 200。

## 2. 原始 HTML 是否有正文

| 域名 | 可见字符 | 英文词 | 汉字 | 判断 | 摘录 |
|---|---|---|---|---|---|
| www.hashspring.com/en | 约 13,700 | 约 2,180 | 0 | 有正文 | “PINNED ANALYSIS The Four-Quarter Rhythm of Bitcoin, Ethereum, and SOL … Viewed over the full year, Bitcoin seemed to have been falling all along.” |
| tapesift.com | 约 310 | 约 46 | 0 | 正文很少，主要内容靠脚本生成 | “Crypto, US stock and ETF watchlists TapeSift… Track crypto, US stocks and ETFs on one watchlist. Compare charts, read market news…” |
| tradingzz.com | 约 35,600 | 约 5,800 | 11 | 有正文 | “You sleep, zz. I'll trade. Copy a strategy. Stop it whenever you want. Tradingzz is a paper record of crypto st…” |
| yakpik.com | 约 3,900 | 约 240 | 约 1,930 | 有正文 | “发现 AI 应用 按用途发现 AI 应用，查看产品官网、编辑精选和创始人访谈。应用 播客内容生成器 · …” |
| yakpik.ai | 约 8,200 | 约 1,240 | 21 | 有正文 | “Discover AI apps Find AI apps by task, browse official product links and explore editorial picks and founder interviews.” |

TapeSift 首页原始 HTML 里，主区域只有标题和一个 “TapeSift…” 占位，下面有一段说明、来源链接和栏目导航。geo-doctor 统计的可见字符约 267，结论相同。

## 3. AI 搜索爬虫是否被挡

robots.txt：五个域名都只有 `User-agent: *` 一组，并写了 `Allow: /`。HashSpring 禁止 /api/、/admin/、/s/；Tradingzz、yakpik.com、yakpik.ai 禁止 /api/。没有任何一组单独针对上述 8 个爬虫，首页路径对 8 个爬虫都允许。

用爬虫 User-Agent 请求首页：

| 域名 | GPTBot | OAI-SearchBot | ChatGPT-User | ClaudeBot | PerplexityBot | Google-Extended | Bytespider | Baiduspider |
|---|---|---|---|---|---|---|---|---|
| www.hashspring.com | 301→200 | 301→200 | 301→200 | 301→200 | 301→200 | 301→200 | 301→200 | 301→200 |
| tapesift.com | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| tradingzz.com | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| yakpik.com | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| yakpik.ai | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |

每个爬虫标识拿到的原始正文长度与普通请求相同。说明：伪造的 User-Agent 只表示服务器对这个字符串返回了什么，不代表真实的 AI 爬虫访问过，也不能排除对方按 IP 另行判断。

## 4. llms.txt 是否可读、是否与网站一致

| 域名 | 标题 / 品牌 | 列出的网址 | 兄弟站点 |
|---|---|---|---|
| www.hashspring.com | “# HashSpring”，与首页品牌一致 | 11 个绝对网址最终都是 200（根路径经 301 到 /en）；文中列出的 /en、/zh、/fil 下 flashnews、analysis、market、trending、about 共 15 个路径也都是 200 | 未提到其他站点 |
| tapesift.com | “# TapeSift”，与首页品牌一致 | 14 个网址都是 tapesift.com，全部 200 | 未提到其他站点 |
| tradingzz.com | “# Tradingzz”，写明 independent brand | 9 个 tradingzz.com 网址和 1 个 Telegram 链接，全部 200 | 未提到其他站点，llms.txt 中没有 LBank |
| yakpik.com | “# Yakpik”，中文站说明 | 去掉句末中文句号后，列出的网址全部 200；https://yakpik.com/llms-full.txt 为 200 | 写有“英文站见 https://yakpik.ai/llms.txt”，该地址 200 |
| yakpik.ai | “# Yakpik”，英文站说明 | 列出的网址全部 200；https://yakpik.ai/llms-full.txt 为 200 | 写有“The Chinese site is https://yakpik.com/llms.txt”，该地址 200 |

说明：自动提取 yakpik.com 的 llms.txt 网址时，曾把句末的“。”算进网址，得到两个 404。去掉句号后重新请求，https://yakpik.ai/llms.txt 和 https://yakpik.com/llms-full.txt 都是 200，不是失效链接。

按既有约定，站点之间只做轻绑定。本次不建议跨域 canonical、复制内容、llms.txt 互相提及或批量互链。Yakpik 两个域名的 llms.txt 已经互相指向对方的 llms.txt，这里只记录现状，不建议扩展。

## 5. Yakpik 根路径和 Google 验证标记

- https://yakpik.com/ 直接返回 200，没有跳转。两个 google-site-verification 标记都在，两个 baidu-site-verification 标记也都在。
- https://yakpik.ai/ 直接返回 200，没有跳转。两个 google-site-verification 标记都在，两个 baidu-site-verification 标记也都在。
- 本次没有改 Yakpik。页面上有百度标记，不等于百度站长已经验证通过；百度验证由另一项工作继续处理，本次没有介入。

## 结论

五个域名的首页（HashSpring 经 301 后）、robots.txt、sitemap.xml、llms.txt 都能打开。robots.txt 没有挡住所检查的 AI 搜索爬虫，用这些爬虫标识请求首页都得到 200。llms.txt 的品牌与网站一致，列出的网址没有失效。HashSpring、Tradingzz、Yakpik 两个域名的首页原始 HTML 有正文。TapeSift 首页原始 HTML 正文很少。

从这次检查看，没有发现会阻止提交的 GEO 问题。本次没有执行任何提交。

## 值得讨论的建议（均未实施）

1. **建议讨论：TapeSift 首页原始正文偏少。** 不执行脚本时只有约 46 个英文词，主要内容靠脚本生成，AI 爬虫直接读到的内容有限。此前的 TapeSift 草稿 PR #14 涉及服务端正文，仍需先看预览并确认后再决定，本次没有处理。
2. **建议讨论：Tradingzz 首页原始 HTML 的 Venues 区域把 LBank 列为交易场所之一**，与 Binance、OKX、Bybit、Bitget、BingX、Pionex 并列，页面可见文字中出现 “LBank Signals”。Tradingzz 的 llms.txt 没有提到 LBank，并写明是 independent brand。既有约定是 Tradingzz 保持独立、对外不提 LBank。这是否需要调整，请 Johnason 决定；本次没有改动。
3. **记录，不建议改：Yakpik 两个 llms.txt 互相提到对方。** 按轻绑定约定，不建议增加更多互相提及或互链。

以下未确认的 GEO 方案内容本次没有实施：Yakpik 标题改写、/fil/about 翻译、每日简报新增 GEO 部分。
