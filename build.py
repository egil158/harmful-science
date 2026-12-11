"""Build the claim-only archive from CSV; no external dependencies."""
import csv, html, re
from pathlib import Path
from collections import Counter
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parent
E=lambda s: html.escape(str(s),quote=True)
with (ROOT/'cases.csv').open(encoding='utf-8-sig',newline='') as f:
    rows=list(csv.DictReader(f))
with (ROOT/'categories.csv').open(encoding='utf-8-sig',newline='') as f:
    categories=[r['category'] for r in csv.DictReader(f)]
def start_year(value):
    value=value.strip()
    century=re.match(r'^(\d+)(?:st|nd|rd|th) century',value)
    if century: return (int(century.group(1))-1)*100
    year=re.match(r'^(\d{4})',value)
    if year: return int(year.group(1))
    raise ValueError(f'Unrecognized year: {value}')
rows.sort(key=lambda r: start_year(r['year']))
counts=Counter(); seen=set(); entries=[]; top_count=0
for r in rows:
    key=r['id']; category=r['category'].strip()
    if key in seen or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',key): raise ValueError(f'Invalid ID: {key}')
    if category not in categories: raise ValueError(f'Exactly one valid category required: {key} ({category})')
    if not r['claim'].strip() or not r['title'].strip(): raise ValueError(f'Missing claim: {key}')
    seen.add(key); counts[category]+=1
    source=r['representative_source'].strip()
    if source not in r['sources'].split(' | '): raise ValueError(f'Representative source not in source list: {key}')
    label,url=source.split('::',1)
    if urlsplit(url).scheme!='https' or not urlsplit(url).netloc: raise ValueError(f'Invalid URL: {key}')
    featured=r["featured"] == "1"
    top_count+=int(featured)
    entries.append(f'<li class="case" id="{E(key)}" data-category="{E(category)}" data-featured="{int(featured)}"{ "" if featured else " hidden" }><a class="claim" href="{E(url)}" target="_blank" rel="noopener noreferrer" title="{E(label)}">{E(r["title"])} <span class="year">({E(r["year"])})</span></a></li>')
buttons=''.join(f'<button type="button" data-category="{E(cat)}" aria-pressed="{str(cat=="Top").lower()}">{E(cat)} <span>{n}</span></button>' for cat,n in [('Top',top_count),('All',len(rows)),*((c,counts[c]) for c in categories)])
t=(ROOT/'page.tmpl').read_text(encoding='utf-8')
for key,value in {'CATEGORIES':buttons,'CLAIMS':'\n'.join(entries),'COUNT':str(top_count)}.items():
    marker='__'+key+'__'
    assert t.count(marker)==1,marker
    t=t.replace(marker,value)
(ROOT/'index.html').write_text(t,encoding='utf-8')
print(f'Built {len(rows)} claims across {len(categories)} fields.')
