---
title: WorkBuddy 的小程序能力：能用到什么程度
type: topic
tags: [WorkBuddy, 小程序, 发布, 云开发]
updated: 2026-12-06
ttl: 90d
sources: [raw/2026-12-06-workbuddy-miniprogram.md]
---

# WorkBuddy 小程序能力

**一句话**：它是一个"零代码生成 + 代发布"的产品闭环，**不是可搬运的工具**；后端由 CloudBase 承载。

## 它到底做了什么

生成原生小程序 → 按需接云服务（数据库/认证/存储/AI）→ 以**微信第三方服务商身份**代上传代码、生成试用版、提审、发布。全程不需要装开发者工具、不需要配 AppID。^[extracted]

## 能不能给我们用

| 能力 | 可用性 | 原因 |
|---|---|---|
| 生成小程序 | ✗ | 绑客户端与账号体系 |
| 代发布（提审/正式版） | ✗ | 需服务商授权通道 |
| 后端 CloudBase | ✓（独立接入，不必依赖 WorkBuddy） | 环境本身可单独开通 |
| 其 Skill/知识 | ✗ | 未开源 |

## 三个要记住的限制

1. **试用版 14 天、到期自动注销、不能转正**——只适合验证点子。^[extracted]
2. 正式版需备案 + 审核；账号归用户，但流程在平台侧。^[extracted]
3. 每个开启云服务的小程序跑在**独立 CloudBase 环境**，PostgreSQL + 认证 + 存储 + 免密钥 AI。^[extracted]

## 对我们的意义

想"零代码快速出个能扫码的 Demo"时，这是最省事的路径；想"长期可控、代码在我手里"时，走自己的 CLI 链路（`references/miniprogram-ci.md` + `references/wxcloud-cli.md`）。
