# seogeo-kit：自有 SEO / GEO 操作过程、框架与技能

本目录整理我们为各个产品站点做 SEO（搜索引擎优化）和 GEO（生成式引擎优化，即被 ChatGPT、Perplexity、Google AI 概览等 AI 搜索收录和引用）的操作过程、框架、检查工具和技能草稿。目标是以后直接作为独立仓库的初始内容；目前只在本地，**尚未创建仓库，也没有推送**。

当前覆盖三个产品：

| 产品 | 域名 | 仓库 |
|---|---|---|
| HashSpring | www.hashspring.com | xiangzhang3/hashspring（公开） |
| TapeSift | tapesift.com | xiangzhang3/tapesift（私有） |
| Tradingzz | tradingzz.com | xiangzhang3/tradingzz（私有） |

## 目录说明

```
seogeo-kit/
├── README.md                         本说明
├── framework/
│   ├── framework-v1.md               自有 SEO/GEO 框架 v1（六层模型、优先级、分阶段流程、三站问题映射）
│   ├── checklist-v1.md               配套检查清单，每个产品一份逐项勾选
│   ├── seogeo_check.py               自写只读检查脚本（Python 标准库，只发 GET）
│   └── trial-<站点>.md / .json        三站试跑结果（2026-12-22 11:45–11:47）
├── reports/
│   ├── baseline-2026-12-22.md        市场 skills 调研 + 三站收录现状 + 互绑建议（每日简报的基线）
│   └── distribution-check-2026-12-23.md  三站对外传播（推特等社媒）优先级检查
├── process/
│   ├── 2026-12-22-操作过程.md         按时间顺序记录当天每一步的输入、做法、产出和结论
│   └── 2026-12-23-操作过程.md         三站对外传播优先级检查与同步到仓库
├── research/
│   └── market-skills-summary.md      市场 SEO/GEO skills 调研摘要（推荐、来源 URL、许可证、安全注意）
├── skills/                           我们自己的技能草稿（Agent Skills 格式，SKILL.md）
│   ├── seogeo-site-audit/            单站只读 SEO/GEO 检查，结果按 P0/P1/P2 排序
│   ├── seogeo-daily-brief/           三站每日简报流程
│   ├── seogeo-new-product-onboarding/ 新产品从零到被收录的接入流程
│   └── seogeo-submission/            提交与推送准备；对外提交需 Johnason 确认
└── sites/
    ├── hashspring.md                 HashSpring 现状与待办
    ├── tapesift.md                   TapeSift 现状与待办
    └── tradingzz.md                  Tradingzz 现状与待办
```

## 怎么用于新产品

1. 按 `skills/seogeo-new-product-onboarding/SKILL.md` 登记产品，复制 `framework/checklist-v1.md` 建一份 `sites/<产品>.md`。
2. 用 `skills/seogeo-site-audit/SKILL.md` 跑基线：
   ```bash
   python3 framework/seogeo_check.py <域名> --siblings <兄弟站域名，逗号分隔> --out reports/checks/<产品>-<日期>
   ```
   脚本需要 Python 3，只用标准库。
3. 按框架 v1 的顺序推进：先修 L1 收录基础，再做 L2 提交，然后 L3 内容、L4 GEO，最后 L5 持续监测。
4. 需要提交时按 `skills/seogeo-submission/SKILL.md` 准备清单，确认后再执行。
5. 纳入 `skills/seogeo-daily-brief/SKILL.md` 的每日简报。
6. 把有效做法写回 `framework/`，更新版本号。

## 约束

- 默认只读。
- 改产品仓库走 PR，由 Johnason 审阅。
- 对外提交（GSC、Bing、IndexNow、百度）、合并上线、轮换密钥需 Johnason 确认。
- 不在任何文件中写出密钥值。
- 不复制第三方 skill 仓库；tigerless-labs/seo-ops 无许可证，只作内部参考。

## 待补

- 技能目前是草稿，尚未安装到任何技能目录，也未在实际执行中验证。
- 框架 v1 仍是草案，按执行结果迭代。
- 许可证：本仓库将来公开还是私有、采用什么许可证，待决定。
- 历史每日简报、提交记录表、AI 问题集与引用记录表尚未建立。
