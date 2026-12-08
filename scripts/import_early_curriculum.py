"""One-time import of reviewed Sections 1–10 into the shared content format.
Existing JSON is never overwritten; subsequent edits use the canonical records.
"""
import json
from pathlib import Path
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]
def pair_html(section):
 return [''.join(str(c) for c in section.select_one(f'.bilingual > [lang={lang}] .lang-block').contents) for lang in ('en','es')]
for sec in range(1,11):
 target=ROOT/f'content/learn-section-{sec}.json'
 if target.exists():continue
 rows=[]
 for n in range(1,33):
  p=BeautifulSoup((ROOT/f'lessons/s{sec:02}-l{n:02}.html').read_text(),'html.parser');sections=p.select('.lesson-section')
  questions=[]
  for q in p.select('.mcq-card'):
   questions.append(dict(en=q.select_one('.question-pair > [lang=en]').get_text(' ',strip=True),es=q.select_one('.question-pair > [lang=es]').get_text(' ',strip=True),options=[[o.select_one(f'[lang={l}]').get_text(' ',strip=True) for l in ('en','es')] for o in q.select('.choice-text')],correct=q['data-correct'],explanation=[q.select_one(f'.answer-body .bilingual > [lang={l}]').get_text(' ',strip=True) for l in ('en','es')]))
  sources=[dict(url=a['href'],en=a.select_one('[lang=en]').get_text(' ',strip=True),es=a.select_one('[lang=es]').get_text(' ',strip=True).removeprefix('/').strip()) for a in p.select('.sources a')]
  rows.append(dict(section=sec,lesson=n,title=[p.h1.get_text(strip=True),p.select_one('.title-es').get_text(strip=True)],lecture=pair_html(sections[0]),application=pair_html(sections[1]),questions=questions,sources=sources))
 target.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(f'Imported {sec}: {len(rows)} lessons')
