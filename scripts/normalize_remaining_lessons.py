"""Render reviewed bilingual curriculum records using the shared lesson template."""
import json,re,html
from pathlib import Path
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]
DATA=[ROOT/f'content/learn-section-{s}.json' for s in range(1,23)]
E=html.escape

def pair(parts):
 return '<div class="bilingual">'+''.join('<div lang="'+lang+'"><div class="language-label">'+label+'</div><div class="lang-block">'+body+'</div></div>' for lang,label,body in zip(('en','es'),('English','Español'),parts))+'</div>'

def render():
 rows=[row for path in DATA for row in json.loads(path.read_text())]
 nav=str(BeautifulSoup((ROOT/'lessons/s01-l01.html').read_text(),'html.parser').select_one('#main-nav'))
 subjects={1:('Physical Oceanography','Oceanografía física'),2:('Chemical Oceanography','Oceanografía química'),3:('Biological Oceanography','Oceanografía biológica'),4:('Geological Oceanography','Oceanografía geológica'),5:('Marine Ecology','Ecología marina'),6:('Marine Climatology','Climatología marina'),7:('Marine Acoustics','Acústica marina'),8:('Marine Geology & Geophysics','Geología y geofísica marina'),9:('Coastal & Estuarine Science','Ciencia costera y estuarina'),10:('Ocean Engineering & Technology','Ingeniería y tecnología oceánica'),11:('Marine Vertebrates','Vertebrados marinos'),12:('Marine Invertebrates','Invertebrados marinos'),13:('Marine Microbiology','Microbiología marina'),14:('Marine Botany & Phycology','Botánica marina y ficología'),15:('Marine Ethology','Etología marina'),16:('Marine Taxonomy & Systematics','Taxonomía y sistemática marina'),17:('Coral Health Assessment','Evaluación de la salud del coral'),18:('Benthic Surveys','Levantamientos bentónicos'),19:('Fish Population Surveys','Censos de poblaciones de peces'),20:('Water Quality Monitoring','Monitoreo de calidad del agua'),21:('Invasive Species Tracking','Seguimiento de especies invasoras'),22:('Long-Term Change Detection','Detección de cambios a largo plazo')}
 for r in rows:
  sec,n=r['section'],r['lesson']; name=f's{sec:02}-l{n:02}.html';en,es=r['title'];sub,subs=subjects[sec]
  title=f'S{sec:02}·L{n:02} {sub} — {en} / {es}'
  head='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+E(title)+'</title><meta name="description" content="'+E(f'{sub}: {en}. English and Spanish lesson with three practice questions.',quote=True)+'"><link rel="canonical" href="https://catamarandan.org/lessons/'+name+'"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&amp;family=DM+Sans:wght@400;500;600&amp;display=swap" rel="stylesheet"><link rel="stylesheet" href="../assets/learn-lessons.css"><script src="../assets/learn-lessons.js" defer></script></head><body data-language="both"><a class="skip-link" href="#lesson">Skip to lesson / Ir a la lección</a>'+nav
  body='<main class="card" id="lesson"><header class="lesson-header"><div class="eyebrow">Section / Sección '+f'{sec:02} · Lesson / Lección {n:02} / 32'+'</div><h1 lang="en">'+E(en)+'</h1><p class="title-es" lang="es">'+E(es)+'</p><p class="subject"><span lang="en">'+E(sub)+'</span> · <span lang="es">'+E(subs)+'</span></p></header>'
  body+='<div class="lesson-toolbar"><a href="../learn.html?section='+str(sec)+'">All 32 lessons / Las 32 lecciones</a><div class="language-buttons" role="group" aria-label="Language / Idioma"><button data-language-choice="both" aria-pressed="true">EN + ES</button><button data-language-choice="en" aria-pressed="false">English</button><button data-language-choice="es" aria-pressed="false">Español</button></div></div>'
  for heading,key in [('Lesson / Lección','lecture'),('Application / Aplicación','application')]:body+='<section class="lesson-section"><h2>'+heading+'</h2>'+pair(r[key])+'</section>'
  body+='<section class="lesson-section"><h2>Practice — 3 questions / Práctica — 3 preguntas</h2>'
  for i,q in enumerate(r['questions'],1):
   body+='<div class="mcq-card" data-correct="'+q['correct']+'"><div class="mcq-num">QUESTION '+str(i)+' / PREGUNTA '+str(i)+'</div><div class="bilingual question-pair"><div lang="en">'+E(q['en'])+'</div><div lang="es">'+E(q['es'])+'</div></div><ul class="mcq-options">'
   for letter,option in zip('ABCD',q['options']):body+='<li><label class="choice"><input type="radio" name="q'+str(i)+'" value="'+letter+'" aria-label="'+letter+'"><span class="choice-letter">'+letter+'.</span><span class="choice-text"><span lang="en">'+E(option[0])+'</span><span lang="es">'+E(option[1])+'</span></span></label></li>'
   body+='</ul><button class="check-answer" type="button">Check / Comprobar</button><p class="question-feedback" role="status" aria-live="polite"></p><details class="answer-key"><summary>Show answer / Ver respuesta</summary><div class="answer-body"><p>Answer / Respuesta: <span class="answer-letter">'+q['correct']+'</span></p><div class="bilingual"><div lang="en"><p>'+E(q['explanation'][0])+'</p></div><div lang="es"><p>'+E(q['explanation'][1])+'</p></div></div></div></details></div>'
  body+='</section><section class="lesson-section sources"><h2>Further reading / Lecturas complementarias</h2><ul>'
  for src in r['sources']:body+='<li><a href="'+E(src['url'],quote=True)+'" target="_blank" rel="noopener noreferrer"><span lang="en">'+E(src['en'])+'</span><span lang="es"> / '+E(src['es'])+'</span></a></li>'
  prev=f's{sec:02}-l{n-1:02}.html' if n>1 else f'../learn.html?section={sec}'
  nex=f's{sec:02}-l{n+1:02}.html' if n<32 else f'../learn.html?section={sec}'
  body+='</ul></section><nav class="lesson-navigation" aria-label="Lesson navigation / Navegación de lecciones"><a href="'+prev+'">← Previous / Anterior</a><a href="'+nex+'">'+('Next / Siguiente →' if n<32 else 'Section overview / Resumen de la sección')+'</a></nav><footer class="lesson-footer">Catamaran Dan · Learn Along With Me / Aprende Conmigo<br>Section / Sección '+f'{sec:02} · Lesson / Lección {n:02} of / de 32'+'</footer></main></body></html>\n'
  (ROOT/'lessons'/name).write_text(head+body)
 # Keep the curriculum titles and Spanish labels aligned with each actual lesson.
 page=(ROOT/'learn.html').read_text()
 manifest=json.loads(re.search(r'const SECTION_LESSONS = (.*);',page).group(1))
 topics=json.loads(re.search(r'const LESSON_TOPIC_ES = (.*);',page).group(1))
 for r in rows:
  sec,n=r['section'],r['lesson'];name=f's{sec:02}-l{n:02}.html'
  manifest.setdefault(str(sec),[[f's{sec:02}-l{i:02}.html',''] for i in range(1,33)])
  manifest[str(sec)][n-1]=[name,subjects[sec][0]+' — '+r['title'][0]]
  topics[name]=r['title'][1]
 page=re.sub(r'const SECTION_LESSONS = .*;',lambda m:'const SECTION_LESSONS = '+json.dumps(manifest,ensure_ascii=False)+';',page,count=1)
 page=re.sub(r'const LESSON_TOPIC_ES = .*;',lambda m:'const LESSON_TOPIC_ES = '+json.dumps(topics,ensure_ascii=False)+';',page,count=1)
 # Completion status and section titles use the same canonical subject labels.
 for sec,(en,es) in subjects.items():
  pattern=r'(\{id:'+str(sec)+r', num:[^,]+, )title:.*?, title_es:.*?, (category:.*?published:)(?:true|false)(\})'
  page=re.sub(pattern,lambda m:m[1]+'title:'+json.dumps(en,ensure_ascii=False)+', title_es:'+json.dumps(es,ensure_ascii=False)+', '+m[2]+'true'+m[3],page,count=1)
 (ROOT/'learn.html').write_text(page)
 from lesson_visuals import apply_visuals
 apply_visuals()
if __name__=='__main__':
 render()
