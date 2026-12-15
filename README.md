# 关卡 09：误删提交急救 (`case/09-reflog-rescue`)

## 场景背景
几乎每个开发者都经历过“手滑惨案”：执行了 `git reset --hard HEAD~2` 或 `git branch -D` 把还没推到远程的核心代码删得干干净净。

别慌！只要提交曾经进过本地 Git 仓库，**`git reflog`** 就会忠实记录最近 30 天内 HEAD 的每一次移动，随时可以把代码救回来。

## 通关目标
1. 先故意制造一次“灾难”：执行 `git reset --hard HEAD~2`（你会看到 `core.py` 直接消失了！）。
2. 运行 **`git reflog`**，找到提交说明为 `feat: 完成核心算法 v2` 对应的 commit hash。
3. 使用 **`git reset --hard <救回的hash>`** 把分支恢复到 v2 版本。
4. 运行 `python3 check.py` 验收。

## 重置本关
```bash
git reset --hard origin/case/09-reflog-rescue && git clean -fd
```
