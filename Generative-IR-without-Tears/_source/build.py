from pathlib import Path
from html import escape
from lxml import html
import re

ROOT = Path(__file__).resolve().parents[1]
chapters = [
('检索，为什么可以变成生成？','固定任务、输出对象与系统边界；把 Generative IR 与 RAG 分开。'),
('先理解一个强检索基线','从倒排索引、双塔和负例出发，理解生成接口改变了什么。'),
('把一篇文档写成一串 token','完整复算文档概率，理解 teacher forcing 与参数化索引。'),
('怎样设计一个好地址','原子、文本与语义 ID；逐步计算残差量化，并处理碰撞。'),
('在合法路径中寻找高分结果','前缀树、束搜索、剪枝反例，以及容易忽视的归一化约定。'),
('预测 token，为什么能学到相关性？','梯度、多正例、文档排序与前缀监督，连接训练和搜索。'),
('把代表性论文放回系统','沿共同设计轴阅读 GENRE、DSI、NCI、SEAL 与 RIPOR。'),
('从生成式检索走向推荐','TIGER、内容与行为、序列边界、冷启动和混合检索。'),
('怎样知道它真的有效','复算评价指标；控制数据协议，分析更新成本与错误来源。'),
('亲手运行，然后提出研究问题','用纯 Python 验证机制，设计消融，再走向真实模型实验。')]
refs = [
('hnsw','Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs','https://arxiv.org/abs/1603.09320','Malkov、Yashunin · 2016 / 2018','多层近邻图访问结构。第 2 章只使用结构性说明，不引用无条件复杂度或性能结论。'),
('vqvae','Neural Discrete Representation Learning','https://arxiv.org/abs/1711.00937','van den Oord、Vinyals、Kavukcuoglu · 2017','§3 的量化、直通梯度与码本 / commitment 分工。第 4 章给出独立教学推导。'),
('selection','Recommendations as Treatments: Debiasing Learning and Evaluation','https://proceedings.mlr.press/v48/schnabel16.html','Schnabel et al. · ICML 2016','推荐日志的选择偏差与基于倾向的校正。第 8 章介绍问题与成立条件，不宣称已得到因果用户收益。'),
('bm25-implementation','BM25Similarity — Lucene 9.12.3 documentation','https://lucene.apache.org/core/9_12_3/core/org/apache/lucene/search/similarities/BM25Similarity.html','Apache Lucene · 固定版本 9.12.3','第 2 章正 IDF 形式的实现参考；手算例子明确采用自己的完整评分约定。'),
('irbook','Introduction to Information Retrieval','https://nlp.stanford.edu/IR-book/','Manning、Raghavan、Schütze · 2008','检索基础、索引、概率检索与评价；第 2、9 章的基础参考。'),
('dpr','Dense Passage Retrieval for Open-Domain Question Answering','https://arxiv.org/abs/2004.04906','Karpukhin et al. · 2020','双编码器稠密段落检索；用于理解基线，不代表所有稠密方法。'),
('rag','Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks','https://arxiv.org/abs/2005.11401','Lewis et al. · 2020','检索增强的文本生成；用于澄清回答生成与标识生成的任务边界。'),
('genre','Autoregressive Entity Retrieval','https://arxiv.org/abs/2010.00904','De Cao et al. · 2020 / ICLR 2021','实体名称生成与受约束解码。对应第 5、7 章；任务对象是实体。'),
('dsi','Transformer Memory as a Differentiable Search Index','https://arxiv.org/abs/2202.06991','Tay et al. · 2022','文档标识、内容索引与查询检索的联合学习；对应第 3、7 章。'),
('seal','Autoregressive Search Engines: Generating Substrings as Document Identifiers','https://arxiv.org/abs/2204.10628','Bevilacqua et al. · 2022','文档内子串作为标识及其检索映射；对应第 7 章。'),
('nci','A Neural Corpus Indexer for Document Retrieval','https://arxiv.org/abs/2206.02743','Wang et al. · 2022','语义 ID、前缀感知解码、查询增强与一致性；对应第 6、7 章。'),
('dsipp','DSI++: Updating Transformer Memory with New Documents','https://arxiv.org/abs/2212.09744','Mehta et al. · 2022 / 2023','持续加入文档时的参数化索引更新与遗忘；对应第 9 章。'),
('tiger','Recommender Systems with Generative Retrieval','https://arxiv.org/abs/2305.05065','Rajput et al. · 2023','§3.1 语义 ID、残差量化与碰撞；§3.2 序列推荐。对应第 4、8 章。'),
('ripor','Scalable and Effective Generative Information Retrieval','https://arxiv.org/abs/2311.09134','Zeng et al. · 2023 / 2024','相关性驱动的 ID 与前缀排序优化；对应第 4–7 章。正文的通用排序损失不是该论文完整损失的复刻。'),
('liger','Unifying Generative and Dense Retrieval for Sequential Recommendation','https://arxiv.org/abs/2411.18814','Yang et al. · 2024 预印本','生成式与稠密序列检索的受控比较及混合方式；对应第 8 章。不据此宣称一种方法普遍胜出。')]

