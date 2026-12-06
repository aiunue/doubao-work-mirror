#!/usr/bin/env python3
"""知识库来源体检：比对页面版本戳与正文指纹，只报告不改库。

用法：
  python3 tools/kb-refresh.py            # 只检查，输出变更报告
  python3 tools/kb-refresh.py --update   # 确认后写入新的指纹/核对日期（raw 不动）

判定优先级：页面自带"最后编辑于" > 规范化正文 sha256 > ttl 到期。
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import date

KB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIRECRAWL = os.path.expanduser("~/.cargo/bin/firecrawl-local")
EDIT_RE = re.compile(r"最后一次编辑于\s*(\d{4}-\d{2}-\d{2})")


def fetch(url: str) -> str:
    if url.endswith((".md", ".txt")) or "raw.githubusercontent.com" in url:
        out = subprocess.run(["curl", "-sS", "--compressed", "--max-time", "25", url],
                             capture_output=True, text=True)
    else:
        out = subprocess.run([FIRECRAWL, "scrape", url, "--markdown", "--timeout", "25000"],
                             capture_output=True, text=True,
                             env={**os.environ, "FIRECRAWL_CLOUD": "off"})
    if out.returncode != 0 or not out.stdout.strip():
        raise RuntimeError((out.stderr or "empty response").strip()[:120])
    return out.stdout


def fingerprint(text: str) -> str:
    norm = re.sub(r"\s+", " ", text).strip()
    return hashlib.sha256(norm.encode()).hexdigest()[:12]


def main() -> int:
    update = "--update" in sys.argv
    path = os.path.join(KB, "sources.json")
    data = json.load(open(path, encoding="utf-8"))
    today = date.today()
    rows, changed = [], False

    for s in data["sources"]:
        try:
            text = fetch(s["url"])
        except Exception as e:  # 网络失败不应中断整轮体检
            rows.append((s["id"], "抓取失败", str(e), "-"))
            continue

        now_hash = fingerprint(text)
        m = EDIT_RE.search(text)
        now_edit = m.group(1) if m else None
        ttl_age = (today - date.fromisoformat(s["captured"])).days
        ttl_over = ttl_age > s.get("ttl_days", 90)

        if now_edit and s.get("last_edit"):
            if now_edit == s["last_edit"]:
                verdict, is_change = "版本戳未变", False
            else:
                verdict, is_change = f"页面已更新 {s['last_edit']}→{now_edit}", True
        elif s.get("dynamic"):
            # 第三方文章页：含阅读数/评论/风控跳转，正文指纹不可靠，只做 ttl 复核
            verdict, is_change = "动态页面（跳过指纹）", False
        elif s.get("hash"):
            if now_hash == s["hash"]:
                verdict, is_change = "正文未变", False
            else:
                verdict, is_change = "正文有变化", True
        else:
            verdict, is_change = "首次登记", True
        if ttl_over:
            verdict += f"；ttl 超期 {ttl_age}d"
            is_change = True
        if is_change:
            changed = True
        rows.append((s["id"], verdict, now_edit or "-", now_hash))

        if update:
            s["last_edit"] = now_edit or s.get("last_edit")
            s["hash"] = now_hash
            if "未变" in verdict or "首次登记" in verdict:
                s["captured"] = today.isoformat()

    print(f"{'来源':<26}{'结论':<30}{'版本戳':<12}指纹")
    for r in rows:
        print(f"{r[0]:<26}{r[1]:<30}{r[2]:<12}{r[3]}")

    if update:
        json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print("\n已写入新指纹（raw/ 未改动）")
    return 1 if changed else 0


if __name__ == "__main__":
    sys.exit(main())
