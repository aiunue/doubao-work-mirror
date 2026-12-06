---
title: Firecrawl Local crawl 发布原始资料
type: raw
tags: [爬虫, AI-Agent, MCP, Rust]
crawled: 2026-12-06
sources:
  - https://x.com/firecrawl/status/2128169597937266930
  - https://www.firecrawl.dev/changelog/firecrawl-local-crawl
  - https://crates.io/crates/firecrawl-local/0.1.1
  - https://apidog.com/blog/what-is-firecrawl-local/
  - https://news.sulat.com/2026/11/19/firecrawl-local/
  - https://cloud.tencent.cn/developer/article/2790389
---

# 原文摘录（抓取于 2026-12-06）

## X 帖子（@firecrawl，2026-12-02/03）

> Introducing crawl in Firecrawl Local. Agents can now crawl entire websites in milliseconds.
> - 20x faster Rust crawl (vs self-hosted)
> - 100 pages in 550ms
> - 9x less memory at peak
> - 100% open source
> Compatible out of the box with all of our MCP & SDKs.

评论（原文）：
- @toriodev: does the site's rate limiter agree with 100 pages in 550ms
- @lutjenlee: Is there a proxy? or am I going to get banned from every site Claude visits?
- @Marcin_Jeziorek: 认为这是研究型产品的新方向

## Changelog 脚注（Benchmarks）

> 20x compares a 577-page Local crawl (1.68s median) with self-hosted crawling 566 pages (34.5s), using default settings and 3 runs each. The 100-page result was 0.53-0.56s over 5 runs with Python docs served locally. Peak memory was 0.5-0.7GB for Local versus 6.3-6.7GB for self-hosted.

## crates.io README（v0.1.1）

- 单二进制，无 DB/队列/容器；`cargo install firecrawl-local`
- 命令：scrape / crawl / map / serve / mcp / init / search / find-tools / data / login
- `serve` 在 localhost:3002 复刻 v2 API：/v2/scrape、/v2/map、/v2/crawl（含 status/cancel）、/v2/batch/scrape、/health；v0/v1 不提供
- `crawl` 参数：--limit（默认 100）、--max-depth、--include/--exclude、--entire-domain、--out
- 清洗代码直接编译自 apps/api/native/src（napi noop 特性），与云端输出同源
- crawl 时读取 robots.txt（RFC 9309），站长可按 UA `FirecrawlLocal` 配置
- 安全：serve 只监听 127.0.0.1，默认拒绝私网；链路本地/云元数据地址（169.254.169.254）所有模式永久拦截，含重定向与 DNS 后复检；Chrome 无头 + 一次性 profile + 回环代理逐连接检查
- 云交接：search（本机无索引）、被封锁页面兜底、Alexandria；FIRECRAWL_CLOUD=auto|search|off
- 限制：本地不支持 json / summary 格式与 browser actions；任务在内存，1 小时过期；截图依赖本机 Chrome；AGPL-3.0
- Node.js ≥22 仅 MCP 需要（实测要求 22.23.4+）

## 第三方实测（hifox，2026-11-27，v0.1.0）

- 关闭云端：scrape example.com 单页 1.6s；crawl Firecrawl 文档 10 页 4.2s（144KB Markdown）；map 3.9s
- serve 空闲内存约 10MB，单页抓取后 16MB；返回 creditsUsed:0、engine:"local-fetch"
- 代理环境首次抓取可能报 TLS 错误，设置 HTTPS_PROXY 后恢复

## 腾讯云社区拆解（2026-11-22，main@e6c2ffdf）

- apps/local 约 8,219 行 Rust；apps/api/src 约 30.4 万行 TS
- 自建 5 页本地迷你站点 crawl：0.02s 抓完 2 页（85.5 pages/s）
- Metadata 格式 warning 与实际输出口径不一致（真值在 data.metadata）
- 仓库顶层 firecrawl-skills / firecrawl-cli-skills / firecrawl-workflows 仅有 README 占位
