# Remitly US 分流规则

适用于 Remitly 美国站及其 iOS、Android App 的域名规则。当前版本从 93 个审计域名中保留 8 条规则，另有 24 个具体主机已被上级后缀覆盖，包括 `api.remitly.io`、`cardpayments.remitly.io` 和 `media.remitly.io`。需要补查的 App 流程见下表。

| 客户端 | 规则文件 | 订阅方式 |
| --- | --- | --- |
| Loon | [Remitly.list](Remitly.list) | 在订阅规则中添加这一份 Raw 文件，选择自己的策略 |
| Surge | [Surge/Remitly.list](Surge/Remitly.list) | 在 `[Rule]` 中用 `RULE-SET,<Raw URL>,<策略>` 引用 |
| Clash Verge Rev / Mihomo | [Clash/Remitly.yaml](Clash/Remitly.yaml) | 以 `type: http`、`behavior: classical`、`format: yaml` 定义 rule provider，再用 `RULE-SET,Remitly,<策略>` 引用 |

[Loon/Remitly.list](Loon/Remitly.list) 是根目录文件的相同副本。Loon 订阅其中任意一个即可。Loon 本地规则与插件规则的匹配优先级见官方文档。 [Loon 规则说明](https://nsloon.app/docs/Rule/)

### Mihomo 引用示例

把 `REMITLY_RAW_URL` 换成 `Clash/Remitly.yaml` 的 Raw URL，把 `已有策略组` 换成自己的策略组名称。示例用于说明字段，合并时使用配置中原有的 `rule-providers` 和 `rules` 区段。

```yaml
rule-providers:
  Remitly:
    type: http
    behavior: classical
    format: yaml
    url: "REMITLY_RAW_URL"
    path: ./ruleset/Remitly.yaml
    interval: 86400
rules:
  - RULE-SET,Remitly,已有策略组
```

### 已验证的用途

| 功能 | 证据与验证范围 |
| --- | --- |
| 美区网页和静态资源 | 官网、帮助页、联系页与部分官网脚本已读取。公开网页请求记录也显示 API 和静态资源主机。 |
| 注册及登录 | 已检查美区公开入口和页面依赖。凭证提交、验证码、登录成功后跳转仍需要实际会话证据。 |
| 汇率及费用 | 已核对公开美元汇率页。特定收款方式、费率和最终费用仍需要实际流程证据。 |
| 客服 | 已核对公开帮助页、五个客服前端脚本及公开联系页引用的 Salesforce 专属租户。租户根路径跳转后的采样返回 503，实时聊天仍待验证。 |
| App 深度链接、客服短链 | 美国官网和专属 OneLink 主机均发布 iOS、Android 的 App 关联文件。公开品牌短链 `remit.ly` 仍跳转到 Remitly 官网。实际唤起、回跳及 WebView 行为仍需两端日志。 |
| App 启动、账户、收款人、订单、支付、通知 | 软件商店与公开卡产品页确认业务存在。初始化、登录后账户信息、收款人管理、订单状态、支付/3DS、通知投递和 WebView 均缺少真实请求记录。 |

验证记录见 [逐域审计](audit/Domain-Audit.csv)、[第三方依赖](audit/ThirdParty-Audit.md)、[待确认与验证限制](audit/Unverified-Domains.md) 和 [证据来源](SOURCES.md)。

### 维护

更新 `audit/Domain-Audit.csv` 的证据及决定后，用 Python 3 重新生成和检查四个规则文件。候选主机进入正式规则需要可追溯的归属和用途证据，专属第三方租户使用精确域名。规则集仅表达域名匹配，用户自行选择出站策略。

```sh
python scripts/build.py
python scripts/build.py --check
```

生成器自动去重，移除已被父后缀覆盖的细项，并检查审计决定和发布内容保持一致。规则文件使用 UTF-8 和 LF。Root、Loon 与 Surge 为等同的两字段文本；Mihomo 用 YAML `payload` 保留相同顺序和内容。
