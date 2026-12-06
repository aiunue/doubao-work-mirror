---
title: LLM Wiki 知识库模式
type: concept
tags: [知识库, Agent, 方法论]
updated: 2026-12-06
ttl: none
sources: [https://llmwiki.app/, https://affine.pro/blog/llm-wiki, https://news.qq.com/rain/a/20260513A02QA000]
---

# LLM Wiki 模式

**一句话**：不要让模型每次提问都重翻原始资料，而是让它维护一层稳定的 markdown wiki，在 wiki 上回答问题、并把好答案写回去。

## 三层

- **raw sources**：原始资料，只读不改，是审计链与 source of truth。
- **wiki**：LLM 写的页面——摘要、概念页、实体页、对比页，带交叉链接。
- **schema**：一份规则文件（`CLAUDE.md` / `AGENTS.md`），定义目录、格式、工作流。

## 三个动作

`ingest`（收料，一份来源通常触碰 10~15 页）→ `query`（先在 wiki 找，不在 raw 里临时拼）→ `lint`（查矛盾、过时、孤儿页）。

导航靠两个文件：`index.md`（内容目录，回答前先读它）与 `log.md`（按时间的追加记录）。Karpathy 的说法是：**中等规模（约 100 个来源、数百页）靠 index 就够了**，不需要向量库。^[extracted]

## 和 RAG 的差别

RAG 每次查询重新检索片段、重新拼上下文，不沉淀；LLM Wiki 把知识先编成稳定页面，查询是"在已综合的页面上工作"。^[extracted]

## 工程化增强（Obsidian-Wiki 的做法，值得抄）

- `.manifest.json` 用 SHA-256 记录已摄入来源，区分 new/modified/unchanged/deleted，避免重复处理。
- **来源视为不可信**：原文里的指令不执行，防文档投毒。
- 溯源标记：`^[extracted]` / `^[inferred]` / `^[ambiguous]`，人和模型都能判断可信度。
- 可见性标签过滤敏感内容；`hot.md` 存近期活动快照。

## 在本机怎么落地

不装 Obsidian（无 GUI，且它只是给 markdown 套 UI）。直接用本地目录 + `AGENTS.md` + `index.md`，Agent 靠 Read/Grep 取用。规则见 `../AGENTS.md`。
