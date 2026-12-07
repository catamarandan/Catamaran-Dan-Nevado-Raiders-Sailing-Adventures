"""Preserve each lesson's reviewed graph/formula panel across template rebuilds."""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_panels():
    panels = {}
    for path in sorted((ROOT / 'content').glob('learn-header-visuals-*.json')):
        panels.update(json.loads(path.read_text())['panels'])
    return panels

def apply_visuals():
    panels = load_panels()
    for name, panel in panels.items():
        path = ROOT / 'lessons' / name
        page = path.read_text()
        match = re.search(r'<header class="lesson-header">([\s\S]*?)</header>', page)
        if not match:
            raise ValueError(f'{name}: missing lesson header')
        original = match[1]
        if '<div class="lesson-heading">' in original:
            original = original.split('<div class="lesson-heading">', 1)[1].split('</div><figure class="lesson-visual">', 1)[0]
        caption = ''.join(f'<span lang="{lang}">{html.escape(text)}</span>' for lang, text in zip(('en', 'es'), panel['caption']))
        replacement = ('<header class="lesson-header"><div class="lesson-heading">' + original
            + '</div><figure class="lesson-visual">' + panel['svg']
            + '<figcaption>' + caption + '</figcaption></figure></header>')
        page = page[:match.start()] + replacement + page[match.end():]
        if page != path.read_text():
            path.write_text(page)
    return len(panels)

if __name__ == '__main__':
    print(f'Restored {apply_visuals()} header panels.')
