# Dou3 机械臂控制手册

中文 Sphinx 学习手册，面向首次使用 Dou3 Python SDK 的读者。章节位于 `docs/`，示例位于 `examples/`。可从[在线手册](https://tiansongyu.github.io/arm-control/)阅读。

## 构建

在本目录使用 Python 3.10 或更高版本。本仓库将生成的网页一起提交，GitHub Pages 从 `master` 根目录发布；原首页继续使用 Jekyll。

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-docs.txt
.venv/bin/python -m sphinx -E -a -W --keep-going -n -b html -d docs/_build/doctrees docs ../../arm-control
.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory ../..
```

打开 `http://127.0.0.1:8000/arm-control/`。修改章节后重新构建，检查侧栏、中文搜索和示例输出，再将手册源码与 `arm-control/` 网页一并提交。

## 示例

`python3 examples/check_pose.py` 只处理教学数据，预期依次输出 `False` 和 `True`。`examples/read_arm.py` 需要安装 Dou3 SDK 的环境及可访问的 Driver，只申请只读会话。接口版本与实现位置见手册的“版本与源码索引”。
