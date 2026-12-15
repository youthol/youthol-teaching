# 关卡 05：修改/删除冲突 (`case/05-conflict-delete`)

## 场景背景
除了文本行冲突，团队协作里另一类高频冲突是 **`CONFLICT (modify/delete)`**：
- 你在当前分支 `case/05-conflict-delete` 修复了旧接口 `legacy_api.py` 的一个小问题；
- 队友在 `case/05-conflict-delete-b` 完成了架构迁移，直接删除了 `legacy_api.py`，统一改用 `new_api.py`。

## 通关目标
1. 执行 `git merge origin/case/05-conflict-delete-b`，观察 `deleted by them / modified by us` 提示。
2. 团队已确认全面迁移到 `new_api.py`，因此需要 **接受删除决策**：使用 `git rm legacy_api.py` 确认删除该文件。
3. 完成合并提交（`git commit`），运行 `python3 check.py` 验收。

## 提示命令
```bash
git merge origin/case/05-conflict-delete-b
git status
git rm legacy_api.py
git commit -m "merge: 接受删除旧版 legacy_api.py 的迁移方案"
python3 check.py
```

## 重置本关
```bash
git merge --abort 2>/dev/null; git reset --hard origin/case/05-conflict-delete && git clean -fd
```
