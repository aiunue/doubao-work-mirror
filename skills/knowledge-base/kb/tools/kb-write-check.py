#!/usr/bin/env python3
"""动笔前的 10 秒自检：这个库刚刚被别人动过吗？

任何会话在改 kb/ 或技能目录之前跑一遍。只读，不写任何文件。

用法：
  python3 tools/kb-write-check.py            # 默认看最近 24 小时
  python3 tools/kb-write-check.py --hours 72
"""
import argparse
import os
import subprocess
import sys
import time

KB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def git(*args):
    try:
        return subprocess.run(["git", "-C", KB, *args], capture_output=True,
                              text=True, timeout=15).stdout.strip()
    except Exception as e:
        return f"(git 不可用: {e})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=int, default=24)
    a = ap.parse_args()

    print("=" * 56)
    print(f"知识库自检  {time.strftime('%Y-%m-%d %H:%M')}  窗口 {a.hours}h")
    print(f"位置 {KB}")

    head = git("log", "-1", "--format=%h %ad %s", "--date=format:%m-%d %H:%M")
    print(f"最新提交 {head if head else '(无提交)'}")

    st = git("status", "--porcelain")
    print("\n[未提交改动]")
    print("  无" if not st else "\n".join("  " + l for l in st.splitlines()[:20]))
    if len(st.splitlines()) > 20:
        print(f"  …共 {len(st.splitlines())} 条")

    print("\n[最近 3 次提交]")
    for l in git("log", "-3", "--format=%h  %ad  %s",
                 "--date=format:%m-%d %H:%M").splitlines():
        print("  " + l)

    cutoff = time.time() - a.hours * 3600
    recent = []
    for root, dirs, files in os.walk(KB):
        dirs[:] = [d for d in dirs if d not in {".git", "__pycache__", "archive"}]
        for f in files:
            if not f.endswith((".md", ".json", ".py", ".tsv")):
                continue
            p = os.path.join(root, f)
            try:
                mt = os.path.getmtime(p)
            except OSError:
                continue
            if mt > cutoff:
                recent.append((mt, os.path.relpath(p, KB)))
    recent.sort(reverse=True)
    print(f"\n[{a.hours}h 内被改过的文件] {len(recent)} 个")
    for mt, rel in recent[:15]:
        print(f"  {time.strftime('%m-%d %H:%M', time.localtime(mt))}  {rel}")

    print("\n判读：若出现你不认识的改动，先读文件与 log.md 尾部，只做增量；"
          "要整页覆盖前先 git diff。")


if __name__ == "__main__":
    sys.exit(main())
