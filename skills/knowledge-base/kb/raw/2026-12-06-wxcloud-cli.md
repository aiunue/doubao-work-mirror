---
title: 原始资料 · 微信云托管 CLI
source_url: https://developers.weixin.qq.com/miniprogram/dev/wxcloudservice/wxcloudrun/src/guide/cli/
fetched: 2026-12-06
doc_note: 页面标注"最后一次编辑于 2026-08-24"
---

# 微信云托管 CLI（官方原文摘录）

> 微信云托管推出 CLI 工具，帮助开发者能够在本地或者自定义 CI/CD 中快速进行版本创建和其他操作。

## 安装与密钥

```bash
npm install -g @wxcloud/cli
```

> CLI 工具的登录采用了密钥形式，在使用前需要前往微信云托管控制台-设置-CLI 密钥 生成，生成时需要账号管理员扫码，可以新建多个密钥，用于在不同地方使用。
> 获取的密钥不会在平台中显式保存，所以在新建后需要自己妥善保管。

## 登录

```bash
wxcloud login -a <appId> -k <privateKey>
wxcloud logout
```

## 查看

```bash
wxcloud env:list [--json]
wxcloud service:list -e <envId> [-s <serviceName>] [-p <page>] [--json]
wxcloud version:list -e <envId> -s <serviceName> [--json]
```

`env:list` 返回 `Alias / EnvId / CreateTime`。`service:list` 返回 `ServerName / Status / IsPublicAccess / DefaultPublicDomain / CustomDomain / CreatedTime / UpdatedTime`。`version:list` 返回 `VersionName / Status / CreatedTime / UpdatedTime`。每页 100 条。

## 建服务

```bash
wxcloud service:create -e <envId> -s <serviceName> [--isPublic]
```

同名返回 `ResourceInUse`：「当前环境已存在同名服务，请改名后重试」。

## 部署

```bash
wxcloud run:deploy [PATH] -e <envId> -s <serviceName> [options]
```

参数：`--containerPort`、`--dockerfile`、`--targetDir`、`--libraryImage`、`--envParams`（`xx=a&yy=b`）、`--releaseType`（FULL/GRAY）、`--override`、`--detach`、`--noConfirm`、`--remark`。

> 支持本地代码上传，发布版本后直接 100% 接入现网。

并发部署返回 `ResourceInUse`：「当前已有部署发布任务运行中，请结束后再执行」。

原文示例：

```bash
wxcloud run:deploy --envId wxrun-id --serviceName demo --libraryImage demo-001-20220425111535 --containerPort 80 --releaseType FULL --remark 测试备注 --noConfirm --detach
wxcloud run:deploy --targetDir=. --dockerfile=Dockerfile --containerPort=80 --envId=wxrun-id --serviceName=demo
wxcloud run:deploy --envId=wxrun-id --serviceName=demo --override
```

## 回滚

```bash
wxcloud run:rollback -e <envId> -s <serviceName> -v <version>
```

版本落后时报 `InvalidParameter`：「当前版本 server-001 落后于回滚版本 server-003」。

## 上传存储

```bash
wxcloud storage:upload <目录> -e <envId> -m <storage|staticstorage> -r <remotePath>
```
