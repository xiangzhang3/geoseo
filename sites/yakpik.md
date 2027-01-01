# Yakpik · SEO / GEO 检查项

| 公开页面 | 中文 | English |
| --- | --- | --- |
| 首页 | [yakpik.com](https://yakpik.com/cn) | [yakpik.ai](https://yakpik.ai/global) |
| 快讯 | [新品快讯](https://yakpik.com/cn/hunt) | [New apps](https://yakpik.ai/global/hunt) |
| 应用 | [DeepSeek](https://yakpik.com/cn/app/deepseek) | [DeepSeek](https://yakpik.ai/global/app/deepseek) |
| 专题 | [社区发现](https://yakpik.com/cn/collection/agents-in-action) | [Community picks](https://yakpik.ai/global/collection/agents-in-action) |
| 站点地图 | [sitemap.xml](https://yakpik.com/sitemap.xml) | [sitemap.xml](https://yakpik.ai/sitemap.xml) |
| 抓取声明 | [robots.txt](https://yakpik.com/robots.txt) | [robots.txt](https://yakpik.ai/robots.txt) |
| 更新订阅 | [feed.xml](https://yakpik.com/feed.xml) | [feed.xml](https://yakpik.ai/feed.xml) |

## SEO

- [ ] 分别检查两个域名的首页跳转、响应状态和不依赖 JavaScript 的正文。
- [ ] 检查规范地址是否指向对应语言的正式页面，双向 hreflang 是否一致。
- [ ] 核对每个域名的站点地图只列当前域名下的公开可索引页面，且 robots.txt 指向正确的地图。
- [ ] 抽查快讯、应用和专题之间的内链，更新日期与实际内容变化一致。
- [ ] 分开核对搜索引擎提交回执、抓取情况和实际收录结果。

## GEO

- [ ] 核对应用名称、场景、适用端和官方来源，检查中英文是否指向同一产品。
- [ ] 比较结构化数据和页面正文，检查产品类别、官方链接及更新时间。
- [ ] 分别检查中英文问答是否准确提及产品、是否引用公开原页，区分提及和可核对的引用。

## 进展记录

- 2027-01-01 约 22:00 起，部署 Google 统计，并开始百度站长。时间均为北京时间。
- 开始前，yakpik.com 和 yakpik.ai 没有 Google Analytics 标签，没有 google-site-verification，也没有 baidu-site-verification。
- 已新建 Google Analytics 媒体资源 yakpik，资源 ID 为 properties/572198804，时区 Asia/Shanghai。yakpik.com 衡量 ID 为 G-XV3HCCP88X，yakpik.ai 衡量 ID 为 G-Y0PJRD2XTT。
- 标签改动在 xiangzhang3/yakpik-hunt 拉取请求 https://github.com/xiangzhang3/yakpik-hunt/pull/53 ，分支 cursor/ga4-yakpik-hosts-96f8，提交 464547f36d18b47e05648dc2221aa6f8f73d56aa。起点是当时线上分支 yakpik/release-20270101-1000 的提交 1b3415ce。页面按主机名选择衡量 ID。
- 第一次执行因 Vercel CLI 未登录而没有部署。随后预览部署 dpl_2eDgSaqas7N31efi6gD35Zybsnd3，构建为 website/ 下 npm run publish:build，产出 demo。切换前核对：两个首页和 Read Frog 详情页为 200，两个衡量 ID 在 HTML 中，两份站点地图各 15610 个详情页，设计师首页 CSS index-DQURELkU.css 仍含 home-layout。
- 用户要求把 Google 上线后，yakpik.com 和 yakpik.ai 指向该预览部署。此前生产部署为 dpl_2YSrEuKwCSkEBB6VQmzmaLMX3ZbN。切换后两个首页和 Read Frog 详情页为 200，主机映射为 yakpik.com 使用 G-XV3HCCP88X、yakpik.ai 使用 G-Y0PJRD2XTT。两份站点地图仍各 15610 个详情页。设计师 CSS 仍在。
- 核对确认的是页面 HTML 里已有标签。没有核对 Analytics 是否已经开始收到访问。
- 百度站长未完成。浏览器当时未登录。用户选择已有百度账号，使用短信登录并请求了验证码。写这条记录时，两个域名的站点验证尚未完成，也没有部署百度验证标签或文件。百度站长验证没有成功。
- Google Search Console 验证不在这次请求范围内，这里没有完成。IndexNow 回执不等于已经收录。
- 过程记录：`process/2027-01-01-Yakpik统计与百度站长.md`。
- 2027-01-01 后续，时间均为北京时间。上一条写完后，已有百度账号登录成功。站点列表显示 tuoniao.fm 和 www.tuoniao.fm。yakpik.com 和 yakpik.ai 都不在这个账号里。
- 添加 https://yakpik.com 没有成功。点击「下一步」后出现提示「验证失败，请重试」。
- 2027-01-01 约 23:30，再次提交 https://yakpik.com 一次。百度出现安全验证，要求拖动滑块把图片转正。第一次验证失败，提示「图片未转正」。第二次尝试之后，百度再次提示「验证失败，请重试」。
- yakpik.com 没有通过第一步，因此没有尝试 yakpik.ai。添加站点流程没有进入验证方式页面。没有取得或部署百度验证 meta 标签或验证文件。没有为百度改 DNS，也没有改线上站点。
- Google Analytics 仍按上文记录保持上线。本次没有改 Analytics 的事实。
- 本条后续写于 2027-01-01 23:32。过程记录仍见 `process/2027-01-01-Yakpik统计与百度站长.md`。
