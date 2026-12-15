# 关卡 11：交互式 Rebase 整理凌乱提交 (`case/11-rebase-squash`)

## 场景背景
运行 `git log --oneline`，你会看到这个功能分支上有 5 条非常凌乱的提交：
`wip`、`写一半先提交`、`修个错别字`、`忘了加换行`、`终于能跑了`。

在发起 PR 之前，优秀的工程习惯是用 **`git rebase -i`** 把它们合并（`squash` / `fixup`）成 **1 条干净、符合 Conventional Commits 规范的提交**。

## 通关目标
1. 执行 `git rebase -i HEAD~5`。
2. 在弹出的编辑器里，保留第 1 条为 `pick`（或 `reword`），将后面 4 条改为 `squash`（简写 `s`）或 `fixup`（简写 `f`）。
3. 将最终合并后的提交说明写成规范格式，例如：`feat: 实现待办清单核心功能`。
4. 确保总提交数变为 **2 条**（`init` + 你整理后的 1 条规范提交），运行 `python3 check.py` 验收。

## 重置本关
```bash
git rebase --abort 2>/dev/null; git reset --hard origin/case/11-rebase-squash && git clean -fd
```
