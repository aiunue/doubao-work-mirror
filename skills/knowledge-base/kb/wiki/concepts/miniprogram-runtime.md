---
title: 小程序运行时与渲染架构
type: concept
tags: [小程序, 框架, 生命周期, 渲染]
updated: 2026-12-06
ttl: 180d
sources: [raw/2026-12-06-miniprogram-framework-runtime.md]
---

# 小程序运行时与渲染架构

小程序的"卡、白屏、定时器不走、返回后状态没了"这类问题，大半能归到三层机制：生命周期（前台/后台/挂起/销毁）、组件框架（exparser 或 glass-easel）、渲染引擎（Webview 或 Skyline）。

## 生命周期状态机（决定代码何时会停）

| 状态 | 触发 | 代码表现 |
| --- | --- | --- |
| 冷启动 | 首次打开 / 已销毁后再打开 | 重新加载，`App.onLaunch` → `Page.onLoad` |
| 热启动 | 未销毁，后台回前台 | 保留状态，不重新加载 |
| 后台 | 用户"关闭"（胶囊、右滑、返回键、锁屏） | 短暂运行，部分 API 受限 |
| 挂起 | 后台满 **5 秒** | JS 线程停止，内存保留，回调延后 |
| 销毁 | 挂起后 **30 分钟**未回前台，或内存告警 | 完全终止 |

推论：依赖 `setTimeout`、轮询、动画的进度在"挂起"后必然停摆，恢复时补不上；需要连续性的能力（后台音乐、后台定位）要单独申请，否则同样会挂起。^[inferred]

## 启动落点与状态恢复

- 不带 path 的冷启动（A 类场景）走 `restartStrategy`：默认 `homePage`；改成 `homePageAndLatestPage` 可回到上次退出页，但**不能用于 tab 页**，且退出超过一天（默认）后失效。^[extracted]
- 带 path 的冷启动直接进对应页；热启动会 `autoReLaunch` 到该页。^[extracted]
- 想保留输入框、勾选这类页面状态，只能自己写：销毁前 `onSaveExitState` 存、下次启动读 `exitState`，默认不还原。^[extracted]
- 版本门槛：`restartStrategy` 需基础库 2.8.0+，退出状态需 2.7.4+，低版本必须兼容。^[extracted]

## 组件框架与渲染引擎是两组开关

| 维度 | 传统（默认） | 新一代 | 约束 |
| --- | --- | --- | --- |
| 组件框架 | exparser | glass-easel（开源） | 决定 `Page`/`setData` 实现与 WXML 运行方式 |
| 渲染引擎 | Webview | Skyline | Skyline 必须配 glass-easel，反向不强制 |

两者都是**按页面独立选择**，所以同一个项目里不同页面可以跑在不同组合上——这也是"某个页面样式对不上、组件行为不一致"的常见根因：先确认这一页用的是哪套引擎，再谈兼容。^[inferred]

## 对开发判断的影响

- 排查白屏/首屏慢：先分清是 Webview 还是 Skyline 页面，两套的渲染路径与可用组件不同。^[inferred]
- 排查"后台回来数据不刷新"：命中挂起（5 秒）而非崩溃，需要在 `onShow` 重新拉取而不是依赖常驻定时器。^[inferred]
- 排查"退出再进状态丢了"：默认就不还原，除非配了 `restartStrategy` + `onSaveExitState`。^[extracted]
- 内存类崩溃（iOS"运行内存不足"）：监听 `wx.onMemoryWarning` 主动释放，别等系统回收。^[extracted]

## 来源

- 运行机制、界面渲染架构、指南首页（抓取于 2026-12-06；页面版本戳 2026-08-10 / 08-11 / 09-10）

## 相关技能

- 卡顿/首屏/内存的排查动作见技能 `wechat-miniprogram-dev/references/performance.md`（本文只讲机制，不复制步骤）
- 工程结构与配置见同技能 `references/project-structure.md`
