#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

def git(*args, check=True):
    res = subprocess.run(["git", *args], text=True, capture_output=True)
    if check and res.returncode != 0:
        raise RuntimeError(res.stderr)
    return res.stdout.strip(), res.returncode

def main():
    errors = []
    if git("status", "--porcelain")[0]:
        errors.append("工作区不干净或冲突尚未提交完成。")

    parents = git("rev-list", "--parents", "-n", "1", "HEAD")[0].split()[1:]
    if len(parents) < 2:
        errors.append("当前 HEAD 不是合并提交，请先执行 `git merge origin/case/04-conflict-content-b`。")
    else:
        _, code = git("merge-base", "--is-ancestor", "origin/case/04-conflict-content-b", "HEAD", check=False)
        if code != 0:
            errors.append("当前分支尚未合入 `origin/case/04-conflict-content-b`。")

    text = Path("roster.md").read_text(encoding="utf-8")
    for marker in ("<<<<<<<", "=======", ">>>>>>>"):
        if marker in text:
            errors.append(f"roster.md 中仍残留冲突标记 `{marker}`。")
    for item in ("后端组：张伟", "前端组：李娜", "周三 19:00", "鸿远楼 302", "运维组：王强"):
        if item not in text:
            errors.append(f"roster.md 缺少必要信息：`{item}`。")

    if errors:
        print("❌ 关卡 04 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 04 通过！你已掌握常规文本合并冲突的解决流程。")

if __name__ == "__main__":
    main()
