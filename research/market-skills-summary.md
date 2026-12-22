# 市场 SEO / GEO Skills 调研摘要

来源：`reports/baseline-2026-12-22.md` 第一、四、五部分。调研时间 2026-12-22 11:00–11:35（UTC+8）。star 数来自 GitHub API（2026-12-22 11:13），skills.sh 安装量来自当日页面。许可证已对照本地浅克隆中的 LICENSE 文件核对。

本目录只保存结论和来源链接，**不复制任何第三方仓库的文件**。

---

## 1. 总体发现

- anthropics/skills（Anthropic 官方 skills 仓库）里没有 SEO/GEO skill，候选都来自第三方。
- 公开基准 seo-skill-bench（https://github.com/aleclindz/seo-skill-bench ，43 star，MIT）：2026-11-24 榜单前十名（含不用 skill 的基线 74.0 分）差距在 ±8 以内，14 个参赛 skill 中 10 个低于基线。
- **选型原则：优先选带确定性检查脚本、结论有证据的 skill；skill 的价值在于流程、检查脚本和覆盖面。**

## 2. SEO 方向推荐

| # | 名称 | 来源 | 热度 | 许可证 | 适用点 | 注意 |
|---|---|---|---|---|---|---|
| S1 | Claude SEO | https://github.com/AgriciDaniel/claude-seo | 36,509 star；skills.sh 254.0K | MIT | 覆盖最全：技术审计、sitemap、schema、hreflang、GEO、Bing/IndexNow、GSC/GA4；适合当知识库和全站审计框架 | 依赖 Claude Code 插件路径和子代理；上下文占用大；基准得分接近基线 |
| S2 | SEO Skills | https://github.com/Illyism/seo-skills | 2,660 star；skills.sh 43.9K | MIT | 基准第 4，缺陷检出率 71%；on-page 强调 SSR HTML、问答式 H2、HTML 表格 | 不含脚本；GSC skill 默认接第三方 LinkDR 托管 MCP，不建议用；有 parasite-and-pr、block-ai-scrapers 等偏灰色或与 GEO 目标相反的 skill，不要启用 |
| S3 | seo-ops | https://github.com/tigerless-labs/seo-ops | 992 star；skills.sh 28 | **无 LICENSE** | 30 项 SEO/GEO 结构检查，带证据的 pass/fail，适合上线验收；已在 Tradingzz 只读试跑 | **无许可证，只作内部参考，不复制、不再分发** |
| S4 | SEO Operator | https://github.com/marketingskills/seo | 12 star；skills.sh 1.4K | MIT | site-foundation-audit 零依赖确定性脚本，贴合「快速收录」；在 Tradingzz 试跑 11 项全 PASS | README 提供 curl \| bash 安装，不要这样装；与 coreyhaines31/marketingskills 同名但关系未核实；实时 GSC/GA4 走第三方 RefreshAgent |
| S5 | EveryInfra SEO Skills | https://github.com/everyinfra/seo-skills | 1,924 star；skills.sh 17 | Apache-2.0 | 对「快速提交 / 收录」最有用：IndexNow 提交器、GSC/GA4/Bing API、百度资源平台说明（zh 市场资料） | star/fork 比例异常（18 fork）；guard_hook 会写入 .claude/settings.json 和 git pre-push 钩子 |
| S6 | SuperSEO Skills | https://github.com/inhouseseo/superseo-skills | 447 star；skills.sh 2.0K | Apache-2.0 | 内容生产与改写：brief、E-E-A-T、语义差距、主题集群 | 不涉及技术收录 |

看过但未进推荐：coreyhaines31/marketingskills（67,653 star，偏方法论，基准 66.1 低于基线）、seranking/seo-skills（235 star，依赖付费 MCP）、Ryze-AI-Adgent/open-seo-mcp-claude-skills（13,084 star，实时数据需付费）、seo-skills/seo-audit-skill（1,279 star，398 条规则 CLI）。

## 3. GEO 方向推荐

