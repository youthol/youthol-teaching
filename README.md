# 关卡 10：游离 HEAD 脱险 (`case/10-detached-head`)

## 场景背景
如果你直接 `git checkout <某个历史commit的hash>`，Git 会提示：
`You are in 'detached HEAD' state.`

在游离状态下直接修改并 commit，如果贸然切回别的分支，新提交就会变成“孤儿”找不到。正确做法是立刻用 `git switch -c <新分支名>` 把当前游离提交挂到一条正式分支上。

## 通关目标
1. 执行 `git checkout HEAD~1`，进入游离 HEAD 状态（回到 `init: 初始化版本 1`）。
2. 新建文件 `rescue_note.txt`，写入任意非空内容并提交（`git add rescue_note.txt && git commit -m "docs: 在游离态下记录笔记"`）。
3. 使用 **`git switch -c fix/from-detached`** 将这次游离提交保存到新分支 `fix/from-detached`。
4. 在 `fix/from-detached` 分支上运行 `python3 check.py` 验收。

## 重置本关
```bash
git switch case/10-detached-head && git reset --hard origin/case/10-detached-head
git branch -D fix/from-detached 2>/dev/null; git clean -fd
```
