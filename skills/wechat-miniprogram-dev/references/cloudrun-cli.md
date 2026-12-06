# 微信云托管 CLI

官方包 `@wxcloud/cli`，命令前缀 `wxcloud`。CLI 走**密钥登录**，不是扫码，适合本地脚本和 CI。

官方页：`/miniprogram/dev/wxcloudservice/wxcloudrun/src/guide/cli.html`

## 准备

```bash
node -v && npm -v                 # 先有 npm
npm install -g @wxcloud/cli
wxcloud --help
```

密钥在控制台「设置 → CLI 密钥」生成，**生成时需账号管理员扫码**，且平台不保存，生成后自己收好；可建多个密钥用于不同场景（本地 / CI 各一把）。

## 命令速查

### 登录 / 注销

```bash
wxcloud login -a wxAPPID -k <privateKey>
wxcloud logout
```

### 查环境、服务、版本

```bash
wxcloud env:list --json
wxcloud service:list -e <envId> --json
wxcloud service:list -e <envId> -s <serviceName> --json
wxcloud version:list -e <envId> -s <serviceName> --json
```

`env:list` 返回 `Alias / EnvId / CreateTime`；`service:list` 返回 `ServerName / Status / IsPublicAccess / DefaultPublicDomain / CustomDomain / CreatedTime / UpdatedTime`；`version:list` 返回 `VersionName / Status / CreatedTime / UpdatedTime`。`-p` 指定页码，每页 100 条。

### 建服务

```bash
wxcloud service:create -e <envId> -s <serviceName> --isPublic
```

- `--isPublic`：开公网访问。只被同环境服务或 VPC 内资源调用时不要开；不开只限制“外向内”，不影响服务向外发请求。
- 重名会返回 `ResourceInUse`（“当前环境已存在同名服务”），换名再试。

### 部署（发布新版本）

```bash
wxcloud run:deploy [PATH] -e <envId> -s <serviceName> -c <containerPort>
```

| 参数 | 作用 |
|---|---|
| `PATH` | 项目根目录，默认 `.` |
| `-e, --envId` | 环境 ID |
| `-s, --serviceName` | 服务名 |
| `-c, --containerPort` | 容器监听端口，**必须与进程实际监听端口一致** |
| `--dockerfile` | 代码包形式的 Dockerfile 文件名（默认 `Dockerfile`） |
| `--targetDir` | 代码包形式的构建目标目录 |
| `--libraryImage` | 用线上镜像仓库的 tag 部署（镜像形式），与代码包二选一 |
| `--envParams` | 服务环境变量，`xx=a&yy=b`，本版本起生效并同步到服务设置 |
| `--releaseType` | `FULL` 全量 / `GRAY` 灰度 |
| `--override` | 缺省参数沿用上一次命令的配置 |
| `--detach` | 立即返回，不打印部署日志 |
| `--noConfirm` | 跳过发布前二次确认 |

部署成功后**直接 100% 接现网**（`FULL`）。同一环境并发部署会返回 `ResourceInUse`：“当前已有部署发布任务运行中”。

常用写法：

```bash
# 代码包：当前目录 + 指定 Dockerfile + 80 端口
wxcloud run:deploy --targetDir=. --dockerfile=Dockerfile --containerPort=80 \
  -e wxrun-id -s demo

# 镜像：用已有镜像 tag，全量发布，不等待
wxcloud run:deploy -e wxrun-id -s demo --libraryImage demo-001-20220425111535 \
  -c 80 --releaseType FULL --remark 测试备注 --noConfirm --detach

# 沿用上次配置
wxcloud run:deploy -e wxrun-id -s demo --override
```

### 回滚

```bash
wxcloud run:rollback -e <envId> -s <serviceName> -v <versionName>
```

回滚版本必须比当前线上版本新，否则返回 `InvalidParameter`（“当前版本 xxx 落后于回滚版本 yyy”）。

### 上传存储

```bash
wxcloud storage:upload <目录> -e <envId> -m storage --remotePath /
```

`-m`：`storage` 对象存储 / `staticstorage` 静态资源存储；`-c` 并发数。

## 从零到上线的顺序

1. **先让容器本地跑通**：`docker build -t demo . && docker run -p 80:80 demo`，浏览器或 curl 能拿到响应。本地不过，云端一定不过。
2. 确认 `Dockerfile`、`package.json`（或对应语言依赖清单）、入口文件三件套齐全。
3. `wxcloud login` → `wxcloud env:list` 拿到 `EnvId`。
4. `wxcloud service:create -e <envId> -s demo --isPublic`（新服务才需要）。
5. `wxcloud run:deploy -e <envId> -s demo -c <port>`，首次不加 `--detach`，看构建日志。
6. 验证：`service:list` 看 `Status`，公网域名 `curl`，小程序端 `callContainer` 打通。
7. 出问题先 `version:list` 找到上一个正常版本，`run:rollback` 回退，再离线排查。

## CI 里怎么用

- 密钥放 CI 的 Secret，不要写进仓库；用 `wxcloud login -a $APPID -k $WXCLOUD_KEY`。
- 只有部署步骤需要密钥，构建、测试步骤不要暴露。
- 部署加 `--noConfirm --detach` 避免卡在交互；需要看失败原因时去掉 `--detach`。
- 灰度发布用 `--releaseType GRAY`，验证后再全量；官方也支持绑定代码仓库 + push 触发流水线（`scene/deploy/ci.html`、`scene/deploy/github-actions.html`）。

## 常见返回码

| code | 含义 | 处理 |
|---|---|---|
| `ResourceInUse`（同名服务） | 环境里已有该服务名 | 换服务名，或对已有服务直接 `run:deploy` |
| `ResourceInUse`（部署任务运行中） | 上一个部署还没结束 | 等它结束，别并发重试 |
| `InvalidParameter`（回滚） | 目标版本比线上旧 | 选更新的版本 |
| 部署成功但访问失败 | 端口 / 进程 / 冷启动 | 见 `cloudrun-runtime.md` 与 `troubleshooting.md` |
