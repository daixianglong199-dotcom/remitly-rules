# 待确认与验证边界

[逐域审计 CSV](Domain-Audit.csv) 覆盖 93 个不同域名。5 个第一方根域和 3 个专属托管主机进入规则。24 个主机由父后缀覆盖，48 个候选排除，13 个待确认。确认归属或专属托管关系共 48 个，其中 45 个为第一方命名空间、已核实品牌站或公开注册域，3 个为专属托管。

## 独立归属或业务用途待确认

- 12 个品牌注册候选列在公开项目范围副本中。注册信息未公开机构归属或显示隐私代理，根域未返回 A/AAAA，也未找到实际美区服务。它们是 `remitly.net`、`remitly.org`、`remitlyapi.com`、`remitlycard.com`、`remitlycredit.com`、`remitlydata.com`、`remitlyit.com`、`remitlypay.com`、`remitlypayments.com`、`remitlywallet.com`、`remitly-vendor.com`、`remitlytest.com`。 [范围副本](https://bugbountytips.org/programs/hackerone/remitly) · [IANA RDAP](https://data.iana.org/rdap/dns.json)
- `app-widgets-portal.remitee.net` 出现在帮助页 CSP，是否属于 Remitly 专属托管及实际用途仍不明确。 [美国帮助页](https://www.remitly.com/us/en/help)

## 已确认归属，生产用途未纳入

- `remitly.me`、`remitly.cash`、`remitly.xyz` 的公开注册资料列有 Remitly 机构，当前均无公开根域 A/AAAA。 [IANA 根区数据库](https://www.iana.org/domains/root/db)
- 11 个原有地区域和补查的 `remitly.at` 均观察到 301 跳转和有效 TLS。加拿大、英国、澳洲、德国、西班牙、法国、奥地利的入口跳到相应国家／地区页面。 `remitly.com.mx`、`remitly.eu`、`remitly.jp`、`remitly.mx` 当次跳到通用首页，尚无美区服务直接引用证据。详见 CSV 的 `http_root` 列。
- `access.remitly.com` 与 `remitlyweb-assets-prod.int.remitly.com` 当次为 NXDOMAIN，已由第一方后缀自然覆盖。 `ablink.info.remitly.com` 有公开 DNS 和证书，邮件中的实际流量仍待核验。
- `passbook.app`、`help.passbook.app` 属于历史产品 Passbook。Remitly 已停止该产品，原有的 `passbook-api.remitly.io` 仍在 `remitly.io` 后缀下。另有 `www.remit.ly` 返回 NXDOMAIN，正式规则精确匹配可用的短链根域 `remit.ly`。 [停止服务说明](https://www.remitly.com/us/tr/help/article/passbook-closing)

## 需要真实 App 日志补充

iOS 和 Android 的冷启动、登录后的账户和收款人管理、报价与实际费用、订单、支付与 3DS、短信/邮件链接和系统推送均待查。WebView 及第三方支付域可能随版本、付款方式、汇款走廊及账户状态变化。公开页面可验证主要网页入口和部分正常请求，无法检验 App 整体覆盖率。客服网页的 Salesforce 专属租户已确认，聊天完成情况也需要真实会话日志。

补充日志时，保留主机名、客户端及版本、操作阶段和规则命中结果即可。公开审计只保存脱敏后的技术信息。
