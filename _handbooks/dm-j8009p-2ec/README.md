# 达妙 DM-J8009P-2EC V1.1 参数手册

中文 Sphinx 学习站。解释产品页的规格、特征值、尺寸图、四种控制模式、通信和保护，并附复算与自测。资料以达妙同型号 V1.1 产品页与使用说明书为准。

- [在线阅读](https://tiansongyu.github.io/dm-j8009p-2ec/)
- [正文入口](docs/index.md)
- [来源与版本](docs/sources.md)

## 构建

在本目录使用 Python 3.10 或更高版本。首次安装 Python 依赖及下载渲染器需要联网。

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-docs.txt
.venv/bin/python scripts/vendor_assets.py
.venv/bin/python -m sphinx -E -a -W --keep-going -n -D nb_execution_mode=force -b html docs docs/_build/html
.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory docs/_build/html
```

打开 http://127.0.0.1:8000/ 。Windows 使用 `.venv\Scripts\python`。Notebook 在构建时执行。Mermaid 与 MathJax 的固定版本由构建脚本下载，许可证随发布资源保留，读者浏览时无需访问 CDN。

## GitHub Pages

个人站仓库中，源码放在 `_handbooks/dm-j8009p-2ec/`，成品放在 `dm-j8009p-2ec/`。更新时从源码目录构建，再提交源码和发布目录。

```bash
.venv/bin/python -m sphinx -E -a -W --keep-going -n -D nb_execution_mode=force -b html -d docs/_build/doctrees docs ../../dm-j8009p-2ec
```

公开的说明书和厂商图纸通过链接查看。文档内计算用来解释规格及单位，例题未连接或操作电机。
