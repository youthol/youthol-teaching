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
    cur = git("branch", "--show-current")[0]
    if cur != "case/06-stash-hotfix":
        errors.append(f"请切回 `case/06-stash-hotfix` 分支再运行验收（当前：{cur}）。")

    target_html, code = git("show", "case/06-stash-target:homepage.html", check=False)
    if code != 0:
        errors.append("本地未找到 `case/06-stash-target` 分支，请先 `git switch case/06-stash-target` 修复并提交。")
    elif "青春在线" not in target_html or "青春再线" in target_html:
        errors.append("`case/06-stash-target` 分支的 `homepage.html` 尚未把 `青春再线` 改为 `青春在线` 并提交。")

    if not Path("feature_draft.py").exists():
        errors.append("未追踪文件 `feature_draft.py` 未恢复！暂存时请记得加 `-u` 参数（`git stash push -u`），回来后执行 `git stash pop`。")

    cur_html = Path("homepage.html").read_text(encoding="utf-8")
    if "WIP: 新功能开发到一半" not in cur_html:
        errors.append("`homepage.html` 的半成品修改未恢复，请确认已运行 `setup.py` 并 `git stash pop`。")

    if errors:
        print("❌ 关卡 06 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 06 通过！你已掌握 git stash push -u 与救火切分支流程。")

if __name__ == "__main__":
    main()
