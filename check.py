#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

def main():
    errors = []
    if git("status", "--porcelain"):
        errors.append("工作区不干净，请先提交或清理改动。")

    parents = git("rev-list", "--parents", "-n", "1", "HEAD").split()[1:]
    if len(parents) != 2:
        errors.append("当前 HEAD 不是双父节点的 Merge Commit！请确认使用的是 `git merge --no-ff` 而非普通快进合并。")

    html = Path("index.html").read_text(encoding="utf-8")
    if "欢迎加入青春在线" not in html:
        errors.append("index.html 中未找到 `欢迎加入青春在线`。")

    if errors:
        print("❌ 关卡 03 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 03 通过！你已理解 Fast-Forward 与 --no-ff 合并的历史区别。")

if __name__ == "__main__":
    main()
