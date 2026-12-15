#!/usr/bin/env python3
from pathlib import Path

Path("homepage.html").write_text(
    "<h1>欢迎来到山东理工大学青春再线</h1>\n<section>WIP: 新功能开发到一半...</section>\n",
    encoding="utf-8",
)
Path("feature_draft.py").write_text("# 半成品新功能草稿\nSTATUS = 'WIP'\n", encoding="utf-8")
print("已生成半成品改动（含未追踪文件 feature_draft.py），请用 `git stash push -u` 暂存后切分支修 Bug！")
