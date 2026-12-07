---
name: wechat-miniprogram-dev
display_name: "微信小程序开发"
description: 微信小程序（含云开发、微信云托管）的工程搭建、代码编写、后端接入、CLI 部署与线上排错指引。当用户要新建或修改小程序项目、写 WXML/WXSS/JS、配置 app.json 与分包、接入 wx.cloud 云开发或 wx.cloud.callContainer、使用 wxcloud CLI 部署到云托管、诊断小程序/容器报错、或查询某个小程序 API、组件、配置项在官方文档的哪一页时使用。
---

# 微信小程序开发

## 这个技能怎么用

三级加载，别上来全读：

1. **本文件**：判断场景、给主流程、给铁律。读完就能动手。
2. **`references/`**：按场景只读相关那一份，不要批量读取。
3. **官方文档在线现查**：细节、字段、能力清单只信原文；用本文件末尾的 URL 模板直接抓，不要把整站搬进上下文。

官方文档全站约 3500 页且持续更新，**不作为本地副本维护**；本地只保留“怎么找、怎么用、哪里会坑”。

## 先定位场景

| 用户要什么 | 走哪条路 |
|---|---|
| 从零做一个能跑的小程序 | 复制 `assets/scaffold/`，再按 `references/project-structure.md` 改页面与配置 |
| 选后端方案（云开发 / 云托管 / 自建） | 读 `references/architecture-choice.md` |
| 后端跑在微信云托管、要上线 / 回滚 / CI | 读 `references/cloudrun-cli.md`，容器约束见 `references/cloudrun-runtime.md` |
| 报错、部署失败、访问不通、白屏 | 读 `references/troubleshooting.md`，按报错串查表 |
| 要上传体验版、做 CI 自动发布、拿上传二维码 | 读 `references/release-pipeline.md`（`miniprogram-ci`，无 GUI 也能传） |
| 要提审上线、怕审核驳回、搞不清备案/类目/隐私 | 读 `references/go-live-checklist.md`；被驳回或想预检读 `references/review-rejections.md` |
| 接微信支付、退款、订阅消息 | 读 `references/payments-subscribe.md`（含必须本人操作的前置清单与三条实现路径） |
| “某个 API / 组件 / 配置怎么写” | 用下方“文档现查”的 URL 模板抓原文，不要凭记忆答字段 |
| 页面结构、生命周期、分包、自定义组件 | 读 `references/project-structure.md` |
| 写单测 / 想自动化验收 / 判断"没有开发者工具能测到哪一步" | 读 `references/testing.md`（组件单测无需开发者工具，页面 E2E 必须要有） |
| 卡顿、首屏慢、内存涨、启动慢 | 读 `references/performance.md`；机制背景见知识库 `wiki/concepts/miniprogram-runtime.md`（5s 挂起 / 30min 销毁 / Skyline 与 glass-easel 绑定） |
| 只想弄清“为什么会这样”而不是要改代码 | 先查知识库 `index.md`（`miniprogram-runtime`、`miniprogram-framework-nav`），别在技能里刨原理解释 |
| 云开发后端：环境管理、数据库、云函数、存储、AI 模型调用、CloudBase MCP/CLI | 转同级技能 `cloudbase`：读 `/home/user/.doubao/agent_mode/workspace/.user_skills/cloudbase/SKILL.md`，它的 `references/` 按平台拆了子技能（`miniprogram-development`、`auth-wechat-miniprogram`、`cloud-functions`、`cloudrun-development` 等），按需只读一份 |

**分工**：本技能负责“小程序前端 + 工程配置 + 云托管部署排错”，`cloudbase` 负责“云开发后端与 CloudBase 工具链”。两者都涉及小程序时，先用本技能定结构和页面，再转 `cloudbase` 接后端，不要同时读两套总览。

**与知识库的分工**：本技能只放“怎么做到”；“为什么这样、参数口径什么时候会变”在知识库 `knowledge-base/kb/`（机制页 `wiki/concepts/miniprogram-runtime.md`、分区地图 `wiki/references/miniprogram-framework-nav.md`）。需要引用事实时写“见 kb/xxx”，不要把数值抄进技能，避免官方一改两处都过期。

## 开发主流程

