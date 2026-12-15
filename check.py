#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

def main():
    errors = []
    git_dir = Path(git("rev-parse", "--git-dir"))
    if (git_dir / "BISECT_START").exists():
        errors.append("你还在 bisect 模式中！请先执行 `git bisect reset` 回到分支顶部。")

    ans_path = Path("answer.txt")
    if not ans_path.exists():
        errors.append("未找到 `answer.txt`，请把定位到的错误 commit 前 7 位 hash 写入 `answer.txt`。")
    else:
        user_ans = ans_path.read_text(encoding="utf-8").strip().lower()
        target_hash = git("log", "--grep=优化权重计算公式", "--pretty=%H", "-n", "1").lower()
        if not target_hash:
            errors.append("无法定位目标提交，请确认处于完整的 `case/15-bisect-bug` 分支。")
        elif len(user_ans) < 7 or not target_hash.startswith(user_ans):
            errors.append(f"`answer.txt` 中的 hash (`{user_ans}`) 不正确，请重新用 `git bisect` 定位。")

    if errors:
        print("❌ 关卡 15 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 15 通过！你已掌握 git bisect 二分排错大法。")

if __name__ == "__main__":
    main()
