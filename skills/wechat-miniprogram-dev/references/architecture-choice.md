# 后端方案选型：云开发 / 云托管 / 自建

选错这一层，后面所有开发方式都要返工。先用这张表把方向定下来，再动手。

## 一句话结论

- **只做小程序、要最快上线、不想碰服务器** → 云开发（云函数 + 云数据库 + 云存储）。
- **有现成后端代码（Java/PHP/Go/Python/Node）、要容器、要 MySQL/Redis、要微服务** → 微信云托管。
- **要对接已有系统、要跑非容器化环境、要对外提供标准 HTTP 给多端** → 自建服务器 + 域名。

## 对比

| 维度 | 云开发 | 微信云托管 | 自建服务器 |
|---|---|---|---|
| 形态 | Serverless（云函数、文档型数据库、对象存储） | 容器（Dockerfile 部署，支持任意语言） | 自己的服务器 / 云厂商主机 |
| 上手成本 | 最低，无需运维 | 中，需要会写 Dockerfile | 最高，网络、证书、备案、运维全自理 |
| 是否要域名 | 不需要 | 小程序内调用不需要；外部访问才需要 | 必须 HTTPS + 备案 + 后台配置 |
| 数据库 | 云数据库（文档型，MongoDB 风格） | 自带 MySQL，可另接 Redis 等 | 自选 |
| 适合存量代码迁移 | 不适合，要改写成云函数 | 适合，打包成镜像即可 | 适合 |
| 冷启动 | 云函数有冷启动 | 有，副本数最小 0 时明显 | 无（常驻） |
| 计费 | 按调用/资源包 | 按实例规格 + 时长 | 固定或包年 |
| 小程序内鉴权 | 免鉴权（天然带 openid） | `callContainer` 请求头自带 openid，无需 wx.login 换 | 自己做登录态 |

## 关键取舍点

1. **要写 SQL / 用事务 / 有复杂查询** → 云开发的文档型数据库不合适，选云托管（MySQL）或自建。
2. **有存量 Java/Spring、PHP 项目** → 云托管，把 `Dockerfile` 补上就能上；重写云函数成本极高。
3. **后端还要给 H5、App、第三方用** → 云托管需开公网访问 + 域名（或用自建），云开发可走 HTTP API 但形态受限。
4. **预算敏感、流量小、原型阶段** → 云开发或云托管最低规格；注意云托管最小副本 0 的冷启动代价。
5. **需要长连接 / WebSocket** → 云托管支持（`development/websocket/`），云函数不适合。
6. **需要定时任务** → 云开发有定时触发器；云托管靠外部触发（cron / 云函数调用）；自建自便。
7. **合规要求数据落地自有 IDC** → 自建或私有化，不要用托管方案。

## 迁到云托管时最容易踩的两件事

- 原服务里的 `sns/jscode2session`、`getAccessToken` 这类自维护令牌逻辑，在开启“开放接口服务”后会走云调用链路，容易出现 `api.weixin.qq.com` 超时 / 502。迁完要么改用云调用，要么在服务设置里关掉该开关再重新部署。
- 本地能跑、云端起不来：九成是 Dockerfile 缺依赖安装、数据库地址还写 `localhost`、或运行时版本与 Dockerfile 不一致。详见 `troubleshooting.md`。

## 官方对照

- 云开发能力概览：`/miniprogram/dev/wxcloudservice/wxcloud/basis/getting-started.html`
- 云托管基础概念与适用场景：`/miniprogram/dev/wxcloudservice/wxcloudrun/src/basic/intro.html`、`.../src/basic/scene.html`
- 云托管计费：`/miniprogram/dev/wxcloudservice/wxcloudrun/src/Billing/price.html`

计费数字不要凭记忆写，现查上面链接。
