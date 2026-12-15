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
        errors.append("工作区仍有未解决的冲突或未提交改动。")

    _, code = git("merge-base", "--is-ancestor", "origin/case/05-conflict-delete-b", "HEAD", check=False)
    if code != 0:
        errors.append("尚未合并 `origin/case/05-conflict-delete-b`。")

    if Path("legacy_api.py").exists():
        errors.append("`legacy_api.py` 仍然存在，请确认使用 `git rm legacy_api.py` 删除。")
    if not Path("new_api.py").exists():
        errors.append("`new_api.py` 不应被删除。")

    if errors:
        print("❌ 关卡 05 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 05 通过！你已掌握修改/删除类合并冲突的处理方式。")

if __name__ == "__main__":
    main()
