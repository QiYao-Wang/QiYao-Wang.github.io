from pathlib import Path
from lxml import html,etree
import json,re,html as esc
BASE=Path(__file__).parent
OUT=BASE.parent
chapter_ids=['introduction','preliminaries','rl-training','improved-rl','reasoning','agents','multimodal','conclusion','systems','references']
titles=['引言','基础：LLM 与 RL','理解 LLM 训练中的 RL','面向 LLM 的 RL 改进','用于推理的 RL','智能体 RL','多模态 RL','结论与未来方向','附录：系统与数据集','参考文献']
files={k:(f'chapter-{i+1:02d}.html' if i<8 else k+'.html') for i,k in enumerate(chapter_ids)}
sections={};counts={};owners={}
for f in BASE.glob('*.zh.json'):
 stem=f.name.removesuffix('.zh.json');src=html.fromstring((BASE/(stem+'.html')).read_text());values=json.loads(f.read_text()); records=json.loads((BASE/(stem+'.json')).read_text())
 assert len(values)==len(records),stem
 for e in list(src.xpath('//*[@data-translation-key]')):
  key=e.get('data-translation-key');value=values[key];original=' '.join(e.text_content().split())
  if value==original:continue # Retain original math markup and bibliographic metadata.
  anchors=[(a.text_content(),dict(a.attrib)) for a in e.xpath('.//a')]
  encoded=esc.escape(value)
  for label,attrs in anchors:
   needle=esc.escape(' '.join(label.split()))
   if needle in encoded:
    replacement='<a '+ ' '.join(f'{k}="{esc.escape(v,quote=True)}"' for k,v in attrs.items())+'>'+needle+'</a>'
    encoded=encoded.replace(needle,replacement,1)
   else:
    # Rare named resource link whose translated label changed: retain accessible source link.
    encoded+=' <a href="'+esc.escape(attrs['href'],quote=True)+'" class="source-link">'+esc.escape(label)+'</a>'
  for child in list(e):e.remove(child)
  e.text=None
  frag=html.fragment_fromstring(encoded,create_parent='div');e.text=frag.text
  for child in list(frag):e.append(child)
 for e in src.xpath('//*[@data-translation-key]'):e.attrib.pop('data-translation-key',None)
 sections[stem]=src
 counts[stem]={'units':len(records),'figures':len(src.xpath('.//figure')),'images':len(src.xpath('.//img')),'tables':len(src.xpath('.//table'))}
 if stem.startswith('reader-') and stem[7:] in files:
  for e in [src]+src.xpath('.//*[@id]'):
   if e.get('id'):owners[e.get('id')]=files[stem[7:]]

def links(src):
 for a in src.xpath('.//a[@href]'):
  h=a.get('href');target=h.partition('#')[2]
  if (h.startswith('#') or h.startswith('reader-en.html#')) and target in owners:a.set('href',owners[target]+'#'+target)
  elif h in ['index-en.html','reader-en.html','cheatsheet-en.html','glossary-en.html']:a.set('href',h.replace('-en',''))
  if not re.match(r'https?://',a.get('href')):a.attrib.pop('target',None)
 return etree.tostring(src,encoding='unicode',method='html')

def nav(active):
 return ''.join(f'<a class="{"active" if active==k else ""}" href="{files[k]}" '+('aria-current="page"' if active==k else '')+f'>{str(i+1)+". " if i<8 else ""}{titles[i]}</a>' for i,k in enumerate(chapter_ids))

