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
- 2026-12-06 实测补录：`firecrawl-local 0.1.1` 装入云主机 `~/.cargo/bin`（单线程编译 5m53s，双线程曾 OOM）；新增 `fcserve` 启动脚本；`serve` 在代理环境需 `--allow-private`
- 2026-12-06 新增 raw/2026-12-06-firecrawl-local-bench.md（部署过程 + 12 项实测耗时 + 4 个坑）
- 2026-12-06 更新 wiki/references/firecrawl-local.md（加"本机现状"与实测口径）、新增 wiki/topics/doc-harvest-workflow.md（批量 vs 逐页对比、站点 `.md` 源路子）
- 2026-12-06 建技能 `doc-harvest`（批量抓取命令模板），kb 只留判断与指针，不复制步骤
- 2026-12-06 补录 wechat-miniprogram-map 页：微信文档 `.md` 端点与批量抓取口径
- 2026-12-06 说明：本环境 `kb/` 下无 `.git`，本次未做本地提交；需要版本留痕时先 `git init` 或接远端
- 2026-12-06 建保鲜机制：kb/sources.json（4 个来源登记 url/captured/last_edit/hash/ttl）、kb/tools/kb-refresh.py（只读体检，退出码 1 表示有变化）；首次登记并验证幂等
- 2026-12-06 新增 wiki/topics/kb-freshness.md（判定优先级：版本戳 > 正文指纹 > ETag > map 比对；自动只报告、改写由人确认）
- 2026-12-06 落地周检：定时任务「知识库来源体检」（cron 0 20 * * 0，云端），只报告不自动改写；写入 kb-freshness 页
- 2026-12-06 ingest 小程序框架指南（dev/framework）：不做全量镜像，取运行时/渲染/生命周期主题 → raw/2026-12-06-miniprogram-framework-runtime.md + wiki/concepts/miniprogram-runtime.md + wiki/references/miniprogram-framework-nav.md
- 2026-12-06 取料口径确认：框架指南每页带"最后一次编辑于"与 `/index.md`；crawl 40 页 6.2s
- 2026-12-06 定架构：小程序业务=1 个入口技能（wechat-miniprogram-dev）+ 分层 references + 知识库事实层；不拆平行技能
- 2026-12-06 新增技能 reference `performance.md`（启动/setData/内存/导航，依据官方 performance 系列，版本戳 2026-08-21）
- 2026-12-06 技能路由表补两行：性能排查、纯原理问题转知识库；kb 机制页回链技能
- 2026-12-06 状态澄清：助手为回合制执行，回复发出即本轮结束、不自动续跑；此前"我会自己补支付/订阅与审核库"未落地，已在 index 待办中标注"承诺但未执行"，避免下次误以为已完成
- 2026-12-06 补齐两块缺口（上轮承诺、本轮实际执行）：技能新增 `references/payments-subscribe.md`（下单/调起/回调/查单/关单 + 订阅消息三步 + 前置清单）、`references/review-rejections.md`（六类驳回原因 + 提审 8 条快查）
- 2026-12-06 ingest 支付与审核来源：jsapi 下单 4012791897、调起 4012791857、回调 4012791861、开发指引 4012791870、订阅消息页（2026-11-12）、wx.requestPayment、reject.md → raw/2026-12-06-miniprogram-pay-subscribe-review.md
- 2026-12-06 index 待办已划掉"支付/订阅""审核库"，仅保留"回调验签解密代码样例（需真实商户参数验证）"
- 2026-12-06 建全站骨架：crawl 各板块入口 → kb/data/wxdocs-skeleton.tsv（4543 条 url/title/last_edit/section）；新增 wiki/references/wxdocs-skeleton.md
- 2026-12-06 口径修正：此前"3492 页"只是 /miniprogram/dev 一支；全站（含运营/安全/介绍/设计）合计 4543 条
- 2026-12-06 建重建脚本 tools/wxdocs-skeleton.py（--quick 冒烟 20s 通过；--update 归档旧表）并挂季度定时任务「小程序文档骨架重建」（1/4/7/10 月 1 日 21:30）
- 2026-12-06 14:15 发现并发会话（38458721184407298, 13:26）已在本库新增 wxcloud-cli/miniprogram-ci/backend-selection/workbuddy-miniprogram/llm-wiki-pattern 五页并改写 AGENTS/index/sources；本会话停止重复取料，改为一致性收口 [s-38458721523075330]
- 2026-12-06 14:24 修正 index 计数：来源 8→13（sources.json 实为 13 条）、地图页 3492→4543；新增 wiki/topics/kb-multi-session.md 定义并发写入约定 [s-38458721523075330]
- 2026-12-06 14:27 新增 tools/kb-write-check.py（动笔前自检：未提交改动/最近提交/24h 内变更文件），约定页同步补"一条命令先看状态" [s-38458721523075330]
- 2026-12-06 14:30 实测三份副本：`.user_skills` vm 与 Windows 同一份；Windows 本地根 `DoubaoWork\skills` 为空；公开镜像 53 文件、4 处落后本机、缺 3 个本机文件 [s-38458721523075330]
- 2026-12-06 14:30 改造 Windows 同步脚本为报告优先（默认零写入；-Apply 先整份备份；本机独有默认保留；-Purge 才删；.git 不计入），实跑两遍；旧脚本留档 v1-old.ps1.txt，新增 同步知识库-应用.cmd [s-38458721523075330]

