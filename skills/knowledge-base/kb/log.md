# 时间线

## 2026-12-06

- 建库。采用 Karpathy LLM Wiki 模式：`raw/` 只读、`wiki/` 由 Agent 维护、`AGENTS.md` 定规则；不引入 Obsidian / 向量库。
- ingest 3 份来源：官方 `miniprogram-ci` 概述、微信云托管 CLI 指南、WorkBuddy 小程序发布文档 + CloudBase 博客。
- 产出 6 页：1 concept、3 topics、2 references，全部标注来源与 ttl。
- 结论留存：① 官方站 3492 页，不做本地镜像，改"索引+现查"；② WorkBuddy 是产品闭环不可搬运，CloudBase 后端可独立接入；③ 上传链路可用 `miniprogram-ci` 无头完成，无需开发者工具。
- 2026-12-06 ingest: Firecrawl Local（X 帖子 + changelog 脚注 + crates.io README + 实测文章）→ raw/2026-12-06-firecrawl-local-crawl.md, wiki/references/firecrawl-local.md
- 2026-12-06 库迁入技能目录 kb/，随账号跨环境同步（原项目目录改为软链）
- 2026-12-06 确立同步方式：事实源在云主机 kb/，跨机器靠版本化资产包（tar.gz）发布；GitHub 私有库 aiunue/doubao-work 已建但未接入推送凭据
- 2026-12-06 远端已接通：GitHub 私有库 `aiunue/doubao-work`（main 分支），含 skills/knowledge-base（含 kb/）与 skills/wechat-miniprogram-dev；同步协议见仓库 README.md
