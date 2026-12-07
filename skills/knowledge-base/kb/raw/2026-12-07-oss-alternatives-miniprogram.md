# 2026-12-07 小程序开源补缺 · 来源摘录

## msojocs/wechat-web-devtools-linux

> 本项目是一个完整的搭建 Linux 下可用的"微信开发者工具"的脚本和工具集……修改自 dragonation/wechat-devtools。
> 当前工具可以在 Linux 上构建最新版 2.02.2608080，支持 CLI 模式。
> 在项目的 bin 目录中有 wechat-devtools-cli 脚本，是微信开发者工具的命令行支持 的 Linux 版本。
> Docker：未安装 wine，仅限 cli 调用。`docker run -it -v $PWD:/projects canyoutle/wxdt sh -c "cli -l && cli -p /projects/your-project"`
> 纯 Linux 支持，使用 cpp 实现模拟官方编译器（wx-compiler）。

来源：https://github.com/msojocs/wechat-web-devtools-linux

## 小程序自动化（官方）

> 运行环境：Node.js > 8.0、基础库 ≥ 2.7.3、开发者工具 ≥ 1.02.1907232。
> 必须开启工具安全设置中的 CLI/HTTP 调用功能，否则 SDK 无法启动自动化功能。
> `cli --auto <project_root>` 打开指定项目并开启自动化；`--auto-port <port>` 指定监听端口。
> 真机自动化：`miniProgram.remote()` 会打印二维码，扫码后脚本在真机继续执行；`auto:true` 时微信 7.0.6(安卓)/6.6.7(iOS) 以上免扫码。
> `miniProgram.screenshot` 目前只有开发者工具模拟器支持。

来源：https://developers.weixin.qq.com/miniprogram/dev/devtools/auto/quick-start.html 、 /auto/remote.html 、 /auto/miniprogram.html

## miniprogram-ci（官方）

> 从微信开发者工具中抽取小程序/小游戏项目代码的编译模块，实现一键构建 npm / 预览 / 上传小程序。可运行在 Coding-CI、GitHub Actions。
> 使用前需以管理员身份在"开发设置"下载代码上传密钥；CI 机器 IP 不固定时通常关闭 IP 白名单。
> 支持 `ci.cloud.uploadFunction` 上传云开发云函数（env/name/path/remoteNpmInstall）。

来源：https://developers.weixin.qq.com/miniprogram/dev/devtools/ci.html

## 服务器域名规则（官方）

> 域名只支持 https（request/uploadFile/downloadFile）与 wss（socket）；域名不能使用 IP 地址或 localhost；域名必须经过 ICP 备案。
> 可配置端口，配置后只能向该端口请求；不配端口则请求 URL 也不能带端口（含默认 443）。
> 新备案域名需 24 小时后才可配置；不支持父域名。

来源：https://developers.weixin.qq.com/miniprogram/dev/framework/ability/network

## CloudBase for Supabase 版

> 以 PostgreSQL 为核心，将 API、身份权限融入数据库、自动生成 REST API、RLS 行列级权限。
> 由腾讯云与微信小程序团队联合推出，小程序通过云调用免鉴权使用微信开放能力，云函数中经 wx-server-sdk 自动获得 OPENID。

来源：https://cloud.tencent.com/product/tcbs

## Taro H5 预览

> H5 模式，无需特定的开发者工具，在执行完下述命令之后即可通过浏览器进行预览（`taro build --type h5 --watch`）。
> 微信小程序模式需要自行下载并打开微信开发者工具，选择项目根目录预览。

来源：https://docs.taro.zone/docs/GETTING-STARTED

## 组件库

> Vant Weapp：80+ 组件、零外部依赖、单测覆盖率 90%+、MIT。
> TDesign：微信小程序组件库 tdesign-miniprogram 1.18.0，MIT，最低基础库 ^2.6.5。

来源：https://vant-ui.github.io/vant-weapp/ 、 https://tdesign.tencent.com/about/introduce-en

## 静态检查

> eslint-plugin-wxml：lint .wxml 与内联 wxs，查语法与风格；当前所有规则 fixable 为 null，不支持 --fix。
> wxml-parser-rs：@wxml/parser 的 Rust + napi-rs 实现，附带多平台预编译二进制。

来源：https://eslint-plugin-wxml.js.org/rules/ 、 https://www.npmjs.com/package/wxml-parser-rs
