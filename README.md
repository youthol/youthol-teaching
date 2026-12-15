# 关卡 17：Tag 版本管理与基于旧 Tag 热修复 (`case/17-tag-release`)

## 场景背景
当前主干已经推进到 `v2.0.0-dev` 大版本重构（尚不能上线），但线上正在运行的 `v1.0.0` 版本（由标签 `v1.0.0` 标记）发现了一个展示 Bug：`app.py` 里的 `BANNER` 错写成了 `"YouthOL v1.0 beta"`。

我们需要基于历史标签 **`v1.0.0`** 切出热修复分支进行修复，并打上新的附注标签 **`v1.0.1`**。

## 通关目标
1. 查看标签列表：`git tag -n`，确认 `v1.0.0` 存在。
2. 基于标签 `v1.0.0` 创建并切换热修复分支：**`git switch -c hotfix/v1.0.1 v1.0.0`**。
3. 修改 `app.py` 中的 `BANNER` 为 `"YouthOL v1.0.1"`，并将 `version.txt` 改为 `1.0.1`。
4. 提交修复（例如 `fix: 修正 v1.0.1 版本横幅文案`）。
5. 为这次修复打一个 **附注标签（Annotated Tag）**：
   ```bash
   git tag -a v1.0.1 -m "Release v1.0.1 hotfix"
   ```
6. 在 `hotfix/v1.0.1` 分支上运行 `python3 check.py` 验收。

## 重置本关
```bash
git switch case/17-tag-release && git reset --hard origin/case/17-tag-release
git branch -D hotfix/v1.0.1 2>/dev/null; git tag -d v1.0.1 2>/dev/null; git clean -fd
```
