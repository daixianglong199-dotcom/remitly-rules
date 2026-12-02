# 第三方依赖

用户提供的 13 个第三方候选全部登记，其中 6 个是共用服务，7 个是监测、归因或实验服务。另从公开网页收录 3 个 Remitly 专属托管主机，均采用 `DOMAIN` 精确匹配。

| 类别 | 主机 | 审计结果 |
| --- | --- | --- |
| 专属托管 | `remitly.onelink.me` | 美区官网 iOS/Android 下载入口用这个 AppsFlyer 租户。 [美国官网](https://www.remitly.com/us/en) |
| 专属托管 | `remitly.my.site.com` | 美国帮助及联系页 CSP 指向这个 Salesforce 租户。根路径跳转后的采样为 503，聊天功能仍待验证。 [美国联系页](https://www.remitly.com/us/en/help/contact) |
| 专属托管 | `dqyag3aekzepn.cloudfront.net` | 美国帮助页的五个前端脚本直接来自这个分发，均返回 200 和 JavaScript。 [帮助页](https://www.remitly.com/us/en/help) · [脚本样本](https://dqyag3aekzepn.cloudfront.net/narwhal-assets/compressed/helpCenter_2126a5259b4dc719600a.js) |
| 共用深度链接 | `api2.branch.io` | Branch 通用 API。 [公开网页观测](https://radar.noxtica.com/p/remitly/network) |
| 共用安全服务 | `www.recaptcha.net`、`cdn.siftscience.com` | 验证码和反欺诈。CSP 的许可和请求证据分别见来源。 [公开网页 CSP](https://urlscan.io/result/019e73bf-cd8f-743e-8c9d-78a6ee468dae/) · [公开网页观测](https://radar.noxtica.com/p/remitly/network) |
| 共用页面服务 | `api.bigidcmp.cloud`、`cdn.fonts.net`、`widget.trustpilot.com` | 分别用于同意管理、字体和评论组件。 [公开网页观测](https://radar.noxtica.com/p/remitly/network) |
| 通用监测 | `sessions.bugsnag.com`、`notify.bugsnag.com`、`bam.nr-data.net` | Bugsnag 会话和错误遥测、New Relic 性能观测。 `notify.bugsnag.com` 有 CSP 证据，未在本次样本确认实际发送。 [公开网页 CSP](https://urlscan.io/result/019e73bf-cd8f-743e-8c9d-78a6ee468dae/) · [公开网页观测](https://radar.noxtica.com/p/remitly/network) |
| 通用归因与实验 | `appsflyersdk.com`、`statsig.com`、`statsigapi.net`、`statsigcdn.com` | AppsFlyer SDK 与 Statsig 实验／配置域。许可子域存在于 CSP，完整的 App SDK 请求仍待日志确认。 [公开网页 CSP](https://urlscan.io/result/019e73bf-cd8f-743e-8c9d-78a6ee468dae/) |
| 关联仍待确认 | `app-widgets-portal.remitee.net` | 美区帮助页 CSP 提及。专属租户与客户业务用途均待进一步验证。 [帮助页](https://www.remitly.com/us/en/help) |

公开来源另补查 `wa.onelink.me`、`impressions.onelink.me`、`bigidcmp.cloud`、`service.force.com`、`cdn.plaid.com`、`inquiry.withpersona.com`、`sdk.onfido.com`、`assets.onfido.com`、`applepay.cdn-apple.com` 和 `pay.google.com`，均为共用服务。 `remitly.tod8mp.net` 关联网页营销归因请求，归在监测和归因。 [帮助页](https://www.remitly.com/us/en/help) · [公开网页观测](https://radar.noxtica.com/p/remitly/network)

共用服务、监测和待确认主机沿用客户端中原有的路由策略。

后续 GitHub 规则比对还核对了 `plaid.com`、`production.plaid.com`、`secure.plaid.com`、`analytics.plaid.com`、`salesforceliveagent.com` 和 `d435v9-inapps.appsflyersdk.com`。Plaid 与 Salesforce 的共用接口和 AppsFlyer 的 SDK 归因端点均留在审计中。 [上游候选规则](https://github.com/LeiyuG/Surge/blob/01e8971c3ab1f181fb00b4a7db25b21a21665a55/rules/Remitly.list) · [Plaid](https://plaid.com/docs/api/#api-host) · [Salesforce](https://help.salesforce.com/s/articleView?id=sf.setup_domains.htm&type=5)
