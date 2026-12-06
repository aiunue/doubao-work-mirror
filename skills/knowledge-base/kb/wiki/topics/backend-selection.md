---
title: 后端选型 · 云开发 vs 云托管 vs 自建
type: topic
tags: [小程序, 云开发, 云托管, 选型]
updated: 2026-12-06
ttl: 180d
sources: [https://developers.weixin.qq.com/miniprogram/dev/wxcloudservice/wxcloudrun/src/basic/intro.html, https://docs.cloudbase.net/ai/cloudbase-ai-toolkit/tutorials/workbuddy-miniprogram]
---

# 后端选型

**一句话**：只做小程序、想最快上线 → 云开发；有存量代码要跑容器 → 云托管；要对接外部系统 → 自建。

## 对比

| 维度 | 云开发 | 微信云托管 | 自建 |
|---|---|---|---|
| 形态 | Serverless（云函数/数据库/存储） | Docker 容器，任意语言 | 自己的服务器 |
| 域名 | 不需要 | 小程序内调用不需要 | 必须 HTTPS + 备案 + 配域名 |
| 数据库 | 文档型（云开发）/ PostgreSQL（新版 CloudBase） | 自带 MySQL | 自选 |
| 存量代码迁移 | 要改写成云函数 | 打镜像即可 | 直接迁 |
| 冷启动 | 云函数有 | 有（副本最小 0 时明显） | 无 |
| 小程序内鉴权 | 免鉴权 | `callContainer` 头里自带 openid | 自己做登录态 |

## 判据

- 要写 SQL、用事务、复杂查询 → 云开发文档库不合适，选云托管或自建。^[inferred]
- 有 Spring / PHP 存量项目 → 云托管。重写成云函数成本极高。^[inferred]
- 要给 H5 / App / 第三方用 → 云托管需开公网 + 域名，或自建。
- 要长连接 → 云托管支持 WebSocket，云函数不适合。^[inferred]
- 敏感数据必须自有 IDC → 自建或私有化。

## 两个容易混的产品

- **微信云托管**：容器，`wxcloud` CLI 管。
- **腾讯云开发 CloudBase**：AI 原生后端（PostgreSQL + 认证 + 存储 + 云函数 + 云托管 + AI）；微信侧有免鉴权云调用、云函数内 `wx-server-sdk` 直接拿 OPENID。
- 二者不是同一个产品线，账号、控制台、计费都分开。^[extracted]

## 迁云托管的两个坑

1. 自维护 `getAccessToken` / `jscode2session` 的老逻辑，开启「开放接口服务」后走云调用链路，容易 `api.weixin.qq.com` 超时/502——改云调用，或关掉开关重新部署。
2. 本地能跑云端起不来：Dockerfile 缺依赖、数据库还连 localhost、运行时版本不一致。
