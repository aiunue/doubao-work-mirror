---
title: 微信小程序 · 资料地图
type: topic
tags: [小程序, 文档, 导航]
updated: 2026-12-06
ttl: 180d
sources: [https://developers.weixin.qq.com/miniprogram/dev/framework/]
---

# 微信小程序资料地图

**一句话**：官方站**开发板块**约 **3492 页**、**全站 4543 条**（含运营/安全/介绍/设计，明细见 [[wxdocs-skeleton]]）。不做本地镜像；靠 URL 规则 + 分类索引定位，只抓单页。

## 分区规模（2026-12-06 实测）

| 分区 | 页数 | 装什么 |
|---|---|---|
| `dev/api` | 1273 | 客户端 API（media 312 / device 220 / base 130 / ui 100 / network 77 / open-api 59 …） |
| `dev/server` | 561 | 服务端 HTTP API（`API/` 524）+ 消息推送 `event_push` |
| `dev/wxcloudservice` | 528 | 云开发 387 + 云托管 141 |
| `dev/reference` | 313 | 框架参考，其中 **xr-frame 占 265** |
| `dev/framework` | 307 | 指南正文（open-ability 70 / device 49 / runtime 29 / performance 27 …） |
| `dev/platform-capabilities` | 290 | 行业能力、城市服务 |
| `dev/devtools` | 115 | 开发者工具、minitest、CI |
| `dev/component` | 86 | 内置组件，一组件一页 |
| `dev/ai` | 19 | 小程序 AI 能力 |

## URL 规则

- 组件：`/miniprogram/dev/component/<name>.html`
- 客户端 API：`/miniprogram/dev/api/<分类>/<子类?>/<wx.名称>.html`
- 框架参考：`/miniprogram/dev/reference/api/<App|Page|Component>.html`
- 服务端：`/miniprogram/dev/server/API/<模块>/api_<接口>.html`
- 云托管：`/miniprogram/dev/wxcloudservice/wxcloudrun/src/<quickstart|basic|guide|development|scene>/...`
- 云开发：`/miniprogram/dev/wxcloudservice/wxcloud/<guide|basis|reference-sdk-api>/...`

完整“问题 → 页面”对照在技能里：`wechat-miniprogram-dev/references/doc-map.md`。

## 结论性判断

- 全量镜像不可行：体量大 + 官方"最后一次编辑于"持续更新，副本几个月就过期。
- 正确姿势：**索引 + 规则 + 现查**；本地只留"怎么找、哪里会坑"。
- 时效性内容（包体积上限、最低基础库、计费、类目政策）**一律现查**，不背数字。

## 批量取料的口子（2026-12-06 实测）

- 每页右上角带"查看 Markdown / 复制给 LLM"，URL 换成 `.../index.md` 即得纯正文：CLI 页 333 行、0.31s、无侧栏导航。
- 仍不建议整站镜像；按子目录批量时用 `crawl "<目录>/" --limit N --out ./pages`，实测云托管 `guide/` 25 页 2.1s / 264KB，侧栏链接会混进正文，需要干净正文就走 `index.md`。
- 流程模板见技能 `doc-harvest`。