- 2026-12-06 [s-38458721523075330] 定稿"权威与写入端"四条：仓库为唯一真相、写入端只留云主机、Windows 只读镜像每 15 分钟拉取、冲突拒绝覆盖；更正"两台同一份磁盘"的旧结论。

- 2026-12-06 [s-38458721523075330] 更正上条记录（第 37 行）："三份副本、vm 与 Windows 同一份"是当时误判，实为两份物理副本 + 滞后单向同步；权威模型见 [[kb-multi-session]] 定稿节。

- 2026-12-06 [s-38458721523075330] 更正 AGENTS.md 第 11 行（"同一份挂载"→两份独立副本）与"版本"节（仅云主机用 git），留更正标记；用户授权我代为决定。

- 2026-12-06 [s-38458721523075330] 校正 log 时间戳：把事后估算的 14:2x/14:5x 换成 git 提交真实时间（14:15/14:24/14:30）；以后 log 写时间一律取 `git log --date=format:%H:%M`。

- 2026-12-06 [s-38458721523075330] 查清私有库 aiunue/doubao-work：仅 8 份 references（缺新三份），决定冻结不删；新建 wiki/topics/repo-inventory.md 记录五处副本与判据。
- 2026-12-06 15:2x 复核并发成果：三份 references（performance / payments-subscribe / review-rejections）已落地；但 `wechat-miniprogram-dev/SKILL.md` 的路由表未连上它们，按渐进式加载等于"存在但找不到"，已补 4 行入口（性能 / 支付与订阅 / 驳回对照 / 提审配合）[s-38458721184407298]
- 2026-12-06 15:3x 实证并写进约定页 `kb-multi-session`：「Windows 侧是只读镜像，计划任务 DoubaoKB-AutoSync 每 15 分钟覆盖；在 Windows 手改 kb/技能最多存活 15 分钟」——此前把三次被覆盖误记成"并发会话覆盖"，实为同步机制 [s-38458721184407298]
- 2026-12-06 15:2x 核实 Windows 端 Python：`python` 3.13.18 可用、`py` 不存在、node v22.23.2；`AGENTS.md` 机械件表据此把"未验证"改为已核实结论 [s-38458721184407298]

- 2026-12-06 19:4x 调研抖音兴趣卡并落盘：新增 raw/2026-12-06-douyin-interest-card-official.md（官方全面开放公告：三命题、好玩好用好看、收藏/分享数据门槛、12-01~12-18 招募窗口）、raw/2026-12-06-douyin-interest-card-external.md（产品形态第三方观察+Feed直玩设计规范）；新建 wiki/topics/douyin-interest-card.md；index 与 sources.json 同步。[s-38458775387567362]

