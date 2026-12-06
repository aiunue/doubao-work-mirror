# 排错速查

先分辨**故障层**：小程序前端 / 网络请求 / 云托管构建 / 云托管运行 / 云开发。层级错了会白查半天。

## 第一层判断

| 现象 | 大概率在哪 | 先做 |
|---|---|---|
| 编译期报错 | 配置 / 路径 | 看控制台第一条红字，通常是 `app.json` 或 `usingComponents` 路径 |
| 工具正常、真机异常 | 域名 / 基础库 / 原生组件 | 真机开 vConsole，看 `request:fail` 具体串 |
| 请求超时或 4xx/5xx | 后端 / 域名配置 | `curl` 同一接口，区分是链路问题还是业务问题 |
| 部署阶段报错 | Dockerfile / 构建 | 本地 `docker build` 复现 |
| 部署成功但访问不通 | 端口 / 进程 / 冷启动 | 看服务状态与日志 |

## 云托管：运行阶段

| 报错 / 现象 | 原因 | 处理 |
|---|---|---|
| `SERVICE_NOT_READY`、`connect ECONNREFUSED`，控制台“服务启动中” | 副本数最小 0，缩容后冷启动 | 等重启完成；要稳态就把最小值设 1 或优化启动速度 |
| `Readiness probe failed: dial tcp ...: connect: connection refused` | 健康检查失败：**端口填错**，或进程反复重启不稳定 | 核对发布端口与进程实际监听端口；查日志是否崩溃 / OOM |
| 部署失败，但业务日志看起来正常 | 端口与真实监听不一致 | 统一 `containerPort`、`process.env.PORT`、Dockerfile `EXPOSE` |
| `Back-off restarting failed container` | 代码启动即挂 | 看服务日志；确认日志采集路径配置正确 |
| `check pod status is not ok` | 服务反复重启 | 取消部署重试；仍失败提工单 |
| 概率性 500，无明显代码错误 | CPU / 内存打满、OOM | 服务监控看资源；调大规格；扩缩容条件改用内存使用率 |
| 写入容器的文件过一会消失 | 容器不持久化 | 改用对象存储 |
| 容器时间差 8 小时 | 默认 UTC | Dockerfile 设时区；无 Dockerfile 模式改不了 |
| `api.weixin.qq.com` 超时 / 502，仍在用 `sns`、`jscode2session`、`getAccessToken` | 开放接口服务开关开启后走云调用链路 | 关闭该开关重新部署，或改云调用 |
| `PKIX path building failed` / `self signed certificate` | 证书链问题 | 见云调用 FAQ 证书部分 |
| `Insufficient account balance` | 欠费 | 充值后重试 |
| `ClusterInAbnormalStat` / `CheckCloudBaseRunVpcDownVpc` / `DescribeCloudBaseRunServerVersion cluster not create` | 底层异常 | 重新部署，或删服务重建；不行提工单 |

## 云托管：构建阶段

| 报错 / 现象 | 原因 | 处理 |
|---|---|---|
| 本地正常，云端失败 | 缺依赖安装、数据库地址仍指 `localhost`、运行时版本与 Dockerfile 不一致 | 三处逐一核对 |
| `NoClassDefFoundError` 等缺依赖 | Dockerfile 没装依赖 | 换更完整的基础镜像，别只补 `RUN apk add` |
| `no such file or directory` | 文件不存在 / 被 `.dockerignore`、`.gitignore` 忽略 / `COPY` 改了路径 | 查忽略文件和 COPY 路径 |
| `network connection aborted` | 国外源不稳 | 换国内镜像源 |
| 构建日志空白、无报错 | 构建超时（约 10 分钟） | 精简依赖层、用缓存、分开构建 |
| 拷官方模板后部署失败 | 少了 `MYSQL_ADDRESS` / `MYSQL_USERNAME` / `MYSQL_PASSWORD` | 在服务设置补环境变量 |
| eggjs `npm run start` 反复启动 | `--daemon` 进程守护 | 去掉 `--daemon` |
| Dockerfile 里引用环境变量 / MySQL 内网地址不生效 | 构建阶段服务未就绪 | 移到运行时再读，别在构建期连库 |
| Docker Compose 部署失败 | 不支持 Compose | 改成单容器 Dockerfile |
| 无 Dockerfile 部署 PHP 报 `Cannot read -C 'conf/nginx.conf'` | 缺 `conf/nginx.conf` | 按官方模板补齐 |

