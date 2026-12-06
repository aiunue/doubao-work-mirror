---
title: 知识库多会话并发写入约定
type: topic
tags: [知识库, 协作, 一致性]
updated: 2026-12-06
ttl: none
sources: []
---

# 知识库多会话并发写入约定

一个账号可能同时开多个会话，多个 Agent 会往同一个 `kb/` 写。没有约定时会出现"同一页被两份理解覆盖"和"计数/索引漂移"。

## 已发生的事实

2026-12-06 13:26，另一个会话在同一 KB 内新增 5 页（`wxcloud-cli`、`miniprogram-ci`、`backend-selection`、`workbuddy-miniprogram`、`llm-wiki-pattern`）并改写 `AGENTS.md`、`index.md`、`sources.json`。同期本会话在补支付/审核与骨架索引。^[extracted]

后果不是内容错，而是**计数漂移**：`index.md` 写"8 个来源"，`sources.json` 实为 13 条。^[extracted]

## 一条命令先看状态

动笔前跑 `python3 tools/kb-write-check.py`（默认看最近 24 小时）：列出未提交改动、最近 3 次提交、窗口内被改过的文件。看到不认识的改动就先读，别覆盖。^[extracted]

## 写入前必做（三步）

1. 读 `index.md` 与 `log.md` 尾部各一次：确认目标页是否已被别处新建，避免重复建页。
2. 看目标文件 mtime：若晚于本次任务开始时间，说明别人刚写过，先读再改，只做增量。
3. 改 `index.md`、`sources.json` 这类"全局计数"文件前重新读一遍，不凭记忆改数字。

## 写入方式

- `log.md` 只追加，行尾带会话标记（如 `[s-38458721523075330]`），便于分辨谁写的。
- 自己新建的页才整页重写；别人建的页只追加小节或改错句。
- 同一主题两侧都要写时，**事实留在 KB、步骤留在技能**，别两边各抄一份。

## 未解决

`AGENTS.md` 第 85 行写"本库用 git 管版本"，但本机 `kb/` 下无 `.git`，该承诺未兑现。要么补 git 初始化，要么改掉这句话——属"人可改"范畴，需本人决定。^[ambiguous]

## 三份副本（2026-12-06 实测确认）

同一套技能/知识库在这个账号下存在三个位置，这是"不同会话给出相反答案"的物理原因：^[extracted]

1. `.user_skills`（`...\.doubaowork\agent_mode\workspace\.user_skills`）：**云主机与 Windows 是同一份**。在 Windows 上能看到云主机 14:15 建的 `.gitignore`、`tools/wxdocs-skeleton.py`、`wiki/topics/kb-multi-session.md`。
2. `C:\Users\Administrator\DoubaoWork\skills`：Windows 的本地技能根，**当前为空**。以它为根检索会得出"技能里什么都没有"。
3. 公开镜像 `aiunue/doubao-work-mirror`：53 个文件，**落后本机**——4 个文件的内容比本机旧（`index.md`、`log.md`、`doc-harvest/SKILL.md`、`wxdocs-skeleton.md`），3 个本机文件镜像里没有（`tools/wxdocs-skeleton.py`、`kb-multi-session.md`、`.gitignore`）。^[extracted]

判断"哪份最新"不看对话里的话，看三处：文件 mtime、`kb/` 的 git log、镜像 tarball 的文件哈希。

## 同步脚本已改为报告优先

原脚本 `C:\Users\Administrator\DoubaoWork\sync-doubao-work.ps1` 是"移走旧目录 → 整份复制镜像内容"，会把本机改动无声吃掉（按上面 4 个差异，跑一次就会回退我刚做的修正）。^[inferred]

改造后（2026-12-06 实跑两遍验证）：^[extracted]

- 双击 `同步知识库.cmd` = **只报告**：逐文件 sha256 比对，列出「会被覆盖 / 会新增 / 仅本机有」，一个字节不写
- `同步知识库-应用.cmd` = `-Apply`，先整份备份到 `_bak_<时间戳>` 再只覆盖有差异的文件
- 本机独有文件默认保留，只有 `-Apply -Purge` 才删
- 旧脚本留档 `sync-doubao-work.v1-old.ps1.txt`（带"不要运行"标注）
