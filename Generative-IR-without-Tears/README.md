# Generative Information Retrieval without Tears

原创中文教程：十章独立页面，九个交互演示，两份标准库实验程序，术语、公式和参考文献配套页。

## 编辑与构建

正文位于 `_source/01.html` 至 `_source/10.html`。目录、模板、配套页由 `_source/build.py` 生成；修改正文后重新运行：

```sh
python3 -m pip install lxml  # 构建工具需要；网页和实验均不需要
python3 _source/build.py
python3 _source/validate.py
python3 examples/toy_retrieval.py --beam 2
python3 examples/mechanism_lab.py all
```

从网站仓库根目录运行静态 HTTP 服务后访问 `/Generative-IR-without-Tears/`。数学排版复用仓库内 `/RL-without-Tears-ZH/vendor/katex/`，网站 favicon 位于 `/images/`；无外部 CDN 运行依赖。`_source` 是编辑源文件，不需要作为 Jekyll 页面发布。

## 边界

手工语料、概率、码本、梯度与指标例子不代表真实模型结果。Python 实验只用标准库，不训练 Transformer。研究机制有原始来源，见 `references.html` 及 `_source/sources.md`。

## 已执行验证（2026-12-01）

- Python 检查联合概率、精确排序与束搜索、删除后原始分数、空语料、量化及指标。
- Chrome / Playwright：14 页 × 1440、390、320 px，共 42 次页面检查；无页面横向溢出、KaTeX 错误或 JavaScript 异常。
- 播放、暂停、单步、重置、束宽切换、量化输入、NDCG 排序切换、减少动态效果及禁用 JS 时的静态替代。
- 732 个本地链接/锚点/资源引用；手机章节导航和 Blog 学习教程入口。
- 查看桌面首页、搜索树、手机页面截图；据此将手机搜索树改成可读的竖排视图。

以上是内容与工程自检，不是独立同行评审或真实读者学习效果实验。

## 深度修订

十章正文约 58,000 字符（含公式源码和英文术语，按 HTML 文本统计），原初稿约 21,000。新增内容已按主节与子节重排，沿原有问题链展开，而非追加到一个大附录。核心章涵盖概率分解与树分类、输出层与训练对齐、VQ 梯度、编码利用率与碰撞、完整搜索轨迹、精确搜索与停止条件、归一化、排序与蒸馏、数据采样和验证。

`mechanism_lab.py` 复算 BM25、向量度量反序、二维残差、贪心量化反例、beam 宽度非单调反例、约束归一化、有限差分梯度和评价指标。数字已运行核验。
