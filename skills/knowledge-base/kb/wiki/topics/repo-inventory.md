---
title: 资产副本清单与冻结决定
type: topic
tags: [知识库, 协作, 仓库]
updated: 2026-12-06
ttl: none
sources: []
---

# 资产副本清单与冻结决定

同一套技能 + 知识库在这个账号下一度散成多处。2026-12-06 逐个查清并定了处置：^[extracted]

| # | 位置 | 角色 | 状态（2026-12-06 核查） |
|---|---|---|---|
| 1 | 云主机 `/home/user/.../.user_skills/` | **唯一写入端** | 工作副本，自带 git，持续提交 |
| 2 | Windows `...\.doubaowork\...\.user_skills\` | 只读镜像 | 计划任务 `DoubaoKB-AutoSync` 每 15 分钟拉取，不参与 git |
| 3 | 仓库 `aiunue/doubao-work-mirror`（公开） | **唯一真相源** | 62 个文件，含 skills/knowledge-base 全量 + data + tools |
| 4 | 仓库 `aiunue/doubao-work`（私有） | **已冻结** | 只剩 8 份 references，缺 performance / payments-subscribe / review-rejections 三份，相当于 13:39 前的旧状态；不再写入、不再作为任何判断依据；README 顶部已加「已冻结」横幅（2026-12-06，commit 7626101），指向镜像 |
| 5 | Windows `DoubaoWork\skills` | 空目录 | Windows 的"本地技能根"为空，以它为根检索会得出"技能里什么都没有"，属配置假象 |

## 判据

- 问"是不是最新"：只查第 3 项仓库 tarball 的文件哈希，不看对话、不看某台机器的 mtime。
- 私有库为什么留着不删：删了历史不可恢复；冻结（不写、不读、不引用）+ README 横幅已经足够消除分叉风险，不必 archive。
- 同步完成后的客观状态（2026-12-06 16:1x）：云主机 vs 镜像逐文件零差异；Windows 拉取后 62/62 一致、safe update 0、conflict 0、local only 0。

## 关联

- 写入纪律与冲突处理：[[kb-multi-session]]
- 复发检测：`python3 tools/kb-write-check.py`
