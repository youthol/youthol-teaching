#!/usr/bin/env python3
from pathlib import Path

content = '''"""青春在线基础工具模块。"""


def app_name() -> str:
    return "YouthOL"


# --- 功能区 ---
def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to YouthOL."


# --- 数学工具区 ---
def safe_divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("除数不能为 0")
    return a / b
'''
Path("app.py").write_text(content, encoding="utf-8")
print("已向 app.py 注入两处独立改动，请运行 `git diff` 查看并使用 `git add -p app.py` 分两次提交。")
