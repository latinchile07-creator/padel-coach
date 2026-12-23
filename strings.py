"""Every English sentence the app shows, in order. build.py uses it to check translations."""
import json, re
from html.parser import HTMLParser

class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.skip = 0; self.out = []
    def handle_starttag(self, tag, a):
        if tag in ('script', 'style', 'title'): self.skip += 1
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'title'): self.skip -= 1
    def handle_data(self, d):
        if not self.skip and re.search('[A-Za-z]', d): self.out.append(d.strip())

def strings(d):
    page = (d / 'index.html').read_text()
    t = Text(); t.feed(page)
    out = [x for x in t.out if x != 'Read the Glass']
    out += [x.replace("\\'", "'") for x in re.findall(r"\btr\('((?:[^'\\]|\\.)*)'", page)]
    out += re.findall(r"\$\{H\('([^']+)'\)\}", page) + re.findall(r"T\([^()]*,'([A-Z][^']+)'\)", page) + [re.search(r"N0='([^']+)'", page)[1]]
    out += ['Padel court from above, showing player positions and ball path', 'You', 'Mate', 'Opp']
    out += re.findall(r"'([^']+)'", re.search(r"\$\('presets'\)\.innerHTML=\[(.*?)\]", page)[1])
    for x in json.loads((d / 'tactics.json').read_text()):
        out += [x['name'], x['why'], *[s['text'] for s in x['steps']], *x['cues'], x['drill'], x['aim']]
    for x in json.loads((d / 'puzzles.json').read_text()):
        out += [x['question'], *[y for o in x['options'] for y in (o[0], o[3])], *([x['source']['match']] if x.get('source') else [])]
    for x in json.loads((d / 'shots.json').read_text()):
        out += [x['name'], x['what'], *x['when'], x['avoid'], *x['tips'], x['mistake'], *[s[1] for s in x['steps']]]
    return list(dict.fromkeys(out))

def spoken(d):
    """The English sentences the app reads aloud, each needing a recording in every language."""
    out = ['A', 'B', 'C', 'Not the best choice. This one will come back.', 'Correct.', 'When to use it', 'Tips', re.search(r'id="bnc"[^>]*>([^<]+)', (d / 'index.html').read_text())[1]]
    load = lambda f: json.loads((d / f).read_text())
    for x in load('tactics.json'): out += [x['name'], x['why'], *[s['text'] for s in x['steps']]]
    for x in load('puzzles.json'): out += [x['question'], *[y for o in x['options'] for y in (o[0], o[3])]]
    for x in load('shots.json'): out += [x['name'], x['what'], *x['when'], *x['tips'], *[s[1] for s in x['steps']]]
    return list(dict.fromkeys(out))
