# youthol-teaching

山东理工大学青春在线程序部 **Git 实战训练营** 专用练习仓库。

本仓库将日常团队开发中最常见的 Git 场景拆分成了 **5 个阶段、17 个独立实战关卡（对应 23 个 `case/*` 分支 + `v1.0.0` 标签）**。每个场景分支都有独立精简的提交历史、关卡说明（`README.md`）以及 **本地一键自检脚本（`check.py`）**，练完即可立刻验证是否过关。

---

## 零基础快速开始（完全不懂 Git 也能跟着做）

> 想要看 **纯鼠标 VS Code 动图演示**（克隆、切分支、看 Diff 提交、解冲突、Stash、Amend），请先对照青春在线内部 Wiki：[《Git 教学》](https://wiki.youthol.com.cn/doc/git-jiao-xue-Ps1yeCy5se)。

### 第 0 步：电脑准备（只需做一次）

1. 安装 [Git](https://git-scm.com/downloads)（一路点 Next）和 [VS Code](https://code.visualstudio.com/)，并注册一个 [GitHub](https://github.com/) 账号。
2. 打开 VS Code → 顶部菜单 `终端` → `新建终端`，配置你的名字和邮箱（不配这一步后面无法提交）：
   ```bash
   git config --global user.name "你的名字或GitHub用户名"
   git config --global user.email "你的GitHub注册邮箱"
   ```

### 第 1 步：在 GitHub 网页上 Fork 本仓库

1. 点击本页面右上角的 **Fork** → 点击绿色 **Create fork**，把仓库复制到你自己名下。
2. 跳转到你自己账号的仓库后，点击绿色 **Code** 按钮，复制 **HTTPS** 链接（形如 `https://github.com/<你的用户名>/youthol-teaching.git`）。

### 第 2 步：把仓库克隆（Clone）到本地电脑

- **方式 A：VS Code 纯鼠标操作（推荐新手）**
  1. 打开空白 VS Code → 点最左侧 **源代码管理** 图标 → 点蓝色 **Clone Repository**。
  2. 粘贴第 1 步复制的链接回车 → 选一个本地保存文件夹点 **OK** → 完成后点右下角 **Open** 打开。
  3. 点击 `Changes` 右上角 **`...`** → **Fetch**，拉取全部练习分支。
- **方式 B：命令行操作**
  ```bash
  git clone https://github.com/<你的GitHub用户名>/youthol-teaching.git
  cd youthol-teaching
  git fetch --all --tags
  ```

> 提示：如果后续官方主仓库更新了题目，可以添加上游仓库同步：
> ```bash
> git remote add upstream https://github.com/youthol/youthol-teaching.git
> git fetch upstream --tags
> ```

### 2. 怎么闯关 & 怎么重置

切换到任意一个关卡分支，阅读该分支根目录下的 `README.md`，完成后运行 `python3 check.py` 自检：

```bash
# 例如：进入第 4 关（文本合并冲突）
git switch case/04-conflict-content

# 阅读本关任务说明
cat README.md

# 按要求完成操作后，运行本地自检脚本
python3 check.py
```

如果不小心把某个关卡分支改乱了，可以随时一键重置回初始状态：

```bash
git reset --hard origin/<分支名>
git clean -fd
```

---

## 任务 0：Fork + PR 入门打卡（在 `main` 分支完成）

在开始 `case/*` 闯关前，先完成最基础的开源协作流程（本仓库已开启 **GitHub Actions 自动审 PR**）：

1. 基于最新 `main` 分支新建个人分支，分支名必须为 `stu/<你的学号或GitHub名>`：
   ```bash
   git switch main
   git switch -c stu/<你的ID>
   ```
2. 在 `stu/` 目录下新建以你 ID 命名的文件夹，并添加一个自我介绍文件（例如 `stu/<你的ID>/intro.md`），具体格式参考 [stu/README.md](stu/README.md)。
3. 使用符合 **Conventional Commits** 规范的提交信息提交：
   ```bash
   git add stu/<你的ID>
   git commit -m "docs: 添加 <你的ID> 的个人介绍"
   git push -u origin stu/<你的ID>
   ```
4. 前往 GitHub 提交 **Pull Request** 到 `youthol/youthol-teaching` 的 `main` 分支。
5. 等待页面底部的 **PR 自动验收机器人** 评论：全部显示 ✅ 后，联系学长/学姐合并。

---

## 闯关地图（5 阶段 · 17 大实战场景）

### 第一阶段：基础提交流程（入门必做）

| 关卡 | 分支名 | 核心场景 | 练习重点 |
| :---: | :--- | :--- | :--- |
| 01 | `case/01-stage-and-diff` | 局部暂存与拆分提交 | `git diff`、`git add -p` 将同一文件的两处改动拆成两条独立提交 |
| 02 | `case/02-gitignore-trap` | `.gitignore` 失效排查 | 已追踪文件无法被忽略时，用 `git rm --cached` 安全解除追踪 |

### 第二阶段：分支、暂存与各类冲突（高频核心）

| 关卡 | 分支名 | 核心场景 | 练习重点 |
| :---: | :--- | :--- | :--- |
| 03 | `case/03-ff-vs-noff` | FF 与 `--no-ff` 合并 | 对比快进合并与 `git merge --no-ff` 保留分支历史节点的差异 |
| 04 | `case/04-conflict-content`<br>`case/04-conflict-content-b` | 文本内容合并冲突 | `git merge` 触发冲突、读懂冲突标记、保留双方有效改动 |
| 05 | `case/05-conflict-delete`<br>`case/05-conflict-delete-b` | 修改/删除冲突 | 处理 `CONFLICT (modify/delete)`，用 `git rm` / `git add` 决策 |
| 06 | `case/06-stash-hotfix`<br>`case/06-stash-target` | 暂存半成品切分支救火 | `git stash push -u` 暂存含未追踪文件的半成品 → 切分支修复 → `stash pop` |

### 第三阶段：撤销、回退与“急救”（保命技能）

| 关卡 | 分支名 | 核心场景 | 练习重点 |
| :---: | :--- | :--- | :--- |
| 07 | `case/07-amend-commit` | 修补最近一次提交 | `git commit --amend` 补加漏提交的文件并修正错别字，不产生多余提交 |
| 08 | `case/08-reset-vs-revert` | 本地回退 vs 安全回滚 | 用 `git revert` 安全撤销历史中间的错误提交，同时保留后续正常提交 |
| 09 | `case/09-reflog-rescue` | 误删提交/分支找回 | 模拟手滑 `git reset --hard` 丢失代码，再用 `git reflog` 救回 |
| 10 | `case/10-detached-head` | 游离 HEAD 脱险 | 在 `detached HEAD` 状态下提交后，用 `git switch -c` 安全挂回分支 |

### 第四阶段：团队协作与历史整理（进阶必备）

| 关卡 | 分支名 | 核心场景 | 练习重点 |
| :---: | :--- | :--- | :--- |
| 11 | `case/11-rebase-squash` | 交互式 Rebase 整理历史 | `git rebase -i` 将 5 条凌乱提交 `squash/fixup` 整理成 1 条规范提交 |
| 12 | `case/12-rebase-upstream`<br>`case/12-rebase-feat` | 变基同步上游主干 | `git rebase` 同步主干更新，处理变基冲突并保持线性历史 |
| 13 | `case/13-cherry-pick-release`<br>`case/13-cherry-pick-dev` | 跨分支精准摘取修复 | `git cherry-pick` 只把紧急修复提交搬到发布分支，不带入未完成功能 |
| 14 | `case/14-pull-diverge`<br>`case/14-pull-remote` | 远程分叉 / Push 被拒 | 模拟 `rejected (fetch first)`，用变基思路线性同步分叉分支 |

### 第五阶段：故障排查与版本发布（工程进阶）

| 关卡 | 分支名 | 核心场景 | 练习重点 |
| :---: | :--- | :--- | :--- |
| 15 | `case/15-bisect-bug` | 二分查找定位 Bug | `git bisect`（含 `bisect run` 自动二分）在 12 条提交中 4 步揪出 Bug 源头 |
| 16 | `case/16-blame-and-search` | 代码考古与溯源 | `git blame` 与 `git log -S` 精准查出某行代码的作者及被删除函数的历史 |
| 17 | `case/17-tag-release` | Tag 版本管理与热修复 | 基于历史标签 `v1.0.0` 切出 `hotfix/v1.0.1` 修复并打附注标签 `git tag -a` |

---

## 常用命令速查

```bash
git status -sb                 # 简洁查看工作区状态
git log --oneline --graph --all # 图形化查看所有分支提交历史
git branch -a                  # 查看本地与远程所有分支
git switch <branch>            # 切换分支
git switch -c <new-branch>     # 创建并切换新分支
git tag -n                     # 查看标签及附注说明
```

> 配套文档：青春在线内部 Wiki《Git 教学》与《Git 学习与团队协作进阶》（`https://wiki.youthol.com.cn`）。
