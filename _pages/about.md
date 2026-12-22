---
permalink: /
title: "About Me"
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

<style>
  dl {
    margin-bottom: 60px; /* 调整这个值以获得合适的间距 */
    clear: both;
  }

  /* 全局文本颜色 */
  body {
    color: #333; /* 主要文本颜色 */
    background-image: url('../images/bg.jpg'); /* 背景图片 */
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
  }

  /* 链接颜色 */
  a {
    color: #0066cc; /* 链接颜色 */
  }

  /* 作者名字颜色 */
  strong {
    color: #000; /* 作者名字颜色 */
  }

  /* 年份标题颜色 */
  .year-title {
    color: #666;
  }

  /* 会议标签样式 */
  .conference-label {
    position: absolute;
    top: 10px;
    left: -5px;
    background-color: #2c3e50;  /* 深蓝色背景 */
    color: white;  /* 白色文字 */
    padding: 6px 12px;
    border-radius: 6px;
    font-size: 0.95em;
    font-weight: 600;
    letter-spacing: 0.5px;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
    z-index: 1;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    font-style: italic;  /* 添加斜体 */
  }

  /* 鼠标悬停效果 */
  .conference-label:hover {
    background-color: #34495e;  /* 悬停时稍微变亮 */
    transition: background-color 0.2s ease;
  }

  dl dt img {
    width: 100%; /* 在移动端默认占满宽度 */
    aspect-ratio: 2/1; /* 设置宽高比为2:1，即高度为宽度的一半 */
    object-fit: cover; /* 确保图片不会被裁剪 */
    display: block;
    margin: 10px 10px 10px 0px; /* 适当的间距 */
    
    /* 添加美化效果 */
    border-radius: 8px; /* 让图片有轻微的圆角 */
    border: 2px solid #ddd; /* 添加淡灰色的边框 */
    box-shadow: 3px 3px 10px rgba(0, 0, 0, 0.2); /* 添加轻微阴影 */
    padding: 5px; /* 给图片一些内边距，让它不贴着边框 */
    background-color: #fff; /* 设置背景色，让图片更加干净 */
  }

  /* 在桌面端（宽度大于768px）时固定宽度 */
  @media screen and (min-width: 768px) {
    dl dt img {
      width: 350px;
    }
  }

  dl dt {
    position: relative;
  }

  hr {
    border: 1px solid #ebebeb; /* 调整分隔线的颜色和样式 */
    /* margin: 10px;  */
    clear: both; 
  }

  dl dd {
  margin-top: 5px; 
  margin-bottom: 5px;
}

  dl dd strong {
  font-weight: bold;
  color: black;
  }

  .co-first {
    color: red;
  }

  .down {
    transform: rotate(180deg);
  }

  /* 教育和工作经历卡片样式 */
  .experience-card, .education-card {
    display: flex;
    align-items: center;
    gap: 25px;
    margin-bottom: 30px;
    padding: 20px;
    background: #f8f9fa;
    border-radius: 12px;
    transition: all 0.3s ease;
    border: 1px solid #e9ecef;
  }

  .experience-card:hover, .education-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
    border-color: #dee2e6;
  }

  .experience-info, .education-info {
    flex: 1;
  }

  .experience-logo, .education-logo {
    flex-shrink: 0;
    width: 100px;
    height: 100px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: white;
    border-radius: 10px;
    padding: 10px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  }

  .experience-logo img, .education-logo img {
    width: 100%;
    height: 100%;
    object-fit: contain;
  }

  .experience-title, .education-title {
    font-size: 1.2em;
    margin-bottom: 8px;
    color: #2c3e50;
  }

  .experience-title a, .education-title a {
    color: #2c3e50;
    text-decoration: none;
    transition: color 0.3s ease;
  }

  .experience-title a:hover, .education-title a:hover {
    color: #3498db;
  }

  .experience-role, .education-role {
    color: #666;
    font-style: italic;
    margin-bottom: 5px;
  }

  .experience-topics, .education-topics {
    color: #666;
    font-style: italic;
  }

  .section-title {
    font-size: 1.8em;
    color: #2c3e50;
    margin: 40px 0 20px;
    padding-bottom: 10px;
    border-bottom: 2px solid #ecf0f1;
  }

  /* 奖学金和荣誉部分样式 */
  .honors-list {
    list-style: none;
    padding: 0;
  }

  .honors-list li {
    margin-bottom: 15px;
    padding: 15px 20px;
    background: #f8f9fa;
    border-radius: 8px;
    border-left: 4px solid #3498db;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
  }

  .honors-list li:hover {
    transform: translateX(5px);
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  }

  .honors-list li strong {
    color: #2c3e50;
  }

  .honors-list li a {
    color: #3498db;
    text-decoration: none;
    transition: color 0.3s ease;
  }

  .honors-list li a:hover {
    color: #2980b9;
  }

  /* 服务部分样式 */
  .service-section {
    margin-bottom: 30px;
  }

  .service-section h3 {
    color: #2c3e50;
    font-size: 1.3em;
    margin: 25px 0 15px;
    padding-bottom: 8px;
    border-bottom: 2px solid #ecf0f1;
  }

  .service-list {
    list-style: none;
    padding: 0;
  }

  .service-list li {
    margin-bottom: 12px;
    padding: 12px 15px;
    background: #f8f9fa;
    border-radius: 6px;
    transition: transform 0.3s ease;
  }

  .service-list li:hover {
    transform: translateX(5px);
  }

  .service-list li a {
    color: #3498db;
    text-decoration: none;
    transition: color 0.3s ease;
  }

  .service-list li a:hover {
    color: #2980b9;
  }
  .scholar-citation-badge {
    display: inline-flex;
    align-items: baseline;
    flex-wrap: wrap;
    gap: 0.25em;
    max-width: 100%;
    margin: 0.2em 0 0.2em 0.3em;
    padding: 0.1em 0.55em;
    border: 1px solid #dbe5f1;
    border-radius: 0.5em;
    background: #f5f8fc;
    color: #35628f;
    font-size: 0.82em;
    line-height: 1.65;
    text-decoration: none;
    vertical-align: baseline;
  }
  .scholar-citation-badge:hover,
  .scholar-citation-badge:focus-visible {
    border-color: #8aaacf;
    background: #edf3fb;
    color: #214e80;
  }
  .scholar-citation-badge strong { color: #8b1e2d; font-weight: 800; font-size: 1.15em; }
  .scholar-citation-date { color: #66758a; font-size: 0.88em; }
</style>

{% if site.google_scholar_stats_use_cdn %}
{% assign gsDataBaseUrl = "https://cdn.jsdelivr.net/gh/" | append: site.repository | append: "@" %}
{% else %}
{% assign gsDataBaseUrl = "https://raw.githubusercontent.com/" | append: site.repository | append: "/" %}
{% endif %}
{% assign url = gsDataBaseUrl | append: "google-scholar-stats/gs_data_shieldsio.json" %}

<span class='anchor' id='about-me'></span>

Hello, my name is Qiyao Wang (王琪尧). I am a second year Ph.D. student at the University of Chinese Academy of Sciences (UCAS), supervised by Prof. <a href="https://minyang.me/">Min Yang</a>. <a class="scholar-citation-badge" href="{{ site.author.googlescholar }}" target="_self" title="Google Scholar citations · data updated {{ site.data.google_scholar.updated }} · updated weekly on Monday at 08:00 China Standard Time"><span>Google Scholar ·</span> <span><strong id="total_cit" aria-live="polite">{{ site.data.google_scholar.citedby | default: '—' }}</strong> citations</span><span id="scholar-citation-date" class="scholar-citation-date">· as of {{ site.data.google_scholar.updated | slice: 0, 10 }}</span></a><br>
I obtained my Bachelor's degree in Artificial Intelligence from Dalian University of Technology (2021-2025).
During my undergraduate studies, I worked in the Dalian University of Technology <em>Information Retrieval Laboratory (DUT-IR)</em>
and <em>Public Service Science and Engineering Laboratory</em>, supervised by Prof. <a href="http://faculty.dlut.edu.cn/linyuan/zh_CN/index.htm">Yuan Lin</a>,
Prof. <a href="http://faculty.dlut.edu.cn/2004012069/en/index.htm">Kan Xu</a>
and Prof. <a href="https://faculty.dlut.edu.cn/linhongfei/zh_CN/index/789935/list/index.htm">Hongfei Lin</a>.

<p>
I warmly welcome undergraduates (any major) from DUT to join our research group for collaborative exploration. 
And if you are interested in my research, <strong style="color: darkred">feel free to collaborate with me</strong>!
</p>
<p>
作为项目负责人和指导者，带领团队获得 11 项国家级奖项（包括 2024 年挑战杯国家银奖, 2025 年挑战杯国家级一等奖, 2026 年挑战杯国家级一等奖）和 13 项省级奖项。指导多名大连理工大学计算机、人工智能、公共管理、知识产权等专业本科生前往中国科学院大学、中国科学技术大学、复旦大学及大连理工大学等国内名校深造。
</p>

<p>本科期间，发表《中文信息学报》(CCF-T1) 一作两篇。主导研发的知识产权服务大模型“太保”于第十四届中国国际专利技术与产品交易会发布。学术服务与研究成果受"光明日报"等主流媒体及"新智元"等媒体报道。</p>

<p>博士生在读，目前以第一作者身份发表，自然语言处理国际顶级会议 ACL (CCF-A) 一篇，国内核心期刊《中文信息学报》（CCF-T1）一篇；以合作者身份参与发表，ACL (CCF-A) 一篇, ICLR (CCF-A) 一篇, NeurIPS (CCF-A) 一篇；社科领域顶级期刊 CSSCI 论文 3 篇（《情报杂志》《图书情报工作》及《图书馆理论与实践》）。参与研发开源基础模型 (IQuest-Q1)，发布基础模型技术报告 1 篇。国内发明专利申请 7 项，授权 2 项；软件著作权授权 8 项。</p>

<p><em><strong>Email</strong></em>: wangqiyao25@mails.ucas.ac.cn</p>

<hr>

My primary research interests include <strong>Post-Training, General Agents, Working Agents, and Domain-Specific Agents</strong>.
I am currently leading the Taibao-IP team, focusing on developing advanced IP intelligence services and building LLM-based algorithms and models. More details can be found on our Wechat official account, <strong>Taibao-IP</strong> [[Github Organization](https://github.com/AIforIP)].

<hr>
<p style="font-family: 'Times New Roman', sans-serif;">Those who can imagine anything, can create the impossible.<br>Sometimes it is the people who no one imagines anything of, that do the things that no one can imagine.<br><span style="font-style: italic; float: right;">—— Alan · Mathison · Turing</span></p>

# 📌 Research Interests  

- ***Post-Training***: Developing scalable and data-efficient methods—including supervised fine-tuning, reinforcement learning, reward modeling, and preference optimization—to improve the reasoning, generation, retrieval, and multimodal capabilities of LLMs and MLLMs. [[RL](https://wangqiyao.me/RL/)] [[MLLMs](https://wangqiyao.me/MLLMs/)]
- ***General Agents***: Building general-purpose agents through large-scale agentic data synthesis, agentic post-training, and reinforcement learning. [[Topic Homepage](https://wangqiyao.me/General-Agentic-AI/)]
- ***Working Agents***: Developing reliable agents that can plan, use tools, maintain memory, and complete long-horizon tasks in real-world work environments.
- ***AI for Science and Social Science***: Developing domain-specific LLM and MLLM applications to accelerate research and discovery across the natural and social sciences.
  - ***Social Computing and Simulation***: Using LLMs and multi-agent systems to model human behavior, simulate social interactions, and study collective dynamics.
  - ***IP Intelligence***: Advancing AI for intellectual property services and studying intellectual property issues surrounding AI. [[Topic Homepage](https://wangqiyao.me/IPIntelligence/)] [![Awesome-LLM4Patents](https://img.shields.io/github/stars/QiYao-Wang/Awesome-LLM4Patents)](https://github.com/QiYao-Wang/Awesome-LLM4Patents)
  - ***Legal Intelligence***: Developing LLMs for legal reasoning and applications.
  - ***Biomedical Intelligence***: Applying AI to biomedical research and healthcare applications.

<!-- <p align="center">
  <img src="/images/research-focus.png" alt="Research Focus: Advancing LLMs and Agentic AI for Complex Reasoning, Retrieval, and Domain-Specific Intelligence" style="max-width: 100%; height: auto;">
</p> -->
 
# 🔥 News

<div style="max-height: 200px; overflow-y: auto;">
<ul>
  <li><em><strong>2026.11.21:</strong></em> &nbsp;🎤 I gave a talk titled “Towards IP Intelligence: 面向知识产权全生命周期的大模型与智能体研究” at <a href="https://panshi-forum.tashan.ac.cn/">中国科学院大学2026研究生论坛 · 磐石AI4S学科交叉分论坛</a>.</li>
  <li><em><strong>2026.11:</strong></em> &nbsp;🎉 As the Team Supervisor, I successfully guided my team to win the First Prize at the national level in the 15th “Challenge Cup” China College Students’ Entrepreneurship Plan Competition!</li>
  <li><em><strong>2026.10.22:</strong></em> &nbsp;🧠 The <a href="https://arxiv.org/abs/2610.30949">IQuest-Q1 technical report</a> is now available on arXiv.</li>
  <li><em><strong>2026.10.10:</strong></em> &nbsp;🧠 <a href="https://iquestlab.github.io/">IQuest-Q1</a>, an open-source agentic foundation model for CLI systems, is now available.</li>
  <li><em><strong>2026.09.29:</strong></em> &nbsp;🧠 Our <a href="https://arxiv.org/abs/2609.37559">APM-Bench</a>, a benchmark for cross-session persistent memory in egocentric streaming video assistants, is now available. [<a href="https://github.com/Jianguo-Huang11/APM-Bench">Github</a>]</li>
  <li><em><strong>2026.05.05:</strong></em> &nbsp;🧠 Our <a href="https://arxiv.org/abs/2605.03571">PatRe</a> benchmark for full-stage patent examination and rebuttal generation is now available. [<a href="https://patre.wangqiyao.me/">Website</a>] [<a href="https://github.com/AIforIP/PatRe">Github</a>]</li>
  <li><em><strong>2026.04.30:</strong></em> &nbsp;🧠 Our <a href="https://arxiv.org/abs/2604.27419">InteractWeb-Bench</a> for interactive website generation is now available. [<a href="https://interactweb-bench.wangqiyao.me/">Website</a>] [<a href="https://github.com/AIforIP/InteractWeb-Bench">Github</a>]</li>
  <li><em><strong>2026.04.06:</strong></em> Two papers accepted by ACL 2026.</li>
  <li><em><strong>2025.12.02:</strong></em> One <a href="https://kns.cnki.net/kcms2/article/abstract?v=dSUnQCB_TmPD5Vo4M5Z7pve-TNwni0aOM8xTQxBn92ZW4SwcjVu0H-I4LcD0yvSdizMLRdGYj4WBuKMRxhrErrC57hdXpKpawq-ZtygDhHQ4Mb5vl48xRfcsRpRtYNrhKRixZSuUptVPYGDluXKqtzZ2pRzYI5TVWcxA9ZNqOofYBsuwqyHduQ==&uniplatform=NZKPT&language=CHS">paper</a> published by <i>Library Theory and Practice</i> (CSSCI). </li>
  <li><em><strong>2025.11.03:</strong></em> &nbsp;🎉 As the Team Supervisor, I successfully guided my team to win the Third Prize at the national level in the 19th “Challenge Cup” National College Students’ Extracurricular Academic Science and Technology Competition! </li>
  <li><em><strong>2025.10.19:</strong></em> &nbsp;🎉 As the Team Supervisor, we have advanced to the on-site national finals of the 2025 Challenge Cup. See you in Nanjing on November 1st!</li>
  <li><em><strong>2025.07.30:</strong></em> &nbsp;🎉 As the Team Supervisor, I successfully guided my team to win the Third Prize at the national level in the 18th China College Students' Computer Design Competition.</li>
  <li>
    <em><strong>2025.06.14:</strong></em> &nbsp;🧠 My work <em>AutoPatent</em> was presented as a poster at the 
    <strong>Young Scholars Symposium on Natural Language Processing (YSSNLP) 2025, Dalian</strong>. Many thanks to the organizers for the opportunity!
  </li>
  <li><em><strong>2025.06.12:</strong></em> &nbsp;🎉 My undergraduate thesis titled "Research and Application of Large Language Models in the Intellectual Property Field" was awarded as an Outstanding Thesis (校优秀本科毕业论文) (<strong style="color:darkred;">Top 4.39%</strong>).</li>
  <li><em><strong>2025.03.03:</strong></em> &nbsp;🎉 As the leader of the Taibao-ip team, we provided DeepSeek model deployment services to the School of Public Administration at Dalian University of Technology, which was featured in reports by Guangming Daily and the school itself. <p>[<a href="https://app2.gmdaily.cn/as/opened/n/88779004361149b8afb610ce04c162f6">News 1</a>] [<a href="https://mp.weixin.qq.com/s/yokeA5uiy1SxsbwmvCfiVQ">News 2</a>]</p></li>
  <li><em><strong>2024.12.20:</strong></em> &nbsp;🎉 Our latest work, AutoPatent, has been reported by Xinzhiyuan and will continue to be expanded and improved in the future.[<a href="https://mp.weixin.qq.com/s/H6zsbruPl4wtYOFCOIphBA">News</a>]</li>
  <li><em><strong>2024.12.08:</strong></em> &nbsp;🎉 As the project leader, I successfully led my team to win the Third Prize at the national level in the 18th iCAN Innovation Contest.</li>
  <li><em><strong>2024.11.02:</strong></em> &nbsp;🎉 As the project leader, I successfully led my team to won second prize at the national level of the 14th “Challenge Cup” China College Students’ Entrepreneurship Competition.</li>
</ul>
</div>

# 📚 Research Papers

<link rel="stylesheet" href="{{ '/assets/css/research-papers.css' | relative_url }}">
<div id="research-papers">
<div class="paper-tabs" role="tablist" aria-label="Research topics" hidden>
<button type="button" role="tab" id="topic-all" data-topic="all" aria-controls="paper-panel" aria-selected="true" tabindex="0">All</button>
<button type="button" role="tab" id="topic-reports" data-topic="reports" aria-controls="paper-panel" aria-selected="false" tabindex="-1">Technical Reports</button>
<button type="button" role="tab" id="topic-agents" data-topic="agents" aria-controls="paper-panel" aria-selected="false" tabindex="-1">Agent</button>
<button type="button" role="tab" id="topic-post-training" data-topic="post-training" aria-controls="paper-panel" aria-selected="false" tabindex="-1">Post-Training</button>
<button type="button" role="tab" id="topic-working-agent" data-topic="working-agent" aria-controls="paper-panel" aria-selected="false" tabindex="-1">Working Agent</button>
<button type="button" role="tab" id="topic-ip" data-topic="ip" aria-controls="paper-panel" aria-selected="false" tabindex="-1">IP Intelligence</button>
<button type="button" role="tab" id="topic-science" data-topic="science" aria-controls="paper-panel" aria-selected="false" tabindex="-1">AI for Science</button>
<button type="button" role="tab" id="topic-social-science" data-topic="social-science" aria-controls="paper-panel" aria-selected="false" tabindex="-1">AI for Social Science</button>
</div>
<div class="paper-filters" role="group" aria-label="Publication status" hidden>
<button type="button" data-kind="all" aria-pressed="true">All</button>
<button type="button" data-kind="publications" aria-pressed="false">Publications</button>
<button type="button" data-kind="manuscripts" aria-pressed="false">Manuscripts</button>
</div>
<p class="paper-legend"><sup>*</sup> Equal contribution · <sup>†</sup> Corresponding author</p>
<div id="paper-panel" role="tabpanel" aria-labelledby="topic-all" tabindex="0">
<section class="paper-section" data-kind="publications"><h2>Publications</h2>
<div class="paper-group"><h3>First / Co-first Author</h3><ul class="paper-list">
<li class="paper-card" data-date="2026" id="paper-ipbench" data-topics="ip"><a class="paper-figure" href="{{ "/images/publications/ipbench.png" | relative_url }}"><img src="{{ "/images/publications/ipbench.png" | relative_url }}" alt="ipbench overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">Towards IP Intelligence: Benchmarking Large Language Models on Intellectual Property Knowledge and Practice.</div>
<div class="paper-authors"><em><strong>Qiyao Wang</strong>, Guhong Chen, Hongbo Wang, Huaren Liu, Minghui Zhu, Zhifei Qin, Linwei Li, Yilin Yue, Shiqiang Wang, Jiayan Li, Yihang Wu, Ziqiang Liu, Longze Chen, Run Luo, Liyang Fan, Jiaming Li, Lei Zhang, Kan Xu, Chengming Li, Hamid Alinejad-Rokny, Shiwen Ni<sup>†</sup>, Yuan Lin<sup>†</sup>, Min Yang<sup>†</sup></em></div>
<div class="paper-venue">SIAT-NLP and DUT-IR. <strong>ACL 2026 (CCF-A) Findings</strong>.</div>
<div class="paper-links"><a href="https://ipbench.wangqiyao.me"><span class="paper-link-symbol" aria-hidden="true">🌐</span><span class="paper-link-label">Project Page</span></a>
    <a href="https://arxiv.org/abs/2504.15524"><span class="paper-link-symbol" aria-hidden="true">📄</span><span class="paper-link-label">Paper</span></a>
    <a href="https://huggingface.co/datasets/IPBench/IPBench"><span class="paper-link-symbol" aria-hidden="true">🤗</span><span class="paper-link-label">Hugging Face</span></a>
    <a class="paper-brand-link" href="https://github.com/IPBench/IPBench"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a> |
    News: <a href="https://mp.weixin.qq.com/s/YBuvuJctiAtpuW0XYXl38w">深度学习与自然语言处理</a>
    <a href="https://github.com/IPBench/IPBench"><img src="https://img.shields.io/github/stars/IPBench/IPBench" alt="IPBench"></a>{% include paper_citations.html id="STze0QgAAAAJ:3fE2CSJIrl8C" %}</div>
</div></li>
<li class="paper-card" data-date="2025" id="paper-cage" data-topics=""><a class="paper-figure" href="{{ "/images/publications/cage-overview.png" | relative_url }}"><img src="{{ "/images/publications/cage-overview.png" | relative_url }}" alt="CAGE: 协同增强扩展词获取流程" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title"><span>CAGE: 基于协同增强相关反馈的查询扩展方法.</span></div>
<div class="paper-authors"><em><strong>Qiyao Wang</strong>, Hongbo Wang, Peiyu He, Yuan Lin<sup>†</sup>, Kan Xu and Hongfei Lin.</em></div>
<div class="paper-venue">2025. CCIR 2025. <strong>中文信息学报 (CCF-T1, CCF-B, 北大核心)</strong>. DUT-IR.</div>
<div class="paper-links">{% include paper_citations.html id="STze0QgAAAAJ:W7OEmFMy1HYC" %}</div>
</div></li>
<li class="paper-card" data-date="2026" id="paper-autopatent" data-topics="agents working-agent ip"><a class="paper-figure" href="{{ "/images/publications/autopatent.png" | relative_url }}"><img src="{{ "/images/publications/autopatent.png" | relative_url }}" alt="autopatent overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title"><span>AutoPatent: 基于多智能体的自动专利生成框架.</span></div>
<div class="paper-authors"><em><strong>Qiyao Wang</strong>, Shiwen Ni, Guhong Chen, Hamid Alinejad-Rokny, and Yuan Lin<sup>†</sup>, Min Yang<sup>†</sup></em></div>
<div class="paper-venue">2026. <strong>中文信息学报 (CCF-T1, CCF-B, 北大核心)</strong>.
      SIAT-NLP and DUT-IR.</div>
<div class="paper-links"><a href="https://autopatent.wangqiyao.me/"><span class="paper-link-symbol" aria-hidden="true">🌐</span><span class="paper-link-label">Project Page</span></a>
      <a class="paper-brand-link" href="https://arxiv.org/pdf/2412.09796"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/arxiv.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">arXiv</span></a>
      <a class="paper-brand-link" href="https://github.com/QiYao-Wang/AutoPatent"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a>
      | News: <a href="https://mp.weixin.qq.com/s/H6zsbruPl4wtYOFCOIphBA">新智元</a>
      <a href="https://github.com/QiYao-Wang/AutoPatent">
      <img src="https://img.shields.io/github/stars/QiYao-Wang/AutoPatent" alt="AutoPatent"></a>{% include paper_citations.html id="STze0QgAAAAJ:u-x6o8ySG0sC" %}</div>
</div></li>
<li class="paper-card" data-date="2024" id="paper-ecpe" data-topics="post-training"><a class="paper-figure" href="{{ "/images/publications/ecpe-overview.webp" | relative_url }}"><img src="{{ "/images/publications/ecpe-overview.webp" | relative_url }}" alt="ECPE-Qwen task execution workflow" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title"><span>ECPE-Qwen</span><span>: 微调大语言模型进行零样本情绪原因对抽取.</span></div>
<div class="paper-authors"><em><strong>Qiyao Wang</strong>, Liang Yang, Kan Xu, Yuan Lin<sup>†</sup> and Hongfei Lin.</em></div>
<div class="paper-venue">CCIR 2024. <strong>中文信息学报 (CCF-T1, CCF-B, 北大核心)</strong>. DUT-IR.</div>
<div class="paper-links"><a href="http://jcip.cipsc.org.cn/article/doi/10.3969/j.issn.1003-0077.2026.05.010"><span class="paper-link-symbol" aria-hidden="true">📄</span><span class="paper-link-label">Paper</span></a> |
      <a href="https://mp.weixin.qq.com/s/mkd7lqDpFGa0eLHYURoXGA">News</a>{% include paper_citations.html id="STze0QgAAAAJ:M3ejUd6NZC8C" %}</div>
</div></li>
<li class="paper-card" data-date="2024" id="paper-ipeval" data-topics="ip"><a class="paper-figure" href="{{ "/images/publications/ipeval-overview.webp" | relative_url }}" aria-label="View ipeval framework or task overview"><img src="{{ "/images/publications/ipeval-overview.webp" | relative_url }}" alt="ipeval framework or task overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">IPEval: A Bilingual Intellectual Property Agency Consultation Evaluation Benchmark for Large Language Models.</div>
<div class="paper-authors"><em><strong>Qiyao Wang</strong>, Hongbo Wang, Jianguo Huang, Shule Lu, Yuan Lin<sup>†</sup>, Kan Xu, Liang Yang, Hongfei Lin.</em></div>
<div class="paper-venue">DUT-IR. 2024.</div>
<div class="paper-links"><a href="https://ipeval.wangqiyao.me/"><span class="paper-link-symbol" aria-hidden="true">🌐</span><span class="paper-link-label">Project Page</span></a>
     <a href="https://arxiv.org/pdf/2406.12386"><span class="paper-link-symbol" aria-hidden="true">📄</span><span class="paper-link-label">Paper</span></a>
     <a href="https://huggingface.co/datasets/Mathsion/IPEval"><span class="paper-link-symbol" aria-hidden="true">🤗</span><span class="paper-link-label">Hugging Face</span></a>
     <a class="paper-brand-link" href="https://github.com/QiYao-Wang/IPEval"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a>
     <a href="https://github.com/QiYao-Wang/ipeval"><img src="https://img.shields.io/github/stars/QiYao-Wang/ipeval" alt="IPEval"></a>{% include paper_citations.html id="STze0QgAAAAJ:u5HHmVD_uO8C" %}</div>
</div></li>
</ul></div>
<div class="paper-group"><h3>Co-author</h3><ul class="paper-list">
<li class="paper-card" data-date="2026-11" id="paper-technology-opportunity" data-topics="ip social-science"><a class="paper-figure" href="{{ "/images/publications/technology-opportunity-overview.png" | relative_url }}"><img src="{{ "/images/publications/technology-opportunity-overview.png" | relative_url }}" alt="融合动态检索与迭代优化的技术机会识别整体研究框架" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">融合动态检索与迭代优化的技术机会识别——以人形机器人领域为例.</div>
<div class="paper-authors"><em>Yuan Lin, Hongbo Wang, Chenxi Xu<sup>†</sup>, <strong>Qiyao Wang</strong>.</em></div>
<div class="paper-venue"><strong>情报杂志 (CSSCI)</strong>. Accepted. 2026. DUT-IR, Fudan University and SIAT-NLP.</div>
<div class="paper-links">{% include paper_citations.html %}</div>
</div></li>
<li class="paper-card" data-date="2026-07" id="paper-ipagents" data-topics="agents working-agent ip social-science"><a class="paper-figure" href="{{ "/images/publications/ipagents-overview.webp" | relative_url }}"><img src="{{ "/images/publications/ipagents-overview.webp" | relative_url }}" alt="知识产权智能体服务体系整体架构" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title"><span>大语言模型驱动知识产权服务智能体研究.</span></div>
<div class="paper-authors"><em>Yuan Lin<sup>†</sup>, Chenxi Xu, <strong>Qiyao Wang</strong> and Huaren Liu.</em></div>
<div class="paper-venue">2026.07. <strong>图书情报工作 (CSSCI, 北大核心, 南大核心)</strong>. DUT-IR.</div>
<div class="paper-links"><a href="https://kns.cnki.net/kcms2/article/abstract?v=lj-1FT9NYjAosSU0rkR3eAemiyJJV0UT9espBjfpbnQLhymtG7Sl0mkeef-85SJKmmq_DJ9cyAzKtMh_7RFvFt2wintqOS6GXLM5uR9cCp-riN0KG-UfNHLX3XuCClO4zO7cF6G7vgGLVAtZ1vKHegVR-d65xlS1d4ckvaRFH8NzunTn5ppPRw==&uniplatform=NZKPT&language=CHS"><span class="paper-link-symbol" aria-hidden="true">📄</span><span class="paper-link-label">Paper</span></a>{% include paper_citations.html %}</div>
</div></li>
<li class="paper-card" data-date="2026" id="paper-tdscaling" data-topics="agents post-training working-agent"><a class="paper-figure" href="{{ "/images/publications/tdscaling-overview.webp" | relative_url }}" aria-label="View tdscaling framework or task overview"><img src="{{ "/images/publications/tdscaling-overview.webp" | relative_url }}" alt="tdscaling framework or task overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">Beyond Quantity: Trajectory Diversity Scaling for Code Agents.</div>
<div class="paper-authors"><em>Guhong Chen, Chenghao Sun, Cheng Fu, <strong>Qiyao Wang</strong>, Zhihong Huang, ChaoPeng Wei, Guangxu Chen, Feiteng Fang, Ahmadreza Argha, Bing Zhao, Xander Xu, Qi Han, Hamid Alinejad-Rokny, Qiang Qu, Binhua Li, Shiwen Ni, Min Yang, HU WEI, Yongbin Li </em></div>
<div class="paper-venue">SIAT-NLP and Qoder. <strong>ACL 2026 (CCF-A) Findings</strong>.</div>
<div class="paper-links"><a class="paper-brand-link" href="https://arxiv.org/abs/2602.03219"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/arxiv.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">arXiv</span></a>
     <a class="paper-brand-link" href="https://github.com/Eileen19200930/TDScaling"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a> |
     News: <a href="https://mp.weixin.qq.com/s/YGig9EA4HXdxskq3vk7M9w">深度学习与自然语言处理</a>
     <a href="https://github.com/Eileen19200930/TDScaling"><img src="https://img.shields.io/github/stars/Eileen19200930/TDScaling" alt="TDScaling"></a>{% include paper_citations.html id="STze0QgAAAAJ:UebtZRa9Y70C" %}</div>
</div></li>
<li class="paper-card" data-date="2026" id="paper-oprm" data-topics="post-training"><a class="paper-figure" href="{{ "/images/publications/oprm-overview.webp" | relative_url }}" aria-label="View oprm framework or task overview"><img src="{{ "/images/publications/oprm-overview.webp" | relative_url }}" alt="oprm framework or task overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">Learning Ordinal Probabilistic Reward from Preferences.</div>
<div class="paper-authors"><em>Longze Chen, Lu Wang, Renke Shan, Ze Gong, Run Luo, Jiaming Li, Jing Luo, <strong>Qiyao Wang</strong>, Min Yang</em></div>
<div class="paper-venue">SIAT-NLP. <strong>ICLR 2026 (CCF-A)</strong>.</div>
<div class="paper-links"><a href="https://openreview.net/forum?id=0Vf5trUAVF"><span class="paper-link-symbol" aria-hidden="true">📄</span><span class="paper-link-label">Paper</span></a>
     <a class="paper-brand-link" href="https://arxiv.org/abs/2602.12660"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/arxiv.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">arXiv</span></a>
     <a class="paper-brand-link" href="https://github.com/ritzz-ai/OPRM"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a>
     <a href="https://huggingface.co/collections/ritzzai/oprm"><span class="paper-link-symbol" aria-hidden="true">🤗</span><span class="paper-link-label">Hugging Face</span></a>
     <a href="https://github.com/ritzz-ai/OPRM"><img src="https://img.shields.io/github/stars/ritzz-ai/OPRM" alt="OPRM"></a>{% include paper_citations.html id="STze0QgAAAAJ:hqOjcs7Dif8C" %}</div>
</div></li>
<li class="paper-card" data-date="2025" id="paper-supergpqa" data-topics=""><a class="paper-figure" href="{{ "/images/publications/supergpqa.png" | relative_url }}"><img src="{{ "/images/publications/supergpqa.png" | relative_url }}" alt="supergpqa overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">SuperGPQA: Scaling LLM Evaluation across 285 Graduate Disciplines.</div>
<div class="paper-authors"><em>M-A-P Team, Xinrun Du, et al., <strong>Qiyao Wang</strong> (Core Contributor listed in Alphabetical Order), et al., Ge Zhang</em></div>
<div class="paper-venue">M-A-P. <strong>NeurIPS 2025 (CCF-A)</strong>.</div>
<div class="paper-links"><a href="https://supergpqa.github.io"><span class="paper-link-symbol" aria-hidden="true">🌐</span><span class="paper-link-label">Project Page</span></a>
     <a href="https://arxiv.org/abs/2502.14739"><span class="paper-link-symbol" aria-hidden="true">📄</span><span class="paper-link-label">Paper</span></a>
     <a href="https://huggingface.co/datasets/m-a-p/SuperGPQA"><span class="paper-link-symbol" aria-hidden="true">🤗</span><span class="paper-link-label">Hugging Face</span></a>
     <a class="paper-brand-link" href="https://github.com/SuperGPQA/SuperGPQA"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a>
     <a href="https://github.com/SuperGPQA/SuperGPQA"><img src="https://img.shields.io/github/stars/SuperGPQA/SuperGPQA" alt="SuperGPQA"></a>{% include paper_citations.html id="STze0QgAAAAJ:9yKSN-GCB0IC" %}</div>
</div></li>
<li class="paper-card" data-date="2025" id="paper-survey" data-topics=""><a class="paper-figure" href="{{ "/images/publications/survey-overview.webp" | relative_url }}" aria-label="View survey framework or task overview"><img src="{{ "/images/publications/survey-overview.webp" | relative_url }}" alt="survey framework or task overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">A Survey on Large Language Model Benchmarks.</div>
<div class="paper-authors"><em>Shiwen Ni, Guhong Chen, Shuaimin Li, Xuanang Chen, Siyi Li, Bingli Wang, <strong>Qiyao Wang</strong>, Xingjian Wang, Yifan Zhang, Liyang Fan, Chengming Li, Ruifeng Xu, Sun Le, Min Yang<sup>†</sup></em></div>
<div class="paper-links"><a href="https://arxiv.org/abs/2508.15361"><span class="paper-link-symbol" aria-hidden="true">📄</span><span class="paper-link-label">Paper</span></a>
     <a href="https://huggingface.co/papers/2508.15361"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fpapers%2F2508.15361%3F&amp;query=%24.upvotes&amp;label=HF%20Upvotes&amp;color=ffd21e" alt="LLM Benchmarks Survey Hugging Face upvotes"></a>{% include paper_citations.html id="STze0QgAAAAJ:zYLM7Y9cAGgC" %}</div>
</div></li>
<li class="paper-card" data-date="2025" id="paper-ipservice" data-topics="ip social-science"><a class="paper-figure" href="{{ "/images/publications/ipservice-overview.webp" | relative_url }}"><img src="{{ "/images/publications/ipservice-overview.webp" | relative_url }}" alt="基于大语言模型的知识产权运行机制" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title"><span>基于大语言模型的知识产权信息服务模型构建及应用.</span></div>
<div class="paper-authors"><em>Yuan Lin<sup>†</sup>, Chenxi Xu, <strong>Qiyao Wang</strong>, and Kun Ding.</em></div>
<div class="paper-venue">2025. <strong>图书馆理论与实践 (CSSCI扩展版, 北大核心)</strong>. DUT-IR.</div>
<div class="paper-links"><a href="https://kns.cnki.net/kcms2/article/abstract?v=dSUnQCB_TmPD5Vo4M5Z7pve-TNwni0aOM8xTQxBn92ZW4SwcjVu0H-I4LcD0yvSdizMLRdGYj4WBuKMRxhrErrC57hdXpKpawq-ZtygDhHQ4Mb5vl48xRfcsRpRtYNrhKRixZSuUptVPYGDluXKqtzZ2pRzYI5TVWcxA9ZNqOofYBsuwqyHduQ==&uniplatform=NZKPT&language=CHS"><span class="paper-link-symbol" aria-hidden="true">📄</span><span class="paper-link-label">Paper</span></a>{% include paper_citations.html id="STze0QgAAAAJ:qxL8FJ1GzNcC" %}</div>
</div></li>
</ul></div>
</section>
<section class="paper-section" data-kind="manuscripts"><h2>Manuscripts</h2>
<div class="paper-group"><h3>First / Co-first Author</h3><ul class="paper-list">
<li class="paper-card" data-date="2026-10-27" id="paper-workfactory" data-topics="agents post-training working-agent"><a class="paper-figure" href="{{ "/images/publications/workfactory-overview.webp" | relative_url }}" aria-label="View workfactory framework or task overview"><img src="{{ "/images/publications/workfactory-overview.webp" | relative_url }}" alt="workfactory framework or task overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">WorkFactory: Turning Professional Intents into Executable Work for Scalable Agent Training.</div>
<div class="paper-authors"><em>Ziyang Zeng<sup>*</sup>, Tingyang Chen<sup>*</sup>, Jia Deng<sup>*</sup>, <strong>Qiyao Wang<sup>*</sup></strong>, Shuo Tang<sup>*</sup>, Yike Yang<sup>*</sup>, Tao Ren<sup>*</sup>, Wayne Xin Zhao, Feng Chang, Jujie He, Chuan Hao, Ran Tao, Bryan Dai</em></div>
<div class="paper-venue">IQuest Research.</div>
<div class="paper-links"><a class="paper-brand-link" href="https://arxiv.org/abs/2610.37161"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/arxiv.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">arXiv</span></a>
     <a class="paper-brand-link" href="https://github.com/IQuestLab/WorkFactory"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a>
     <a href="https://github.com/IQuestLab/WorkFactory"><img src="https://img.shields.io/github/stars/IQuestLab/WorkFactory" alt="WorkFactory"></a>
     <a href="https://huggingface.co/papers/2610.37161"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fpapers%2F2610.37161%3F&amp;query=%24.upvotes&amp;label=HF%20Upvotes&amp;color=ffd21e" alt="WorkFactory Hugging Face upvotes"></a>{% include paper_citations.html id="STze0QgAAAAJ:QIV2ME_5wuYC" %}</div>
</div></li>
<li class="paper-card" data-date="2026-10-26" id="paper-mpo" data-topics="agents post-training"><a class="paper-figure" href="{{ "/images/publications/mpo-overview.webp" | relative_url }}" aria-label="View mpo framework or task overview"><img src="{{ "/images/publications/mpo-overview.webp" | relative_url }}" alt="mpo framework or task overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">Multiscale Policy Optimization for Long-Horizon LLM Agents.</div>
<div class="paper-authors"><em>Tao Ren<sup>*</sup>, Hui Yang<sup>*</sup>, Jia Deng<sup>*</sup>, Tingyang Chen<sup>*</sup>, <strong>Qiyao Wang<sup>*</sup></strong>, Shuo Tang<sup>*</sup>, Ziyang Zeng<sup>*</sup>, Yuhua Jiang, Guanghao Li, Huatong Song, Yining Li, Yifan Luo, Kunbao Ding, Feng Chang, Chuan Hao, Ran Tao, Bryan Dai, Jiafeng Liang, Jinyang Jiang</em></div>
<div class="paper-venue">IQuest Research.</div>
<div class="paper-links"><a class="paper-brand-link" href="https://arxiv.org/abs/2610.35013"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/arxiv.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">arXiv</span></a>
     <a class="paper-brand-link" href="https://github.com/IQuestLab/Multiscale-Policy-Optimization"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a>
     <a href="https://github.com/IQuestLab/Multiscale-Policy-Optimization"><img src="https://img.shields.io/github/stars/IQuestLab/Multiscale-Policy-Optimization" alt="Multiscale Policy Optimization"></a>
     <a href="https://huggingface.co/papers/2610.35013"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fpapers%2F2610.35013%3F&amp;query=%24.upvotes&amp;label=HF%20Upvotes&amp;color=ffd21e" alt="Multiscale Policy Optimization Hugging Face upvotes"></a>{% include paper_citations.html id="STze0QgAAAAJ:7PzlFSSx8tAC" %}</div>
</div></li>
<li class="paper-card" data-date="2026-10-24" id="paper-patex" data-topics="agents post-training working-agent ip"><a class="paper-figure" href="{{ "/images/publications/patex-overview.webp" | relative_url }}" aria-label="View patex framework or task overview"><img src="{{ "/images/publications/patex-overview.webp" | relative_url }}" alt="patex framework or task overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">Novel or Not? PatEx-Gym: Agentic Prior-Art Search for Novelty Assessment in Patent Examination.</div>
<div class="paper-authors"><em><strong>Qiyao Wang</strong>, Xinyi Chen, Hongbo Wang, Jiayuan Lu, Jianhang Li, Minghuan Tan, Yuan Lin, Min Yang</em></div>
<div class="paper-venue">SIAT-NLP and DUT-IR.</div>
<div class="paper-links"><a href="https://patex-gym.wangqiyao.me"><span class="paper-link-symbol" aria-hidden="true">🌐</span><span class="paper-link-label">Project Page</span></a>
     <a class="paper-brand-link" href="https://arxiv.org/abs/2610.33503"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/arxiv.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">arXiv</span></a>
     <a class="paper-brand-link" href="https://github.com/AIforIP/PatEx-Gym"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a>
     <a href="https://github.com/AIforIP/PatEx-Gym"><img src="https://img.shields.io/github/stars/AIforIP/PatEx-Gym" alt="PatEx-Gym"></a>
     <a href="https://huggingface.co/papers/2610.33503"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fpapers%2F2610.33503%3F&amp;query=%24.upvotes&amp;label=HF%20Upvotes&amp;color=ffd21e" alt="PatEx-Gym Hugging Face upvotes"></a>{% include paper_citations.html id="STze0QgAAAAJ:dhFuZR0502QC" %}</div>
</div></li>
<li class="paper-card" data-date="2026-05" id="paper-patre" data-topics="working-agent ip"><a class="paper-figure" href="{{ "/images/publications/patre-overview.webp" | relative_url }}" aria-label="View patre framework or task overview"><img src="{{ "/images/publications/patre-overview.webp" | relative_url }}" alt="patre framework or task overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">PatRe: A Full-Stage Office Action and Rebuttal Generation Benchmark for Patent Examination.</div>
<div class="paper-authors"><em><strong>Qiyao Wang<sup>*</sup></strong>, Xinyi Chen<sup>*</sup>, Longze Chen, Hongbo Wang, Hamid Alinejad-Rokny, Yuan Lin, Min Yang</em></div>
<div class="paper-venue">SIAT-NLP and DUT-IR.</div>
<div class="paper-links"><a href="https://patre.wangqiyao.me/"><span class="paper-link-symbol" aria-hidden="true">🌐</span><span class="paper-link-label">Project Page</span></a>
     <a class="paper-brand-link" href="https://arxiv.org/pdf/2605.03571"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/arxiv.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">arXiv</span></a>
     <a class="paper-brand-link" href="https://github.com/AIforIP/PatRe"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a>
     <a href="https://github.com/AIforIP/PatRe"><img src="https://img.shields.io/github/stars/AIforIP/PatRe" alt="PatRe"></a>
     <a href="https://huggingface.co/papers/2605.03571"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fpapers%2F2605.03571%3F&amp;query=%24.upvotes&amp;label=HF%20Upvotes&amp;color=ffd21e" alt="PatRe Hugging Face upvotes"></a>{% include paper_citations.html id="STze0QgAAAAJ:MXK_kJrjxJIC" %}</div>
</div></li>
<li class="paper-card" data-date="2026-04" id="paper-interactweb" data-topics="agents working-agent"><a class="paper-figure" href="{{ "/images/publications/interactweb-overview.webp" | relative_url }}" aria-label="View interactweb framework or task overview"><img src="{{ "/images/publications/interactweb-overview.webp" | relative_url }}" alt="interactweb framework or task overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">InteractWeb-Bench: Can Multimodal Agent Escape Blind Execution in Interactive Website Generation?</div>
<div class="paper-authors"><em><strong>Qiyao Wang<sup>*</sup></strong>, Haoran Hu<sup>*</sup>, Longze Chen, Hongbo Wang, Hamid Alinejad-Rokny, Yuan Lin, Min Yang</em></div>
<div class="paper-venue">SIAT-NLP and DUT-IR.</div>
<div class="paper-links"><a href="https://interactweb-bench.wangqiyao.me/"><span class="paper-link-symbol" aria-hidden="true">🌐</span><span class="paper-link-label">Project Page</span></a>
     <a class="paper-brand-link" href="https://arxiv.org/pdf/2604.27419"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/arxiv.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">arXiv</span></a>
     <a class="paper-brand-link" href="https://github.com/AIforIP/InteractWeb-Bench"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a>
     <a href="https://github.com/AIforIP/InteractWeb-Bench"><img src="https://img.shields.io/github/stars/AIforIP/InteractWeb-Bench" alt="InteractWeb-Bench"></a>
     <a href="https://huggingface.co/papers/2604.27419"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fpapers%2F2604.27419%3F&amp;query=%24.upvotes&amp;label=HF%20Upvotes&amp;color=ffd21e" alt="InteractWeb-Bench Hugging Face upvotes"></a>{% include paper_citations.html id="STze0QgAAAAJ:8k81kl-MbHgC" %}</div>
</div></li>
<li class="paper-card" data-date="2026-03" id="paper-flowpie" data-topics="agents science"><a class="paper-figure" href="{{ "/images/publications/flowpie-overview.webp" | relative_url }}" aria-label="View flowpie framework or task overview"><img src="{{ "/images/publications/flowpie-overview.webp" | relative_url }}" alt="flowpie framework or task overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">FlowPIE: Test-Time Scientific Idea Evolution with Flow-Guided Literature Exploration.</div>
<div class="paper-authors"><em><strong>Qiyao Wang<sup>*</sup></strong>, Hongbo Wang<sup>*</sup>, Longze Chen, Zhihao Yang, Guhong Chen, Hamid Alinejad-Rokny, Hui Li, Yuan Lin, Min Yang</em></div>
<div class="paper-venue">SIAT-NLP and DUT-IR.</div>
<div class="paper-links"><a href="flowpie.wangqiyao.me"><span class="paper-link-symbol" aria-hidden="true">🌐</span><span class="paper-link-label">Project Page</span></a>
     <a class="paper-brand-link" href="https://arxiv.org/pdf/2603.29557"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/arxiv.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">arXiv</span></a>
     <a class="paper-brand-link" href="https://github.com/AIforIP/FlowPIE"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a>
     <a href="https://github.com/AIforIP/FlowPIE"><img src="https://img.shields.io/github/stars/AIforIP/FlowPIE" alt="FlowPIE"></a>
     <a href="https://huggingface.co/papers/2603.29557"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fpapers%2F2603.29557%3F&amp;query=%24.upvotes&amp;label=HF%20Upvotes&amp;color=ffd21e" alt="FlowPIE Hugging Face upvotes"></a>{% include paper_citations.html id="STze0QgAAAAJ:5nxA0vEk-isC" %}</div>
</div></li>
</ul></div>
<div class="paper-group"><h3>Co-author</h3><ul class="paper-list">
<li class="paper-card" data-date="2026-09" id="paper-apm" data-topics="agents"><a class="paper-figure" href="{{ "/images/publications/apm-overview.webp" | relative_url }}" aria-label="View apm framework or task overview"><img src="{{ "/images/publications/apm-overview.webp" | relative_url }}" alt="apm framework or task overview" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">APM-Bench: Benchmarking Cross-session Persistent Memory for Egocentric Streaming Video Assistants.</div>
<div class="paper-authors"><em>Jianguo Huang<sup>*</sup>, Jinming Liu<sup>*</sup>, <strong>Qiyao Wang</strong>, Liang Xu, Jianhang Li, Zhimian Wen, Mingda Li, Shule Lu, Zhicheng Wang, Yuhan Guo, Xin Jin, Wenjun Zeng</em></div>
<div class="paper-venue">SJTU.</div>
<div class="paper-links"><a class="paper-brand-link" href="https://arxiv.org/abs/2609.37559"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/arxiv.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">arXiv</span></a>
     <a class="paper-brand-link" href="https://github.com/Jianguo-Huang11/APM-Bench"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a>
     <a href="https://github.com/Jianguo-Huang11/APM-Bench"><img src="https://img.shields.io/github/stars/Jianguo-Huang11/APM-Bench" alt="APM-Bench"></a>
     <a href="https://huggingface.co/papers/2609.37559"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fpapers%2F2609.37559%3F&amp;query=%24.upvotes&amp;label=HF%20Upvotes&amp;color=ffd21e" alt="APM-Bench Hugging Face upvotes"></a>{% include paper_citations.html id="STze0QgAAAAJ:_kc_bZDykSQC" %}</div>
</div></li>
</ul></div>
</section>
<section class="paper-section" id="technical-reports" data-kind="reports"><h2>Technical Reports</h2>
<div class="paper-group"><ul class="paper-list">
<li class="paper-card" data-date="2026-10" id="paper-iquest" data-topics="reports"><a class="paper-figure" href="{{ "/images/publications/iquest-overview.webp" | relative_url }}" aria-label="View IQuest-Q1 benchmark performance comparison"><img src="{{ "/images/publications/iquest-overview.webp" | relative_url }}" alt="IQuest-Q1 benchmark performance comparison" loading="lazy" decoding="async"></a><div class="paper-content">
<div class="paper-title">IQuest-Q1: Advancing Foundation Capabilities for Agentic CLI Systems.</div>
<div class="paper-authors">Contributor</div>
<div class="paper-links"><a href="https://iquestlab.github.io/"><span class="paper-link-symbol" aria-hidden="true">🌐</span><span class="paper-link-label">Project Page</span></a>
     <a class="paper-brand-link" href="https://arxiv.org/abs/2610.30949"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/arxiv.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">arXiv</span></a>
     <a href="https://huggingface.co/IQuestLab/IQuest-Q1"><span class="paper-link-symbol" aria-hidden="true">🤗</span><span class="paper-link-label">Hugging Face</span></a>
     <a class="paper-brand-link" href="https://github.com/IQuestLab/IQuest-Q1"><img class="paper-brand-icon" width="13" height="13" src="{{ "/assets/icons/github.svg" | relative_url }}" alt="" aria-hidden="true"><span class="paper-link-label">GitHub</span></a>
     <a href="https://github.com/IQuestLab/IQuest-Q1"><img src="https://img.shields.io/github/stars/IQuestLab/IQuest-Q1" alt="IQuest-Q1"></a>
     <a href="https://huggingface.co/papers/2610.30949"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fpapers%2F2610.30949%3F&amp;query=%24.upvotes&amp;label=HF%20Upvotes&amp;color=ffd21e" alt="IQuest-Q1 Hugging Face upvotes"></a>{% include paper_citations.html id="STze0QgAAAAJ:ZeXyd9-uunAC" %}</div>
</div></li>
</ul></div>
</section>
</div>
</div>
<script src="{{ "/assets/js/research-papers.js" | relative_url }}" defer></script>

# 🤖 Spotlight Models

<p><strong>General Base Model</strong></p>
- IQuest-Q1: Open-source agentic foundation model for CLI systems. (Contributor)
  [<a href="https://iquestlab.github.io/">Website</a>]
  [<a href="https://arxiv.org/abs/2610.30949">Arxiv</a>]
  [<a href="https://huggingface.co/IQuestLab/IQuest-Q1">Hugging Face</a>]
  [<a href="https://github.com/IQuestLab/IQuest-Q1">Github</a>]
  <a href="https://github.com/IQuestLab/IQuest-Q1"><img src="https://img.shields.io/github/stars/IQuestLab/IQuest-Q1" alt="IQuest-Q1"></a>

<p><strong>Domain-Specific Model</strong></p>
- Taibao(太保): Intellectual Property Service Large Language Model, published by <a href="https://spap.dlut.edu.cn/info/1123/4095.htm">School of Public Administration and Policy, DUT</a>, <a href="https://ir.dlut.edu.cn/">DUTIR Lab</a> and <a href="https://www.dlcipf.cn/">CNIPA-CIPF</a> (Leader) <a href="https://github.com/QiYao-Wang/Taibao"><img src="https://img.shields.io/github/stars/QiYao-Wang/Taibao" alt="Taibao"></a>

<hr>


# 🔧 Projects

<p><strong>Research Projects</strong></p>
<div>
  <ul>
    <li>大语言模型技术对知识产权数据开放和使用的影响研究：以专利为例. 国家知识产权战略实施研究基地专项研究. ZX250602. (Student Member)</li>
    <li>融合多源信息的学术推荐研究. 国家自然科学基金面上项目. 61976036. (Student Member)</li>
    <li>基于专利图谱和企业画像的专利推荐技术研究. 全国哲学社会科学工作办公室国家社科基金一般项目. 20BTQ074. (Student Member)</li>
  </ul>
</div>

<p><strong>College Students' Innovative Entrepreneurial Training Plan Program</strong></p>

<details>
<summary style="color:gray; cursor:pointer;">Projects in Dalian University of Technology.</summary>
<div>
<ul>
  <li>Innovative technology generation based on large language models. <i>Hongbo Wang, Hanyu Kang, Yihang Wu, Jiting Sui, Xiao Yang</i>. Supervisor: <i>Yuan Lin, Kan Xu, <strong>Qiyao Wang</strong></i>. National Level. 2025-2026.</li>
  <li>Patent Image and Text Understanding Based on Multimodal Large Models. Student: <i>Haoran Hu, Yifan Mo, Jiayuan Lu, Kaibin Lin, Mingda Li</i>. Supervisor: <i>Yuan Lin, Kan Xu, <strong>Qiyao Wang</strong></i>. Provincial Level. 2025-2026.</li>
  <li>Research on large language models for intellectual property public service. <i><strong>Qiyao Wang</strong>, Jianguo Huang, Shule Lu, Huaren Liu</i>. Supervisor: <i>Yuan Lin, Kan Xu</i>. National Level. 2023.09-2025.04. Leader. Completed.</li>
  <li>Research and application of technological gene based on representation learning. <i><strong>Qiyao Wang</strong>, Jiaxu Wu et.al.</i>. Supervisor: <i>Yuan Lin, Kan Xu</i>. School Level. 2022.12-2024.04. Leader. Completed.</li>
</ul>
</div>
</details>

# 🪡 Intellectual Property
<p><strong>Patents</strong></p>

- Method and System for Patent Retrieval Agent Evaluation and Trajectory Selection Training. ***Qiyao Wang**, Jianhang Li, Hongbo Wang, Yuan Lin, Wenfei Liu, Kan Xu*. 202611650304.1. 2026.10.23. DUT. Pending.
- Method and System for Generating Patent Dependent Claims Based on Reasoning-Aware Evaluation and Iterative Feedback. ***Qiyao Wang**, Hongbo Wang, Yuan Lin, Hanyu Kang, Xinhao Gao, Kan Xu, Wenfei Liu, Yilin Yue, Zhifei Qin, Yihang Wu*. CN122491216A. 2026.7.31. DUT. Pending.
- Flow-Guided Scientific Idea Evolution Generation Method, Electronic Device, and Computer-Readable Storage Medium. *Hongbo Wang, **Qiyao Wang**, Yuan Lin, Xinhao Gao, Kan Xu, Wenfei Liu, Yihang Wu*. CN122332541A. 2026.07.03. DUT. Pending. (Supervisor)

<details>
<summary style="color:gray; cursor:pointer;">Show more</summary>
<ul>
  <li>Method, Apparatus, Computer Device, and Storage Medium for Recommending Procurement Evaluation Experts in Universities. Rong Cao, Xinzhuo Wu, Yuan Lin, <strong><em>Qiyao Wang</em></strong>, Kan Xu, Wenfei Liu, Hongbo Wang. 202511277799.3. 2025.09.29. DUT. Pending. (Main Member)</li>
  <li>Method for Audio Transcription Annotation and Analysis Based on Multi-Agent Collaboration Mechanism. Hongbo Wang, Yuan Lin, <strong><em>Qiyao Wang</em></strong>, Huanming Wang. CN120492633A. 2025.05.30. DUT. Pending. (Main Member)</li>
  <li>Method, Apparatus, Electronic Device, and Storage Medium for Generating a Patent Application Document. Shiwen Ni, Min Yang, <strong><em>Qiyao Wang</em></strong>. CN202411824533.1. 2024.12.12 CAS-SIAT. Pending. (Sole Student Member)</li>
  <li>A query expansion method based on collaborative enhancement at the term level. <strong><em>Qiyao Wang</em></strong>, Shule Lu, Yang Yang, Yuan Lin et.al. CN118467708A. 2024.08.09. DUT. Licensed.</li>
  <li>A Technology Integration Opportunity Prediction Method Based on Large Language Models. <strong><em>Qiyao Wang</em></strong>, Kan Xu, Shule Lu et.al. CN118246534A. 2024.06.25. DUT. Licensed.
  </li>
</ul>
</details>

<br>

<p><strong>Software Copyrights</strong></p>

- Intelligent Patent Examination Assistance System. *Yanchao Jian, **Qiyao Wang**, Huaren Liu, Zhifei Qin, Hongbo Wang, Xufeng Chen, Kan Xu, Yuan Lin*. 2025SR1158441. 2025.07.03. DUT. Licensed. (Supervisor)
- IntelliPatent: Chinese Patent Document Generation System. *Chenxing Li, **Qiyao Wang**, Huaren Liu, Zhifei Qin, Shiqiang Wang, Haoran Hu, Hongbo Wang, Kan Xu, Yuan Lin*. 2025SR1158561. 2025.07.03. DUT. Licensed. (Supervisor)
- IntelliCode Document Assistant System. *Haoran Hu, **Qiyao Wang**, Hongbo Wang, Zhifei Qin, Huaren Liu, Shiqiang Wang, Chenxing Li, Kan Xu and Yuan Lin.* 2025SR0724402. 2025.05.06. DUT. Licensed. (Supervisor)

<details>
<summary style="color:gray; cursor:pointer;">Show more</summary>
<ul>
  <li>Automated Patent Drafting System. Rong Cao, <strong>Qiyao Wang</strong>, Huaren Liu, Zhifei Qin, Boyu Ma, Jingru Sun, Hongbo Wang, Kan Xu and Yuan Lin. 2025SR0675652. 2025.04.24. DUT. Licensed. (Supervisor)</li>
  <li>Smart Technology Contract Generation System. Shiqiang Wang, <strong>Qiyao Wang</strong>, Huaren Liu, Zhifei Qin, Hongbo Wang, Haoran Hu, Chenxing Li, Kan Xu and Yuan Lin. 2025SR0674957. 2025.04.24. DUT. Licensed. (Supervisor)</li>
  <li>Multimodal Smart Home System. <strong><em>Qiyao Wang</em></strong>, Yuan Lin et.al. 2024SR0971269. 2024.07.10. DUT. Licensed.</li>
  <li>Intellectual Property Intelligent Information Service Platform. <strong><em>Qiyao Wang</em></strong>, Yuan Lin et.al. 2024SR0971263. 2024.07.10. DUT. Licensed.</li>
  <li>Technology Integration Opportunity Discovery System. <strong><em>Qiyao Wang</em></strong>, Yuan Lin et.al. 2024SR0681926. 2024.05.20. DUT. Licensed.</li>
</ul>
</details>

# 🎖 Honors and Awards
<p><strong>Academic Awards</strong></p>

- ***2025.06***: Undergraduate thesis *Research and Application of Large Language Models in the Intellectual Property Field* —— ***Outstanding Thesis (校优秀本科毕业论文)*** (<span style="color:darkred">***Top 4.39%***</span>)

<p><strong>Media Coverage</strong></p>

- ***2025.09.28***: IPBench was reported by <a href="https://mp.weixin.qq.com/s/YBuvuJctiAtpuW0XYXl38w">深度学习与自然语言处理</a>.
- ***2025.03.01***: Taibao-IP Team provided DeepSeek model deployment services for the School of Public Administration at DUT, which reported by <a href="https://app2.gmdaily.cn/as/opened/n/88779004361149b8afb610ce04c162f6">光明日报<a>.
- ***2024.12.12***: AutoPatent was reported by <a href="https://mp.weixin.qq.com/s/H6zsbruPl4wtYOFCOIphBA">新智元</a>.

<p><strong>Competition Awards</strong></p>

<p style="color:gray"><strong>Bold text</strong> indicates national level.</p>

<p style="color:gray; font-size:0.95em;" id="award-counts">Counting...</p>

<div id="competition-awards-list">
<ul>
  <li><strong><em>2026.11</em></strong>: The 15th "Challenge Cup" College Students' Entrepreneurship Plan Competition —— <span style="color:darkred"><strong><em>First Prize</em></strong></span> at the National level. (Supervisor)</li>
  <li><strong><em>2026.06</em></strong>: 2026 "Challenge Cup" College Students' Entrepreneurship Plan Competition —— <em>Grand Prize</em> in Liaoning Province. (Supervisor)</li>
  <li><strong><em>2025.11</em></strong>: The 19th "Challenge Cup" National College Students' Extracurricular Academic Science and Technology Competition —— <span style="color:darkred"><strong><em>First Prize</em></strong></span> at the National level. (Supervisor)</li>
  <li><strong><em>2025.10</em></strong>: The 11th Liaoning Province TRIZ Cup College Student Innovation Method Competition —— <em>First Prize</em> in Liaoning Province. (Supervisor)</li>
</ul>

<details>
<summary style="color:gray; cursor:pointer;">Show more</summary>
<ul>
  <li><strong><em>2025.08</em></strong>: The 17th "Challenge Cup" Liaoning Province College Student Extracurricular Academic and Technological Works Competition —— <em>Grand Prize</em> in Liaoning Province. (Supervisor)</li>
  <li><strong><em>2025.08</em></strong>: The 13th China TRIZ Cup College Students' Innovation Method Competition —— <strong><em>Second Prize</em></strong> at the National level. (Supervisor)</li>
  <li><strong><em>2025.08</em></strong>: The 2025 China International College Students Innovation Competition <strong>(×2)</strong> —— <em>Silver Prize</em> in Liaoning Province. (Supervisor)</li>
  <li><strong><em>2025.07</em></strong>: The 18th China College Students' Computer Design Competition —— <strong><em>Third Prize</em></strong> at the National level. (Supervisor)</li>
  <li><strong><em>2025.06</em></strong>: 2025 University Computer Competition, Internet Technology Challenge <strong>(×2)</strong> —— <em>Third Prize</em> in Northeast Regional. (Supervisor)</li>
  <li><strong><em>2025.06</em></strong>: The 12th College Students Innovation and Entrepreneurship Annual Meeting —— <em>Second Prize</em> in Liaoning Province. (Leader)</li>
  <li><strong><em>2025.05</em></strong>: The 18th China College Students' Computer Design Competition —— <em>First Prize</em> in Liaoning Province. (Supervisor)</li>
  <li><strong><em>2024.12</em></strong>: The 18th iCAN Innovation Contest —— <strong><em>Third Prize</em></strong> at the National level. (Leader)</li>
  <li><strong><em>2024.11</em></strong>: The 14th "Challenge Cup" College Students' Entrepreneurship Plan Competition —— <span style="color:darkred"><strong><em>Second Prize</em></strong></span> at the National level. (Leader)</li>
  <li><strong><em>2024.10</em></strong>: The 18th iCAN Innovation Contest —— <em>Second Prize</em> in Liaoning Province. (Supervisor)</li>
  <li><strong><em>2024.09</em></strong>: 2024 University Computer Competition, Internet Technology Challenge —— <strong><em>Third Prize</em></strong> at the National level. (Leader)</li>
  <li><strong><em>2024.09</em></strong>: The 12th China TRIZ Cup College Students' Innovation Method Competition —— <strong><em>Second Prize</em></strong> at the National level. (Leader)</li>
  <li><strong><em>2024.08</em></strong>: The 2024 China International College Students Innovation Competition —— <em>Gold Prize</em> in Liaoning Province. (Leader)</li>
  <li><strong><em>2024.07</em></strong>: The 14th "Challenge Cup" College Students' Entrepreneurship Plan Competition —— <em>Grand Prize</em> in Liaoning Province. (Leader)</li>
  <li><strong><em>2024.07</em></strong>: The 17th China College Students' Computer Design Competition —— <strong><em>Second Prize</em></strong> at the National level. (Leader)</li>
  <li><strong><em>2023.06</em></strong>: The 18th "Challenge Cup" College Students' Extracurricular Academic Science and Technology Works Competition —— <em>Grand Prize</em> in Liaoning Province. (Main Member)</li>
  <li><strong><em>2023.03</em></strong>: U.S. National College Mathematics Competition —— <strong><em>Honorable Prize</em></strong> at the National level. (Leader)</li>
  <li><strong><em>2022.11</em></strong>: The 14th National College Students' Mathematics Competition —— <strong><em>First Prize</em></strong> at the National level. (Single Member)</li>
</ul>
</details>

</div>

# 📖 Educations
- ***2025.09 - (5 years)***, pursuing a Ph.D. degree in Computer Technology, ShenZhen Institute of Advanced Technology, Chinese Academy of Sciences, China.
- ***2021.09 - 2025.06***, Bachelor degree in AI, School of Future Technology, Dalian University of Technology, China.
  
# 💬 Academic Services
<p><strong>Reviewer</strong></p>
<ul>
<li>
<strong>Conference Reviewer</strong>: NeurIPS 2026, ACL Rolling Review (Oct. 2026, Jan. 2027), ICLR 2027, WWW 2027, COLING 2027, NAACL 2027, ACL 2027, CVPR 2027.
</li>
<li>
<strong>Journal Reviewer</strong>: Expert Systems. 
</li>
</ul>

<p><strong>Talks</strong></p>

- ***2026.11.21***: <a href="https://panshi-forum.tashan.ac.cn/">中国科学院大学2026研究生论坛 · 磐石AI4S学科交叉分论坛</a>. **Towards IP Intelligence: 面向知识产权全生命周期的大模型与智能体研究**. **(Outstanding Oral Presentation Award)**
- ***2024.12.09***: 大连理工大学厚德书院科创座谈会. <a href="https://mp.weixin.qq.com/s/fuMAmP7zYZMMlxLAlxJx0w">Link</a>
- ***2024.11.20***: 大连理工大学“挑战杯“经验分享会. <a href="https://mp.weixin.qq.com/s/r1-7V-a5C7FR-fPE6hJNQQ">Link</a>

<p><strong>Mentees & Advisees</strong></p>

- ***2026***: Three students.
  - Hongbo Wang (王宏波), 攻读硕士研究生；去向：中国科学院深圳先进技术研究院, SIAT-NLP
  - Xinyi Chen (陈欣宜), 攻读硕士研究生；去向：中国科学院软件研究所, 中文信息处理实验室
  - Haoran Hu (胡浩然), 攻读硕士研究生；去向：中国科学技术大学

# 💻 Internships
- ***2026.06 - 2026.12***: Ubiquant, iQuest, Beijing
- ***2025.10 - 2026.03***: Tongyi Lab, Alibaba, Beijing
- ***2022.12 - 2025.09***: DUTIR, Dalian

<div style="width: 300px; height: auto;">
  <script type="text/javascript" id="clustrmaps" 
    src="//clustrmaps.com/map_v2.js?d=1J0Kg5XE2qpaBmH0VRGPD-8rXYQu5zUhIvPZUdSitXg&cl=ffffff&w=a">
  </script>
</div>

Updated at November, 2026. ![](https://komarev.com/ghpvc/?username=QiYao-Wang&color=brightgreen)


<script>
    // Dynamically count competition awards by keywords
    function countAwards() {
        var container = document.getElementById('competition-awards-list');
        if (!container) return;
        var items = container.querySelectorAll('li');
        var national = 0, provincial = 0;
        for (var i = 0; i < items.length; i++) {
            var text = items[i].textContent;
            var m = text.match(/\u00d7\s*(\d+)/);
            var mult = m ? parseInt(m[1]) : 1;
            if (text.indexOf('National level') !== -1) {
                national += mult;
            } else if (text.indexOf('Province') !== -1 || text.indexOf('Provincial') !== -1 || text.indexOf('Regional') !== -1) {
                provincial += mult;
            }
        }
        var el = document.getElementById('award-counts');
        if (el) {
            el.innerHTML = 'National: <strong style="color:#2c3e50;">' + national + '</strong> &nbsp;|&nbsp; Provincial: <strong style="color:#2c3e50;">' + provincial + '</strong>';
        }
    }
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', countAwards);
    } else {
        countAwards();
    }
</script>
