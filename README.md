# 关卡 16：代码考古与溯源 (`case/16-blame-and-search`)

## 场景背景
接手老项目时，经常会遇到两个经典灵魂拷问：
1. `legacy_service.py` 里那行莫名其妙的 `MAGIC_RETRY = 42` 是**谁**写的？
2. 听说以前代码里有个叫 `legacy_auth` 的函数，不知道在**哪次提交**里被删掉了？

## 通关目标
1. 使用 **`git blame legacy_service.py`** 查出添加 `MAGIC_RETRY = 42` 这行代码的作者名（`author`）。
2. 使用 **`git log -S "legacy_auth" --oneline`** 查出**删除** `legacy_auth` 函数的那次提交（取前 7 位短 hash）。
3. 在当前目录新建 `answer.json`，填入你的答案：
   ```json
   {
     "author": "填入作者名",
     "deleted_commit": "填入7位短hash"
   }
   ```
4. 运行 `python3 check.py` 验收。

## 重置本关
```bash
git reset --hard origin/case/16-blame-and-search && git clean -fd
```
