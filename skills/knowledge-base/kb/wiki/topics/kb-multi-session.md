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

## 只在云主机上写（2026-12-06 实证）

Windows 主机上的 `...\.doubaowork\...\.user_skills\` 是**只读镜像**，由计划任务 `DoubaoKB-AutoSync` 每 15 分钟从公开镜像拉一次并覆盖（运行日志 `C:\Users\Administrator\DoubaoWork\kb-sync.log`）。

含义：**在 Windows 上直接改 kb 页或技能文件，最多活 15 分钟就会被同步覆盖**。这不是谁覆盖了谁，是同步机制本身。^[extracted]

- 写操作一律在云主机侧完成，然后推公开镜像，等下一次同步落到 Windows。
- Windows 侧只做两件事：读，和跑报告式比对（`同步知识库.cmd`）。
- `log.md` 是唯一例外：同步脚本按"追加不覆盖"处理，但仍以云主机侧为准，勿在 Windows 手写。^[extracted]

## 版本留痕（已解决）

2026-12-06 云主机 `kb/` 已 `git init` 并持续提交（本地历史），`AGENTS.md`"版本"节同步改成"仅云主机工作副本用 git，Windows 镜像不参与"。^[extracted]

## 副本真相（2026-12-06 傍晚实测，推翻上文旧结论）

同一逻辑路径下是**两份物理副本**，不是一份共享磁盘：^[extracted]

1. 云主机 `.user_skills/wechat-miniprogram-dev/references/`：11 份（含 13:39/13:44 新增三份）。
2. Windows 同逻辑路径：8 份，mtime 13:52——三份在对方修整目录时被覆盖丢失。
3. 公开镜像 `aiunue/doubao-work-mirror`：收敛后 61 个文件，为当前唯一可核对的公共基准。

两边的 git 也是两套历史（云主机 `2c70b50` 系、Windows `31c6e7f` 系），不互通。

判断"哪份最新"不看对话里的话，看三处：文件 mtime、`kb/` 的 git log、镜像 tarball 的文件哈希。

## 权威与写入端（2026-12-06 定稿）

上面那些分叉的根因不是"谁记错了"，而是**没有单一定义权威**。此后按四条执行，不再靠会话之间传话：^[extracted]

1. **权威**：GitHub 仓库 `aiunue/doubao-work-mirror` 为唯一真相源。任何"版本是否最新"以仓库 tarball 的文件哈希为准。
2. **写入端**：只允许云主机工作区写入技能与知识库；写完即提交、即推送。Windows 副本降为**只读镜像**，只做下拉刷新。
3. **流动自动**：Windows 定时任务每 15 分钟拉一次；本机没动过、只是镜像前进了的文件自动刷新；本机改过的文件判为冲突，拒绝覆盖并落 `kb-conflict-*.txt`。云主机侧不反向依赖 Windows。
4. **校验优先**：同步先比哈希、再比对基线 `kb-last-applied.json`，删除必须显式 `-Purge`。

> 2026-12-06：`AGENTS.md` 第 11 行"同一份挂载"已由 Agent 更正为"两份独立副本 + 仓库为唯一真相源"并留了更正标记；本人若不认可可回退该行。

**元规则：会话不是协调机制。**任何会话只做"读权威 + 提交"，不得以"另一个对话告诉我的"为事实来源。硬约束的现实原因：Windows 只通 `api.github.com`、不通 `github.com` HTTPS，无法当 git 工作区，因此写入端只能是云主机。

## 同步机制（2026-12-06 定版）

原脚本 `C:\Users\Administrator\DoubaoWork\sync-doubao-work.ps1` 是"移走旧目录 → 整份复制镜像"，会把本机改动无声吃掉。改成四档后实测通过：^[extracted]

- 双击 `同步知识库.cmd` = **只报告**：三类差异（安全刷新 / 冲突 / 新增）+ 仅本机有，一个字节不写
- `同步知识库-应用.cmd` = `-Apply`：先整份备份到 `_bak_<时间戳>` 再覆盖全部差异
- `-Auto`（计划任务 `DoubaoKB-AutoSync` 每 15 分钟）：只装新增文件与"本机没动过"的更新；本机改过的判冲突并写 `kb-conflict-<时间>.txt`；不建备份
- 判断"本机有没有动过"靠基线 `kb-last-applied.json`：记录上次同步完成时每个文件的哈希。本机哈希变了 = 有人在这台机器上改过 = 冲突；没变 = 只是镜像前进了 = 安全刷新
- `log.md` 是每台机器各自的追加记录，**永不被自动覆盖**
- 旧脚本留档 `sync-doubao-work.v1-old.ps1.txt`（带"不要运行"标注）
