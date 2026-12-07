---
title: agent-brain-skill — AI Agent 大脑/记忆/评测 Skill 包
type: reference
tags: [线索, AI工具, Agent, 记忆体系, 评测]
updated: 2026-12-07
ttl: 180d
status: 已试用
sources: []
---

# agent-brain-skill

开源 Skill 包，把一篇 X 长文的 7 大模块工程化封装：Briefs 派单、Memory 持久记忆、Skills 单任务技能、Evals 评测自进化、Taste 品味审稿、Parallel Agents 并行、Routines 定时复盘。^[inferred]

## 何时可能用上

- 想给 AI Agent 搭持久记忆、任务规范、审美审稿或自动评测体系时，参考其模块划分与模板结构。
- 对照本库 `wiki/profile/` 四页设计的来源思路时回看。

## 关键信息

- 仓库：`bianhai-111/agent-brain-skill`（GitHub）；MIT 协议。
- 安装（其官方方式，本库未采用）：`git clone https://github.com/bianhai-111/agent-brain-skill.git && cd agent-brain-skill && bash install.sh`。
- 适配宿主：Antigravity / Claude Code / Codex / Cursor / OpenClaw / Grok Bot。

## 出处

- GitHub 仓库页；抖音图文（@黑皮K｜数字游民），见到日期 2026-12-07。

## 备注

- **可信度口径**：个人搬运/封装，截至 2026-12-07 仅 2 Star、1 Fork、1 次提交；宣传话术（"前 0.1%""自我进化大脑""爆火神贴"）不作事实引用，未经独立验证。
- 其 demo 通过率 16.7%→66.7%→100% 为**固定规则脚本 × 固定 demo 集结果，非真实写作质量承诺**。
- 安装脚本只做文件复制、无联网下载/改系统；Python 评测脚本只读文本做规则判定（已审）。
- 本次已把其中可用部分迁移进本库：profile 四页（me/preferences/voice/taste）、Brief 归技能、Evals 降级路径；Part6 并行、Part7 定时复盘本期不迁移（见 [[multi-agent-parallel-gap]]）。
