#!/usr/bin/env python3
import subprocess
import sys

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

def main():
    errors = []
    if git("status", "--porcelain"):
        errors.append("工作区不干净，请确保所有改动已提交。")

    commits = git("rev-list", "--reverse", "HEAD").splitlines()
    if len(commits) < 3:
        errors.append(f"需要至少新增 2 条独立提交（当前总提交数：{len(commits)}）。")
    else:
        c1, c2 = commits[-2], commits[-1]
        d1 = git("show", c1, "--", "app.py")
        d2 = git("show", c2, "--", "app.py")
        has_greet_1 = "+def greet(" in d1
        has_div_1 = "+    if b == 0:" in d1
        has_greet_2 = "+def greet(" in d2
        has_div_2 = "+    if b == 0:" in d2
        if not ((has_greet_1 and not has_div_1 and has_div_2 and not has_greet_2) or
                (has_div_1 and not has_greet_1 and has_greet_2 and not has_div_2)):
            errors.append("两处改动（greet 函数与 safe_divide 除零检查）未拆分到两条独立提交中。")

        m1 = git("log", "-1", "--pretty=%s", c1)
        m2 = git("log", "-1", "--pretty=%s", c2)
        if not (m1.startswith(("feat:", "fix:")) and m2.startswith(("feat:", "fix:"))):
            errors.append(f"两条提交信息请分别使用 feat: 和 fix: 前缀（当前：'{m1}' / '{m2}'）。")

    try:
        import app
        assert app.greet("YouthOL") == "Hello, YouthOL! Welcome to YouthOL."
        assert app.safe_divide(10, 2) == 5
        try:
            app.safe_divide(1, 0)
            errors.append("safe_divide(1, 0) 未抛出 ValueError。")
        except ValueError:
            pass
    except Exception as e:
        errors.append(f"app.py 功能校验失败：{e}")

    if errors:
        print("❌ 关卡 01 未通过：")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ 关卡 01 通过！你已掌握 git diff 与 git add -p 局部暂存。")

if __name__ == "__main__":
    main()
