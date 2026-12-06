#!/usr/bin/env python3
"""重建微信官方文档骨架索引，并与旧表做差集。

用法：
  python3 tools/wxdocs-skeleton.py            # 只报告：新增页 / 下架页 / 版本戳变化，不覆盖
  python3 tools/wxdocs-skeleton.py --update   # 用新表覆盖 kb/data/wxdocs-skeleton.tsv（旧表存 archive/）
  python3 tools/wxdocs-skeleton.py --quick    # 冒烟测试：每板块最多 30 页
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date

KB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FC = os.path.expanduser("~/.cargo/bin/firecrawl-local")
SECTIONS = {
    "/miniprogram/dev": "https://developers.weixin.qq.com/miniprogram/dev/",
    "/miniprogram/product": "https://developers.weixin.qq.com/miniprogram/product/",
    "/miniprogram/security": "https://developers.weixin.qq.com/miniprogram/security/",
    "/miniprogram/introduction": "https://developers.weixin.qq.com/miniprogram/introduction/",
    "/miniprogram/design": "https://developers.weixin.qq.com/miniprogram/design/",
}
OLD = os.path.join(KB, "data", "wxdocs-skeleton.tsv")
ARCHIVE = os.path.join(KB, "data", "archive")


def crawl(section: str, url: str, out: str, limit: int) -> int:
    env = {**os.environ, "FIRECRAWL_CLOUD": "off"}
    subprocess.run([FC, "crawl", url, "--limit", str(limit), "--max-depth", "4", "--out", out],
                   capture_output=True, text=True, env=env)
    return len(glob.glob(os.path.join(out, "*.md")))


def parse(dirs: dict) -> dict:
    rows = {}
    for section, d in dirs.items():
        for f in glob.glob(os.path.join(d, "*.md")):
            text = open(f, encoding="utf-8", errors="ignore").read()
            m = re.search(r'url: "([^"]+)"', text)
            if not m:
                continue
            t = re.search(r'title: "([^"]+)"', text)
            e = re.search(r"最后一次编辑于\s*(\d{4}-\d{2}-\d{2})", text)
            rows[m.group(1).split("?")[0].rstrip("/")] = (
                t.group(1) if t else "", e.group(1) if e else "", section)
    return rows


def load_old() -> dict:
    old = {}
    if not os.path.exists(OLD):
        return old
    with open(OLD, encoding="utf-8") as fh:
        next(fh, None)
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 4:
                old[parts[0]] = (parts[1], parts[2], parts[3])
    return old


def main() -> int:
    quick = "--quick" in sys.argv
    update = "--update" in sys.argv
    limit = 30 if quick else 900

    tmp = tempfile.mkdtemp(prefix="wxdocs-")
    dirs, counts = {}, {}
    for section, url in SECTIONS.items():
        d = os.path.join(tmp, section.strip("/").replace("/", "_"))
        os.makedirs(d, exist_ok=True)
        dirs[section] = d
        counts[section] = crawl(section, url, d, limit)

    new = parse(dirs)
    old = load_old()

    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    edited = [(u, old[u][1], new[u][1]) for u in set(new) & set(old)
              if new[u][1] and old[u][1] and new[u][1] != old[u][1]]

    print(f"抓取：{sum(counts.values())} 页；去重后 {len(new)} 条")
    for s, c in counts.items():
        print(f"  {c:5d}  {s}")
    print(f"新增 {len(added)} ｜ 下架 {len(removed)} ｜ 版本戳变化 {len(edited)}")
    for u in added[:10]:
        print(f"  + {u}  {new[u][0][:40]}")
    for u in removed[:10]:
        print(f"  - {u}")
    for u, a, b in edited[:10]:
        print(f"  ~ {a}→{b}  {u}")

    if update and not quick:
        if os.path.exists(OLD):
            os.makedirs(ARCHIVE, exist_ok=True)
            shutil.copy(OLD, os.path.join(ARCHIVE, f"wxdocs-skeleton-{date.today():%Y%m%d}.tsv"))
        with open(OLD, "w", encoding="utf-8") as fh:
            fh.write("url\ttitle\tlast_edit\tsection\n")
            for u in sorted(new):
                fh.write(f"{u}\t{new[u][0]}\t{new[u][1]}\t{new[u][2]}\n")
        print(f"\n已更新 {OLD}")

    shutil.rmtree(tmp, ignore_errors=True)
    return 1 if (added or removed or edited) else 0


if __name__ == "__main__":
    sys.exit(main())
