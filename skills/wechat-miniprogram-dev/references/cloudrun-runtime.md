# 云托管运行时与调用

部署成功 ≠ 能访问。这一层决定“跑得起来、调得通、不花冤枉钱”。

## 容器侧硬约束

- **监听端口**必须等于发布时填的容器端口；进程要监听 `0.0.0.0`（只绑 `127.0.0.1` 健康检查必然失败）。
- Node 示例：`const port = process.env.PORT || 80; app.listen(port)`。
- **Dockerfile 中多行 `CMD` 只有最后一行生效**，要串行命令用 `&&` 或写 `sh -c`。
- **不支持 Docker Compose**，一个服务一个容器。
- **构建阶段无法读取**：环境变量、MySQL 内网地址都还没就绪，别在构建里连库或引用变量。
- 基础镜像优先用“自带依赖”的完整镜像，而不是在 `RUN apk add` 里一个个补，构建更快也更稳。
- 构建超时约 10 分钟，依赖下载失败多半是国外源，换国内镜像源。
- 容器**默认 UTC**。要北京时间，在 Dockerfile 里设时区（`TZ=Asia/Shanghai` 或安装 tzdata）；无 Dockerfile 模式不支持改时区。

## 实例与冷启动

- 「实例副本数」最小值为 0 时，**半小时无请求自动缩容到 0**；下次请求要重新拉起，期间报 `ECONNREFUSED` / `SERVICE_NOT_READY`，控制台显示“服务启动中”。
- 彻底避免：把最小值设 1，代价是持续计费；折中做法是优化启动速度 + 关键时段设 1。
- 概率性 500、OOM：先在「服务监控」看 CPU / 内存；Java 服务建议 ≥1 核 2G；内存型服务把扩缩容条件改成内存使用率。

## 数据与文件

- **容器不持久化**：写入容器的文件在扩缩容/重启后还原。图片、视频、导出文件一律走对象存储或静态资源存储。
- 容器内可用 MySQL（环境变量 `MYSQL_ADDRESS` / `MYSQL_USERNAME` / `MYSQL_PASSWORD`），拷官方模板部署时要自己补这三个变量，否则连不上库。
- Redis 等中间件按官方实践接入（`practice/redis.html`）。

## 小程序调用：`wx.cloud.callContainer`

基础库 **≥ 2.23.0**，并在小程序后台把「基础库最低版本」设到 2.23.0 以上。

```js
// app.js
App({ onLaunch() { wx.cloud.init() } })

// 任意页面
const res = await wx.cloud.callContainer({
  config: { env: 'prod-01' },
  path: '/api/order',
  method: 'POST',
  header: { 'X-WX-SERVICE': 'demo' },   // 服务名必填
  data: { id: 1 }
})
```

要点：

- `wx.cloud.init()` 全局执行一次即可，未 init 就调用会报 `Cloud API isn't enabled`；异步 init 未完成时可退避重试（约 300ms 后重试，最多几次）。
- `header` 必填且必须带 `X-WX-SERVICE`（服务名，在控制台服务列表看）。
- 想拿 Promise 就不要传 `success/fail/complete`。
- 返回非 JSON 时加 `dataType: 'text'`。
- **限制**：请求 ≤100KiB（对象类型可到 20MiB，但不建议塞图片）、响应 ≤1000KiB、`timeout` ≤15s。大文件走对象存储。

## 为什么优先用它而不是 wx.request

- 走内网，不耗公网流量，免疫 DDoS，只有授权的小程序/公众号能访问。
- 免配服务器域名、免备案。
- 就近接入，无跨地域延迟。
- **后端直接从请求头拿到 openid / unionid / IP**，不需要 `wx.login` 换 code。资源复用场景下取 openid 的字段不一样，要按官方说明取。

只被自家小程序调用时，建议在服务设置里**关闭公网访问**。

## 跨主体 / 资源复用

- 同主体多小程序：配「资源复用」，用 `new wx.cloud.Cloud({ resourceAppid, resourceEnv })` 再 `init()`，然后 `callContainer`。
- 不同主体：推荐微信开放平台第三方平台；否则把对方当“其他客户端”走公网，需配服务器域名，且用不了云调用与微信令牌。

## 云调用与微信开放能力

开启「开放接口服务」后可直接在容器内调微信开放接口，不用自己维护 access_token。历史项目里自维护 `getAccessToken` / `jscode2session` 的逻辑，迁移后容易 `api.weixin.qq.com` 超时或 502——要么改成云调用，要么关掉该开关重新部署。

相关页：`.../src/development/weixin/callback.html`、`.../src/guide/weixin/{open,token,pay,push}.html`、云调用 FAQ `.../src/development/call/faq.html`。

## 本地调试

上线前先本地 Docker 跑通；官方调试指引 `.../src/guide/debug/dev.html`，可在控制台“云端调试”开 WebShell 进容器看环境。日志采集路径在「服务设置 → 基础信息」配置，配错会看不到日志。
