---
title: 支付与订阅消息落地
---

# 支付与订阅消息落地（小程序）

两条链路，四个共同前提：**小程序已认证、已开通支付（或已申请到模板）、有服务端能收回调、用户主动授权**。先把这几件事的状态问清楚，再谈代码。

## 一、必须本人/主体操作的部分（我代不了）

- 申请微信支付商户号：营业执照、法人身份、结算账户，需法人或经办人验证
- 小程序后台「功能-微信支付」完成绑定与授权
- 商户平台：设置 **APIv3 密钥**、下载**商户 API 证书/私钥**、获取**商户号 mchid** 与**证书序列号**
- 公众平台：创建/申请订阅消息**模板 ID**
- 网页内支付场景还要在商户平台配置 **JSAPI 支付授权目录**

把这四项当成"前置条件清单"逐项确认，缺一项后面全部卡住。

## 二、支付：三条实现路径

| 路径 | 适用 | 代价 |
| --- | --- | --- |
| 自建服务端调 v3 API | 已有后端、要完全控制 | 自己做 RSA 签名、证书轮换、验签解密 |
| 云开发「云调用」 | 用云开发、想少写代码 | 免证书免签名，能力受云调用封装范围限制 |
| 云托管自建服务 + 容器内签名 | 后端已跑在云托管 | 证书要放环境变量/密钥挂载，容器重启不丢配置 |

选型原则：能用云调用就别自己签名；要接分账、退款、代金券等复杂能力，走自建或工作流。

## 三、支付时序与关键约束

1. **下单**：`POST /v3/pay/transactions/jsapi`（域名 `api.mch.weixin.qq.com`）
   必填：`appid`、`mchid`、`description`、`out_trade_no`（商户侧唯一）、`notify_url`、`amount.total`（**单位分**）、`payer.openid`（必须是该 appid 下的 openid）
   返回 `prepay_id`，**有效期 2 小时**，超时要用原参数重新下单
2. **签名**：签名串固定五段，每段以 `\n` 结尾——
   `HTTP方法\nURL(不含域名)\n时间戳(秒)\n随机串\n请求体\n`，用商户私钥 SHA256-RSA 签名，放 `Authorization` 头；`Wechatpay-Serial` 传证书序列号
3. **调起**：`wx.requestPayment({timeStamp, nonceStr, package:"prepay_id=xxx", signType:"RSA", paySign})`
   `paySign` 用 `appId\ntimeStamp\nnonceStr\npackage\n` 再签一次；`signType` 在 v3 必须 `RSA`（默认值 MD5 只适用 v2）
4. **回调**：微信向 `notify_url` 发通知，商户须在 **5 秒内**完成验签并应答；业务逻辑异步处理，不要同步做耗时操作
   通知体里 `resource.algorithm = AEAD_AES_256_GCM`，用 **APIv3 密钥** Base64 解码后解密，得到真正订单数据
5. **兜底**：前端 `wx.requestPayment` 的成功回调**不等于**支付成功，必须再查单（按 `out_trade_no` 或 `transaction_id`）；回调可能重复、可能延迟
6. **关单**：用户放弃的订单要主动关闭，避免重复支付

### 必接接口清单（官方视为"接入不完整"）

下单 → 调起 → 查单（两个查单接口二选一）→ 支付成功回调 → 关单。

## 四、支付高频坑

- 金额单位是**分**，前端页面显示用元，别直接透传
- `openid` 用错 appid（公众号 openid 与小程序 openid 不通用）
- 证书序列号与私钥不匹配、或用了平台证书当商户证书
- 时间戳用了毫秒；必须秒级
- 回调没做幂等，重复通知导致重复发货
- 回调地址是 `http`、或公网不可达、或经过重定向
- 云托管容器重启后证书丢失（应放环境变量或密钥管理，不落镜像）
- 退款、查单也要签名，别以为只有下单要

## 五、订阅消息

链路：**公众平台建模板（拿 template_id）→ 小程序内 `wx.requestSubscribeMessage` 拿用户授权 → 服务端 `subscribeMessage.send` 下发**。

- 一次性订阅：用户授权一次，可下发一条；长期订阅只对特定类目开放
- 下发限额：开通支付能力的小程序 **3kw/日**，未开通 **1kw/日**
- 用户勾选"总是保持以上选择"后不再弹窗，改选择要去小程序设置页
- 用户行为会以 `subscribe_msg_popup_event` 事件推送到消息服务器或云托管，可据此记录 accept/reject
- 模板字段名必须与模板一致；下发前先确认用户还有可下发次数

### 订阅消息高频坑

- 把订阅消息当营销推送群发（会被限制甚至封禁）
- 用户没授权就下发，直接报错
- 模板字段缺失或类型不对（如 thing 长度超限）
- 在支付成功页强插授权弹窗，导致审核被判诱导

## 六、官方原文（要字段细节和错误码时现查）

- 下单接口：`pay.weixin.qq.com/doc/v3/merchant/4012791897`
- 调起支付：`pay.weixin.qq.com/doc/v3/merchant/4012791857`
- 支付回调：`pay.weixin.qq.com/doc/v3/merchant/4012791861`
- 签名规则：`pay.weixin.qq.com/doc/v3/merchant/4012365336`
- 客户端接口：`developers.weixin.qq.com/miniprogram/dev/api/payment/wx.requestPayment.html`
- 订阅消息指南：`developers.weixin.qq.com/miniprogram/dev/framework/open-ability/subscribe-message.html`
- 云开发支付（免签名路径）：`developers.weixin.qq.com/miniprogram/dev/wxcloud/guide/wechatpay/wechatpay.html`

以上页面均支持在 URL 后加 `.md` 直接取干净正文。
