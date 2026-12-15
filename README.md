# 关卡 12：变基同步上游主干 (`case/12-rebase-feat`)

## 场景背景
你从老版本主干切出了特性分支 `case/12-rebase-feat` 进行开发。开发期间，上游主干 `case/12-rebase-upstream` 又合入了 2 条新提交，并且同时修改了 `config.py`。

为了让 PR 保持清爽的线性历史（不产生多余的 `Merge branch 'main' into feat`），团队要求用 **`git rebase`** 将特性分支变基到最新主干之上。

## 通关目标
1. 切换到 `case/12-rebase-feat` 分支。
2. 执行 `git rebase origin/case/12-rebase-upstream`。
3. 遇到 `config.py` 冲突时，同时保留上游的 `APP_VERSION = "2.1.0"` 和特性分支的 `ENABLE_PROFILE = True`，删除冲突标记。
4. 执行 `git add config.py && git rebase --continue` 完成变基。
5. 运行 `python3 check.py` 验收。

## 重置本关
```bash
git rebase --abort 2>/dev/null; git switch case/12-rebase-feat && git reset --hard origin/case/12-rebase-feat && git clean -fd
```
