---
title: 微信小程序文档 · 全站骨架索引
type: reference
tags: [小程序, 文档, 导航, 索引]
updated: 2026-12-06
ttl: 90d
sources: [raw/2026-12-06-miniprogram-framework-runtime.md]
---

# 微信小程序文档 · 全站骨架索引

官方文档不做正文镜像，但**先建了一张 URL 骨架表**：4543 条页面（url + 标题 + 页面版本戳 + 所属板块），存 `kb/data/wxdocs-skeleton.tsv`。找页从此不再靠猜。

## 板块与规模（2026-12-06 实测）

| 板块 | 入口 | 页数 |
| --- | --- | --- |
| 开发 | `/miniprogram/dev/` | 3492 |
| 运营 | `/miniprogram/product/` | 473 |
| 数据安全 | `/miniprogram/security/` | 55 |
| 介绍 | `/miniprogram/introduction/` | 21 |
| 设计 | `/miniprogram/design/` | 10 |
| 其他（公众号/开放平台/小游戏等，抓取时顺带进入） | `/doc/*`、`/minigame/*` | 492 |

总 4543 条，其中带"最后一次编辑于"版本戳的可在表里直接看到。

## 用法

```bash
# 按关键词找页（标题/URL 都可）
grep -i "订阅消息" kb/data/wxdocs-skeleton.tsv

# 看某板块全部页
awk -F'\t' '$4=="/miniprogram/dev"{print $1}' kb/data/wxdocs-skeleton.tsv

# 找到后只抓这一页
firecrawl-local scrape "<url>" --markdown
```

配合 `scripts`：单页 0.3–0.6s，所以"先查表、再抓一页"比整段抓取更省。

## 维护

- 骨架本身是**可重建**的产物：`crawl <板块入口> --limit N --max-depth 4 --out`，全站约 8 分钟（16 并发）。
- 定期比对：新骨架与旧表做 URL 差集，新增页/下架页一目了然；页面"最后编辑于"变化则回到该页复核。
- 正文永不入表，表里只有指针，所以不会出现"表里的内容过期了却还在回答"。

## 已知边界

- 抓取会顺着链接进入相邻板块（`/doc/*` 那 492 条就是顺带抓到的），不影响定位，但统计时按 `section` 字段区分。
- 需要登录、付费或地区限制的页面抓不到，表里也不会有。
- 页面合并/拆分会让 URL 失效，季度重建一次即可对齐。

## 自动化（2026-12-06 落地）

- 脚本：`kb/tools/wxdocs-skeleton.py`（只读模式给差集报告；`--update` 覆盖并按日期归档旧表到 `data/archive/`；`--quick` 冒烟测试 20 秒）
- 定时任务「小程序文档骨架重建」：每季度首日（1/4/7/10 月 1 日）21:30，云端执行；只报告新增/下架/版本戳变化，覆盖需人工确认
- 首次执行 2027-01-01 21:30
