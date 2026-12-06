# 发布链路：预览、上传、CI

小程序侧的上传不依赖开发者工具，`miniprogram-ci` 是开发者工具抽出的编译模块，**无 GUI 也能预览和上传**，Linux / Mac / CI 都适用。

官方页：`/miniprogram/dev/devtools/ci.html`

## 前置：密钥与白名单

1. 微信公众平台 → 管理 → 开发管理 → 开发设置 → **小程序代码上传** → 生成「代码上传密钥」。
2. 同一处配 **IP 白名单**，官方建议默认开启；开了白名单后，只有名单内 IP 能调上传接口（CI 机器、公司出口 IP 要加进去）。
3. 密钥**只在生成时可见**，平台不存明文，丢了只能重置；权限包含预览和上传。

## 项目对象

```js
const ci = require('miniprogram-ci')
const project = new ci.Project({
  appid: 'wxsomeappid',
  type: 'miniProgram',              // miniProgram | miniProgramPlugin | miniGame | miniGamePlugin
  projectPath: '/abs/path/to/proj', // 必须是 project.config.json 所在目录
  privateKeyPath: '/abs/path/private.yourAppid.key',
  ignores: ['node_modules/**/*'],
})
```

`projectPath` 指错、项目不完整，会出现“编译时找不到文件”的报错。`node_modules` 一定要 ignores。

## 三个高频动作

### 预览（生成二维码）

```js
const res = await ci.preview({
  project,
  desc: 'dev-20261206',
  setting: { es6: true, minify: false },
  qrcodeFormat: 'image',                    // image | base64 | terminal
  qrcodeOutputDest: '/tmp/preview.jpg',     // 必填
  // pagePath: 'pages/index/index',
  // searchQuery: 'a=1&b=2',
  // scene: 1011,
  onProgressUpdate: console.log,
})
```

`desc` 会显示在“小程序助手”的开发版列表里，写清分支/日期便于区分。

### 上传（等价于工具里点“上传”）

```js
const res = await ci.upload({
  project,
  version: '1.1.1',
  desc: 'release note',
  setting: { es6: true, minify: true },
  robot: 1,          // 1~30，指定用哪个 CI 机器人
  onProgressUpdate: console.log,
})
```

返回值 `subPackageInfo` 含 `__FULL__`（整包）、`__APP__`（主包）和各分包体积——**可直接当包体积门禁**：超过阈值就让 CI 失败。

### 构建 npm

```js
const warning = await ci.packNpm(project, { ignores: [], reporter: infos => console.log(infos) })
```

用 `miniprogram_npm` 的项目，上传前必须先 packNpm，否则运行时报模块找不到。`node_modules` 在项目外时用 `ci.packNpmManually({ packageJsonPath, miniprogramNpmDistDir })`。

## 顺手上云（省开工具）

```js
// 云函数
await ci.cloud.uploadFunction({ project, env: 'env-id', name: 'getQuote', path: './cloudfunctions/getQuote', remoteNpmInstall: true })
// 云托管版本（需 miniprogram-ci@alpha）
await ci.cloud.uploadContainer({ project, env, containerRoot: './server', version: { uploadType: 'package', containerPort: 80, serverName: 'demo', minNum: 0, maxNum: 1, policyType: 'cpu', policyThreshold: 60, flowRatio: 100 } })
// 云存储 / 静态托管（alpha）
await ci.cloud.uploadStorage({ project, env, path: './assets', remotePath: '/img' })
```

`remoteNpmInstall: true` 只传源码，云端装依赖，镜像干净且快。

## 命令行方式（CI 里最省事）

```bash
npm i -g miniprogram-ci

miniprogram-ci preview \
  --pp ./demo-proj/ --pkp ./private.YOUR_APPID.key --appid YOUR_APPID \
  --uv 1.0.0 -r 1 --enable-es6 true \
  --qrcode-format image --qrcode-output-dest /tmp/qr.jpg

miniprogram-ci upload \
  --pp ./demo-proj/ --pkp ./private.YOUR_APPID.key --appid YOUR_APPID \
  --uv 1.0.0 -r 1 --enable-es6 true

miniprogram-ci cloud functions upload \
  --pp ./proj --appid YOUR_APPID --pkp ./key \
  --env YOUR_ENV_ID --name YOUR_FN --path ./cloudfunctions/YOUR_FN --remote-npm-install true
```

## 编译设置项

`setting` 里可传：`es6`（转 ES5）、`es7`（增强编译）、`minify`（压缩全部）、`minifyJS`、`minifyWXML`、`minifyWXSS`、`codeProtect`（代码保护）、`autoPrefixWXSS`（样式补全）。**要和开发者工具里的设置保持一致**，否则本地正常、上传后行为不同。

## 代理

按顺序取：`HTTPS_PROXY` → `https_proxy` → `HTTP_PROXY` → `http_proxy` → npm 的 https-proxy / http-proxy / proxy；也可 `ci.proxy('URL')` 或命令行 `--proxy`。`servicewechat.com` 会被加入 `no_proxy`。

## 常见失败

| 现象 | 原因 | 处理 |
|---|---|---|
| 上传返回权限/鉴权类错误 | 密钥不对、或当前机器 IP 不在白名单 | 重新生成密钥；把出口 IP 加进白名单 |
| `-1` 之类系统错误 | 网络/代理/服务端抖动 | 先 `ci.preview` 验证密钥与网络，再上传 |
| 编译期报找不到文件 | `projectPath` 不是 `project.config.json` 目录，或文件被 ignores 掉 | 核对路径与 ignores |
| 上传成功但线上报模块缺失 | 没跑 `packNpm` | 上传前先 packNpm |
| 页面白屏、体积超限 | 主包过大 | 看返回的 `subPackageInfo`，拆分分包 |

## 与开发者工具 CLI 的分工

Mac 上装了开发者工具时也可用它的 CLI 打开/预览项目：

```bash
/Applications/wechatwebdevtools.app/Contents/MacOS/cli open --project "/path/to/project"
```

但 CI/服务器环境优先用 `miniprogram-ci`：不依赖 GUI、不受登录态影响、可脚本化。

## 和云托管 CLI 别混

- `miniprogram-ci`：管**小程序代码包**（预览、上传、云函数、云托管版本）。
- `wxcloud`：管**云托管服务**（建服务、发布、回滚、版本列表）。
两者都能上云托管，但 `miniprogram-ci` 只在有 AppID + 上传密钥时可用，`wxcloud` 走云托管自己的 CLI 密钥。
