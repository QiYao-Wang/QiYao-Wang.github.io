# 中文版说明

原版：https://niutrans.github.io/RL-without-Tears/
源码：https://github.com/NiuTrans/RL-without-Tears
上游提交：8a21b5e8004647fb8ef8775bd39d8584d9fec3ab

原作者：Chenglong Wang、Hang Zhou、Tongran Liu、Jingbo Zhu、Tong Xiao。
原项目采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。本译作沿用此许可，由 Qiyao Wang 使用 AI 辅助整理，非官方版本，不表示原作者认可。

## 翻译范围

完整翻译上述提交的在线 HTML 网站：八章正文、系统与数据集附录、首页、公式速查、术语表。保留段落、小节、例子、公式、图表、图注和参考文献。不是压缩选译。正文拆为 chapter-01.html 至 chapter-08.html，附录与参考文献另页；reader.html 为目录，并兼容旧锚点链接。

“完整”指原版在线网站内容，而非论文 PDF 全文。在线版自身是论文的引导阅读版本；英文 PDF、图内英文标签、论文题名、作者名、模型和数据集名称保留原文。主要术语保留对应英语。原始英文页面保留为 *-en.html。

## 校验与维护

_translation/ 保存分段原文、中文映射、构建和校验脚本。运行 `python3 _translation/build.py` 重建页面，运行 `python3 _translation/validate.py` 核对公式、结构、链接。需要 Python 与 lxml。
translation-coverage.json 记录 1,388 个文本单元及各节的图表数量（包含保留原文的专名、数学符号和参考文献）。行间公式与原文逐项核对，仅忽略排版空白差异。KaTeX 0.16.11 与字体在 vendor/katex 本地提供，许可随附。

2026-11-30：替换最初的缩写选译版，补齐全部在线正文并拆分独立章节。
