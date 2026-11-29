# 从三相交流到 FOC

中文 Sphinx 学习站，使用继承 `sphinx_rtd_theme` 的 MABEL 手册主题。从三相电流、逆变桥和 PWM 讲到 FOC 电流环，再以行星减速执行器说明速度环与位置环。站内包含旋转坐标交互图、可复算的 R-L 波形模型、三环响应实验和练习。

[在线阅读](https://tiansongyu.github.io/learning-foc/)

- [FOC 怎样控制转矩](docs/04-foc.rst)
- [电流环、速度环与位置环](docs/04-servo-loops.rst)

## 构建

需要 Python 3.10 或更高版本。在本目录运行：

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-docs.txt
.venv/bin/python -m sphinx -W --keep-going -n -b html docs docs/_build/html
```

`requirements-docs.txt` 固定 Sphinx 8.1.3、父主题 3.1.0 和中文分词器 jieba 0.42.1。正文用 reStructuredText 编写，子主题在 `docs/_themes/`，图表随源码提供。普通构建不需要绘图库。页面可离线阅读。

## 本地阅读

```bash
.venv/bin/python -m http.server 8767 --bind 127.0.0.1 --directory docs/_build/html
```

打开 <http://127.0.0.1:8767/>。搜索通过 HTTP 访问验证；直接打开 `docs/_build/html/index.html` 可以阅读正文，但浏览器对 `file://` 的搜索资源加载可能有限制。若端口被占用，另选可用端口。

## 修改图表与核验模型

可选绘图依赖在 `requirements-figures.txt`：

```bash
.venv/bin/python -m pip install -r requirements-figures.txt
.venv/bin/python scripts/generate_figures.py
.venv/bin/python scripts/check_models.py
.venv/bin/python -m sphinx -W --keep-going -n -b html docs docs/_build/html
```

绘图需要可用的中文字体，脚本优先使用 Noto Sans CJK；公式检查本身仅用 Python 标准库。源代码位于 `scripts/`，图表位于 `docs/_static/`，交互图的 HTML 位于 `docs/_includes/`。交互图不自动播放，可用方向键操作原生滑块。

## 内容边界

所有数值都是教学假设。R-L 模型用于观察 PWM 电压与电流波形。坐标图展示平衡三相电流与旋转坐标的换算。三环实验模拟刚性减速器、q 轴电流环及机械负载，省略齿隙、弹性和 PWM 开关纹波。

## 发布到 GitHub Pages

源码位于 `_handbooks/learning-foc/`，生成的网页位于仓库根目录的 `learning-foc/`。从本目录运行以下命令，将构建结果写到发布目录。

```bash
.venv/bin/python -m sphinx -E -a -W --keep-going -n -b html -d docs/_build/doctrees docs ../../learning-foc
```

更新内容后，把源码与重新生成的网页一起提交到 `master`。GitHub Pages 用 Jekyll 处理首页，并按仓库根目录的 `_config.yml` 复制 Sphinx 的静态资源。

## 验证记录（2026-11-18）

- 严格构建通过：`sphinx -W --keep-going -n -b html`，无警告。
- 检查了 10 个生成 HTML 页面的 696 处内部链接、资源路径和锚点。
- Chrome 实测 8 个内容页面、6 个窄屏页面、移动目录，以及滑块方向键、数值更新、零电流状态和恢复初始值。
- 中文搜索已实际查询“电角度”“逆变桥”“旋转磁场”，英文查询 `FOC`；均返回相关页面。
- 数值核验覆盖 1,444 组理想角度/电流组合。R-L 模型在 1、0.5、0.25 μs 步长下的电流有效值分别约为 4.17592、4.23444、4.22791 A；后两者差异约 0.154%。这是教学模型的数值结果。
- 外部链接检查中，8 个网址通过，4 个 Microchip 主站网址返回 HTTP 403，3 个 Developer Help 网址超时。相关资料已通过联网检索核对，但未声称全部外部网址通过了本地 HTTP 检查。原始检查输出位于本地 `docs/_build/linkcheck/output.txt`。

桌面、手机和图表检查截图保存在本地 `docs/_build/qa/`，不纳入分发包。

## 三环章节验证

- Sphinx 严格构建通过。Chrome 验证了三环滑块、键盘操作、恢复初始值、中文搜索命中和手机目录开关。
- 数值检查覆盖滑块的全部 779 种组合。默认 30°、反向负载 1.2 N·m 时，仿真在 3 s 处得到 30.00°、0.00 rpm 和 1.67 A 的保持电流。
