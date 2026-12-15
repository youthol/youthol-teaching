# 关卡 02：`.gitignore` 失效排查 (`case/02-gitignore-trap`)

## 场景背景
很多新人都会踩这个坑：不小心把 `.env`、本地配置 `secrets.local.json` 或缓存文件提交进了 Git，后来虽然把它们写进了 `.gitignore`，却发现 Git 依然持续追踪它们的改动！

原因是：`.gitignore` **只对尚未被 Git 追踪的文件生效**。

## 通关目标
1. 检查当前被 Git 追踪的敏感/缓存文件（`.env`、`secrets.local.json`、`__pycache__/cache.tmp`）。
2. 使用 `git rm --cached` 将它们从 Git 暂存区移除追踪（注意：**不要把本地 `.env` 文件从磁盘删掉**）。
3. 确认 `.gitignore` 规则已覆盖这些文件，并提交一次新 commit。
4. 运行 `python3 check.py` 验收。

## 提示命令
```bash
git ls-files
git rm --cached .env secrets.local.json __pycache__/cache.tmp
git status
git commit -m "chore: 移除误追踪的本地配置与缓存文件"
python3 check.py
```

## 重置本关
```bash
git reset --hard origin/case/02-gitignore-trap && git clean -fd
```
