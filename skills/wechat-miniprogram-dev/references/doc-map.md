# 官方文档路由表

微信开放文档全站（小程序部分）约 3500 页。这份文件解决一个问题：**遇到具体问题时，一步跳到正确的那一页**，而不是在站内翻。

## 抓取方式

- 用 `web_fetch` 抓单个页面，不要整站爬。
- 长页返回 `pagination_content`；`end_offset < total_length` 说明没读完，用同一个 `url` 加 `pagination.offset = end_offset` 续读。
- 页面正文里链接被渲染成 `<link text="组件名" />`，即"文字存在、href 不在正文里"，靠下表的 URL 规则自己拼。
- 文档页脚有“最后一次编辑于”，回答涉及时效内容时一起说明。
- 站内搜索：`https://developers.weixin.qq.com/search?query=<关键词>` 只在拼不出路径时用。

## URL 规则（可直接拼）

| 分区 | 规则 | 已验证示例 |
|---|---|---|
| 指南 | `/miniprogram/dev/framework/<主题>/<页>.html` | `/miniprogram/dev/framework/config.html`、`/miniprogram/dev/framework/subpackages/basic.html` |
| 框架参考 | `/miniprogram/dev/reference/api/<App、Page、Component>.html` | `/miniprogram/dev/reference/api/App.html` |
| WXML / WXS / 配置 | `/miniprogram/dev/reference/<wxml、wxs、configuration>/<页>.html` | — |
| 组件 | `/miniprogram/dev/component/<组件名>.html` | `/miniprogram/dev/component/view.html` |
| 客户端 API | `/miniprogram/dev/api/<分类>/<子类?>/<wx.名 或 类名.方法>.html` | `/miniprogram/dev/api/ui/interaction/wx.showToast.html` |
| 服务端 API | `/miniprogram/dev/server/API/<模块>/api_<接口>.html` | `/miniprogram/dev/server/API/B2b/bill/api_addprofitsharingaccount.html` |
| 云托管 | `/miniprogram/dev/wxcloudservice/wxcloudrun/src/<章节>/...` | `/miniprogram/dev/wxcloudservice/wxcloudrun/src/guide/cli.html` |
| 云开发 | `/miniprogram/dev/wxcloudservice/wxcloud/<章节>/...` | `/miniprogram/dev/wxcloudservice/wxcloud/basis/getting-started.html` |
| 平台能力 | `/miniprogram/dev/platform-capabilities/...` | — |
| 开发者工具 | `/miniprogram/dev/devtools/<页>.html` | — |

规律：**客户端 API 的路径 = 分类 / 子类 / 接口名**，接口名就是 `wx.xxx`。分类只有十来个（见下），拼错多半是分类放错。

## 分区规模与用途

| 分区 | 页数 | 装什么 | 什么时候去 |
|---|---|---|---|
| `dev/api` | 1273 | 客户端 API：media 312、device 220、base 130、ui 100、network 77、canvas 76、open-api 59、ai 58、file 55、storage 35、wxml 27、ad 23、route 15、payment 15、navigate 14、location 12、share 11、chattool 10 | 查某个 `wx.*` 的参数、返回值、最低版本；**只抓单接口页** |
| `dev/server` | 561 | 服务端 HTTP API（`API/` 524 页）+ 消息推送 `event_push` | 查 `code2Session`、支付下单、订阅消息发送、access_token |
| `dev/wxcloudservice` | 528 | 云开发 387 + 云托管 141 | 后端部署与云能力 |
| `dev/reference` | 313 | 框架参考；其中 **xr-frame 占 265 页**（3D 框架） | 查 App/Page/Component 生命周期、WXML/WXS 语法；不做 3D 就别进 xr-frame |
| `dev/framework` | 307 | 指南正文：open-ability 70、device 49、runtime 29、performance 27、component-framework 21、view 15、ability 15、plugin 11、app-service 10、custom-component 9、subpackages 5 | 学机制、看最佳实践、分包/自定义组件/性能 |
| `dev/platform-capabilities` | 290 | 行业能力、城市服务、商业能力 | 只有明确要做行业能力（如物流、医疗）才来 |
| `dev/devtools` | 115 | 开发者工具、自动化测试 `minitest`、CI | 写单测、做自动化、配 CI |
| `dev/component` | 86 | 内置组件，一组件一页 | 查属性表和事件 |
| `dev/ai` | 19 | 小程序 AI 能力 | 只在用 AI 能力时来 |

