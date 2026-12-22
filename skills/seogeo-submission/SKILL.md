---
name: seogeo-submission
description: 准备并（仅在 Johnason 确认后）执行站点向搜索引擎的提交与推送：Google Search Console、Bing Webmaster Tools、IndexNow、百度搜索资源平台。当站点修复完成、需要让搜索引擎尽快发现新的或更新的页面时使用。默认只准备提交清单，任何对外提交都必须先得到 Johnason 的明确确认。
---

# seogeo-submission：提交与推送（对外提交需人工确认）

## 通用约束

- **默认只读**：只抓取公开页面、运行只读检查脚本、读取 GSC/GA 只读数据。
- **改仓库走 PR**：任何代码改动（robots、sitemap、canonical、渲染、结构化数据等）先出 PR 或改动方案，由 Johnason 审阅后才合并上线。
- **需要 Johnason 确认的动作**：对外提交（GSC、Bing Webmaster、IndexNow、百度）、合并上线与部署、轮换或更换密钥与修改环境变量、站点间主体关系声明、对外发布内容。
- **不打印密钥**：任何密钥、令牌的值都不写进报告、日志、PR、聊天或本仓库；描述泄露问题时只写文件路径和密钥类型前缀。
- 不使用 curl | bash 之类的远程脚本安装方式；不把第三方托管服务接入我们的 GSC 授权。
- 报告中的时间统一写 UTC+8。

## 硬规则

- **任何对外提交都需要 Johnason 的明确确认**，包括：GSC 提交 sitemap、GSC 请求编入索引、Bing Webmaster 提交、IndexNow 推送、百度资源平台提交或 API 推送。
- 没有确认时，只做到「准备提交清单」并停下，把清单交给 Johnason。
- 不把 IndexNow key、百度推送 token、API 密钥写进报告、PR 或本仓库。

## 渠道

| 渠道 | 覆盖 | 做法 | 注意 |
|---|---|---|---|
| Google Search Console | Google（也是 Google AI 概览的来源） | 验证资源，提交 sitemap，对重点 URL 用「请求编入索引」 | Google 不支持 IndexNow；2023 年起 sitemap ping 接口已停用，不要调用 google.com/ping |
| Bing Webmaster Tools | Bing、Copilot、ChatGPT 搜索的重要来源之一 | 验证站点（可从 GSC 导入），提交 sitemap | 不要调用已停用的 bing.com/ping |
| IndexNow | Bing、Yandex、Naver、Seznam 等 | 站点根目录放 key 文件，内容更新后推送变更 URL | 先确认 key 文件可访问且内容匹配；Google 不参与 |
| 百度搜索资源平台 | 百度 | 验证站点，用普通收录的 API 推送、sitemap 或手动提交 | 面向中文用户的站点优先；需要百度账号 |
| RSS/Atom | 订阅者、部分聚合器 | 保持 feed 有内容、可访问 | 辅助发现渠道 |

## 步骤

1. **提交前检查**：用 seogeo-site-audit 跑一次只读检查。
   - L1 不能有 P0 级 FAIL。
   - 要提交的 URL 必须返回 200、可索引、canonical 自引用、有服务端正文。
   - 不满足时先修复（走 PR），不提交。
2. **核实渠道状态**（只读）：GSC、Bing Webmaster、百度资源平台是否已验证，sitemap 上次读取时间。未核实的写「未核实」。
3. **准备提交清单**：站点、渠道、sitemap 或 URL 列表及数量、提交原因、前置检查结果。
4. **提交 Johnason 确认**，列出清单。停下等待。
5. **确认后执行**：只执行确认范围内的渠道和 URL。
6. **记录**：写入 `reports/submissions.md`（按需创建）：时间（UTC+8）、站点、渠道、URL 数、返回结果、确认依据。
7. **跟踪**：之后的每日简报中观察 sitemap 读取时间、收录状态和最后抓取时间的变化。

## 当前三站相关注意（2026-12-22 基线）

- HashSpring：GSC 中 sitemap 最后读取于 2026-05-05，修复后需重新提交（需确认）。已有 IndexNow key 文件且可访问。seo_push.py 注释误称 IndexNow 覆盖 Google，并调用已停用的 ping 接口，修复时应改正。
- TapeSift：sitemap 于 2026-12-21 22:47 提交。先补服务端正文，再看收录变化。
- Tradingzz：sitemap 于 2026-12-21 10:13 提交。
- 三站的 Bing Webmaster、百度资源平台验证与提交状态尚未核实。
