---
title: 抖音视频抓取的 GitHub / 官方项目清单
type: topic
tags: [抖音, GitHub, 项目清单, AI视频, Skill]
updated: 2026-12-07
ttl: 180d
sources: [raw/2026-12-07-stickman-video-director.md]
---

# 抖音视频抓取项目清单

**一句话**：按抓取日期归档抖音视频里提到的 GitHub 仓库 / 官方项目 / 对标账号；每条含来源视频、仓库地址、用途与核验状态。后续新抓到的项目按时间倒序追加到下表。

## 清单

| 抓取日期 | 项目 / 仓库 | 地址 | 用途 | 来源视频 | 核验 |
|---|---|---|---|---|---|
| 2026-12-07 | kaomei/stickman-video-director | https://github.com/kaomei/stickman-video-director | Agent Skill：把话题/文章/脚本转成火柴人动画视频；Model Engine（A，1–3 分钟短片，默认 Google Flow，可换 Seedance）/ Code Engine（B，5–10 分钟长内容）；9 种画风；MIT | 抖音「赛博自由老爹」https://v.douyin.com/SgaA_cnjvu8/ | 已核验仓库存在；第三方榜单 Stars≈9.6k（2026-12-02 口径） |
| 2026-12-07 | YouTube 对标频道 Zenn | https://www.youtube.com/@Zenn0009 | 火柴人爆款频道参照样本（历史/商业/科普解说风） | 同上 | 画面展示，未独立复核订阅与播放数据 |

## 项目要点（stickman-video-director）

- **定位**：跑在 Claude Code / Codex / Cursor / Gemini CLI / Amp 等编码 Agent 内的 Skill；不是 MCP、不单独起 API 服务，装好后对话调用。^[extracted]
- **工作流**：给话题 / 需求 / 文章链接 / 故事脚本 → 选模式与画风 → Agent 出脚本、画风、音色供确认 → 先出简短样片 → 确认后再生成整条视频。^[extracted]
- **两段配套指令**（作者附在仓库/整理文档中）：① 扫描全网火柴人爆款黑马，找选题与对标账号；② 拆解爆款视频内容结构并迁移到新题材，把抛悬念 / 转折 / 揭秘安排到具体时间节点。^[extracted]
- **边界**：它是"导演"不是"渲染器"——分镜与提示词由它产出，实际画面仍依赖接入的视频生成模型；输出质量与成本随模型走。^[inferred]

## 待复核

- [ ] bilibili 整理文档页内的完整链接（视频末尾画面分辨率不足，未能逐字辨识）。
- [ ] 仓库最新 Star/Fork 数与支持的视频模型清单（ttl 到期复核）。
