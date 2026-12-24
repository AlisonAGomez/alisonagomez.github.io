from pathlib import Path
from html.parser import HTMLParser
import hashlib,json
from urllib.parse import urlsplit,unquote
R=Path(__file__).resolve().parents[1]
class P(HTMLParser):
 def __init__(self): super().__init__(); self.refs=[]; self.ids=set(); self.cards=0
 def handle_starttag(self,t,a):
  a=dict(a)
  if 'id' in a: assert a['id'] not in self.ids; self.ids.add(a['id'])
  if t=='article' and 'project-card' in a.get('class',''): self.cards+=1
  self.refs.extend(a[k] for k in ('href','src') if k in a)
for f in [R/'projetos.html',* (R/'projetos').glob('*.html')]:
 p=P();p.feed(f.read_text('utf-8'))
 if f.name=='projetos.html': assert p.cards==7
 for ref in p.refs:
  u=urlsplit(ref)
  if not u.scheme and u.path: assert (f.parent/unquote(u.path)).exists(),(f,ref)
reports=json.loads((R/'assets/reports/reports.json').read_text('utf-8')); assert len(reports)==4
for x in reports:
 for k in ('pdf','preview','detailUrl'): assert (R/x[k]).is_file()
assert (R/'assets/docs/sinalyx/tcc.pdf').is_file()
print('PASS: 7 cards, 4 relatórios, links locais e IDs das páginas V4 verificadas')
