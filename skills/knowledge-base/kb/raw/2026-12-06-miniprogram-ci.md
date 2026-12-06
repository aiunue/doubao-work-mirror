---
title: 原始资料 · miniprogram-ci 概述
source_url: https://developers.weixin.qq.com/miniprogram/dev/devtools/ci.html
fetched: 2026-12-06
doc_note: 页面标注"最后一次编辑于 2026-08-21"
---

# miniprogram-ci（官方原文摘录）

> miniprogram-ci 是从微信开发者工具中抽离的关于小程序/小游戏项目代码的编译模块。开发者可不打开小程序开发者工具，独立使用 miniprogram-ci 进行小程序代码的上传、预览等操作。

## 密钥

> 访问"微信公众平台"-管理-开发管理-开发设置-小程序代码上传"生成「代码上传密钥」，并配置 IP 白名单。开发者可选择打开 IP 白名单，打开后只有白名单中的 IP 才能调用相关接口。我们建议所有开发者默认开启这个选项，降低风险。代码上传密钥拥有预览、上传代码的权限，密钥不会明文存储在微信公众平台上，一旦遗失必须重置。

## 能力清单

1. 上传代码（对应工具的上传）
2. 预览代码
3. 构建 npm（对应 工具-菜单-工具-构建npm）
4. 上传云开发云函数
5. 上传云托管代码
6. 上传云存储/静态托管文件
7. 代理
8. 获取最近上传版本 sourceMap
9. node 脚本 / 命令行两种调用

## 项目对象字段

`appid`、`type`（miniProgram / miniProgramPlugin / miniGame / miniGamePlugin）、`projectPath`（project.config.json 所在目录）、`privateKeyPath`、`ignores`。

> new ci.Project 调用时，请确保项目代码已经是完整的，避免编译过程出现找不到文件的报错。

## upload 关键参数

`project`（必填）、`version`（必填）、`desc`、`setting`、`onProgressUpdate`、`robot`（1~30）、`threads`。

返回 `subPackageInfo`：`name` 为 `__FULL__` 时是整包，`__APP__` 时是主包，其余为分包；另有 `pluginInfo`、`devPluginId`。

## preview 关键参数

`desc`（显示在"小程序助手"开发版列表）、`setting`、`robot`、`qrcodeFormat`（image / base64 / terminal）、`qrcodeOutputDest`（必填）、`pagePath`、`searchQuery`、`scene`（默认 1011）。

## 编译设置

`es6`（转 ES5）、`es7`（增强编译）、`minifyJS`、`minifyWXML`、`minifyWXSS`、`minify`（压缩全部）、`codeProtect`、`autoPrefixWXSS`。

## 云能力

- `ci.cloud.uploadFunction({ project, env, name, path, remoteNpmInstall })`：`remoteNpmInstall=true` 只传源码、云端装依赖。
- `ci.cloud.uploadContainer(...)` 与 `uploadStorage / uploadStaticStorage` 需 `miniprogram-ci@alpha`。
- 云托管 version 字段需给 `containerPort`、`serverName`、`minNum/maxNum`、`policyType`（目前只支持 cpu）、`policyThreshold`、`flowRatio`。

## 代理顺序

`HTTPS_PROXY` → `https_proxy` → `HTTP_PROXY` → `http_proxy` → npm 的 `https-proxy` / `http-proxy` / `proxy`；并把 `servicewechat.com` 加入 `no_proxy`。也可 `ci.proxy('URL')` 或 `--proxy`。

## 命令行示例（原文）

```bash
miniprogram-ci preview --pp ./demo-proj/ --pkp ./private.YOUR_APPID.key --appid YOUR_APPID --uv PACKAGE_VERSION -r 1 --enable-es6 true --qrcode-format image --qrcode-output-dest '/tmp/x.jpg'
miniprogram-ci upload  --pp ./demo-proj/ --pkp ./private.YOUR_APPID.key --appid YOUR_APPID --uv PACKAGE_VERSION -r 1 --enable-es6 true
```
