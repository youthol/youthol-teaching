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
        errors.append("工作区不干净或 rebase 尚未完成。")

    _, code = git("merge-base", "--is-ancestor", "origin/case/12-rebase-upstream", "HEAD", check=False)
    if code != 0:
        errors.append("当前分支尚未基于最新的 `origin/case/12-rebase-upstream`。")

    merges = git("rev-list", "--merges", "HEAD")[0]
    if merges:
        errors.append("检测到 Merge Commit！本关要求使用 `git rebase` 保持线性历史，而非 `git merge`。")

    cfg = Path("config.py").read_text(encoding="utf-8")
    for m in ("<<<<<<<", "=======", ">>>>>>>"):
        if m in cfg:
            errors.append(f"config.py 中仍残留冲突标记 `{m}`。")
    if 'APP_VERSION = "2.1.0"' not in cfg:
        errors.append('config.py 缺少上游主干更新：`APP_VERSION = "2.1.0"`。')
    if "ENABLE_PROFILE = True" not in cfg:
        errors.append("config.py 缺少特性分支配置：`ENABLE_PROFILE = True`。")
    if not Path("logger.py").exists() or not Path("profile_page.py").exists():
        errors.append("缺少 `logger.py` 或 `profile_page.py`。")

    if errors:
        print("❌ 关卡 12 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 12 通过！你已掌握 git rebase 同步主干与变基冲突处理。")

if __name__ == "__main__":
    main()
