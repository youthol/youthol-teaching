# 关卡 07：修补最近一次提交 (`case/07-amend-commit`)

## 场景背景
刚刚执行完 `git commit`，结果发现两个低级失误：
1. Commit Message 把 `模块` 写成了错别字：`feat: 添加登录模快`；
2. 漏提交了一个配套文件 `login_helper.py`。

此时提交还没推给队友，完全没必要再补一条难看的 `fix: 补漏文件+改错字`，直接用 `git commit --amend` 合并修补即可。

## 通关目标
1. 新建 `login_helper.py`，内容写入 `def verify_token(t): return bool(t)`。
2. `git add login_helper.py`。
3. 使用 **`git commit --amend -m "feat: 添加登录模块"`** 修补最近一次提交（总提交数仍保持 2 条）。
4. 运行 `python3 check.py` 验收。

## 重置本关
```bash
git reset --hard origin/case/07-amend-commit && git clean -fd
```
