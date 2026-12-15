# 关卡 08：本地回退 vs 安全回滚 (`case/08-reset-vs-revert`)

## 场景背景
查看 `git log --oneline`，你会发现有 3 条提交：
1. `init: 初始化计算器模块`（`add(a, b)` 正常）
2. `feat: 错误修改了加法逻辑`（把 `a + b` 改坏成了 `a - b`！）
3. `docs: 补充使用说明文档`（新增了 `USAGE.md`，这份文档**必须保留**）

因为这些提交已经推送到了共享分支，**不能**用 `git reset --hard` 粗暴抹除历史，也不能丢掉第 3 条提交里的 `USAGE.md`。

## 通关目标
1. 用 `git log --oneline` 找到「错误修改了加法逻辑」的 commit hash。
2. 执行 **`git revert <错误提交的hash>`**，生成一条新的反向回滚提交。
3. 确认 `calc.py` 恢复正常且 `USAGE.md` 依然存在，运行 `python3 check.py` 验收。

## 重置本关
```bash
git revert --abort 2>/dev/null; git reset --hard origin/case/08-reset-vs-revert && git clean -fd
```
