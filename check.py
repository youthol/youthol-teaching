#!/usr/bin/env python3
import json
import subprocess
import sys
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

def main():
    errors = []
    ans_path = Path("answer.json")
    if not ans_path.exists():
        errors.append("未找到 `answer.json`，请按 README.md 格式创建。")
    else:
        try:
            data = json.loads(ans_path.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"`answer.json` JSON 格式错误：{e}")
            data = {}

        author = str(data.get("author", "")).strip()
        if author != "Bob":
            errors.append(f"`author` 不正确（当前：`{author}`），请用 `git blame legacy_service.py` 查看 `MAGIC_RETRY = 42` 那一行。")

        del_commit = str(data.get("deleted_commit", "")).strip().lower()
        target_hash = git("log", "--grep=清理旧版认证入口", "--pretty=%H", "-n", "1").lower()
        if len(del_commit) < 7 or not target_hash.startswith(del_commit):
            errors.append(f"`deleted_commit` 不正确（当前：`{del_commit}`），请用 `git log -S legacy_auth -p` 找到删除该函数的提交。")

    if errors:
        print("❌ 关卡 16 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 16 通过！你已掌握 git blame 与 git log -S 代码考古技能。")

if __name__ == "__main__":
    main()