| # | 名称 | 来源 | 热度 | 许可证 | 适用点 | 注意 |
|---|---|---|---|---|---|---|
| G1 | ai-seo（coreyhaines31/marketingskills 中） | https://github.com/coreyhaines31/marketingskills | 仓库 67,653 star；ai-seo 单 skill skills.sh 196.3K | MIT | GEO/AEO 方法论完整，适合作为团队方法论基线 | 以指导为主，没有检查脚本 |
| G2 | GEO-SEO Claude | https://github.com/zubair-trabzada/geo-seo-claude | 12,431 star；skills.sh 21.6K | MIT | GEO 方向 star 最多；citability、AI 爬虫、llms.txt 生成 | 最近提交在 10 月；基准 3 次未触发；README 提供 curl \| bash |
| G3 | GEO Optimizer | https://github.com/Auriti-Labs/geo-optimizer-skill | 1,534 star；skills.sh 231 | MIT | 0–100 确定性 AI 就绪度评分，可重复运行，适合三站 GEO 基线 | 分数衡量技术就绪度，不代表一定被引用 |
| G4 | Yao GEO Skills | https://github.com/yaojingang/yao-geo-skills | 962 star；skills.sh 661 | MIT | 中文原创，覆盖 DeepSeek、豆包、百度关键词 | 部分文件头写「All rights reserved」，与 MIT 不一致；采样依赖浏览器登录，注意平台条款 |
| G5 | geo-doctor | https://github.com/Fangx-AI/geo-doctor | 606 star；skills.sh 19 | MIT | 零依赖 Node，从 AI 爬虫视角检查原始 HTML、WAF 拦截（含 Baiduspider、Bytespider）、sitemap、llms.txt、JSON-LD；已在 Tradingzz 试跑 | 轻量，覆盖面有限 |
| G6 | Fire Your SEO Agency | https://github.com/leopard627/fire-your-seo-agency | 1,047 star；skills.sh 123 | MIT | 基准第 2，陷阱规避 100%，基准中表现最好的第三方 skill | 韩文为主 |

补充：deepakness/google-ai-search-optimization（147 star，**无许可证**）整理了 Google 官方 AI 搜索优化指南；seo-skills/geo-audit-skill（45 star，MIT）是确定性 GEO CLI。

## 4. 按「快速提交 / 收录」目标

| 需求 | 最有用的参考 | 说明 |
|---|---|---|
| IndexNow | kostja94/marketing-skills 的 indexnow（https://github.com/kostja94/marketing-skills ，1,203 star，skills.sh 256.1K，MIT）；EveryInfra 的 indexnow.py；claude-seo 的 seo-bing | **Google 不支持 IndexNow**。HashSpring 的 seo_push.py 注释写「IndexNow (Bing/Yandex/Google)」，这是错的 |
| Google 收录 | marketingskills/seo 的 site-foundation-audit、seo-change-monitor；claude-seo 的 seo-sitemap、seo-google；EveryInfra 的 gsc_api.py | Google 2023 年已停用 sitemap ping；HashSpring 的 seo_push.py 仍调用 google.com/ping、bing.com/ping |
| 百度收录 | EveryInfra 的 zh 市场资料（百度资源平台「普通收录」） | 其他候选基本没有百度提交说明 |
| Bing Webmaster | marketingskills/seo 的 bing-ai-visibility；claude-seo 的 seo-bing | Bing 索引是 ChatGPT 搜索和 Copilot 的重要来源之一 |
| robots / AI 爬虫 / llms.txt | seo-ops、marketingskills/seo 的 site-foundation-audit、geo-doctor、GEO-SEO Claude | 都是检查类工具，不会替你提交 |

## 5. 安全注意

- 候选仓库中**没有发现恶意指令、数据外传或隐藏的提示注入**。
- **不要用 curl \| bash 安装**（geo-seo-claude、everyinfra、marketingskills/seo、Agentic-SEO-Skill 的 README 提供这种方式）；改为克隆后人工查看再复制。
- Illyism 的 GSC skill 和 marketingskills/seo 的 live-search-console-data 会把 GSC 授权交给第三方托管服务（LinkDR、RefreshAgent）；我们已有 GSC 连接器，不需要用。
- EveryInfra 的 guard_hook 会写入 .claude/settings.json 和 git pre-push 钩子。
- 无许可证的仓库（tigerless-labs/seo-ops、deepakness/google-ai-search-optimization）只作内部参考，不复制进我们的仓库。
- 第三方 skill 一律先在本地或副本上试用，不直接安装进技能目录。

## 6. 对我们自建技能的启发

- 用确定性、零依赖、带证据的只读脚本做检查（已落地为 `framework/seogeo_check.py`）。
- 检查结果区分 PASS / WARN / FAIL / INFO / MANUAL，便于每日对比。
- 区分搜索型 AI 爬虫和训练型 AI 爬虫。
- 提交类动作与检查分开，提交必须人工确认（见 `skills/seogeo-submission/`）。
