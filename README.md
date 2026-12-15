# 关卡 06：暂存半成品切分支救火 (`case/06-stash-hotfix`)

## 场景背景
你正在 `case/06-stash-hotfix` 分支上开发一个半成品新功能（同时改了 `homepage.html` 还新建了未追踪文件 `feature_draft.py`）。突然线上分支 `case/06-stash-target` 发现一个紧急错别字：`青春再线` 写错了，必须立刻切过去修！

## 通关目标
1. 运行 `python3 setup.py` 生成半成品修改与未追踪文件 `feature_draft.py`。
2. 使用 **`git stash push -u -m "wip: 新功能草稿"`**（注意 `-u` 参数，连同未追踪文件一起暂存）。
3. 切换到 `case/06-stash-target` 分支，将 `homepage.html` 中的 `青春再线` 改为 `青春在线` 并提交。
4. 切回 `case/06-stash-hotfix` 分支，运行 **`git stash pop`** 恢复刚才的半成品现场。
5. 运行 `python3 check.py` 验收。

## 提示命令
```bash
python3 setup.py
git stash push -u -m "wip: 新功能草稿"
git switch case/06-stash-target
# 将 homepage.html 中的 青春再线 改为 青春在线
git add homepage.html && git commit -m "fix: 修正首页名称错别字"
git switch case/06-stash-hotfix
git stash pop
python3 check.py
```

## 重置本关
```bash
git stash clear
git switch case/06-stash-target && git reset --hard origin/case/06-stash-target
git switch case/06-stash-hotfix && git reset --hard origin/case/06-stash-hotfix && git clean -fd
```
