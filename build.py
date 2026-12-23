"""Builds the phone app in docs/ (what GitHub Pages serves) from index.html and puzzles.json. Run after changing either: python3 build.py"""
import json, pathlib, re, shutil
from strings import spoken, strings
d = pathlib.Path(__file__).parent
page = (d / 'index.html').read_text()
skills = {t['id'] for t in json.loads((d / 'tactics.json').read_text())}
seen = set()
for p in json.loads((d / 'puzzles.json').read_text()):
    i = p['id']
    assert re.fullmatch(r'[\w-]+', i) and i not in seen, f'{i}: bad or repeated id'
    seen.add(i)
    assert p['skill'] in skills, f"{i}: unknown skill {p['skill']}"
    assert len(p['players']) == 8 and len(p['from']) == 2 and len(p['options']) == 3, f'{i}: wrong shape'
    if 'play' in p:
        assert len(p['play']) == 3 and all(p['play']), f'{i}: play needs beats for all three options'
        for x in sum(p['play'], []):
            v = x.get('ball', []) + sum(x.get('to', {}).values(), [])
            assert len(v) % 2 == 0 and set(x.get('to', {})) <= set('0123') and all(0 <= n <= (10 if j % 2 else 20) for j, n in enumerate(v)), f'{i}: bad play'
    pts = [p['players'], p['ball'] or [], p['from'], *[o[1:3] for o in p['options']]]
    assert all(0 <= v <= (10 if n % 2 else 20) for a in pts for n, v in enumerate(a)), f'{i}: off the court'
page, n = re.subn(r'<link rel="stylesheet" href="https://fonts[^>]*>', '''<meta name="theme-color" content="#0c4fb5"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Read the Glass">
<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-180.png"><link rel="stylesheet" href="fonts/fonts.css">
<script>self.PADEL_APP=true;addEventListener('beforeinstallprompt',e=>{e.preventDefault();self.PADEL_PROMPT=e});navigator.serviceWorker?.register('sw.js').catch(()=>{})</script>''', page)
assert n == 1
(d / 'docs/index.html').write_text(page)
shutil.copy(d / 'puzzles.json', d / 'docs/puzzles.json')
for f in ('tactics.json', 'shots.json'): shutil.copy(d / f, d / 'docs' / f)
shutil.copytree(d / 'lang', d / 'docs/lang', dirs_exist_ok=True)
print(len(seen), 'puzzles')
english = strings(d)
for f in sorted((d / 'lang').glob('*.json')):
    words = json.loads(f.read_text())
    marks = lambda x: sorted(re.findall(r'\{\w+\}', x))
    for k, v in words.items():
        assert marks(k) == marks(v), f'{f.name}: placeholders differ in {k!r}'
    missing = [x for x in english if x not in words]
    print(f.name, f'{len(english) - len(missing)} of {len(english)} translated')
    for x in missing: print('   missing:', x)
for f in sorted((d / 'docs/audio').glob('*.json')):
    clips = json.loads(f.read_text())
    words = {} if f.stem == 'en' else json.loads((d / 'lang' / f.name).read_text())
    for pack in {c[0] for c in clips.values()}: assert (f.parent / f'{f.stem}-{pack}.mp3').exists(), f'{f.name}: no recording {pack}'
    silent = [x for x in spoken(d) if words.get(x, x) not in clips]
    print('voice', f.stem, f'{len(silent)} not recorded')
    for x in silent: print('   not recorded:', x)
