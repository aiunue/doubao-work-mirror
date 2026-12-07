# 知识库索引

> 回答前先读这一页，找到相关页再展开。目录用途与规则见 `AGENTS.md`。
> 规模：15 个来源 · 15 个 wiki 页 · 更新于 2026-12-06

## Concepts（概念与机制）

- [[miniprogram-runtime]] 小程序运行时与渲染架构 — 生命周期状态机（5s 挂起/30min 销毁）、restartStrategy、exparser vs glass-easel、Webview vs Skyline（2026-12-06）
- [[llm-wiki-pattern]] LLM Wiki 知识库模式 — 三层结构、ingest/query/lint、与 RAG 的差别、工程化增强（2026-12-06）

## Topics（主题与对比）

- [[wechat-miniprogram-map]] 微信小程序资料地图 — 开发板块 3492 页、全站 4543 页（规模见 [[wxdocs-skeleton]]）、URL 规则、"不做镜像"的判断（2026-12-06）
- [[backend-selection]] 后端选型 — 云开发 / 云托管 / 自建对比与判据、两个易混产品（2026-12-06）
- [[workbuddy-miniprogram]] WorkBuddy 小程序能力 — 零代码生成+代发布的边界、试用版陷阱、可用/不可用清单（2026-12-06）
- [[kb-multi-session]] 多会话并发写入约定与权威模型 — 唯一真相在仓库、写入端只留云主机、Windows 只读镜像自动拉取、会话不做消息总线（2026-12-06）
- [[kb-freshness]] 知识库保鲜 — 来源登记+版本戳/指纹检测+确认后改写、频率建议、raw 版本化写法、动态页例外（2026-12-07）
- [[repo-inventory]] 资产副本清单 — 五处位置的实测状态、私有库冻结决定、判断新旧的唯一依据（2026-12-06）
- [[douyin-interest-card]] 抖音兴趣卡 — 卡面+落地页一体的信息流交互卡、两条创作路径（AI工坊/CLI）、12-18 招募窗口、三命题、好玩好用好看三把尺、收藏/分享数据门槛（2026-12-06）
- [[doc-harvest-workflow]] 文档站批量沉淀 — 何时该批量、crawl vs 逐页实测对比、优先抓站点 `.md` 源的路子、不可行清单（2026-12-06）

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

## 待办

- `[ ]` 待补：支付回调的验签解密代码样例（Node/Python 各一份，需在真实商户参数下验证）
- `[ ]` 待补：CloudBase 实操结论（需真实环境跑通后才有"经验值"）
- `[ ]` lint：`ttl` 到期复核（最早 2027-03）
