# 关卡 14：远程分支分叉 / Push 被拒 (`case/14-pull-diverge`)

## 场景背景
新手最常遇到的推送报错之一是：
`! [rejected] ... (fetch first) / Updates were rejected because the remote contains work that you do not have locally.`

这通常是因为你在本地提交了代码（`case/14-pull-diverge`），同时队友也在远程同一分支推了新提交（这里用 `origin/case/14-pull-remote` 模拟）。此时**切忌直接 `git push --force`**（会把队友代码覆盖掉！）。

## 通关目标
1. 查看两个分支的分叉情况：`git log --oneline --graph HEAD origin/case/14-pull-remote`。
2. 使用变基方式线性同步远程新提交（等同于 `git pull --rebase` 的底层操作）：
   ```bash
   git rebase origin/case/14-pull-remote
   ```
3. 确认本地笔记 `local_note.md` 与队友笔记 `teammate_note.md` 同时存在，且提交历史呈一条直线（无多余 Merge Commit）。
4. 运行 `python3 check.py` 验收。

## 重置本关
```bash
git rebase --abort 2>/dev/null; git reset --hard origin/case/14-pull-diverge && git clean -fd
```
