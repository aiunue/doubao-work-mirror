---
title: miniprogram-ci 速查
type: reference
tags: [小程序, 发布, CI, 上传]
updated: 2026-12-06
ttl: 180d
sources: [raw/2026-12-06-miniprogram-ci.md]
---

# miniprogram-ci 速查

无 GUI 也能预览/上传，Linux、Mac、CI 通用。详细原文见 `raw/2026-12-06-miniprogram-ci.md`；操作流程见技能 `wechat-miniprogram-dev/references/release-pipeline.md`。

## 最小可用

```js
const ci = require('miniprogram-ci')
const project = new ci.Project({
  appid, type: 'miniProgram', projectPath, privateKeyPath,
  ignores: ['node_modules/**/*'],
})
await ci.preview({ project, desc, qrcodeFormat: 'image', qrcodeOutputDest: '/tmp/qr.jpg' })
await ci.upload({ project, version: '1.0.0', desc, setting: { es6: true, minify: true }, robot: 1 })
```

```bash
miniprogram-ci upload --pp ./proj --pkp ./key --appid YOUR_APPID --uv 1.0.0 -r 1 --enable-es6 true
```

## 关键点

- 密钥在公众平台「开发设置 → 小程序代码上传」生成，**开了 IP 白名单就只有名单内机器能传**；密钥丢失只能重置。
- `projectPath` 必须是 `project.config.json` 所在目录；`node_modules` 要 `ignores`。
- `robot` 取值 1~30；团队多人 CI 时分机器人，便于区分上传记录。
- 上传返回 `subPackageInfo`：`__FULL__` 整包、`__APP__` 主包、其余分包 → **可直接做体积门禁**。
- 用 `miniprogram_npm` 的项目上传前必须 `packNpm`，否则线上报模块缺失。
- 云函数：`ci.cloud.uploadFunction({ env, name, path, remoteNpmInstall: true })`。
- 云托管/云存储上传需 `miniprogram-ci@alpha`。
