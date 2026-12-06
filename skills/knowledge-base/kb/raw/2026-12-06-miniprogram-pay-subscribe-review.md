---
title: 小程序支付、订阅消息与审核规则原文摘录
type: raw
tags: [小程序, 支付, 订阅消息, 审核]
crawled: 2026-12-06
sources:
  - https://pay.weixin.qq.com/doc/v3/merchant/4012791897.md
  - https://pay.weixin.qq.com/doc/v3/merchant/4012791857.md
  - https://pay.weixin.qq.com/doc/v3/merchant/4012791861.md
  - https://pay.weixin.qq.com/doc/v3/merchant/4012791870.md
  - https://developers.weixin.qq.com/miniprogram/dev/framework/open-ability/subscribe-message.html
  - https://developers.weixin.qq.com/miniprogram/dev/api/payment/wx.requestPayment.html
  - https://developers.weixin.qq.com/miniprogram/product/reject.md
version_stamp: 订阅消息 2026-11-12 / 调起支付 2025.02.26 / 下单 2026.11.02 / 审核页无戳
---

# 原文摘录（抓取于 2026-12-06）

## 支付

- JSAPI 支付必接接口：JSAPI 下单、JSAPI 调起支付、查单（按商户订单号或微信支付订单号，二选一）、支付成功回调、关闭订单；缺一视为接入不完整。^[extracted]
- 下单：`POST /v3/pay/transactions/jsapi`，主域名 `https://api.mch.weixin.qq.com`；返回 `prepay_id`，**有效期 2 小时**，失效需用原参数重新下单。^[extracted]
- 调起参数（wx.requestPayment / WeixinJSBridge）：`appId`、`timeStamp`（秒）、`nonceStr`、`package`（`prepay_id=***`）、`signType`、`paySign`；v3 场景 `signType` 固定 `RSA`，MD5/HMAC-SHA256 仅 v2 适用。^[extracted]
- 调起签名串：`appId\ntimeStamp\nnonceStr\npackage\n` 用 RSA 私钥签名。^[extracted]
- 请求签名串五段：`HTTP方法\nURL(去域名)\n时间戳\n随机串\n请求体\n`，每段以 `\n` 结尾含最后一行。^[extracted]
- 回调：商户需在 **5 秒内**完成验签并应答；`resource.algorithm = AEAD_AES_256_GCM`，密文用 APIv3 密钥 Base64 解码后解密。^[extracted]
- 官方开发指引明确：前端支付返回需再调查单接口确认状态，回调未到也可查单兜底；废弃订单要关单以免资金损失。^[extracted]

## 订阅消息（最后编辑 2026-11-12）

- 三步：公众平台建模板拿 template_id → `wx.requestSubscribeMessage` 拿授权 → 服务端 `subscribeMessage.send` 下发。^[extracted]
- 下发限额：开通支付能力的小程序 3kw/日，未开通 1kw/日。^[extracted]
- 用户勾选"总是保持以上选择，不再询问"后不再弹窗，修改需到小程序设置页。^[extracted]
- 用户行为经 `subscribe_msg_popup_event` 推送（XML/JSON 两种格式，含 `TemplateId`、`SubscribeStatusString`=accept/reject、`PopupScene`）。^[extracted]

## 审核常见拒绝情形（reject.md，无版本戳）

- 类目必须与服务一致，对应页面必须能直接使用该类目服务，不得隐藏、不得多次跳转；首页须能直达或两次点击到达所有提交类目页面。^[extracted]
- 游戏类目一旦选择**不可改**为其他类目。^[extracted]
- 必须是完成品：可打开、可运行、非测试版；有账号体系须提供可体验全部功能的测试号。^[extracted]
- 诱导分享/关注/下载一律拒；广告为主体的拒；测试类内容（算命、抽签、星座）拒。^[extracted]
- 隐私：收集数据须明确告知用途并获授权，注销后删除；不得请求微信账号密码；定位追踪须提供关闭入口。^[extracted]
- 技术规范：禁止音视频自动播放；禁止动态加载/下发可执行代码；有账号体系须提供明显"退出"入口。^[extracted]
