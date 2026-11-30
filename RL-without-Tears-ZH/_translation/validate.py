from pathlib import Path
from lxml import html
from collections import Counter
import re,json
B=Path(__file__).parent;O=B.parent
errors=[]
for f in B.glob('*.zh.json'):
 name=f.name.removesuffix('.zh.json');records=json.loads((B/(name+'.json')).read_text());d=json.loads(f.read_text())
 for r in records:
  # Formula contents are not part of translation; compare in order.
  pattern=r'\\\((.*?)\\\)|\\\[(.*?)\\\]'
  a=re.findall(pattern,r['text'],re.S);b=re.findall(pattern,d[r['id']],re.S)
  if Counter(a)!=Counter(b): errors.append(('math mismatch',r['id'],a,b))
for i,name in enumerate(['introduction','preliminaries','rl-training','improved-rl','reasoning','agents','multimodal','conclusion','systems','references']):
 file=f'chapter-{i+1:02d}.html' if i<8 else name+'.html'
 src=html.fromstring((B/('reader-'+name+'.html')).read_text());dst=html.parse(str(O/file)).xpath('//article/section')[0]
 def block_math(e):
  return Counter(re.sub(r'\s+', '', x) for x in re.findall(r'\\\[(.*?)\\\]', e.text_content(), re.S))
 if block_math(src)!=block_math(dst):errors.append(('display formulas',name))
 for xp in ['.//img','.//figure','.//table','.//tr','.//h3','.//h4']:
  if len(src.xpath(xp))!=len(dst.xpath(xp)):errors.append(('structure',name,xp))
for f in O.glob('*.html'):
 if '-en' in f.name:continue
 doc=html.parse(str(f))
 for e in doc.xpath('//*[@href or @src]'):
  url=e.get('href') or e.get('src')
  if url.startswith(('http','mailto:','data:','/')):continue
  path,_,anchor=url.partition('#');path=path.partition('?')[0];target=O/path if path else f
  if not target.exists():errors.append(('missing file',f.name,url));continue
  if anchor and target.suffix=='.html':
   ids=html.parse(str(target)).xpath('//*[@id]/@id')
   if anchor not in ids:errors.append(('missing anchor',f.name,url))
print(json.dumps(errors,ensure_ascii=False,indent=2));print('errors',len(errors))
