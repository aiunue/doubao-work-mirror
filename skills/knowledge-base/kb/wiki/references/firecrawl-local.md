---
title: Firecrawl Local 速查、本机部署与性能口径
type: reference
tags: [爬虫, AI-Agent, MCP, Rust, Firecrawl]
updated: 2026-12-06
ttl: 90d
sources: [raw/2026-12-06-firecrawl-local-crawl.md, raw/2026-12-06-firecrawl-local-bench.md]
---

# Firecrawl Local 速查、本机部署与性能口径

Firecrawl Local 是把 scrape/crawl/map 压进一个 Rust 单二进制、在本机跑并复刻 v2 API 的形态，2026-12-02 补上 crawl。官方"100 页 550ms"是**本地托管文档站**的管线吞吐，不等于公网抓取速度。

## 三种形态

| 形态 | 载体 | 依赖 |
| --- | --- | --- |
| Local | `cargo install firecrawl-local` | 无 DB/队列/容器；JS 渲染需本机 Chrome |
| Cloud | firecrawl.dev | 账号；有 search + 550+ 数据源 |
| Self-hosted | `apps/api`（约 30 万行 TS） | 自备队列/worker/数据库 |

Docker 镜像属 Local 形态的另一种打包：容器起在本机、流量不经过云端，但云主机当前无 Docker，用二进制即可。^[inferred]

## 本机现状（云主机 vm）

- 已装 `firecrawl-local 0.1.1`：`~/.cargo/bin/firecrawl-local`，23.9MB，PATH 已写进 `~/.bashrc`
- `serve` 拉起脚本：`~/.local/bin/fcserve`（默认 3002，带 `--allow-private`）
- 版本升级：`cargo install firecrawl-local --locked` 覆盖安装即可，registry 缓存已在 `~/.cargo`，重装不再慢
- 内存 3GB 下编译必须单线程：`CARGO_BUILD_JOBS=1`，否则 `chromiumoxide_cdp` OOM 被杀（单进程峰值 2.2GB）^[extracted]

## 关键命令

```bash
firecrawl-local scrape <url> --markdown
firecrawl-local crawl <url> --limit 50 --out ./pages
firecrawl-local map <url>
firecrawl-local serve --port 3002 --allow-private   # 代理环境必须加后者
fcserve                                             # 本机封装
FIRECRAWL_CLOUD=off firecrawl-local mcp --public-only
```

SDK 迁移只需改 base URL：`Firecrawl(api_url="http://localhost:3002")`，本地路由返回 `creditsUsed: 0`、`engine: "local-fetch"`。^[extracted]

## 实测耗时（本机公网，FIRECRAWL_CLOUD=off）

| 场景 | 耗时 |
| --- | --- |
| 单页 scrape（微信文档） | 0.31–0.57s |
| 单页 scrape（36kr 首页，含噪音） | 3.6s |
| crawl 20 页（docs.firecrawl.dev） | 3.4s |
| crawl 25 页（微信云托管 guide，264KB） | 2.1s |
| map 30 条（docs.firecrawl.dev） | 3.5s |
| 浏览器渲染单页（Chromium 无头） | 2.2s |

单页 0.3–0.6s、批量 25 页 2s 量级，瓶颈在目标站 RTT 而非管线；本机公网达不到官方 5.5ms/页。^[inferred]

## 性能口径（官方，须连条件引用）

| 指标 | 官方数字 | 条件 |
| --- | --- | --- |
| crawl 提速 | 20x | Local 577 页 1.68s vs 自托管 566 页 34.5s，默认配置，各 3 次 |
| 100 页 | 0.53–0.56s | 5 次，Python 文档站**本地托管** |
| 峰值内存 | 0.5–0.7GB（约 9x 更省） | 对比自托管 6.3–6.7GB |
| 空闲内存 | 约 10–11MB | 11-18 发布口径 |

换算：100 页 550ms ≈ 5.5ms/页 —— 只在无 RTT、无 TLS、无 JS 渲染的本地静态站成立。^[inferred]

## 边界与坑（含本机实测）

- 本地不支持 `json`/`summary` 格式与 browser `actions`；截图依赖 Chrome。^[extracted]
- crawl/batch 任务只存内存，1 小时过期，serve 停止即丢。^[extracted]
- 不提供 v0/v1 路由；search、被封锁页面兜底、Alexandria 走云（`FIRECRAWL_CLOUD=off` 可全关）。^[extracted]
- crawl 遵守 robots.txt（UA `FirecrawlLocal`），不绕 WAF/CAPTCHA。^[extracted]
- serve 默认只监听 127.0.0.1 且拒私网；出口经回环代理的环境必须 `--allow-private`，否则报 `BLOCKED_TARGET`。^[extracted]
- 目标站是否可达取决于本机网络：本机 `wikipedia`、`news.ycombinator.com` 连 `curl` 都超时，工具无法抓；知乎等 403 站需云兜底 + API key。^[extracted]
- 默认"仅主内容"会剥页脚，但**剥不净正文内嵌的侧栏导航**（微信文档即如此），需要时改抓站点自带 markdown 源。^[extracted]
- AGPL-3.0：改后对外提供托管服务需注意合规。^[extracted]

## 适用判断

- 适合：整站文档批量摄入、更新日志巡检（map 比对 URL）、私密站点调研、本地 RAG 迭代不烧积分、可重复跑的资料沉淀任务。^[inferred]
- 不适合：当反爬采集器用；单页随手读（原生抓取更快）；被墙站；需要结构化 json 抽取的生产抓取。^[inferred]
