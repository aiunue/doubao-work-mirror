---
title: 小程序性能排查
---

# 小程序性能排查（症状 → 判据 → 动作）

官方口径把性能拆成四块：启动、运行时（setData/渲染/导航/资源）、内存、性能数据。排查时**先定块，再定量**，不要一上来就改代码。

背景机制（生命周期、渲染引擎选择）见知识库 `wiki/concepts/miniprogram-runtime.md`，这里只讲动作。

## 一、先量，再改

- 小程序内取数：`wx.getPerformance()`，可拿启动各阶段耗时、`setData` 回调耗时等。
- 线上口径：We 分析 / 服务端接口拉性能数据，看大盘而不是单机感觉。
- 开发者工具 Performance 面板可抓真机跑不出来的细节（但真机为准）。

## 二、启动慢

判断顺序：

1. 主包是否超限或接近 2MB（体积直接决定下载与解压时间）。
2. 是否开了**按需注入 / 用时注入**、是否分包（首屏只加载必需代码）。
3. 首屏是否在 `onLoad` 里同步等接口：应先用骨架/缓存渲染，数据回来再补。
4. 是否用了 `initial-rendering-cache`（首屏渲染缓存）来跳过重复的初始渲染。

## 三、卡顿 / 滑动掉帧（八成是 setData）

官方明确指出：数据更新方法是最容易引发性能问题的接口，且**Shadow 树节点总量比单次数据量影响更大**。

动作清单：

- 只传变化字段，禁止 `this.setData(this.data)`。
- 合并连续更新（组合更新），别在滚动回调里每次 setData。
- 高频场景（倒计时、秒杀）拆成独立小组件，把 Shadow 树压小，在组件内更新。
- `data` 只放 WXML 用到的字段；渲染无关数据挂 `this.xxx` 或纯数据字段。
- 大列表用局部路径更新 `this.setData({['list['+i+']']: item})`，别整列表重设。
- 切后台后停止高频更新（渲染层可能共享线程，后台更新会抢前台资源）。

## 四、内存涨 / 被系统杀掉

- 官方列出的三类典型泄漏：页面实例被长期持有、事件监听未解绑、定时器未清理。
- 监听 `wx.onMemoryWarning`，收到告警主动释放图片缓存、清空大数组。
- 分包 + 按需注入同样省内存，不只是省下载。

## 五、导航与资源

- 页面栈深度有限（默认 10 层），跳转用 `wx.redirectTo`/`reLaunch` 控制栈。
- 图片按需尺寸 + CDN，避免多张原图同屏；大 JSON 预解析成静态资源而不是运行时拼。

## 不要做的事

- 不要凭"感觉"调优：没有 `wx.getPerformance` 或真机数据就先别改。
- 不要把所有优化一次上齐：一处一改一测，否则回退不了。
- 不要把"开发工具流畅"当作线上结论。

## 官方原文（需要数值与最新口径时现查）

- 启动性能：`developers.weixin.qq.com/miniprogram/dev/framework/performance/tips/start.html`
- setData：`.../performance/tips/runtime_setData.html`
- 内存：`.../performance/tips/runtime_memory.html`
- 性能数据与指标：`.../performance/perf_data.html`
