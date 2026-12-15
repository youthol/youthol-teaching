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
    status, _ = git("status", "--porcelain")
    if status:
        errors.append("工作区还有未提交的改动，请先 commit。")

    tracked = set(git("ls-files")[0].splitlines())
    for bad in (".env", "secrets.local.json", "__pycache__/cache.tmp"):
        if bad in tracked:
            errors.append(f"文件 `{bad}` 仍在被 Git 追踪，请用 `git rm --cached {bad}` 解除追踪。")

    if not Path(".env").exists():
        errors.append("本地磁盘上的 `.env` 文件被误删了！`git rm --cached` 应该保留本地文件。")

    for f in (".env", "secrets.local.json", "__pycache__/cache.tmp"):
        _, code = git("check-ignore", "-q", f, check=False)
        if code != 0:
            errors.append(f"`.gitignore` 未正确忽略 `{f}`。")

    commits = git("rev-list", "HEAD")[0].splitlines()
    if len(commits) < 3:
        errors.append("请将解除追踪的改动提交为一个新的 commit。")

    if errors:
        print("❌ 关卡 02 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 02 通过！你已掌握 git rm --cached 解决 .gitignore 失效问题。")

if __name__ == "__main__":
    main()
