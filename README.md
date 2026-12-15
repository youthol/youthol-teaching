# 关卡 04：文本内容合并冲突 (`case/04-conflict-content`)

## 场景背景
你和队友同时修改了值班与例会文档 `roster.md` 的同一段内容：
- 当前分支 `case/04-conflict-content` 补充了 **后端组：张伟** 以及例会时间 **周三 19:00**。
- 队友分支 `case/04-conflict-content-b` 补充了 **前端组：李娜** 以及例会地点 **鸿远楼 302**。

## 通关目标
1. 在当前分支执行 `git merge origin/case/04-conflict-content-b`，触发真实合并冲突。
2. 打开 `roster.md`，读懂 `<<<<<<<`、`=======`、`>>>>>>>` 冲突标记。
3. **保留双方所有有效信息**（同时包含 `后端组：张伟`、`前端组：李娜`、`周三 19:00`、`鸿远楼 302`），并删除所有冲突标记。
4. 执行 `git add roster.md` 并 `git commit` 完成合并提交。
5. 运行 `python3 check.py` 验收。

## 提示命令
```bash
git merge origin/case/04-conflict-content-b
# 手动编辑 roster.md 解决冲突
git add roster.md
git commit -m "merge: 合并前端组与后端组例会信息"
python3 check.py
```

## 重置本关
```bash
git merge --abort 2>/dev/null; git reset --hard origin/case/04-conflict-content && git clean -fd
```