def page(title,body,active='',toc='',english='index-en.html',pager=''):
 n=nav(active)
 return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} · RL without Tears 中文版</title><link rel="icon" href="assets/favicon/favicon-32.png"><link rel="stylesheet" href="styles.css?v=20260911"><link rel="stylesheet" href="zh.css?v=20261130-full"><link rel="stylesheet" href="vendor/katex/katex.min.css"><script defer src="vendor/katex/katex.min.js"></script><script defer src="vendor/katex/auto-render.min.js"></script><script defer src="math.js"></script></head><body><header class="topbar"><a class="brand" href="index.html">RL without Tears <small>中文</small></a><nav class="topnav" aria-label="主导航"><a href="reader.html">目录</a><a href="cheatsheet.html">公式速查</a><a href="glossary.html">术语表</a><a href="{english}">English</a><a href="/blogs/?category=tutorial">返回 Blog</a></nav></header><main class="layout"><aside class="sidebar" aria-label="章节导航"><nav class="chapter-nav">{n}</nav>{'<div class="local-toc"><p>本页目录</p>'+toc+'</div>' if toc else ''}</aside><article class="content reader-content"><details class="mobile-toc"><summary>章节与本页目录</summary><nav>{n}</nav>{toc}</details>{body}{pager}<footer class="edition">原作：Chenglong Wang、Hang Zhou、Tongran Liu、Jingbo Zhu、Tong Xiao。<a href="https://niutrans.github.io/RL-without-Tears/">原版网站</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>。本页为 Qiyao Wang 整理的非官方、AI 辅助中文翻译，沿用原版在线内容；图内英文与英文 PDF 保留。<a href="TRANSLATION.md">版本说明</a>。</footer></article></main></body></html>'''

def toc_for(src):
 result=[]
 for i,h in enumerate(src.xpath('.//h2|.//h3|.//h4')):
  if not h.get('id'):h.set('id','section-'+str(i))
  result.append(f'<a class="toc-{h.tag}" href="#{h.get("id")}">{esc.escape(h.text_content())}</a>')
 return ''.join(result)
for i,k in enumerate(chapter_ids):
 src=sections['reader-'+k];toc=toc_for(src)
 prev=f'<a href="{files[chapter_ids[i-1]]}">← 上一章：{titles[i-1]}</a>' if i else '<a href="reader.html">← 章节目录</a>'
 nxt=f'<a href="{files[chapter_ids[i+1]]}">下一章：{titles[i+1]} →</a>' if i+1<len(chapter_ids) else '<a href="reader.html">返回章节目录 →</a>'
 pager=f'<nav class="chapter-pager" aria-label="章节翻页">{prev}{nxt}</nav>'
 (OUT/files[k]).write_text(page(titles[i],links(src),k,toc,'reader-en.html#'+k,pager))
for doc in ['cheatsheet','glossary','index']:
 original=html.parse(str(OUT/(doc+'-en.html')))
 ordered=[]
 for idx,s in enumerate(original.xpath('//article/section')):
  key=doc+'-'+(s.get('id') or f'section-{idx}');ordered.append(sections[key])
 toc=''.join(toc_for(s) for s in ordered)
 body=''.join(links(s) for s in ordered)
 if doc=='index':
  body=body.replace('href="reader.html"','href="chapter-01.html"')
  body=body.replace('RL without Tears</h1>','RL without Tears</h1><p class="edition-note">原版在线教程的完整中文翻译 · 8 章独立阅读 · 附录、公式速查与术语表</p>')
 (OUT/(doc+'.html')).write_text(page({'index':'首页','glossary':'术语表','cheatsheet':'公式速查'}[doc],body,toc=toc,english=doc+'-en.html'))
body=links(sections['reader-preamble'])+'<div class="chapter-cards">'+''.join(f'<a href="{files[k]}"><span>{"第 "+str(i+1)+" 章" if i<8 else "配套资料"}</span><h2>{titles[i]}</h2><p>进入阅读 →</p></a>' for i,k in enumerate(chapter_ids))+'</div>'
redirect='<script>const chapters='+json.dumps(owners)+';const id=decodeURIComponent(location.hash.slice(1));if(chapters[id])location.replace(chapters[id]+location.hash);</script>'
(OUT/'reader.html').write_text(page('章节目录',body+redirect,english='reader-en.html'))
(OUT/'translation-coverage.json').write_text(json.dumps({'upstream_commit':'8a21b5e8004647fb8ef8775bd39d8584d9fec3ab','scope':'Full upstream HTML website, English PDFs and in-image English labels retained','sections':counts},ensure_ascii=False,indent=2))
print('Built',len(chapter_ids)+4,'pages;',sum(x['units'] for x in counts.values()),'translation units')
