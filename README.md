# 关卡 13：跨分支精准摘取修复 (`case/13-cherry-pick-release`)

## 场景背景
`case/13-cherry-pick-dev` 开发分支上目前有 3 条新提交：
- 2 条未完成的实验性功能（`exp_a.py`、`exp_b.py`），**绝对不能**带到线上；
- 夹在中间的 1 条紧急 Bug 修复（`fix: 修复线上服务端口配置错误`），将 `server.py` 的 `PORT` 从 `-1` 修复为 `8080`。

## 通关目标
1. 查看开发分支的提交记录：`git log --oneline origin/case/13-cherry-pick-dev`。
2. 在当前 `case/13-cherry-pick-release` 分支上，使用 **`git cherry-pick <修复提交的hash>`**，只摘取那 1 条 Bug 修复提交。
3. 确认 `server.py` 的 `PORT == 8080`，且未带入 `exp_a.py` / `exp_b.py`。
4. 运行 `python3 check.py` 验收。

## 重置本关
```bash
git cherry-pick --abort 2>/dev/null; git reset --hard origin/case/13-cherry-pick-release && git clean -fd
```
