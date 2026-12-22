"""Run with Python 3 to rebuild the static tutorial."""
import json
from hashlib import sha256
from html import escape
from pathlib import Path

src = Path(__file__).resolve().parent
root = src.parent
style_version = sha256((root/'style.css').read_bytes()).hexdigest()[:12]
materials = json.loads((src/'materials.json').read_text())
course = 'https://joonspk-research.github.io/cs222-fall24/index.html'
name = 'AI Agents and Simulation'
lessons = [s.strip().splitlines() for s in (src/'lessons.txt').read_text().split('@') if s.strip()]
groups = {1:'模拟的基础',4:'智能体与环境',7:'评估与个体建模',10:'社会系统与表示',13:'局限与展望',15:'嘉宾讲座 · 论文导读'}

def url(i):
    return f'chapter-{i:02}.html' if i else 'index.html'

def number(i):
    return f'{i:02}' if i<=14 else f'G{i-14}'

def anchor(href, label):
    return f'<a href="{escape(href)}">{label}</a>'

def catalog(current, expanded=False):
    result = ''
    for i,(title,lead,*_) in enumerate(lessons,1):
        if i in groups:
            result += f'<h2>{groups[i]}</h2>'
        active = ' aria-current="page"' if i==current else ''
        desc = f'<small>{lead}</small>' if expanded else ''
        result += f'<a href="{url(i)}"{active}><b>{number(i)}</b><span>{title}{desc}</span></a>'
    return result

def body(i):
    title, lead, *lines = lessons[i-1]
    en, pdf, readings = materials[i-1]
    label = '第 '+str(i)+' 讲' if i<=14 else '嘉宾讲座 · 论文导读'
    link = anchor(pdf,'原课件 ↗' if i<=14 else '讲者主页 ↗')
    out = f'<div class="meta">{label}　/　CS 222　·　2024 {link}</div><h1>{title}</h1><div class="en">{en}</div><p class="lead">{lead}</p>'
    if i>14:
        out+='<small>官网未列出本讲课件。以下依据指定论文组织，示例和思考题由本站编写。</small>'
    headings = [line.split(' ',1)[1] for line in lines if line.startswith('#')]
    links = '\n'.join(
        f'<li><a href="#part-{j}">{escape(text)}</a></li>'
        for j, text in enumerate(headings, 1)
    )
    out += f'<section class="outline" aria-labelledby="outline-title"><h2 id="outline-title">本讲路线</h2>\n<ol>\n{links}\n</ol></section>'
    section = 0
    table = False
    for line in lines:
        k,s=line[0],line[1:]
        if table and k!='|':
            out+='</table></div>'
            table=False
        if k=='#':
            page, heading = s.split(' ',1)
            ref = '' if page=='-' else anchor(pdf+'#page='+page.split('-')[0], 'pp. '+page.replace('-','–')+' ↗')
            section += 1
            out+=f'<h2 id="part-{section}">{heading}{ref}</h2>'
        elif line.startswith(('<h3>', '<details ')):
            out+=line
        elif k=='=':
            out+='<div class="formula">'+'<br>'.join(s.split('|'))+'</div>'
        elif k=='|':
            tag='td' if table else 'th'
            if not table:
                columns = len(s.split('/'))
                out+='<div class="wrap"><table>'
                table=True
            out+='<tr>'+''.join(f'<{tag}>{cell}</{tag}>' for cell in s.split('/',columns-1))+'</tr>'
        elif k=='>':
            caption, text=s.split('|',1)
            out+=f'<aside><b>{caption}</b>{text}</aside>'
        elif k=='!':
            out+=(src/(s+'.html')).read_text()
        elif k=='?':
            q,a=s.split('|',1)
            out+=f'<details class="quiz"><summary>自测　{q}</summary><p>{a}</p></details>'
        elif k=='+':
            out+=f'<h2>对照阅读</h2><p>{s}</p><ol>'
            for text,href in readings:
                out+='<li>'+anchor(href,escape(text))+'</li>'
            out+='</ol>'
        else:
            out+=f'<p>{line}</p>'
    prev=anchor(url(i-1),'← '+(lessons[i-2][0] if i>1 else '教程首页'))
    nxt=anchor(url(i+1),lessons[i][0]+' →') if i<len(lessons) else anchor(url(0),'回到目录 ↑')
    return out+f'<footer>{prev}{nxt}</footer>'

intro=f'''<div class="meta">中文学习教程　 /　 STANFORD CS 222　 ·　 FALL 2024</div>
<h1>{name}</h1>
<p class="lead">只给咖啡馆店主一个举办聚会的念头，消息如何传开？谁会赴约？当模拟给出一份名单，我们又凭什么相信它？</p>
<div class="flow"><span>个体<small>经历与决策</small></span>→<span>互动<small>环境与关系</small></span>→<span>总体<small>模式与检验</small></span></div>
<p>本教程按 Joon Sung Park 的 {anchor(course,'Stanford CS 222 课程表')} 与 14 份公开课件编写。点击小节标题旁的页码可直达原课件。每讲附自测，有指定阅读的章节还提供原文或出版页链接。两场嘉宾讲座另作论文导读。</p>
<small>本站独立整理。文中的简化推演、交互算例和自测用于解释机制，研究数据另标出处。阅读链接指向课程所列版本或出版页，部分全文可能需要机构权限。</small>
<p><a class="start" href="{url(1)}">从第 1 讲开始　→</a></p>'''
for i in range(len(lessons)+1):
    title,desc = (lessons[i-1][:2] if i else ('智能体与模拟','从个体行为到社会模拟，按 Stanford CS 222 课件编排的中文教程。'))
    content = body(i) if i else intro+'<div class="catalog">'+catalog(i,True)+'</div>'
    nav = catalog(i)
    extra = ''
    if i == 2:
        for file in ('schelling.css', 'schelling.js'):
            version = sha256((root/file).read_bytes()).hexdigest()[:12]
            asset = f'{file}?v={version}'
            extra += (f'<link rel="stylesheet" href="{asset}">' if file.endswith('css')
                      else f'<script defer src="{asset}"></script>')
    page=f'''<!doctype html>
<html lang="zh-CN"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · {name}</title><meta name="description" content="{escape(desc)}">
<link rel="stylesheet" href="style.css?v={style_version}"><script defer src="reader.js"></script>{extra}</head>
<body><a class="skip" href="#main">跳到正文</a>
<header><a href="index.html">AI Agents <em>and Simulation</em></a>{anchor('/blogs/?category=tutorial','← 学习教程')}</header>
<div class="layout"><nav aria-label="章节目录">{nav}</nav>
<main id="main"><details class="menu"><summary>章节目录</summary>{nav}</details>
{content}
</main></div></body></html>'''
    (root/url(i)).write_text(page)