- 2026-12-07 09:4x 开源补缺调研落盘：新建 wiki/topics/oss-gap-fill-miniprogram.md 与 raw/2026-12-07-oss-alternatives-miniprogram.md，index 同步（15 来源 / 16 wiki 页）；sources.json 未登记，待 kb-refresh 补 hash。结论：仅"无 GUI 跑开发者工具"有开源解（msojocs/wechat-web-devtools-linux，CLI 模式），后端开源受备案域名硬约束不换栈。

- 2026-12-07 12:4x 抖音视频抓取落盘：视频 7716096057540758825（作者「赛博自由老爹」），提取并核验仓库 kaomei/stickman-video-director（MIT，Agent Skill，火柴人动画视频工作流）；新建 raw/2026-12-07-stickman-video-director.md（含 ASR 全量逐字稿）与 wiki/topics/douyin-github-projects.md（抖音抓取项目清单，按日期归档）；index 同步（16 来源 / 17 wiki 页），sources.json 已登记（dynamic，hash 待补）。[s-38458753958728962]

- 2026-12-07 12:1x 建立「线索类素材」收录机制：AGENTS.md 补三类区分、三问判定、线索卡片五段格式与流转规则；index.md 新增「线索收藏」分组。首条样板：clipcat-skill（TikTok 带货爆款复刻 Agent 技能，待了解），raw/2026-12-07-clipcat-skill.md + wiki/references/clipcat-skill.md，sources.json 已登记（dynamic，ttl 180d）。

- 2026-12-07 16:4x Godot 引擎调研落盘：新建 raw/2026-12-07-godot-engine.md 与 wiki/topics/godot-engine.md（版本节奏、4.7/4.8 特性、腾讯领投 W4 1800 万美元、W4 把主机移植技术捐给基金会、移动端崩溃率 <1%、市场份额 7.1%、场景选型判据）；index 同步（23 来源 / 19 wiki 页），sources.json 补 6 条（dynamic，hash 待补）。结论：Godot 已够用于 2D/中小 3D/买断制手游，短板剩 3A 级写实 3D、重内购 F2P 的 SDK 生态、国内人才供给。

- 2026-12-07 17:3x Godot 小游戏准备落盘：新建 raw/2026-12-07-godot-minigame-platforms.md 与 wiki/topics/godot-minigame.md（微信/抖音包体口径、抖音必接侧边栏复访、官方仅支持 Godot 4.5、社区插件 4.7.2 双端、无系统字体须内嵌子集 CJK、软著 60 日法定期限、流量主 UV>500 门槛、可用开源项目清单）；index 同步（29 来源 / 20 wiki 页），sources.json 补 6 条。产出交付物「Godot小游戏-开工前准备清单.md」。

- 2026-12-07 22:1x agent-brain 迁移落盘：经三轮子代理评审（首轮未过→二次有条件通过→三次放行）。AGENTS.md 新增 Profile 层规则（四页拆分、豁免 sources/溯源、脱敏红线与 5 条泄露路径、三方分工与冲突优先级、线索防污染口径、profile 专属 lint 口径）；新建 wiki/profile/ 四页空模板（me/preferences/voice/taste，mirror: platform，无 sources）；references 登记 agent-brain-skill 仓库卡与 multi-agent-parallel-gap 差距卡；index 同步（29 来源 / 26 wiki 页）。profile 内容待采访填写；跨环境推送闭环待实测。
- 2026-12-07 23:2x 节点4 验收：本次 9 文件闭环通过——本地 write-check 无未提交改动、26 页/29 来源计数一致、脱敏扫描未命中；经 GitHub 连接器推 `aiunue/doubao-work-mirror`，9 文件 blob SHA1 与远端逐一一致；Windows 只读镜像已拉取（8 文件 same，log.md 为 append-only 例外且本地已含本次迁移行）。实测暴露存量积压（历史未推镜像，非本次引入）：远端缺 11 文件（5 raw + 5 wiki + 技能 references/testing.md）、落后 2 文件（sources.json、wechat-miniprogram-dev/SKILL.md）。23:5x 经授权已全部补推对齐；复核远端与本地清单一致、local-only 清零。
