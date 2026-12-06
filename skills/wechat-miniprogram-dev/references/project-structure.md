# 工程结构与配置

## 目录骨架

```
project/
├── app.js            # App() 全局逻辑、onLaunch
├── app.json          # 全局配置：页面、窗口、tabBar、分包
├── app.wxss          # 全局样式
├── sitemap.json      # 搜索索引配置
├── project.config.json   # 开发者工具项目配置（appid、编译设置）
├── pages/
│   └── index/
│       ├── index.js      # Page({})
│       ├── index.json    # 页面级配置
│       ├── index.wxml
│       └── index.wxss
├── components/       # 自定义组件（四件套 + Component({})）
├── utils/
└── cloudfunctions/   # 仅云开发：云函数目录
```

可直接复制 `assets/scaffold/` 得到可运行的最小工程。

## app.json 关键字段

```json
{
  "pages": ["pages/index/index"],
  "window": {
    "navigationBarTitleText": "标题",
    "navigationBarBackgroundColor": "#ffffff",
    "navigationBarTextStyle": "black",
    "backgroundColor": "#ffffff",
    "enablePullDownRefresh": false
  },
  "tabBar": {
    "list": [
      { "pagePath": "pages/index/index", "text": "首页", "iconPath": "...", "selectedIconPath": "..." }
    ]
  },
  "subpackages": [
    { "root": "packageA", "pages": ["pages/cat/cat"] }
  ],
  "lazyCodeLoading": "requiredComponents",
  "sitemapLocation": "sitemap.json"
}
```

- `pages` 第一项是启动页；**新增页面必须同时建目录和登记**，否则报“页面不存在”。
- `tabBar.list` 的 `pagePath` 必须已在 `pages` 里；tabBar 最多 5 项（以官方为准）。
- `lazyCodeLoading: "requiredComponents"` 是按需注入，能显著减少启动时注入量，新项目建议开。
- 全字段（含 `plugins`、`preloadRule`、`permission`、`requiredPrivateInfos`、`renderer` 等）见 `/miniprogram/dev/reference/configuration/app.html`。

## 页面与组件

页面 `Page({})`，组件 `Component({})`。

```js
Page({
  data: { list: [] },
  onLoad(query) {},      // 打开时一次，拿路由参数
  onShow() {},           // 每次前台可见
  onReady() {},          // 首次渲染完成
  onHide() {},
  onUnload() {}          // 返回/销毁
})
```

```js
Component({
  properties: { title: { type: String, value: '' } },
  data: {},
  methods: { onTap() { this.triggerEvent('tap') } },
  lifetimes: { attached() {}, detached() {} },
})
```

- 组件要生效必须在页面/父组件的 `.json` 里写 `"usingComponents": { "my-comp": "/components/my-comp/index" }`。
- 组件默认样式隔离（`styleIsolation: "isolated"`），父页面样式影响不到组件内部；需要继承用 `apply-shared`，全共享用 `shared`。
- 组件里改数据用 `this.setData`，事件用 `triggerEvent`，不要 `getApp()` 到处取全局。

## 分包

主包只放启动必需页；功能页拆到 `subpackages`。

```json
"subpackages": [
  { "root": "packageA", "name": "a", "pages": ["pages/x/x"] }
],
"preloadRule": {
  "pages/index/index": { "network": "all", "packages": ["a"] }
}
```

- 分包内不能引用主包私有路径以外的资源时注意相对路径；分包间不能互相引用 JS（要共享就放主包或独立分包）。
- 主包 2MB、分包总量 20MB（会变，现查）；图片优先 CDN，不要进包。

## 云开发初始化（只在用云开发时）

```js
// app.js
App({
  onLaunch() {
    wx.cloud.init({ env: 'your-env-id', traceUser: true })
  }
})
```

调用：`wx.cloud.callFunction({ name, data })`、`wx.cloud.database().collection('x').where(...).get()`、`wx.cloud.uploadFile(...)`。云函数侧 `cloud.init()` + `cloud.getWXContext()` 拿 `OPENID`。

## 项目配置 project.config.json

至少确认：`appid`、`projectname`、`compileType`、`setting.urlCheck`（是否校验合法域名）、`setting.es6`、`setting.minified`、`libVersion`（基础库版本，云托管 `callContainer` 要求 ≥ 2.23.0）。团队协作常把 `project.private.config.json` 加进 `.gitignore`。

## 常见配置错误

| 现象 | 原因 |
|---|---|
| 编译报“页面不存在” | `pages` 里路径与目录名不一致，或大小写不符 |
| 组件不渲染、无报错 | 漏写 `usingComponents`，或路径少写前导 `/` |
| 改了 app.json 不生效 | 未重新编译；分包 root 与目录实际位置不一致 |
| 真机白屏、工具正常 | 用了工具特有 API / 域名未配 / 基础库版本过低 |