1. **确认 AppID 与主体**：没有 AppID 只能用测试号跑本地预览，云开发/云托管能力不可用。
2. **定工程骨架**：`app.json` 的 `pages` 必须登记每个页面路径，漏登记等于页面不存在。分包、tabBar、`requiredPrivateInfos` 一并在这里定。
3. **写页面**：每页 `.js/.json/.wxml/.wxss`，JS 里 `Page({})` 或 `Component({})`。
4. **接后端**：只给小程序自己用 → `wx.cloud.callContainer`（免域名配置、免公网流量、后端直得 openid）；要跨端或外部调用 → 配 HTTPS 域名走 `wx.request`。
5. **本地验收 → 真机验收 → 上传 → 提审**：开发者工具过了不代表真机过，原生组件、登录态、域名校验差异都在真机暴露。上传用 `miniprogram-ci`（见 `release-pipeline.md`），提审前过一遍 `go-live-checklist.md`。

## 铁律（最容易写错的几条）

- **网络请求域名**：必须已备案的 HTTPS 域名并配进小程序后台“服务器域名”；开发者工具可勾“不校验合法域名”，真机不行，`localhost` 真机必然失败。
- **包体积**：主包 2MB 硬上限，分包总量 20MB（以官方最新为准）。图片、字体、大 JSON 放 CDN 或分包，别塞主包。
- **`setData`**：单次数据量约 1MB 级上限，且每次都是跨线程通信。列表用 `this.setData({['list['+i+']']: item})` 精确更新，别整对象重设。
- **`scroll-view`** 必须给确定高度，否则不滚动；页面级滚动直接用页面本身。
- **云托管容器**：进程必须监听容器端口（与发布时填的端口一致）且监听 `0.0.0.0`；Dockerfile 里多行 `CMD` 只有最后一行生效。
- **云托管不持久化**：容器内写文件重启即丢，文件走对象存储；容器默认 UTC，要北京时间在镜像里设时区。
- **冷启动**：实例副本数最小值为 0 时，半小时无请求缩容到 0，下次请求会 `SERVICE_NOT_READY` / `ECONNREFUSED`。怕首屏抖动就把最小值设 1（持续计费）。
- **`callContainer` 硬限制**：基础库 ≥ 2.23.0；请求 ≤100KiB、响应 ≤1000KiB、`timeout` ≤15s。图片走对象存储，别塞请求体。
- **登录**：前端只拿 `wx.login` 的 `code`；`appid + secret + code` 换 openid 只能在服务端做，secret 绝不能进小程序代码。

## 文档现查

站点基址 `https://developers.weixin.qq.com`，用 `web_fetch` 抓单页；长页会分页，`end_offset < total_length` 时用 `pagination.offset` 续读。

| 内容 | URL 模板 |
|---|---|
| 开发指南（框架/能力/分包/性能） | `/miniprogram/dev/framework/<主题>/<页>.html`，索引 `/miniprogram/dev/framework/` |
| 框架参考（App/Page/Component 生命周期） | `/miniprogram/dev/reference/api/<App、Page、Component>.html` |
| 组件 | `/miniprogram/dev/component/<组件名>.html` |
| 客户端 API | `/miniprogram/dev/api/<分类>/<子类?>/<wx.接口名或类名>.html` |
| 服务端 API（code2Session、支付、订阅消息） | `/miniprogram/dev/server/API/<模块>/api_<接口名>.html` |
| 云托管 | `/miniprogram/dev/wxcloudservice/wxcloudrun/src/<quickstart、basic、guide、development、scene>/...` |
| 云开发 | `/miniprogram/dev/wxcloudservice/wxcloud/<guide、basis、reference-sdk-api>/...` |
| 开发者工具 / 自动化测试 | `/miniprogram/dev/devtools/...` |

分区用途与“该抓哪一页”的完整对照见 `references/doc-map.md`。

**抓完要引用**：回答涉及具体字段、限制、报错说明时附上原文链接，不要凭记忆编造参数名或版本号；文档页脚有“最后一次编辑于”，引用时顺带说明时效。

## 版本与时效

以下会变，**回答前先现查、不要写死**：包体积上限、基础库最低版本要求、云托管计费与实例规格、各 API 的“最低版本”、备案与域名政策。本地 references 里的数字只用于判断量级。
