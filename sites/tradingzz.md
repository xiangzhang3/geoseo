# Tradingzz：现状与待办

- 仓库：xiangzhang3/tradingzz（私有）
- 线上域名：https://tradingzz.com（www 308 到裸域）
- 基线日期：2026-12-22（UTC+8）。来源：`../framework/framework-v1.md` 第 5.1 节、`../reports/baseline-2026-12-22.md`、`../framework/trial-*.md`。
- 状态说明：本文件记录基线时的状态；修复进展请在「进展记录」中追加，不覆盖基线。

## 定位

AI 策略交易平台公测，纸面记录，运营方 NexEdge Technologies Limited。llms.txt 写明「independent brand」。

## 基线数据

- 脚本试跑（11:47）：PASS 24，WARN 5，FAIL 0，INFO 5，MANUAL 3。首页原始正文约 5,932 词，服务端渲染完整。
- GSC：资源 https://tradingzz.com/（siteOwner）。sitemap 于 2026-12-21 10:13 提交，132 个 URL；2026-12-07 至 12-20 共 86 次展示、0 点击。
- GSC URL 检查：首页、/strategies、/strategies/trend-grid、/share/tz14-classic-supertrend 都「已提交并编入索引」。
- 已具备：canonical 自引用；llms.txt 200 且内容完整；Organization + WebSite。

## 待办（框架 5.1）

| 优先级 | 问题 | 框架层 | 依据 | 状态 |
|---|---|---|---|---|
| P1 | /share/* 与 /strategies/* 内容重复，/share 也被编入索引 | L3 | 基线报告；复核 /share 仍自引用 canonical 且 index | 待处理：/share 的 canonical 指向对应 /strategies，或设 noindex，并从 sitemap 移除 |
| P1 | robots.txt 未声明 Sitemap | L2 | 基线报告、脚本 S01 | 待修复 |
| P2 | sitemap 无 lastmod | L1 | 基线报告、脚本 F09 | 待排期 |
| P2 | Organization 没有 sameAs | L4 | 脚本 G04 | 待排期 |
| P2 | 页脚链到 https://hashspring.com/，需 2 跳 | L6 | 基线报告、脚本 X01 | 待排期：改为 https://www.hashspring.com/ |
| P2 | http://www.tradingzz.com 需 2 跳 | L1 | 脚本 F02 | 待排期 |
| P1 | Bing Webmaster、百度资源平台验证与提交状态未核实 | L2 | 基线报告只查了 GSC | 待核实 |

## 推进位置

框架 5.2 的第 4 步。仓库改动走 PR。

## 多站点关系

是否在 Organization 中声明与 HashSpring、TapeSift 的主体关系，需要先确认品牌口径（llms.txt 写明 independent brand），并经 Johnason 确认。

## 进展记录

- （暂无）

- 2026-12-23 08:25–08:32 对外传播检查：排第二，适合用 /share 策略数据卡片做补充传播。近 90 天 GSC 展示 90 次，三站最高。只链接了 Telegram 群，没有自有 X 账号。除首页和 /share 外，多数页面声明了 summary_large_image 但没有 og:image。对外文案不提 LBank，纸面收益措辞需谨慎。详见 reports/distribution-check-2026-12-23.md。

- 2026-12-23 09:05：按 Johnason「可以直接改仓库、提交 sitemap」，在 GSC 重新提交 sitemap.xml，随后已下载，132 个 URL，错误 0。
- 2026-12-23：main 提交 `5880000`，页脚 HashSpring 链接改为 `https://www.hashspring.com/`。robots.txt 仍不声明 sitemap，因为仓库测试把「robots 不写 sitemap」定为既定方案。`/share/*` 保持自引用 canonical 并允许收录。
