#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

def main():
    errors = []
    if git("status", "--porcelain"):
        errors.append("工作区不干净。")
    if git("rev-list", "--merges", "HEAD"):
        errors.append("检测到 Merge Commit！请使用 `git cherry-pick` 而非合并整个 dev 分支。")
    if Path("exp_a.py").exists() or Path("exp_b.py").exists():
        errors.append("未完成的实验性文件 (`exp_a.py` / `exp_b.py`) 被带入了发布分支！")

    try:
        import server
        if server.PORT != 8080:
            errors.append(f"server.PORT 应为 8080（当前为 {server.PORT}）。")
    except Exception as e:
        errors.append(f"无法导入 server.py：{e}")

    if errors:
        print("❌ 关卡 13 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 13 通过！你已掌握 git cherry-pick 跨分支精准摘取。")

if __name__ == "__main__":
    main()
