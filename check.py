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
    if cur != "hotfix/v1.0.1":
        errors.append(f"请在 `hotfix/v1.0.1` 分支上运行验收（当前：`{cur}`）。")

    if git("status", "--porcelain")[0]:
        errors.append("工作区不干净，请先提交修复。")

    v1_commit, code1 = git("rev-parse", "v1.0.0^{commit}", check=False)
    if code1 != 0:
        errors.append("未找到标签 `v1.0.0`，请先执行 `git fetch --tags`。")
    else:
        _, is_anc = git("merge-base", "--is-ancestor", v1_commit, "HEAD", check=False)
        if is_anc != 0:
            errors.append("`hotfix/v1.0.1` 不是基于 `v1.0.0` 切出的。")

    if Path("v2_refactor.py").exists():
        errors.append("检测到 v2.0 开发中文件 `v2_refactor.py`！请基于标签 `v1.0.0` 切出分支，而非基于 `case/17-tag-release` 顶部。")

    ver = Path("version.txt").read_text(encoding="utf-8").strip()
    if ver != "1.0.1":
        errors.append(f"`version.txt` 应为 `1.0.1`（当前：`{ver}`）。")

    app_text = Path("app.py").read_text(encoding="utf-8")
    if 'BANNER = "YouthOL v1.0.1"' not in app_text:
        errors.append('`app.py` 中的 BANNER 应修改为 `"YouthOL v1.0.1"`。')

    tag_type, code2 = git("cat-file", "-t", "v1.0.1", check=False)
    if code2 != 0:
        errors.append('未找到标签 `v1.0.1`，请使用 `git tag -a v1.0.1 -m "..."` 创建。')
    elif tag_type != "tag":
        errors.append('`v1.0.1` 是轻量标签，请改用 `git tag -a v1.0.1 -m "..."` 创建附注标签（Annotated Tag）。')
    else:
        tag_target = git("rev-parse", "v1.0.1^{commit}")[0]
        head_commit = git("rev-parse", "HEAD")[0]
        if tag_target != head_commit:
            errors.append("标签 `v1.0.1` 未指向当前修复提交 HEAD。")

    if errors:
        print("❌ 关卡 17 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 17 通过！你已掌握基于历史 Tag 的生产热修复与附注标签发布。")

if __name__ == "__main__":
    main()
