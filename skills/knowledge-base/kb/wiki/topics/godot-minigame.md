---
title: Godot 做微信/抖音小游戏的可行性与坑
type: topic
tags: [Godot, 微信小游戏, 抖音小游戏, 小游戏, 选型]
updated: 2026-12-07
ttl: 90d
sources: [raw/2026-12-07-godot-minigame-platforms.md, raw/2026-12-07-godot-engine.md]
---

# Godot 做微信/抖音小游戏的可行性与坑

一句话结论：抖音有官方 Godot 支持但只锁 4.5；微信没有官方支持，靠社区插件。两家的真正难点不在引擎，而在 4MB 主包、中文字体、必接项和资质排队。

## 版本主线怎么选

- 社区插件 **AnranS/godot_for_minigame**（MIT，v0.3.4，112★/72 commits）认证引擎模板为 4.6.1 / 4.6.3 / **4.7.2**，微信 + 抖音 + TikTok 一套代码双端。^[extracted]
- 抖音官方 TTSDK 仅支持 **Godot 4.5**，不支持自定义版本，但官方维护、开放能力跟手。^[extracted]
- 结论：主线 4.7.2 走插件；遇到抖音专属能力覆盖不全时，切 4.5 官方分支出包（Plan B）。^[inferred]

## 硬约束（两家共有）

- 单线程 WASM、WebGL2（Compatibility 渲染器）；无 Thread / GDExtension / C# / WebRTC；无 TCP/UDP，只有 HTTP 与 WebSocket。^[extracted]
- 包体：微信总 30MB / 主包 4MB / 独立分包 4MB；抖音总 20MB（开虚拟支付 30MB）/ 主包 4MB / 单分包 20MB。^[extracted]
- 插件每次导出只产出一个资源包，不支持自定义多分包；大资源只能塞引擎分包或走 CDN。^[extracted]
- **小游戏宿主无系统字体**：中文必须内嵌并子集化 CJK 字体，否则显示为方块。^[extracted]

## 平台差异

| 维度 | 微信 | 抖音 |
|---|---|---|
| 官方 Godot 支持 | 无 | 有，仅 4.5 |
| 必接能力 | 无 | 首页侧边栏复访（未接有拒审风险） |
| 广告门槛 | 流量主三选一（UV>500 最易达成） | 激励再得等开放能力 |
| 支付 | 安卓可开、iOS 不支持，需版号+软著 | 开虚拟支付后包体放宽到 30MB |
| 资质 | IAA 备案为主；IAP 版号+软著必填 | 软著必填，一号一软著、名称须一致 |

^[extracted]

## 关键路径

1. **软著先启动**：法定期限 60 日，常规约 30 个工作日，加急 3–30 个工作日（约 1000–5000 元）。这是唯一排队项。^[extracted]
2. 本机 Windows 装 Godot 4.7.2 + 两端开发者工具 + 插件。
3. 空项目 + 中文字体子集 + 2D demo，量四个数：包体、冷启动、中端安卓 FPS、内存峰值。^[inferred]
4. 接广告与抖音侧边栏复访，验证变现闭环。^[inferred]

## 可用开源项目

- 适配：AnranS/godot_for_minigame（核心）、抖音官方 TTSDK、dreamygames 工具箱（sela 订阅制）、yuchenyang1994/godot-love-wechat（老方案）
- 骨架：InvadingOctopus/comedot（2D 组件化，MIT，适配 4.7）、brettchalupa/godot_skeleton、ForlornU/TopdownStarter
- 工具链：abarichello/godot-ci（按版本钉死镜像）、GUT 单测、godot-aseprite-wizard、dialogic

## 待复核

- 微信开发者工具对 WASM 实验特性的支持版本；抖音 IDE 版本要求。
- 插件是否补上自定义多分包、CJK 字体自动化。
- 两端包体上限与必接项政策是否变动（建议 90 天一次）。

## 来源

raw/2026-12-07-godot-minigame-platforms.md（抓取 2026-12-07），平台官方文档 + 插件仓库 + 版权中心。
