---
title: Firecrawl Local 速查与性能口径
type: reference
tags: [爬虫, AI-Agent, MCP, Rust, Firecrawl]
updated: 2026-12-06
ttl: 90d
sources: [raw/2026-12-06-firecrawl-local-crawl.md]
---

# Firecrawl Local 速查与性能口径

Firecrawl Local 是把 Firecrawl 的 scrape/crawl/map 压进一个 Rust 单二进制、在本机跑并复刻 v2 API 的形态；2026-12-02 补上了 crawl。官方"100 页 550ms"是**本地托管文档站**的管线吞吐，不是真实公网爬取速度。

## 三种形态

| 形态 | 载体 | 依赖 |
| --- | --- | --- |
| Local | `cargo install firecrawl-local` | 无 DB/队列/容器；JS 渲染需本机 Chrome |
| Cloud | firecrawl.dev | 账号；有 search + 550+ 数据源 |
| Self-hosted | `apps/api`（约 30 万行 TS） | 自备队列/worker/数据库 |

## 关键命令

```bash
firecrawl-local scrape <url> --markdown
firecrawl-local crawl <url> --limit 50 --out ./pages
firecrawl-local map <url>
firecrawl-local serve            # localhost:3002，v2 API
firecrawl-local init --dry-run   # 写 MCP 配置（Claude Code/Cursor/Codex/Gemini CLI/Windsurf）
FIRECRAWL_CLOUD=off firecrawl-local mcp --public-only
```

SDK 迁移只需改 base URL：`Firecrawl(api_url="http://localhost:3002")`，本地路由返回 `creditsUsed: 0`、`engine: "local-fetch"`。^[extracted]

## 性能口径（必须连同条件一起引用）

| 指标 | 官方数字 | 条件 |
| --- | --- | --- |
| crawl 提速 | 20x | Local 577 页 1.68s vs 自托管 566 页 34.5s，默认配置，各 3 次 |
| 100 页 | 0.53–0.56s | 5 次，Python 文档站**本地托管** |
| 峰值内存 | 0.5–0.7GB（约 9x 更省） | 对比自托管 6.3–6.7GB |
| 空闲内存 | 约 10–11MB | 11-18 发布口径，实测印证 |

换算：100 页 550ms ≈ 5.5ms/页，577 页 1.68s ≈ 2.9ms/页 —— 只在无 RTT、无 TLS、无 JS 渲染的本地静态站成立。^[inferred]

11-18 首发时另一组口径是"比自托管快 37 倍、内存 1/230、空闲 11MB"，与 12-02 的 20x/9x 不是同一基准，别混用。^[inferred]

## 边界与坑

- 本地不支持 `json`/`summary` 格式与 browser `actions`；截图依赖 Chrome。^[extracted]
- crawl/batch 任务只存内存，1 小时过期，serve 停止即丢。^[extracted]
- 不提供 v0/v1 路由；search、被封锁页面兜底、Alexandria 走云（`FIRECRAWL_CLOUD=off` 可全关）。^[extracted]
- crawl 遵守 robots.txt（UA `FirecrawlLocal`），不绕 WAF/CAPTCHA；README 未写每域限速参数。^[extracted]
- serve 默认只监听 127.0.0.1 且拒私网；链路本地与云元数据地址永久拦截（含重定向后复检）。^[extracted]
- 代理环境首次抓取可能报 TLS 错，配 `HTTPS_PROXY` 解决。^[extracted]
- AGPL-3.0：改后对外提供托管服务需注意合规。^[extracted]

## 适用判断

- 适合：整站文档摄入给 Agent 读、更新日志巡检（map 比对 URL）、客户/未上线站点私密调研、本地 RAG 迭代不烧积分。^[inferred]
- 不适合：当反爬采集器用；需要结构化 json 抽取、长任务队列、按页计费换稳定性的大规模生产抓取。^[inferred]
