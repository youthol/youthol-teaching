#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

def main():
    errors = []
    if git("status", "--porcelain"):
        errors.append("工作区不干净，请先暂存并用 --amend 提交。")

    commits = git("rev-list", "HEAD").splitlines()
    if len(commits) != 2:
        errors.append(f"分支总提交数应保持为 2 条（当前为 {len(commits)} 条），请使用 `git commit --amend` 而非新建提交。")

    msg = git("log", "-1", "--pretty=%s")
    if msg != "feat: 添加登录模块":
        errors.append(f"最新提交信息应为 `feat: 添加登录模块`（当前为 `{msg}`）。")

    files_in_head = git("show", "--name-only", "--pretty=", "HEAD").splitlines()
    if "login_helper.py" not in files_in_head:
        errors.append("`login_helper.py` 未包含在最新一次提交中。")
    elif not Path("login_helper.py").read_text(encoding="utf-8").strip():
        errors.append("`login_helper.py` 内容不能为空。")

    if errors:
        print("❌ 关卡 07 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 07 通过！你已掌握 git commit --amend 优雅修补提交。")

if __name__ == "__main__":
    main()
