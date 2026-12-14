#!/usr/bin/env python3
"""Build the G3 math Q4 record list (3.12.02-3.15.04): Opti notes, Learn video, key words. No network."""
import re, json, glob, os, sys, importlib.util
from html.parser import HTMLParser
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SB = os.path.join(ROOT, 'tools', 'storybook')
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack = []; s.cur = None; s.depth = 0; s.out = {}; s.buf = []; s.skip = 0
    def handle_starttag(s, tag, a):
        a = dict(a)
        if s.cur is None:
            if tag == 'div' and 'sb-opti' in (a.get('class') or '').split() and a.get('data-slot'):
                s.cur = a['data-slot']; s.depth = 1; s.buf = []
        else:
            if tag == 'div': s.depth += 1
            if tag in ('script', 'style'): s.skip += 1
    def handle_endtag(s, tag):
        if s.cur is None: return
        if tag in ('script', 'style') and s.skip: s.skip -= 1
        if tag == 'div':
            s.depth -= 1
            if s.depth == 0:
                s.out[s.cur] = re.sub(r'\s+', ' ', ''.join(s.buf)).strip(); s.cur = None
    def handle_data(s, d):
        if s.cur is not None and not s.skip: s.buf.append(d)
SLOTS = ['warm-1','think-1','think-done','learn-1','practice-1','own-1','swyk-1','end-1']
def lesson_files():
    for u, n in [(12, range(2, 8)), (13, range(1, 8)), (14, range(1, 6)), (15, range(1, 5))]:
        for l in n:
            f = glob.glob(os.path.join(ROOT, 'math-lesson-3-%02d-%02d-*.html' % (u, l)))
            yield u, l, f[0]
def video(u, l):
    if u == 12:
        src = open(os.path.join(SB, 'est12%02d.py' % l), encoding='utf8').read().split('WD, SENT')[0]
        ns = {}; exec(src.split('import json')[1], ns); d = ns['secs']
        return {'vid-open': d['vid-open'], 'vid-math': ' '.join(d['vid-math']), 'vid-close': d['vid-close']}
    if u == 15:
        src = open(os.path.join(SB, 'est15.py'), encoding='utf8').read()
        ns = {}; exec(src.split('L = {')[0].split('import json')[1] + 'L = {' + src.split('L = {')[1].split('\nfor k, d in L.items')[0], ns)
        d = ns['L']['%02d' % l]
        return {'vid-open': d['open'], 'vid-math': ' '.join(d['math']), 'vid-close': d['close']}
    return None
def build():
    res = []
    for u, l, f in lesson_files():
        s = open(f, encoding='utf8').read()
        p = P(); p.feed(s)
        d = json.loads(re.search(r'id="sb-data">(.*?)</script>', s, re.S).group(1))
        words = ' ... '.join(g['t'][:1].upper() + g['t'][1:] + '.' for g in d['glossary'] if g.get('key'))
        pre = 'g3m-3-%02d-%02d-' % (u, l)
        notes = {pre + k: p.out[k] for k in p.out}
        res.append(dict(u=u, l=l, file=os.path.basename(f), notes=notes, video={pre + k: v for k, v in (video(u, l) or {}).items()},
                        has_video=video(u, l) is not None, words={pre + 'words': words}, slots_found=sorted(p.out)))
    return res
if __name__ == '__main__':
    json.dump(build(), open(sys.argv[1], 'w', encoding='utf8'), indent=1)
