"""Check the published curriculum's shared page contract.

Run with Python 3 and beautifulsoup4. This validates structure and known
regressions; it is not a substitute for scientific or translation review.
"""
import json
import re
import xml.etree.ElementTree as ET
from lesson_visuals import load_panels
from pathlib import Path
from collections import Counter
from urllib.parse import urlsplit
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = (*range(1, 13), 17, 21)
page = (ROOT / 'learn.html').read_text()
manifest = json.loads(re.search(r'const SECTION_LESSONS = (.*);', page).group(1))
spanish = json.loads(re.search(r'const LESSON_TOPIC_ES = (.*);', page).group(1))
panels = load_panels()
errors = []
fingerprints = {}
counts = Counter()

def check(ok, name, message):
    if not ok:
        errors.append(f'{name}: {message}')

for section in SECTIONS:
    check(len(manifest[str(section)]) == 32, str(section), '32 index entries')
    for lesson in range(1, 33):
        name = f's{section:02}-l{lesson:02}.html'
        path = ROOT / 'lessons' / name
        soup = BeautifulSoup(path.read_text(), 'html.parser')
        check(len(soup.select('.lesson-header .lesson-visual svg')) == 1, name, 'one header graph or formula')
        check(name in panels, name, 'persistent visual source')
        if name in panels:
            ET.fromstring(panels[name]['svg'])
            check(panels[name]['svg'] in path.read_text(), name, 'reviewed visual matches source')
        check(len(soup.select('h1[lang=en]')) == 1, name, 'English heading')
        check(len(soup.select('.title-es[lang=es]')) == 1, name, 'Spanish heading')
        check(soup.select_one('.title-es').get_text(strip=True) == spanish.get(name), name, 'Spanish index title')
        check(manifest[str(section)][lesson-1][0] == name, name, 'index order')
        check(manifest[str(section)][lesson-1][1].endswith(soup.h1.get_text(strip=True)), name, 'English index title')
        check(soup.select_one('link[rel=canonical]')['href'] == f'https://catamarandan.org/lessons/{name}', name, 'canonical URL')
        check(len(soup.select('link[href="../assets/learn-lessons.css"]')) == 1, name, 'shared stylesheet')
        check(len(soup.select('script[src="../assets/learn-lessons.js"]')) == 1, name, 'shared behavior')
        check({x['data-language-choice'] for x in soup.select('[data-language-choice]')} == {'en','es','both'}, name, 'language controls')
        headings = [x.get_text(strip=True) for x in soup.select('.lesson-section > h2')]
        check(headings == ['Lesson / Lección','Application / Aplicación','Practice — 3 questions / Práctica — 3 preguntas','Further reading / Lecturas complementarias'], name, 'shared section order')
        for block in soup.select('.bilingual'):
            check(all(block.select_one(f':scope > [lang={lang}]') and block.select_one(f':scope > [lang={lang}]').get_text(strip=True) for lang in ('en','es')), name, 'nonempty bilingual block')
        cards = soup.select('.mcq-card')
        check(len(cards) == 3, name, 'three questions')
        for i, card in enumerate(cards, 1):
            correct = card.get('data-correct')
            check(correct in 'ABCD', name, f'question {i} correct key')
            check(card.select_one('.answer-letter').get_text(strip=True) == correct, name, f'question {i} explanation key')
            inputs = card.select('input[type=radio]')
            check([x['value'] for x in inputs] == list('ABCD'), name, f'question {i} four choices')
            check(all(x['name'] == f'q{i}' for x in inputs), name, f'question {i} radio group')
            check(len(card.select('.choice-text [lang=en]')) == len(card.select('.choice-text [lang=es]')) == 4, name, f'question {i} translated options')
            check(len(card.select('.check-answer')) == len(card.select('.answer-key')) == 1, name, f'question {i} controls')
        check(bool(soup.select('.sources a[href^="https://"]')), name, 'reference links')
        check(all(a.select_one('[lang=en]') and a.select_one('[lang=es]') for a in soup.select('.sources a')), name, 'translated reference labels')
        for a in soup.select('.lesson-navigation a, .lesson-toolbar > a'):
            check((path.parent / urlsplit(a['href']).path).resolve().exists(), name, f'local link {a["href"]}')
        nav = soup.select('.lesson-navigation a')
        check(len(nav) == 2, name, 'previous and next links')
        expected = [f's{section:02}-l{lesson-1:02}.html' if lesson > 1 else f'../learn.html?section={section}', f's{section:02}-l{lesson+1:02}.html' if lesson < 32 else f'../learn.html?section={section}']
        check([a['href'] for a in nav] == expected, name, 'navigation sequence')
        core = soup.select_one('.lesson-section .bilingual').get_text(' ', strip=True)
        check(core not in fingerprints, name, f'duplicate lesson of {fingerprints.get(core)}')
        fingerprints[core] = name
        counts['pages'] += 1
        counts['questions'] += len(cards)

regressions = {
    's10-l01.html': ['diez veces la presión atmosférica por cada mil metros'],
    's07-l02.html': ['every acoustic measurement is a ratio', 'Report signal-to-noise, not raw level'],
    's17-l20.html': ['muestreadados'],
    's21-l11.html': ['Absence data are needed'],
    's21-l25.html': ['<h1 lang="en">Restoration</h1>'],
}
for name, phrases in regressions.items():
    text = (ROOT / 'lessons' / name).read_text()
    for phrase in phrases:
        check(phrase not in text, name, f'regression: {phrase}')
if errors:
    raise SystemExit('\n'.join(errors))
print(f"PASS: {counts['pages']} lessons, {counts['questions']} questions, {len(SECTIONS)} sections; titles, bilingual blocks, templates, header visuals, answer keys, references, navigation, and content regressions.")