fallbacks={
'pipeline':'查询 → 生成 B0 → 目录取回 ANN 正文 → 可选的回答生成。生成标识和生成答案是不同环节。',
'teacher':'目标 B0：先预测 B，概率 0.35；给定正确 B 后预测 0，概率 0.95。损失 −ln(0.35) − ln(0.95) = 1.101115。',
'quantization':'输入 2.7：第一层选码字 2，残差 0.7；第二层选码字 0.5，残差 0.2；重建 2.5，索引 (1,2)，平方误差 0.04。',
'beam':'束宽 1：先保留 A，再得到 A0 (0.30)。束宽 2：先保留 A、B，再得到 B0 (0.3325)、A0 (0.30)。',
'gradient':'根概率 (0.60,0.35,0.05)，目标 B；logits 梯度为 (0.60,−0.65,0.05)。下降一步会提高 B 分支概率；它同时影响 B0 和 B1。',
'map':'输出对象：GENRE / SEAL；地址与学习：DSI / NCI；相关性与前缀：RIPOR。这些是关联的设计轴。',
'recommendation':'截止时刻之前的物品历史 → 保留边界的代码序列 → 预测下一物品代码 → 映射回候选。不能读入未来目标。',
'metrics':'排序 A0、C1、B0；相关等级 A0=2、B0=3：Recall@3=1，RR@3=1，DCG=6.5，IDCG=8.8928，NDCG@3=0.7309。',
'updates':'删除 B0 → 更新合法目录 → 保留原始路径概率重新搜索。剩余质量 0.6675；A0/A1 最高，B1 仍为 0.0175。'}

def nav(current):
    items = [('index.html','课程首页')]+[(f'chapter-{i:02}.html',f'{i:02}　{t}') for i,(t,_) in enumerate(chapters,1)]+[('glossary.html','术语与概念关系'),('cheatsheet.html','公式与诊断速查'),('references.html','参考文献')]
    return ''.join(f'<a href="{file}"'+(' aria-current="page"' if file==current else '')+f'>{escape(title)}</a>' for file,title in items)

def page(file,title,body,chapter=0):
    headings = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>',body)
    toc = '<details class="toc"><summary>本页目录</summary><ol>'+''.join(f'<li><a href="#{id}">{name}</a></li>' for id,name in headings)+'</ol></details>' if headings else ''
    body=re.sub(r'<div data-demo="([^"]+)"></div>',lambda m:f'<div data-demo="{m[1]}"><div class="demo-fallback"><strong>静态演示</strong><p>{fallbacks[m[1]]}</p><small>启用 JavaScript 后可播放、暂停与单步操作。</small></div></div>',body)
    body=re.sub(r'(<table>.*?</table>)',r'<div class="table-scroll">\1</div>',body,flags=re.S)
    prev,nextlink='',''
    if chapter:
        prevfile='index.html' if chapter==1 else f'chapter-{chapter-1:02}.html'
        prevtitle='课程首页' if chapter==1 else chapters[chapter-2][0]
        nextfile='references.html' if chapter==10 else f'chapter-{chapter+1:02}.html'
        nexttitle='参考文献与延伸阅读' if chapter==10 else chapters[chapter][0]
        nextlink=f'<nav class="chapter-nav" aria-label="前后章节"><a href="{prevfile}"><small>← 上一站</small>{prevtitle}</a><a href="{nextfile}"><small>下一站 →</small>{nexttitle}</a></nav>'
    description = chapters[chapter-1][1] if chapter else '生成式信息检索中文教程：表示、学习、搜索、评价与推荐。'
    output=f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)} · Generative IR without Tears</title><meta name="description" content="{escape(description)}"><link rel="icon" href="/images/favicon-32x32.png"><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="/RL-without-Tears-ZH/vendor/katex/katex.min.css"><script defer src="/RL-without-Tears-ZH/vendor/katex/katex.min.js"></script><script defer src="/RL-without-Tears-ZH/vendor/katex/auto-render.min.js"></script><script defer src="reader.js"></script><script defer src="demos.js"></script></head>
