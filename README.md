# 关卡 01：局部暂存与拆分提交 (`case/01-stage-and-diff`)

## 场景背景
在实际开发中，经常会在同一个文件里顺手改了两件不相关的事（例如同时写了新功能，又修了一个旧 Bug）。如果直接 `git add .` 打包成一条提交，后续代码审查和回滚会非常痛苦。

## 通关目标
1. 运行 `python3 setup.py`，在工作区 `app.py` 中注入两处独立修改（一处新增 `greet` 函数，一处修复 `safe_divide` 的除零检查）。
2. 使用 `git diff` 查看改动，再用 **`git add -p app.py`** 分块暂存：
   - 第 1 次只暂存 `greet` 函数改动并提交（提交信息以 `feat:` 开头）。
   - 第 2 次再暂存 `safe_divide` 修复改动并提交（提交信息以 `fix:` 开头）。
3. 保持工作区干净，运行 `python3 check.py` 验收。

## 提示命令
```bash
python3 setup.py
git diff
git add -p app.py    # 按 y 暂存当前块，n 跳过，s 可进一步拆分
git diff --staged    # 确认暂存区内容
git commit -m "feat: 新增用户问候函数"
git add app.py
git commit -m "fix: 修复除法函数的除零异常"
python3 check.py
```

## 重置本关
```bash
git reset --hard origin/case/01-stage-and-diff && git clean -fd
```
