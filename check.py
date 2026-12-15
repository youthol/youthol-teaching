#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

def main():
    errors = []
    if git("status", "--porcelain"):
        errors.append("工作区不干净，请完成 revert 提交。")

    log_msgs = git("log", "--pretty=%s").splitlines()
    if len(log_msgs) < 4:
        errors.append("提交数少于 4 条：请使用 `git revert` 新增反向提交，而不是用 `git reset` 删掉历史。")
    if "feat: 错误修改了加法逻辑" not in log_msgs:
        errors.append("原错误提交从历史中消失了，这说明你可能用了 `reset` 而不是共享分支安全的 `revert`。")
    if not Path("USAGE.md").exists():
        errors.append("`USAGE.md` 丢失了！安全回滚不应影响后续正常提交。")

    try:
        import calc
        if calc.add(2, 3) != 5:
            errors.append(f"calc.add(2, 3) 应返回 5，当前返回 {calc.add(2, 3)}。")
    except Exception as e:
        errors.append(f"calc.py 执行出错：{e}")

    if errors:
        print("❌ 关卡 08 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 08 通过！你已掌握共享分支安全回滚（git revert）。")

if __name__ == "__main__":
    main()
