#!/usr/bin/env python3
import re
import subprocess
import sys

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

def main():
    errors = []
    if git("status", "--porcelain"):
        errors.append("工作区不干净，请确保 rebase 已完成。")

    commits = git("rev-list", "HEAD").splitlines()
    if len(commits) != 2:
        errors.append(f"请将 5 条凌乱提交合并为 1 条（期望总提交数为 2，当前为 {len(commits)}）。")

    msg = git("log", "-1", "--pretty=%s")
    if not re.match(r"^(feat|fix|docs|refactor)(\([a-zA-Z0-9._-]+\))?:\s+.+", msg):
        errors.append(f"整理后的提交信息不符合 Conventional Commits 规范（当前：`{msg}`），例如 `feat: 实现待办清单核心功能`。")

    try:
        import todo
        items = []
        todo.add_todo(items, "学习 git rebase -i")
        assert todo.list_todos(items) == ["1. 学习 git rebase -i"]
    except Exception as e:
        errors.append(f"todo.py 功能异常（请勿在 rebase 中丢失代码）：{e}")

    if errors:
        print("❌ 关卡 11 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 11 通过！你的提交历史现在非常清爽。")

if __name__ == "__main__":
    main()
