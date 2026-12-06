---
title: 小程序框架指南 · 分区与取料口径
type: reference
tags: [小程序, 框架, 导航]
updated: 2026-12-06
ttl: 180d
sources: [raw/2026-12-06-miniprogram-framework-runtime.md]
---

# 小程序框架指南 · 分区与取料口径

`dev/framework` 约 307 页，正文是"为什么这样设计 + 怎么写"，**不做全量镜像**；按主题读，读过的只留结论页。

## 分区（按用途取）

| 分区 | 内容 | 沉淀方式 |
| --- | --- | --- |
| `app-service/` | App/Page 注册、生命周期、路由、场景值 | 结论进 [[miniprogram-runtime]]，细节现查 |
| `view/` | WXML / WXSS / 事件 / 渲染 / 动画 / 分包 frameset | 机制进 [[miniprogram-runtime]]，语法现查 |
| `runtime/` | 运行环境、JS 支持度、更新机制、Skyline | 机制进 [[miniprogram-runtime]]，版本门槛现查 |
| `component-framework/` | 自定义组件、组件系统、事件系统 | 用到再读，不预沉淀 |
| `quickstart/`、`structure`、`config` | 工程结构、app.json 配置项 | 配置项一律现查 |
| `open-ability/`、`device/`、`performance/` | 开放能力、设备、性能（约 70/49/27 页） | 按需读，结论才落页 |

## 取料口径

- 每页都有"最后一次编辑于"，可直接当版本号；抓完先看这个日期，比内容 diff 省事。
- 每页都有 `/index.md`（"复制给 LLM"入口），批量时把 URL 换成 `.md`，干净且小。^[extracted]
- 批量实测：`crawl dev/framework/ --limit 40 --max-depth 2 --out` → 40 页 6.2 秒；单页 `scrape` 0.3–0.6 秒。^[extracted]
- 默认 `--markdown` 会带一层站点侧栏导航，进 raw 前需要手工截掉。^[extracted]

## 什么必须现查、不要背

- 基础库版本门槛（`restartStrategy` 2.8.0、退出状态 2.7.4 这类）
- 组件与 WXSS 属性清单、Skyline 支持范围
- 场景值表、分包体积上限、性能指标口径

## 什么时候用这一页

客户问"小程序为什么后台就不跑了""同一套代码两个页面表现不一样"→ 先读 [[miniprogram-runtime]]，再按上表跳原页确认版本细节。