## 云托管：流水线

- 推代码没触发构建：检查「服务设置 → 流水线」push 触发与分支匹配，以及 Git 平台 webhook 是否被删、回调是否成功。
- 流水线执行失败：重新授权代码仓库；检查腾讯云账号下 Coding DevOps 里有没有误删 `cloudbase` 开头的团队。

## 小程序端常见报错

| 报错串 | 原因 | 处理 |
|---|---|---|
| `request:fail url not in domain list` | 域名没配进“服务器域名”，或与配置不完全一致（含端口/协议） | 后台加域名；仅开发阶段可在工具里关校验 |
| `request:fail -102:net::ERR_CONNECTION_REFUSED` | 服务没起 / 地址不通 | 先 `curl` 验证；云托管改用 `callContainer` |
| 真机必失败、`localhost` 或局域网 IP | 真机不认本地地址 | 用公网 HTTPS 域名或 `callContainer` |
| `navigateTo:fail page "..." is not found` / 白屏 | 页面没在 `pages` 登记，或路径拼错 | 补登记 + 核对路径大小写 |
| `Component is not found in path` | `usingComponents` 漏写或路径缺前导 `/` | 补齐声明 |
| `setData: data path "..." not found` | 用字符串路径改不存在的层级 | 先保证父级存在，或用对象展开重建 |
| `Cloud API isn't enabled` | 未 `wx.cloud.init()` 或 init 未完成 | 全局 init 一次；异步场景退避重试 |
| `config:fail,invalid appid` | AppID 错或未登录工具 | 核对 `project.config.json` 的 appid |
| 页面卡顿、滑动掉帧 | 一次 `setData` 数据过大、长列表全量渲染 | 精确路径更新、分页、`recycle-view` 或 Skyline 列表组件 |

## Mac 上最容易卡住的四件事

1. **agent 里找不到 `node/npm`**：nvm 只在交互式 shell 里 source。非交互执行时先 `source ~/.nvm/nvm.sh`，或直接用绝对路径 `~/.nvm/versions/node/vX/bin/node`。症状是“命令不存在”，不是“安装失败”。
2. **开发者工具 CLI 调不通**：必须在工具里开启「设置 → 安全设置 → 服务端口」，然后 `/Applications/wechatwebdevtools.app/Contents/MacOS/cli open --project "/abs/path"`；路径写相对路径会失败。
3. **文件夹权限**：Mac 的「隐私与安全性 → 文件与文件夹」没授权时，读写项目目录会失败；换到用户目录下再试可快速判断。
4. **本地跑云托管容器**：依赖 Docker Desktop 已启动；`docker build` 报 `Cannot connect to the Docker daemon` 是没启动，不是 Dockerfile 问题。

## 高效排错三步

1. **缩小到一层**：能不能本地 `docker run` 复现？`curl` 直连通不通？工具与真机差异在哪？
2. **拿原始报错串**：不要转述“部署失败了”，要完整错误行 + 构建/运行日志（日志采集路径要配）。
3. **回退再定位**：先用 `wxcloud run:rollback` 回到上一正常版本止血，再离线查根因，别在生产上边改边试。

官方排错原文：`/miniprogram/dev/wxcloudservice/wxcloudrun/src/guide/service/faq.html`（服务）、`.../src/development/call/faq.html`（云调用）、`.../src/guide/debug/dev.html`（本地调试）。
