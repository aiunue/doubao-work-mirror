---
title: Godot 引擎现状与选型
type: topic
tags: [游戏引擎, Godot, 开源, 独立游戏, 选型]
updated: 2026-12-07
ttl: 90d
sources: [raw/2026-12-07-godot-engine.md]
---

# Godot 引擎现状与选型

一句话结论：Godot 已是“2D/中小体量 3D + 买断制手游”的成熟选择，2026 年靠腾讯注资 W4 与主机移植免费化补上了最后两块短板；真正的短板只剩三个——3A 级 3D 表现力、重内购长线手游的 SDK 生态、国内人才与外包供给。

## 版本现状（2026-12-07）

- 稳定主线 **4.7**（2026-06-18，补丁 4.7.2）；**4.8 处于 RC2**（2026-12-04），正式版临近。^[extracted]
- 4.8 看点：原生 `Trail3D`、mip 级纹理流送（大世界降 VRAM）、多重反弹 AO、SSCS 接触阴影、动画贴花、编辑器主屏改造为可浮动 Dock、Label 自适应字号、可导出 Apple Vision Pro。^[extracted]
- 4.7 已落地：HDR 输出（不含 Web/Compatibility 渲染器）、`AreaLight3D`、新 Asset Store、内置虚拟摇杆、Android XR/Steam Frame。^[extracted]
- 仍维护 3.x（3.6.3 / 3.7-dev），老项目不必急迁。^[extracted]

## 许可与治理

- MIT 协议，无授权费、无分成、无装机量条款；代码全透明可改。^[extracted]
- 治理方是荷兰非营利 Godot Foundation；腾讯投的是商业公司 W4，**不是引擎本体**，因此不改变开源属性。^[extracted]
- 想改引擎本身或做工业/企业级定制是真实优势；代价是“出事故找谁”要靠 W4 这类商业支持。^[extracted]

## 生态与商业化（2026 两件大事）

1. **腾讯领投 W4 Games 1800 万美元 B 轮**（2026-08），累计融资 3300 万；附带多年亚洲战略合作（本地化、生态、市场）。中国是 Godot 第二大用户聚集地（官网访问量长期第二）。^[extracted]
2. **W4 把主机移植技术整体捐给基金会**（2026-12-04）：PS5 / Xbox Series 先行，Switch 推进中，2027 年内免费开放给有主机厂授权的开发者。^[extracted]
   - 意味着“上主机要买中间件”这条成本线在消失；但开发机资质、评级、认证依旧自己扛。^[extracted]^[inferred]

## 数据面

- Steam 上 Godot 游戏 2024、2025 连续同比 +50%；年销 >100 万美元的作品三年从 2 款到 50+ 款。^[extracted]
- 市场份额约 0.9%（2020）→ 7.1%（2025）；2025 GMTK Game Jam 占比 39%，仅次于 Unity。^[extracted]
- 《杀戮尖塔 2》是标杆：Unity 收费风波后整体重写，EA 首周 300 万份、首月约 1.08 亿美元，中国玩家约四成。^[extracted]
- 移动端：49% 的 Godot 开发者做移动；官方接管 Play Billing / Play Games / StoreKit 2 插件；商业游戏崩溃率从约 4% 修到 <1%。^[extracted]

## 判据：什么时候该选 / 不该选

| 场景 | 结论 |
|---|---|
| 2D、像素风、Roguelike、解谜、叙事 | 首选，专用 2D 引擎 + 编辑器轻（<100MB）+ 迭代快 ^[inferred] |
| 买断制 / 付费手游（iOS+Android） | 可用，2026 已有崩溃率与工具链证据 ^[extracted] |
| 桌面端 Godot 游戏移植移动 | 可行，预留 2–3 周做触控重构与商店接入 ^[extracted] |
| 小团队要上主机 | 2027 年后成本显著下降；赶近期档期仍走 W4 付费服务 ^[extracted] |
| 重内购 + 重度分析 SDK 的 F2P 长线 | 仍建议 Unity（SDK 生态差距大于引擎费用） ^[extracted] |
| 3A 级写实 3D、大团队美术管线 | 不建议，选 Unreal ^[inferred] |
| 需要 Web 导出 + C# | 受限：C# 不支持 Web（4.2 起仅桌面/移动），要么用 GDScript 要么退回 3.x ^[extracted] |

## 待复核（下次问起时先查）

- 4.8 是否已转 stable、4.9 路线图。
- 主机移植免费化的实际落地时间与申请流程（官方口径 2027 年内）。
- 国内 Godot 岗位/外包/发行（Indieark 等）生态是否随腾讯合作起量。

## 来源

- godotengine.org 首页 / download-archive / 4.8 RC2 / 4.8 beta1 / 4.7 HDR / consoles / 主机移植捐赠公告 / 移动端 2026-04 进度
- w4games.com 融资公告、GamesBeat、GameLook、Inven Global、PocketGamer
- godotawesome.com（4.7 特性汇总）、ziva.sh（移动端第三方评估）
- 游民星空、澎湃研究所（市场份额与引擎对比）

详见 `raw/2026-12-07-godot-engine.md`（抓取于 2026-12-07）。
