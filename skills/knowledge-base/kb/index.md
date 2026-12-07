# 知识库索引

> 回答前先读这一页，找到相关页再展开。目录用途与规则见 `AGENTS.md`。
> 规模：29 个来源 · 26 个 wiki 页 · 更新于 2026-12-07

## Concepts（概念与机制）

- [[miniprogram-runtime]] 小程序运行时与渲染架构 — 生命周期状态机（5s 挂起/30min 销毁）、restartStrategy、exparser vs glass-easel、Webview vs Skyline（2026-12-06）
- [[llm-wiki-pattern]] LLM Wiki 知识库模式 — 三层结构、ingest/query/lint、与 RAG 的差别、工程化增强（2026-12-06）

## Topics（主题与对比）

- [[wechat-miniprogram-map]] 微信小程序资料地图 — 开发板块 3492 页、全站 4543 页（规模见 [[wxdocs-skeleton]]）、URL 规则、"不做镜像"的判断（2026-12-06）
- [[backend-selection]] 后端选型 — 云开发 / 云托管 / 自建对比与判据、两个易混产品（2026-12-06）
- [[oss-gap-fill-miniprogram]] 小程序开源补缺 — 无 GUI 跑开发者工具、E2E 三条路线、开源后端的备案硬门槛、组件库（2026-12-07）
- [[workbuddy-miniprogram]] WorkBuddy 小程序能力 — 零代码生成+代发布的边界、试用版陷阱、可用/不可用清单（2026-12-06）
- [[kb-multi-session]] 多会话并发写入约定与权威模型 — 唯一真相在仓库、写入端只留云主机、Windows 只读镜像自动拉取、会话不做消息总线（2026-12-06）
- [[kb-freshness]] 知识库保鲜 — 来源登记+版本戳/指纹检测+确认后改写、频率建议、raw 版本化写法、动态页例外（2026-12-07）
- [[repo-inventory]] 资产副本清单 — 五处位置的实测状态、私有库冻结决定、判断新旧的唯一依据（2026-12-06）
- [[douyin-interest-card]] 抖音兴趣卡 — 卡面+落地页一体的信息流交互卡、两条创作路径（AI工坊/CLI）、12-18 招募窗口、三命题、好玩好用好看三把尺、收藏/分享数据门槛（2026-12-06）
- [[doc-harvest-workflow]] 文档站批量沉淀 — 何时该批量、crawl vs 逐页实测对比、优先抓站点 `.md` 源的路子、不可行清单（2026-12-06）
- [[douyin-github-projects]] 抖音抓取 GitHub/官方项目清单 — 按日期归档视频提到的仓库、用途、对标账号与核验状态（2026-12-07）
- [[godot-minigame]] Godot 做微信/抖音小游戏 — 抖音官方仅锁 4.5、微信靠社区插件、4MB 主包与中文字体是硬坑、软著是关键路径（2026-12-07）
- [[godot-engine]] Godot 引擎现状与选型 — 4.7 稳定/4.8 RC2、4.8 新特性、腾讯领投 W4、主机移植 2027 免费化的真实边界（2026-12-07）

## 线索收藏（见过、可能用上，待了解）

> 只做候选记录，不代表已调研；状态：待了解 / 已试用 / 已淘汰。判定标准见 `AGENTS.md`「线索类素材」。

- [[clipcat-skill]] Clipcat Skill — 装进 Agent 的 TikTok 带货爆款复刻技能（查案例/拆结构/换品复刻/出片），待试用（2026-12-07）
- [[agent-brain-skill]] agent-brain-skill — Agent 大脑/记忆/评测 Skill 包，7 模块；已迁移可用部分进 profile 层，个人搬运未验证（2026-12-07）
- [[multi-agent-parallel-gap]] 多 Agent 并行编排 — 当前能力差距备查，本期不迁移（2026-12-07）

## Profile（个人画像与风格）

> 关于本人的稳定口径；只存脱敏角色级信息，禁写经营数据/人名/纠纷/金额/密钥。规则见 `AGENTS.md`「Profile 层」。

- [[me]] 我是谁 — 身份岗位类型、业务领域、阶段目标、决策偏好快照
- [[preferences]] 偏好与决策约束 — 工作偏好、决策约束、绝对红线
- [[voice]] 表达风格与拉黑词 — 语气句式、认可范例、永久禁用官话
- [[taste]] 审美标杆与终审标准 — 标杆/雷区、ALWAYS/NEVER、审稿口径

## References（参数与速查）

- [[wxdocs-skeleton]] 官方文档全站骨架 — 4543 条 URL 索引（开发 3492 / 运营 473 / 安全 55 / 介绍 21 / 设计 10），按关键词定位再单页抓（2026-12-06）
- [[miniprogram-framework-nav]] 框架指南分区与取料 — 307 页如何按主题取、`/index.md` 口径、哪些数字必须现查（2026-12-06）
- [[miniprogram-ci]] 上传/预览速查 — 密钥与 IP 白名单、project 对象、包体积门禁、packNpm（2026-12-06）
- [[wxcloud-cli]] 云托管 CLI 速查 — login / service:create / run:deploy / rollback 与返回码（2026-12-06）
- [[firecrawl-local]] Firecrawl Local 速查 — 本机部署位置、fcserve、实测耗时（0.3–3.6s/页、25页2.1s）、口径与边界（2026-12-06）

## 原始资料（raw/，只读）

- `raw/2026-12-06-miniprogram-ci.md` 官方 CI 概述原文摘录
- `raw/2026-12-06-wxcloud-cli.md` 官方 CLI 原文摘录
- `raw/2026-12-06-workbuddy-miniprogram.md` WorkBuddy 发布文档 + CloudBase 博客摘录
- `raw/2026-12-06-firecrawl-local-crawl.md` Firecrawl Local 发布与第三方实测摘录
- `raw/2026-12-06-miniprogram-pay-subscribe-review.md` 支付/订阅消息/审核规则原文摘录
- `raw/2026-12-06-miniprogram-framework-runtime.md` 框架指南运行时与渲染原文摘录
- `raw/2026-12-06-douyin-interest-card-official.md` 抖音开放平台兴趣卡全面开放公告原文（命题/优质标准/有效卡认定）
- `raw/2026-12-06-douyin-interest-card-external.md` 兴趣卡产品形态第三方观察 + Feed 直玩设计规范摘录
- `raw/2026-12-06-firecrawl-local-bench.md` 云主机部署过程与逐项实测记录
- `raw/2026-12-07-oss-alternatives-miniprogram.md` 开源补缺来源摘录（Linux 移植版工具、automator、miniprogram-ci、域名备案规则、CloudBase for Supabase、Taro H5、组件库、wxml lint）
- `raw/2026-12-07-stickman-video-director.md` 抖音火柴人 Skill 视频摘录 + ASR 全量逐字稿（kaomei/stickman-video-director）
- `raw/2026-12-07-godot-minigame-platforms.md` 两端包体/必接项/变现/资质口径 + 插件与 CI 项目摘录
- `raw/2026-12-07-godot-engine.md` Godot 版本节奏、4.7/4.8 特性、W4 融资与主机移植捐赠摘录

## 待办

- `[ ]` 待补：支付回调的验签解密代码样例（Node/Python 各一份，需在真实商户参数下验证）
- `[ ]` 待补：CloudBase 实操结论（需真实环境跑通后才有"经验值"）
- `[ ]` lint：`ttl` 到期复核（最早 2027-03）
- `[x]` 镜像对齐：13 个历史积压文件已补推公开镜像（缺 11、落后 2），远端与本地一致、Windows local-only 清零（2026-12-07）
