# 来源与验证记录

采样日期为 2026 年 12 月 2 日。审计 CSV 用下列来源 ID 关联证据。页面链接、CSP 许可、真实请求记录、DNS、证书和注册资料的证明范围各有不同。CSP 允许某主机只表示页面可以连接它，是否有真实请求另行记载。

## 官方与原始网页记录

| ID | 来源及用途 |
| --- | --- |
| US-HOME | 美国官网的链接、HTML、CSP。用于核对品牌入口、下载深度链接、第一方 API、CDN 及允许的依赖。 [美国官网](https://www.remitly.com/us/en) |
| US-HELP / US-CONTACT | 美区帮助页和联系页的 HTML、CSP 及实际脚本链接。用于核对帮助静态分发与 Salesforce 租户。 [帮助](https://www.remitly.com/us/en/help) · [联系我们](https://www.remitly.com/us/en/help/contact) |
| US-AUTH | 公开的网页登录、注册入口及 CSP。 [登录](https://www.remitly.com/us/en/landing/login) · [注册](https://www.remitly.com/us/en/landing/register) |
| US-USD / US-CARD | 公开汇率与 Global Card 产品说明。 [汇率](https://www.remitly.com/us/en/currency-converter) · [Global Card](https://www.remitly.com/us/en/landing/remitly-card) |
| US-PRIVACY | 美国隐私政策核对了业务和服务提供者的背景。 [美国隐私政策](https://www.remitly.com/us/en/home/notice) |
| APP-IOS / APP-ANDROID | 应用发布者、商店入口与公开支持链接。 [Apple App Store](https://apps.apple.com/us/app/remitly-send-money-transfer/id674258465) · [Google Play](https://play.google.com/store/apps/details?id=com.remitly.androidapp&hl=en_US) |
| APP-LINKS | 官网与 OneLink 的四个公开关联文件均返回 HTTP 200 和 JSON，两个主机均配置 Remitly iOS 主 App `com.remitly.remitly` 和 Android 主 App `com.remitly.androidapp`。这证明站点发布了系统关联配置，实际唤起仍需设备记录。 [官网 iOS](https://www.remitly.com/.well-known/apple-app-site-association) · [官网 Android](https://www.remitly.com/.well-known/assetlinks.json) · [OneLink iOS](https://remitly.onelink.me/.well-known/apple-app-site-association) · [OneLink Android](https://remitly.onelink.me/.well-known/assetlinks.json) |
| US-SHORT | Remitly 在 App Store 发布者回复中公开使用 `remit.ly`。实测根域与公开客服短链都返回 HTTP 302 到 `www.remitly.com`，根域 TLS 校验通过，`www.remit.ly` 返回 NXDOMAIN。 [Remitly 开发者回复](https://apps.apple.com/ua/app/remitly-money-transfer-app/id674258465?platform=iphone&see-all=reviews) · [品牌短链根地址](https://remit.ly/) |
| US-PASSBOOK | Remitly 宣布停止 Passbook，官方帮助资料列出最后运营日为 2023 年 5 月 1 日。 [投资者关系记录](https://ir.remitly.com/static-files/0a1dbd31-ba7f-4182-8cdd-dbd58973910f#page=5) · [停止服务说明](https://www.remitly.com/us/tr/help/article/passbook-closing) |
| VENDOR | Plaid 生产接口、Salesforce 共用客服域及 AppsFlyer SDK 的服务端点说明。 [Plaid](https://plaid.com/docs/api/#api-host) · [Salesforce](https://help.salesforce.com/s/articleView?id=sf.setup_domains.htm&type=5) · [AppsFlyer](https://dev.appsflyer.com/hc/docs/troubleshooting-ios) |
| US-JS | 读取 11 个官方页面直接引用的公开脚本并提取 HTTP 状态及引用主机。帮助页的五个 `/narwhal-assets/compressed/` 脚本均返回 200 与 JavaScript。 [帮助页](https://www.remitly.com/us/en/help) · [帮助脚本样本](https://dqyag3aekzepn.cloudfront.net/narwhal-assets/compressed/helpCenter_2126a5259b4dc719600a.js) |
| ONELINK / SALESFORCE | 平台文档分别解释品牌 OneLink 主机和 Salesforce Experience Cloud 的租户站点结构。 [AppsFlyer](https://dev.appsflyer.com/hc/docs/dl_ios_init_setup) · [Salesforce](https://developer.salesforce.com/docs/platform/object-reference/references/standard-objects/object-domain.html) |
| WEB-SCAN | 现有 urlscan 公开页面的请求记录与历史 CSP。页面可读，结果 JSON API 当次返回 403。历史配置可能与现行官网不同。 [公开记录](https://urlscan.io/result/019e73bf-cd8f-743e-8c9d-78a6ee468dae/) |
| WEB-OBS | 已公开的浏览器访问观测，用于补充实际主机及第三方分类。 [Noxtica 网络记录](https://radar.noxtica.com/p/remitly/network) |
| H1-ANN / H1-MIRROR | 官方公告确认 HackerOne 项目。官方范围页在本次文本读取中只返回 JavaScript 外壳，域名与公开范围的对应使用两个公开转载交叉核对。转载来自同一项目，单靠转载列名不足以确认注册机构或生产用途。 [官方公告](https://news.remitly.com/company-and-product-news/bug-bounty-hackerone/) · [HackerOne 范围页](https://hackerone.com/remitly/policy_scopes) · [范围转载一](https://bugbounty.fyi/programs/remitly) · [范围转载二](https://bugbountytips.org/programs/hackerone/remitly) |

## DNS、注册、证书及重定向

- **DNS** 通过 Google Public DNS 逐项记录 A、AAAA 与 CNAME 查询响应。CSV 中 `0` 表示 NOERROR，`3` 表示 NXDOMAIN，地址数量为零的 NOERROR 表示该类型没有返回地址。Rcode 和地址会随时间及解析器变化。CNAME 列仅用于核验，路由规则匹配客户端请求的主机。 [Google Public DNS](https://developers.google.com/speed/public-dns/docs/doh/json)
- **RDAP / WHOIS** 以 IANA 注册局入口为起点，补查可用的注册商转介及注册局 WHOIS。公开隐私代理字段不计作归属证据。只保留公开匹配的 Remitly 机构名。 [IANA RDAP 引导数据](https://data.iana.org/rdap/dns.json) · [IANA 根区数据库](https://www.iana.org/domains/root/db) · [ICANN Lookup](https://lookup.icann.org/)
- **TLS / CT** 使用验证主机名的 TLS 握手记录叶证书主题和颁发者，另外查了四个核心域的 CT 索引。证书主题可以与查询域不同，由 SAN 覆盖时仍然通过主机名验证。CT 查不到具体租户而 TLS 返回平台通配符时，租户归属取自官方页面证据。 `remitly.io` 的一次 crt.sh 查询超时，它的业务子域由 WHOIS、TLS 和网页证据独立确认。 [crt.sh](https://crt.sh/) · [Cert Spotter](https://sslmate.com/certspotter/api/)
- **REDIRECT** 对具备公开解析的候选品牌或地区站点检查正常的 HTTP/HTTPS 根访问，记录状态和允许的重定向目标。品牌 `remitly.co → www.remitly.co → www.remitly.com/`，两跳均 301。各地区跳转目标见 CSV。 [品牌入口](https://remitly.co/)

## GitHub 已有规则检索

检索覆盖 `Remitly`、`remitly.com`、`remitly.io`、`Remitly Loon`、`Remitly Surge`、`Remitly Clash`、`Remitly RuleSet`。以仓库搜索、定向代码搜索、树清单及可读取的文本规则互相复核。默认分支、发布列表和规则路径的检查属于有限样本，历史分支或未公开仓库可能另有规则。

| 仓库 | 观察结果 |
| --- | --- |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | 归档。默认分支递归树 14,865 条路径，未见 Remitly 专属路径。三端 Global 文件未命中，三端对应 Remitly Raw 路径返回 404。 |
| [DivineEngine/Profiles](https://github.com/DivineEngine/Profiles) | 仓库 API 返回 404，原仓库内容无法验证。 |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | 检查默认分支 342 份文本文件，未发现。 |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | 单独查询的 Remitly 发布路径返回 404，读取的 `category-finance.list` 及 `geolocation-!cn.list` 未命中。 |
| [Loyalsoldier/clash-rules](https://github.com/Loyalsoldier/clash-rules) · [Loyalsoldier/v2ray-rules-dat](https://github.com/Loyalsoldier/v2ray-rules-dat) | 发布分支文件树无专属规则。Clash 的 proxy/direct 未命中，reject 仅命中第三方建站平台的相似名称，未用作域名归属证据。 |
| [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community) · [SukkaW/Surge](https://github.com/SukkaW/Surge) · [dler-io/Rules](https://github.com/dler-io/Rules) · [LOWERTOP/Shadowrocket-First](https://github.com/LOWERTOP/Shadowrocket-First) | 默认分支路径或文本样本未发现可复用的专属文件。 |
| [MaroonYS/surge-rules](https://github.com/MaroonYS/surge-rules/blob/52f683b98080595a237c40d450352200901977f9/finance-context.conf) | 金融混合表和展开配置仅匹配 Remitly 的 `remitly.com`。缺少其它第一方域与租户，覆盖不足。 |
| [ZaunEkko/ekko-rules](https://github.com/ZaunEkko/ekko-rules/blob/626b9c94e73f4549a93eaa53cd7ea2f6c3ebde3e/sources/rules/finance.list) · [MAXLYEN/Openclash-Rule](https://github.com/MAXLYEN/Openclash-Rule/blob/18ea57762cfce61b0545ee0c274a4aa5ff8e93ff/rules/yaml/US_Domain.yaml) · [Xiaobei09/Rule-Provider](https://github.com/Xiaobei09/Rule-Provider/blob/55e392e5200f1b84154b40489745c7708ad04c16/ruleset/site/Loon/NR.list) | 金融、国家或流量混合表的 Remitly 条目均为 `remitly.com`。 |

### 第二轮定向比对（GH-RULES）

| 规则来源 | 核对结果 |
| --- | --- |
| [LeiyuG/Surge](https://github.com/LeiyuG/Surge/blob/01e8971c3ab1f181fb00b4a7db25b21a21665a55/rules/Remitly.list) · [LeiyuG/Clash](https://github.com/LeiyuG/Clash/blob/c5b80e0c670a1fdce7aacd5b27befed3ae13b7cf/Remitly.yaml) | 两份专属文件均有 14 条规则行，末次文件提交为 2025 年 10 月 24 日。包含 2 条重复的生产 Plaid 行，也把 Passbook 和跨应用的 Plaid、Salesforce 后缀纳入。其现行 Remitly 主域由本库覆盖。 |
| [specialmenfo/Surge](https://github.com/specialmenfo/Surge/blob/dc05248db333577582641404420f5cab59dccf3a/Personal/Sgmodule/List/UnitedStatesBank.list) | 金融混合表重复收录 Passbook 和共用 Plaid，并含宽泛的进程及 User-Agent 匹配。 |
| [magic0whi/nixos-config](https://github.com/magic0whi/nixos-config/blob/c23d814ff8fea1f1f2849e9c355f9fad32cf5535/modules/common/_sing-box-client/50-gb.nix) | sing-box 配置列出 `remitly.com`、`remitly.io`、`remitly-3pjs.com`、`remit.ly` 和客服 CloudFront 分发。逐项比对后补入 `remit.ly`。 |
| [Chunlion/Clash_Rule-Set](https://github.com/Chunlion/Clash_Rule-Set/blob/a668a229effd900091dce7357958cc0abe191968/rules/Finance-custom.yaml) · [Nodewebzsz/Rule](https://github.com/Nodewebzsz/Rule/blob/54ddfa29b865ff6d8e3e5679fc949719dbecf4ac/UKbank.list) | 前者的金融混合表列出 `remitly.com`，后者使用 `DOMAIN-KEYWORD,remitly`，匹配范围取决于名称字符串。 |

## 客户端格式依据

- Loon 订阅规则接受标准域名规则，发布文件每行是类型与主机。 [Loon 规则](https://nsloon.app/docs/Rule/)
- Surge 外部 RULE-SET 每行由类型及目标组成，策略在引用侧指定。 [Surge Manual](https://manual.nssurge.com/rules/ruleset.html)
- Mihomo 使用 YAML `payload` 和 `classical` rule provider。 [Rule Providers](https://wiki.metacubex.one/en/config/rule-providers/) · [Provider 文件格式](https://wiki.metacubex.one/en/config/rule-providers/content/)

生成脚本逐字节校验四份规则，验证已排除及待确认的主机不会命中。Mihomo v1.19.33 在独立临时目录通过 `-t`，本机隔离实例读取 `Classical` YAML provider 并报告 8 条。Loon 与 Surge 按官方语法静态核对，未在其客户端导入试跑。
