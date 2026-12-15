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
        errors.append("工作区不干净。")

    _, code = git("merge-base", "--is-ancestor", "origin/case/14-pull-remote", "HEAD", check=False)
    if code != 0:
        errors.append("尚未同步 `origin/case/14-pull-remote` 的提交。")

    if git("rev-list", "--merges", "HEAD")[0]:
        errors.append("检测到 Merge Commit！请使用 `git rebase origin/case/14-pull-remote` 体验 `git pull --rebase` 的线性同步效果。")

    if not Path("local_note.md").exists() or not Path("teammate_note.md").exists():
        errors.append("缺少 `local_note.md` 或 `teammate_note.md`。")

    if errors:
        print("❌ 关卡 14 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 14 通过！遇到 push 被拒时，记得优先 `git pull --rebase` 而不是 `push -f`。")

if __name__ == "__main__":
    main()
