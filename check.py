#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

def main():
    errors = []
    branch = git("branch", "--show-current")
    if not branch:
        errors.append("当前仍处于游离 HEAD 状态！请运行 `git switch -c fix/from-detached` 把提交挂到分支上。")
    elif branch != "fix/from-detached":
        errors.append(f"当前分支为 `{branch}`，请按要求先 `git checkout HEAD~1` 提交后创建 `fix/from-detached` 分支。")

    if git("status", "--porcelain"):
        errors.append("工作区不干净，请先提交 `rescue_note.txt`。")

    if not Path("rescue_note.txt").exists() or not Path("rescue_note.txt").read_text(encoding="utf-8").strip():
        errors.append("缺少非空的 `rescue_note.txt` 文件。")

    parent_msg = git("log", "-1", "--pretty=%s", "HEAD~1")
    if parent_msg != "init: 初始化版本 1":
        errors.append(f"该提交的父提交应为 `init: 初始化版本 1`（当前为 `{parent_msg}`），请确认是从 `HEAD~1` 游离态提交的。")

    if errors:
        print("❌ 关卡 10 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 10 通过！你已掌握游离 HEAD 状态的正确脱险方式。")

if __name__ == "__main__":
    main()
