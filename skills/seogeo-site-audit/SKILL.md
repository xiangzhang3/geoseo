---
name: seogeo-site-audit
description: 对一个网站做只读 SEO/GEO 检查。运行 framework/seogeo_check.py，解读 PASS/WARN/FAIL/INFO/MANUAL 结果，结合 GSC 只读数据，按 P0/P1/P2 排序输出问题清单和修复建议。当需要检查某个产品站点能否被搜索引擎和 AI 搜索抓取、收录或引用，或上线后做回归检查时使用。只读，不提交，不改仓库。
---

# seogeo-site-audit：单站只读 SEO/GEO 检查

## 通用约束

- **默认只读**：只抓取公开页面、运行只读检查脚本、读取 GSC/GA 只读数据。
- **改仓库走 PR**：任何代码改动（robots、sitemap、canonical、渲染、结构化数据等）先出 PR 或改动方案，由 Johnason 审阅后才合并上线。
- **需要 Johnason 确认的动作**：对外提交（GSC、Bing Webmaster、IndexNow、百度）、合并上线与部署、轮换或更换密钥与修改环境变量、站点间主体关系声明、对外发布内容。
- **不打印密钥**：任何密钥、令牌的值都不写进报告、日志、PR、聊天或本仓库；描述泄露问题时只写文件路径和密钥类型前缀。
- 不使用 curl | bash 之类的远程脚本安装方式；不把第三方托管服务接入我们的 GSC 授权。
- 报告中的时间统一写 UTC+8。

## 输入

- 站点域名或首页 URL（用规范主机，例如 www.hashspring.com）。
- 可选：兄弟站域名（逗号分隔，用于 L6 多站点检查）、IndexNow key、额外要检查的路径（例如数据驱动页面 /en/analysis）、上一次的检查 JSON（用于对比）。

## 步骤

1. **登记**：记录产品名、规范主机、检查时间（UTC+8）。
2. **运行只读脚本**（只发 GET，不提交任何内容）：
   ```bash
   python3 framework/seogeo_check.py <域名> --siblings <兄弟站域名> [--indexnow-key <KEY>] [--paths <额外路径>] --out <输出目录>/<站点>-<YYYY-MM-DD>
   ```
   - 输出 `<前缀>.md` 和 `<前缀>.json`。
   - 数据驱动的页面（资讯列表、行情、策略快照）用 `--paths` 加入；如果怀疑不稳定，隔一段时间再跑一次，对比两次结果。
3. **解读结果**，按六层看：
   - L1 收录基础：状态码、主机规范化、robots、noindex、canonical、服务端正文、404、软故障页（F17）、sitemap 覆盖与 lastmod。
   - L2 提交前置条件：robots 是否声明 sitemap（S01）、IndexNow key 文件（S02）、RSS（S04）。S03 是 MANUAL。
   - L3 内容与结构：标题、描述、H1、内链、JSON-LD、hreflang。
   - L4 GEO：AI 搜索爬虫放行（G01）、WAF 拦截（G03）、llms.txt（G05）、Organization/sameAs（G04）、可引用内容结构（G06，人工）。
   - L5 监测：M01 为 MANUAL，需要 GSC/GA 数据。
   - L6 多站点：兄弟站链接是否直达（X01）、是否有跨域 canonical（X02）。
4. **补充只读数据**：
   - GSC（只读接口）：sitemap 状态、抽查关键 URL 的收录状态和最后抓取时间、展示和点击。sitemap 列表里的 indexed 字段不可靠，以 URL 检查为准。
   - 如已接入 GA：自然搜索访问、来自 AI 产品（chatgpt.com、perplexity.ai 等）的引荐。
   - 人工抽看核心页面的可引用结构（G06）。
   - 如有仓库访问权限，只读检查是否有硬编码密钥；只报告文件路径和类型，不输出值。
5. **排序**：按框架第 3 节的优先级规则给每个问题定级：
   - **P0**：阻止收录、让搜索引擎看到错误内容，或安全问题（首页非 200、noindex、robots 封禁、服务端无正文、软故障页 200、AI 搜索爬虫被拦截、跨域 canonical、密钥泄露）。
   - **P1**：影响收录效率、提交或 AI 理解（sitemap 缺内容、robots 未声明 sitemap、canonical 不自引用、llms.txt 报错、缺 Organization、跳转链过长）。
   - **P2**：优化项（lastmod、H1、OG、llms.txt 内容、互链小修）。
   - 同级内先处理影响页面多的问题。脚本给出的优先级是默认值，结合影响面可调整，并写明理由。
6. **对比**：如有上一次的 JSON，列出新增、消失、状态变化的检查项。
7. **输出报告**（中文），结构如下：
   - 汇总：PASS/WARN/FAIL/INFO/MANUAL 数量，与上次对比。
   - 问题清单：站点、问题、框架层、优先级、证据（检查项 ID 或 GSC 状态）、建议做法。
   - 建议动作：每条标明是否需要 PR、是否需要 Johnason 确认。
   - 局限：爬虫 UA 探测只反映对该 UA 字符串的响应；抽样检查；词数是粗略估算；内容质量和 GSC/GA 数据需人工或连接器补充。

## 输出位置

- 检查结果：建议放在 `reports/checks/<站点>-<YYYY-MM-DD>.md/.json`（目录按需创建）。
- 站点现状与待办同步到 `sites/<站点>.md`。

## 参考

- `framework/framework-v1.md`：六层模型、优先级规则、确认动作清单。
- `framework/checklist-v1.md`：逐项清单。
- `framework/trial-*.md`：三站试跑示例。
