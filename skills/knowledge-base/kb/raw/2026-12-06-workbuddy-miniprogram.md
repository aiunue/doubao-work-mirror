---
title: 原始资料 · WorkBuddy 小程序能力与 CloudBase 后端
source_url:
  - https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/App-Publishing/Mini-Program
  - https://tcb.cloud.tencent.com/blog/2026/09/28/workbuddy-miniprogram-cloudbase
fetched: 2026-12-06
---

# WorkBuddy 小程序能力（原文摘录）

> WorkBuddy 可以根据需求生成微信原生小程序，按需接入云数据库、身份认证和文件存储等能力，并通过托管发布流程，协助完成代码上传、提交审核和版本发布。

## 三种发布方式

| 版本 | 用途 | 需要已有账号 | 需要微信审核 | 限制 |
|---|---|---|---|---|
| 试用版 | 快速验证 | 否 | 否 | 14 天有效，到期自动注销 |
| 体验版 | 上线前调试验收 | 是 | 否 | 仅体验权限用户可访问 |
| 正式版 | 对外发布长期运营 | 是 | 是 | 需备案并通过审核 |

> 创建试用版后仍可解绑并重新选择发布方式，但试用版不能直接转为正式版。

> 发布时，WorkBuddy 会以微信第三方服务商身份接入你授权的小程序账号，协助完成代码上传、试用版生成、提交审核和版本发布。账号注册、认证、备案、审核及后续运营规则以微信官方要求为准。

## 后端（CloudBase 博客）

> 每一个开启云服务的 WorkBuddy 小程序，后端依然运行在一个独立的 CloudBase 环境中。

> 一个独立的 CloudBase 环境：每个小程序运行在独立的 CloudBase 环境中，资源与数据天然隔离，生命周期独立管理；PostgreSQL 数据库；内置身份认证（微信授权、手机验证码、邮箱）；文件存储与免密钥 AI 调用。

> 尤其是微信授权登录，过去需要开发者自行处理 code2session、会话密钥等流程，现在全部由 CloudBase 托管。

## 产品定位（workbuddy.qq.com）

> WorkBuddy 是腾讯出品的全场景 AI 办公工作台。说出要求、开始执行任务、交付完整成果。

第三方资料提到：底层基于 OpenClaw 框架，兼容 Skills 生态，内置 SkillHub 与 MCP；小程序发布能力需 5.6.1 及以上版本（IT之家 2026-09-24）。`^[inferred]`（来自二手报道，未在官方页核对到版本号）
