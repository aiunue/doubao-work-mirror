---
title: Firecrawl Local 云主机部署与实测记录
type: raw
tags: [爬虫, AI-Agent, Rust, 实测]
crawled: 2026-12-06
sources:
  - 本机实测（云主机 vm，2026-12-06 12:20–13:20 CST）
  - https://raw.githubusercontent.com/firecrawl/firecrawl/main/apps/local/README.md
---

# 部署与实测记录（2026-12-06）

## 宿主环境

- 云主机 vm：Linux x86_64，2 core，内存 3GB（`free -g` 报 3，`free -m` 显示 4032MB），无 swap
- 已有 Rust 1.100.1（`~/.rustup`，二进制在 `~/.cargo/bin`，默认不在 PATH）
- Node 22.23.4；Chromium 在 `/usr/local/bin/chromium`
- 无 Docker，无 docker-compose，故镜像路线不可用
- 出口网络经本地代理（vortex 网关），部分海外站不可达

## 安装过程

1. 首次 `cargo install firecrawl-local --locked`（默认多核并行）：编译到 `chromiumoxide_cdp` 时被 `SIGKILL`，该 crate 单进程 RSS 达 2.2GB，占内存 53% → OOM
2. 复用中间产物 + 单线程重试：`CARGO_TARGET_DIR=/tmp/cargo-install1h835S CARGO_BUILD_JOBS=1 cargo install firecrawl-local --locked` → 成功，`Finished release profile in 5m 53s`
3. 产物：`~/.cargo/bin/firecrawl-local`，23.9MB，`--version` = `firecrawl-local 0.1.1`
4. 依赖包约 200 个 crate，registry 缓存落在 `~/.cargo/registry`（330 个包）

## 实测数据（FIRECRAWL_CLOUD=off）

| 场景 | 命令 | 结果 | 耗时 |
| --- | --- | --- | --- |
| 单页 | `scrape example.com --markdown` | 正文完整 | 1.0s |
| 单页 | `scrape 36kr 首页 --markdown` | 中文正常，含导航噪音 | 3.6s |
| 单页 | `scrape 微信文档 CLI 页 --markdown` | 343 行，参数表/JSON/代码块完整 | 0.57s |
| 单页 | `scrape 微信文档 cli/index.md` | 333 行，零导航噪音 | 0.31s |
| 批量 | `crawl docs.firecrawl.dev --limit 20 --out` | 20 个 md，带 url/title frontmatter | 3.4s |
| 批量 | `crawl 阮一峰博客 --limit 5 --out` | 5 篇中文全文 | 6.0s |
| 批量 | `crawl 微信云托管 guide/ --limit 25 --out` | 25 个 md，264KB | 2.1s |
| 发现 | `map docs.firecrawl.dev --limit 30` | 30 条链接 | 3.5s |
| 发现 | `map 微信云托管 guide 页 --limit 60` | 站点级导航链接（非该子目录全集） | 0.75s |
| 浏览器 | `scrape example.com --browser always` | Chromium 无头渲染成功 | 2.2s |
| API | `serve` + `/v2/scrape` | `{"success":true,...metadata.title}` | 正常 |

## 遇到的问题与处置

- **serve 报 `BLOCKED_TARGET`**：`vortex-*.volces.com does not resolve to an address Firecrawl Local may reach`。原因是出口走回环代理，serve 默认拒绝私网目标 → 加 `--allow-private` 后正常；CLI 模式默认允许私网，不受影响。
- **`news.ycombinator.com`、`en.wikipedia.org` 超时**：同机 `curl` 也 20s 零字节，属网络不可达，非工具问题。
- **知乎首页 403**：工具回"该站未向本机提供页面"，并提示 `FIRECRAWL_CLOUD=auto` 时可走云兜底（需 API key）。
- **crawl 输出仍带导航**：微信文档正文内嵌一层侧栏链接，默认"main content only"未能剥净；因此对该站更优路径是直接抓其自带 `index.md`。
- **沙箱重启会清 `/tmp`**：第一轮编译日志与进程随 12:31 的重启丢失，故构建产物改放持久目录并复用。

## 持久化事实

- `/home/user` 是独立持久卷（`hpvs_fs` 挂载，10TB），跨会话保留；`~/.cargo/bin`、`~/.bashrc`、`~/.local/bin` 均在此
- `/` 为容器 overlay 快照，`/tmp` 挂易失 pmem；`apt` 装的系统包、`/usr/local/bin` 软链、后台进程不保留
- 因此：二进制与配置永久有效；`serve` 进程需每次用 `fcserve` 重新拉起
