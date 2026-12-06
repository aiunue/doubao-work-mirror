---
title: 小程序框架指南原文摘录（运行时与渲染）
type: raw
tags: [小程序, 框架, 运行时]
crawled: 2026-12-06
sources:
  - https://developers.weixin.qq.com/miniprogram/dev/framework/runtime/operating-mechanism.html
  - https://developers.weixin.qq.com/miniprogram/dev/framework/view/rendering.html
  - https://developers.weixin.qq.com/miniprogram/dev/framework/
version_stamp: 2026-08-10 / 2026-08-11 / 2026-09-10
---

# 原文摘录（抓取于 2026-12-06，页面版本戳见上）

## 运行机制（operating-mechanism，最后编辑 2026-08-10）

- 冷启动：首次打开或销毁后再次打开，需重新加载启动；热启动：已打开且未销毁，从后台进前台，一般称"后台切前台"。
- 前后台：用户"关闭"小程序只是进入后台，仍可短暂运行，部分 API 受限；切后台方式含胶囊按钮离开、iOS 右侧滑动、安卓返回键、微信切后台、锁屏。
- 挂起：后台一段时间（目前 5 秒）后 JS 线程停止执行，内存状态保留；事件与接口回调在前台时再触发。使用后台音乐播放、后台地理位置等能力时不进入挂起。
- 销毁：挂起后 30 分钟未回前台即销毁；资源紧张时 iOS 会按策略主动销毁并提示"运行内存不足"，建议监听 `wx.onMemoryWarning` 做内存清理。
- 基础库 1.1.0–1.4.0：从扫一扫/转发等入口（场景值 1007/1008/1011/1025）进入且未置顶，退出即销毁。

## 启动页面与状态恢复

- A 类场景（启动不带 path）：冷启动遵循 `restartStrategy`，可能是首页或上次退出页；热启动保留上次浏览状态。
- B 类场景（带 path）：冷启动进入对应 path；热启动 `autoReLaunch` 自动重加载到该页。
- `restartStrategy`（基础库 2.8.0+）：`homePage`（默认）/ `homePageAndLatestPage`（不可用于 tab 页）；退出过久（默认一天）后不再遵循，直接首页冷启动。
- 退出状态（基础库 2.7.4+）：销毁前回调 `onSaveExitState`，下次启动通过 `exitState` 取回；输入框文本、勾选状态默认不还原。

## 界面渲染架构（rendering，最后编辑 2026-08-11）

- 每个页面渲染时，基础库内两个模块起作用：组件框架（提供 `Page`、`setData` 等 JS 接口 + WXML 构建界面结构）与渲染引擎（绘制界面）。
- 组件框架二选一，每页可独立选择：`exparser`（传统，默认）/ `glass-easel`（新一代，开源）。
- 渲染引擎二选一，每页可独立选择：`Webview`（传统，默认）/ `Skyline`（更高效，有增强特性）。
- 依赖关系：选 `Skyline` 必须选 `glass-easel`；反之不强制。

## 指南首页定位（最后编辑 2026-09-10）

- 首页只做导航，指向 框架参考 / 组件 / API / 服务端 API / 开发者工具 / 云托管 / 云开发 / AI 能力 共 8 个参考文档入口。
