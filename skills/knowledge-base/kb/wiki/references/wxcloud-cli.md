---
title: 微信云托管 CLI 速查
type: reference
tags: [小程序, 云托管, 部署, CLI]
updated: 2026-12-06
ttl: 180d
sources: [raw/2026-12-06-wxcloud-cli.md]
---

# 云托管 CLI 速查

包名 `@wxcloud/cli`，命令 `wxcloud`。完整原文 `raw/2026-12-06-wxcloud-cli.md`；流程与排错见技能 `wechat-miniprogram-dev` 的 `cloudrun-cli.md` / `cloudrun-runtime.md`。

## 骨架

```bash
npm i -g @wxcloud/cli
wxcloud login -a <appId> -k <key>      # 密钥在控制台「设置 → CLI 密钥」生成，管理员扫码，平台不留明文
wxcloud env:list --json
wxcloud service:create -e <envId> -s <name> --isPublic
wxcloud run:deploy -e <envId> -s <name> -c <port> --releaseType FULL
wxcloud version:list -e <envId> -s <name> --json
wxcloud run:rollback -e <envId> -s <name> -v <version>
```

## 关键点

- 部署成功即 **100% 接现网**；灰度用 `--releaseType GRAY`。
- `-c/--containerPort` 必须与容器实际监听端口一致（否则健康检查失败）。
- `--override` 沿用上次配置；`--detach` 立即返回；`--noConfirm` 跳过二次确认（CI 里常用前两个）。
- 同名服务 → `ResourceInUse`；并发部署 → `ResourceInUse`「已有部署任务运行中」；回滚到更旧版本 → `InvalidParameter`。
- 与 `miniprogram-ci` 分工：这个管**云托管服务**，那个管**小程序代码包**。