<body><a class="skip" href="#main">跳到正文</a><header class="site-head"><a class="brand" href="index.html">Generative IR <span>without Tears</span></a><nav aria-label="快捷导航"><a href="references.html">参考文献</a><a href="/blogs/?category=tutorial">← Blog 目录</a></nav></header><div class="layout"><aside class="sidebar" aria-label="课程目录"><p class="label">生成式信息检索 · 中文教程</p><nav>{nav(file)}</nav><hr><a href="examples/toy_retrieval.py" download>↓ 下载 Python 实验</a></aside><main id="main"><details class="mobile-menu"><summary>课程目录 · 十章与配套资料</summary><nav>{nav(file)}</nav></details><div class="eyebrow">{'Chapter '+str(chapter).zfill(2)+' / 10' if chapter else 'A learning journey'}</div><h1>{title}</h1><p class="meta">Generative Information Retrieval · 原创中文讲义 · 更新于 2026 年 12 月 1 日</p>{toc}{body}{nextlink}<footer><a href="/blogs/?category=tutorial">← 返回 Blog 目录</a><p>Qiyao Wang · AI 辅助编写与校核。手工示例与论文结论分别标明；原始工作归各作者所有。本教程借鉴循序渐进、可视化的教学方式，与 RL without Tears 原作者无隶属关系。</p></footer></main></div></body></html>'''
    (ROOT/file).write_text(output)

for i,(title,_) in enumerate(chapters,1):
    page(f'chapter-{i:02}.html',title,(ROOT/f'_source/{i:02}.html').read_text(),i)
intro='''<p class="lead">如果检索不再给每篇文档打分，而是直接生成它的地址，表示、学习、搜索和评价会怎样一起改变？</p>
<p>这是一套以 <strong>Generative Information Retrieval（生成式信息检索）</strong>为主线的中文教程。我们从一个六篇文档的小语料库出发，逐步建立完整系统，再将同一套思路迁移到生成式推荐。先理解问题，再引入工具，最后用反例检查工具的边界。</p>
<div class="objectives"><strong>读完后，你应当能做什么</strong><p>手算一个文档的生成概率，执行约束束搜索，解释语义 ID 的共享与碰撞，分辨模型和搜索错误，并为新方法设计公平实验。</p></div>
<h2 id="path">一条有依赖关系的学习路径</h2><div class="knowledge-path"><span>① 任务与基线</span><span>→ ② 地址与概率</span><span>→ ③ 表示与搜索</span><span>→ ④ 训练与相关性</span><span>→ ⑤ 推荐、评价与实验</span></div>
<p>你需要基本的概率乘法、向量和导数知识；不预设信息检索背景。前六章建立机制，第七章把论文放回机制，第八章迁移到推荐，最后两章讨论证据、维护与实验。熟悉 IR 的读者可从第三章开始，遇到概念再返回。</p>
<h2 id="chapters">十章，逐步展开</h2><div class="chapter-grid">'''+''.join(f'<a class="chapter-card" href="chapter-{i:02}.html"><small>CHAPTER {i:02}</small><h3>{t}</h3><p>{d}</p></a>' for i,(t,d) in enumerate(chapters,1))+'''</div>
<h2 id="practice">边读，边改变一个条件</h2><p>正文从任务动机展开到逐步推导、反例、系统取舍和有答案的练习。九个交互演示覆盖检索流程、teacher forcing、量化、束搜索、梯度、方法定位、推荐、评价和目录更新。每个演示都可以暂停、单步或重置；计算型演示还允许改变输入或配置。先预测变化，再操作验证，比看完动画更有用。</p><p><a href="chapter-05.html#greedy">试试束宽 1 和 2 的差别 →</a>　<a href="chapter-04.html#rq">亲手改变量化输入 →</a></p>
<h2 id="resources">配套资料与阅读边界</h2><p><a href="glossary.html">术语与概念关系</a> · <a href="cheatsheet.html">公式与诊断速查</a> · <a href="references.html">原始参考文献</a> · <a href="examples/toy_retrieval.py" download>六文档实验</a> · <a href="examples/mechanism_lab.py" download>推导与反例实验</a></p><p>正文是重新组织的教学讲义，不是某篇论文的翻译，也不追求穷尽所有最新工作。论文用于支撑具体机制；数值和小语料是可复算的自建示例。配套程序演示概率与搜索，不声称复现训练后的大模型或论文性能。</p>'''
page('index.html','让生成模型学会找到信息',intro)
referencebody='<p class="lead">按正文中的问题返回原始文献。年份区分预印本与会议发表；这里讨论代表性机制，不构成完整文献综述或跨任务排行榜。</p>'
for key,title,url,authors,note in refs:
    referencebody+=f'<section class="reference" id="{key}"><h2>{key.upper() if key!="irbook" else "IR 教材"}</h2><h3><a href="{url}">{escape(title)} ↗</a></h3><p>{authors}</p><p>{note}</p></section>'
referencebody+='<h2 id="provenance">怎样使用这些来源</h2><p>优先阅读论文的任务定义、方法、实验协议与消融，再回头判断结论能否迁移。正文引用定位到机制，不搬用跨数据集分数比较优劣。教学中的六文档库、概率树、标量码本、梯度步和排序例子均为自建，不能作为算法经验优势的证据。</p><p>整理日期：2026-12-01。arXiv 链接可能提供更新版本；复现实验时应固定具体版本、数据、代码提交与超参数。</p>'
page('references.html','参考文献与延伸阅读',referencebody)
gloss=[('检索对象与目标','01','task', [('Corpus / 语料库','当前允许返回的对象集合。对象可能是文档、实体或物品，不能不加区分地混用实验结论。'),('Query / 查询','用户显式表达的信息需求；推荐中常被交互历史替代。'),('Generative retrieval / 生成式检索','本教程特指生成对象标识并将其解析为候选结果的路线。'),('RAG / 检索增强生成','把取回的信息用于答案或文本生成；检索模块可以采用多种方法。')]),('表示与索引','04','choices',[('Document ID / 文档标识','可解析到文档的地址。输出 token 序列与外部原始 ID 可以不同。'),('Semantic ID / 语义标识','让离散代码结构承载对象表示的信息；语义接近不自动等于查询相关。'),('Residual quantization / 残差量化','每层量化尚未被前面码字解释的残差，再把码字相加重建。'),('Collision / 碰撞','不同对象得到同一代码。码空间容量足够也不能保证不碰撞。')]),('学习与搜索','05','trie',[('Teacher forcing / 教师强制','训练下一 token 时提供正确历史前缀，推理时通常无法取得它。'),('Trie / 前缀树','存储合法标识前缀及其续接；负责合法性，不替代相关性判断。'),('Beam search / 束搜索','在每一步保留有限条高分前缀的近似搜索；可能剪掉最终最优路径。'),('Ranking / 排序','按照所定义的文档分数排列候选；模型最优分数和真实相关性不是同一回事。')]),('评价与推荐','09','recall',[('Recall@K / 召回率','前 K 个结果覆盖了多少相关对象；分母是相关集合大小。'),('MRR / 平均倒数排名','每个查询第一个相关结果排名的倒数，再跨查询平均。'),('NDCG / 归一化折损累计增益','分级相关性产生收益，按排名折扣，再以理想排序归一化。'),('Cold start / 冷启动','新用户或新物品缺少历史信号；物品可编码、可生成和能排好是不同层次。')])]
g='<p class="lead">不孤立背术语：沿“任务 → 表示 → 学习 → 搜索 → 评价”的关系返回定义。</p>'
for i,(group,ch,anchor,terms) in enumerate(gloss,1):
    g+=f'<h2 id="group-{i}">{group}</h2><dl>'+''.join(f'<dt><strong>{t}</strong></dt><dd>{d}</dd>' for t,d in terms)+f'</dl><p><a href="chapter-{ch}.html#{anchor}">返回相关章节 →</a></p>'
g += '<h2 id="deeper-concepts">推导中新增的概念</h2><dl><dt><strong>Logits / 未归一化分数</strong></dt><dd>softmax 前的实数分数。改变它们的差值会改变概率；统一加常数不改变分布。见 <a href="chapter-06.html#cross-entropy-derivation">梯度推导</a>。</dd><dt><strong>Straight-through estimator / 直通估计</strong></dt><dd>前向执行离散操作，反向以约定的连续梯度近似；不是离散 argmin 的真实导数。见 <a href="chapter-04.html#vq-gradients">量化梯度</a>。</dd><dt><strong>Best-first search / 最佳优先搜索</strong></dt><dd>每次展开优先队列中的最高分状态；保证依赖有效上界和终止条件。见 <a href="chapter-05.html#exact-search">精确搜索</a>。</dd><dt><strong>Calibration / 校准</strong></dt><dd>对明确事件检查模型置信与实际成功频率是否对应。生成概率不自动等于相关概率。见 <a href="chapter-03.html#full-score-calibration">概率解释</a>。</dd><dt><strong>Selection bias / 选择偏差</strong></dt><dd>观测样本受曝光或用户选择机制影响。推荐中的曝光与 teacher forcing 的前缀差异是两个不同问题。见 <a href="chapter-08.html#exposure">行为日志</a>。</dd><dt><strong>Paired resampling / 配对重采样</strong></dt><dd>在同一查询或用户单位上对新旧方法差异重采样，观察统计不确定性。见 <a href="chapter-09.html#uncertainty">评价区间</a>。</dd></dl>'
page('glossary.html','术语与概念关系',g)
cheat=r'''<p class="lead">公式是推理的索引。使用前先确认条件、分数定义和评价对象。</p>
<h2 id="prob">文档概率与训练</h2><div class="equation">\[p_\theta(z\mid q)=\prod_{t=1}^{L}p_\theta(z_t\mid q,z_{&lt;t}),\qquad \mathcal L=-\sum_{t=1}^{L}\log p_\theta(z_t\mid q,z_{&lt;t}).\]</div><p>z 是文档标识，q 是查询。变长标识需要终止规则；多个 ID 对应同一文档时还需要聚合。<a href="chapter-03.html#factorization">完整推导 →</a></p>
<h2 id="quantization">残差量化</h2><div class="equation">\[r_0=x,\quad k_\ell=\arg\min_k\|r_{\ell-1}-e_{\ell,k}\|^2,\quad r_\ell=r_{\ell-1}-e_{\ell,k_\ell},\quad \hat x=\sum_{\ell=1}^m e_{\ell,k_\ell}.\]</div><p>离散代码是索引序列；这里描述量化，不包含编码器和码本训练。<a href="chapter-04.html#rq">算一遍 →</a></p>
<h2 id="gradient">单步 softmax 梯度</h2><div class="equation">\[\frac{\partial \mathcal L}{\partial a_j}=p_j-\mathbf1[j=y].\]</div><p>a 是 logits，y 是正确 token。负梯度会提高目标 logit；完整网络还受共享参数影响。<a href="chapter-06.html#gradient">跟踪一次更新 →</a></p>
<h2 id="evaluation">评价</h2><div class="equation">\[\operatorname{Recall@K}=\frac{|\operatorname{TopK}\cap R|}{|R|},\qquad \operatorname{DCG@K}=\sum_{i=1}^K\frac{2^{g_i}-1}{\log_2(i+1)},\qquad \operatorname{NDCG@K}=\frac{\operatorname{DCG@K}}{\operatorname{IDCG@K}}.\]</div><p>R 是相关集合，g 是相关等级，IDCG 使用同一集合的理想排序。无相关对象时要说明约定；程序采用零值。<a href="chapter-09.html#ndcg">复算与协议 →</a></p>
<h2 id="diagnosis">质量下降，先检查哪一层？</h2><table><tr><th>观察</th><th>优先检查</th></tr><tr><td>输出不存在</td><td>目录版本、约束树、ID 映射、EOS</td></tr><tr><td>完整精确排序差</td><td>表示、监督目标、标签与输入分布</td></tr><tr><td>精确排序好，近似搜索差</td><td>前缀剪枝、束宽、长度与归一化约定</td></tr><tr><td>离线好，线上差</td><td>时间泄漏、候选协议、更新延迟、负载与分布变化</td></tr></table><p><a href="chapter-10.html#research">从诊断走向可区分的研究假设 →</a></p>'''
page('cheatsheet.html','公式与诊断速查',cheat)
print('Built 14 tutorial pages')
