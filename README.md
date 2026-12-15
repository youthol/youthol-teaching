# 关卡 03：Fast-Forward 与 `--no-ff` 合并 (`case/03-ff-vs-noff`)

## 场景背景
当主分支在切出特性分支后没有新提交时，直接 `git merge` 会触发 **Fast-Forward（快进合并）**，分支指针直接前移，历史图变成一条直线，看不出曾经开过功能分支。

在团队协作中，如果想在 `git log --graph` 里清晰保留“某个功能是由独立分支开发再合入”的记录，通常会使用 `git merge --no-ff`。

## 通关目标
1. 从当前 `case/03-ff-vs-noff` 分支切出一个新分支 `feat/banner`。
2. 在 `feat/banner` 上修改 `index.html`，在 `<body>` 内加入一行 `<h2>欢迎加入青春在线</h2>`，并提交。
3. 切回 `case/03-ff-vs-noff`，使用 **`git merge --no-ff feat/banner`** 合并（保留真实的双父节点 Merge Commit）。
4. 运行 `git log --oneline --graph` 观察分叉再合拢的图形，然后运行 `python3 check.py` 验收。

## 提示命令
```bash
git switch -c feat/banner
# 编辑 index.html 添加 <h2>欢迎加入青春在线</h2>
git add index.html && git commit -m "feat: 添加首页横幅"
git switch case/03-ff-vs-noff
git merge --no-ff feat/banner -m "Merge branch 'feat/banner'"
git log --oneline --graph
python3 check.py
```

## 重置本关
```bash
git reset --hard origin/case/03-ff-vs-noff && git branch -D feat/banner 2>/dev/null; git clean -fd
```