## 按问题直接跳

| 问题 | 抓这一页 |
|---|---|
| 全局配置（pages、window、tabBar、分包、插件） | `/miniprogram/dev/reference/configuration/app.html` |
| 页面配置（导航栏、下拉刷新、页面级组件） | `/miniprogram/dev/reference/configuration/page.html` |
| 项目配置 `project.config.json` | `/miniprogram/dev/devtools/projectconfig.html` |
| App / Page / Component 生命周期与实例方法 | `/miniprogram/dev/reference/api/App.html`、`.../Page.html`、`.../Component.html` |
| 分包与分包预下载 | `/miniprogram/dev/framework/subpackages/basic.html`、`.../preload.html` |
| 自定义组件、样式隔离、behaviors | `/miniprogram/dev/framework/custom-component/` 下的 `component-system`、`extend`、`relations` |
| WXML 语法 / WXS | `/miniprogram/dev/reference/wxml/`、`/miniprogram/dev/reference/wxs/` |
| 网络请求 `wx.request` | `/miniprogram/dev/api/network/request/wx.request.html` |
| 登录 `wx.login` + 服务端换取 | `/miniprogram/dev/api/open-api/login/wx.login.html` + `/miniprogram/dev/server/API/`（用户登录模块） |
| 本地存储 / 文件 | `/miniprogram/dev/api/storage/`、`/miniprogram/dev/api/file/` |
| 页面路由 `wx.navigateTo` 等 | `/miniprogram/dev/api/route/` |
| 支付 | `/miniprogram/dev/api/payment/`（前端）+ `/miniprogram/dev/server/API/`（下单） |
| 小程序调云托管 `wx.cloud.callContainer` | `/miniprogram/dev/wxcloudservice/wxcloudrun/src/development/call/mini.html` |
| 云托管 CLI | `/miniprogram/dev/wxcloudservice/wxcloudrun/src/guide/cli.html` |
| 云托管容器/服务机制 | `/miniprogram/dev/wxcloudservice/wxcloudrun/src/basic/`（intro、noun、overview、scene） |
| 云托管排错 | `/miniprogram/dev/wxcloudservice/wxcloudrun/src/guide/service/faq.html`、`.../guide/debug/` |
| 云托管本地调试 | `/miniprogram/dev/wxcloudservice/wxcloudrun/src/guide/debug/dev.html` |
| 云托管微信开放能力（openid、云调用、token、支付、消息推送） | `/miniprogram/dev/wxcloudservice/wxcloudrun/src/{development、guide}/weixin/...` |
| 云托管灰度 / 回滚 / 流水线 / GitHub Actions | `.../src/guide/service/online.html`、`.../src/scene/deploy/ci.html`、`.../scene/deploy/github-actions.html` |
| 云开发入门（云函数/数据库/存储） | `/miniprogram/dev/wxcloudservice/wxcloud/basis/getting-started.html` |
| 云开发 SDK API（`wx.cloud.*`） | `.../wxcloud/reference-sdk-api/` |
| 云开发 HTTP API | `.../wxcloud/reference-http-api/` |
| 云开发配额 | `.../wxcloud/basis/quota.html` |
| 自动化测试 / CI | `/miniprogram/dev/devtools/minitest/`、`/miniprogram/dev/devtools/auto/` |
| 性能优化 | `/miniprogram/dev/framework/performance/` |

## 别这么用

- **不要**把 `dev/api`（1273 页）或 `dev/reference/xr-frame`（265 页）整段抓下来塞上下文。
- **不要**用正文里 `<link text="xxx" />` 的文字当 URL 依据，按上表规则拼。
- **不要**记数字：包体积、最低基础库、计费、实例规格都现查再答。
- 一个页面解决不了时，优先"指南页（机制） + 参考页（字段）"两页组合，而不是连抓多页。
