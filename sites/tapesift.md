# TapeSift：现状与待办

- 仓库：xiangzhang3/tapesift（私有）
- 线上域名：https://tapesift.com（www 跳到裸域）
- 基线日期：2026-12-22（UTC+8）。来源：`../framework/framework-v1.md` 第 5.1 节、`../reports/baseline-2026-12-22.md`、`../framework/trial-*.md`。
- 状态说明：本文件记录基线时的状态；修复进展请在「进展记录」中追加，不覆盖基线。

## 定位

跨市场（加密、美股、ETF、RWA）自选与新闻观察工具。

## 基线数据

- 脚本试跑（11:46）：PASS 23，WARN 5，FAIL 1，INFO 5，MANUAL 3。首页原始正文约 46 词。
- GSC：资源 https://tapesift.com/（siteOwner）。sitemap 于 2026-12-21 22:47 提交，71 个 URL；过去一年几乎没有展示。
- GSC URL 检查：首页「已提交并编入索引」，最后抓取 2026-12-22 09:58；/stocks、/methodology、/news 都是「已发现 - 尚未编入索引」。
- 已具备：robots 声明 sitemap；canonical 自引用；llms.txt 200 且内容完整。

## 待办（框架 5.1）

| 优先级 | 问题 | 框架层 | 依据 | 状态 |
|---|---|---|---|---|
| P0 | 首页和多数内页原始 HTML 正文很少，内容依赖 JS | L1 | 基线报告；脚本 F06、F16 | 待修复：给首页和主要内页（markets、stocks、news、charts 等）增加服务端正文和内链 |
| P1 | /stocks、/methodology、/news 在 GSC 为「已发现 - 尚未编入索引」 | L1 / L2 | 基线报告 | 待服务端正文修复后观察 |
| P1 | 没有 Organization 结构化数据（只有 WebSite） | L4 | 基线报告、脚本 G04 | 待补 |
| P2 | sitemap 无 lastmod | L1 | 脚本 F09 | 待排期 |
| P2 | http://www.tapesift.com 需 2 跳 | L1 | 脚本 F02 | 待排期 |
| P2 | 链到 https://www.hashspring.com/ 需 1 跳 | L6 | 脚本 WARN | 待排期：改为直达规范地址 |
| P1 | Bing Webmaster、百度资源平台验证与提交状态未核实 | L2 | 基线报告只查了 GSC | 待核实 |

## 推进位置

框架 5.2 的第 3 步，在 HashSpring 修复之后。仓库改动走 PR。

## 进展记录

- （暂无）

- 2026-12-23 08:25–08:32 对外传播检查：不适合作为推特传播入口。首页原始 HTML 可见约 56 个词，内容依赖 JS；og:image 是 512×512 方形 logo，没有 twitter:card；近 90 天 GSC 展示 0。适合作为 HashSpring 帖子里的行情承接工具。详见 reports/distribution-check-2026-12-23.md。

- 2026-12-23 09:05：在 GSC 重新提交 sitemap.xml，随后已下载，71 个 URL，错误 0。复查 `/stocks`、`/news`、`/methodology`，收录状态都是「已发现 - 尚未编入索引」，线上 200。
