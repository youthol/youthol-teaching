# 关卡 15：二分查找定位 Bug (`case/15-bisect-bug`)

## 场景背景
运行 `python3 test_score.py`，你会发现测试挂了！但这个分支上最近连续合入了 12 条提交，最早的 `init` 提交是正常的，不知道是中间哪一条悄悄把积分算法改坏了。

与其肉眼一条条翻，不如用 **`git bisect`** 二分查找——12 条提交最多只需 4 步就能精准锁定罪魁祸首（甚至可以用 `git bisect run` 全自动跑完！）。

## 通关目标
1. 找到最早正常提交（`init: 初始化积分计算模块`）的 hash。
2. 使用 `git bisect` 定位第一个导致 `python3 test_score.py` 失败的 commit：
   ```bash
   git bisect start HEAD <最早正常提交的hash>
   git bisect run python3 test_score.py
   ```
3. 记下定位到的错误提交的 **前 7 位短 hash**，然后务必执行 **`git bisect reset`** 退出二分模式！
4. 将这 7 位短 hash 写入 `answer.txt`（只需写这一行），运行 `python3 check.py` 验收。

## 重置本关
```bash
git bisect reset 2>/dev/null; git reset --hard origin/case/15-bisect-bug && git clean -fd
```
