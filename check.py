#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

def main():
    errors = []
    if not Path("core.py").exists():
        errors.append("`core.py` 当前不存在！请运行 `git reflog` 找到 `feat: 完成核心算法 v2` 的 hash 并 `git reset --hard <hash>` 救回。")
    else:
        text = Path("core.py").read_text(encoding="utf-8")
        if "YOUTHOL-RESCUE-V2" not in text:
            errors.append("`core.py` 不是最终 v2 版本，请检查 `git reflog` 找到 `feat: 完成核心算法 v2`。")

    reflog = git("reflog", "-n", "20")
    if "reset: moving to" not in reflog:
        errors.append("reflog 中未检测到 reset 操作记录：请先执行 `git reset --hard HEAD~2` 模拟误删，再用 `git reflog` 救回来体验全过程！")

    if errors:
        print("❌ 关卡 09 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 09 通过！以后再也不怕手滑 git reset --hard 了。")

if __name__ == "__main__":
    main()
