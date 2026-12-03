#!/usr/bin/env python3
"""Rules check for one G3 MATH VR week. Must print 0 FAIL before Bethany sees the page.
  python3 check_vr.py weeks/19/week.json [built.html]
Ported from the G3 science kit, with the math rules from the g3-math-vr-activity skill.
"""
import csv, html, json, os, re, sys

KIT = os.path.dirname(os.path.abspath(__file__))
fails, warns = [], []
def F(m): fails.append(m)
def Wn(m): warns.append(m)

wp = sys.argv[1]
wdir = os.path.dirname(os.path.abspath(wp))
W = json.load(open(wp, encoding='utf-8'))
cred = json.load(open(os.path.join(wdir, 'credits.json'), encoding='utf-8'))

# ---- the app's asset list: exact names only ----
rows = list(csv.reader(open(os.path.join(KIT, 'vr-assets.csv'), encoding='utf-8-sig')))[1:]
maps = {r[0] for r in rows if r[1] != 'IFX Object'}
objs = {r[0] for r in rows if r[1] == 'IFX Object'}
if W['map'] not in maps: F('map not in vr-assets.csv (exact name): ' + W['map'])
if W['mapWord'].lower() not in W['map'].lower(): F('mapWord must be part of the map name')
if sum(1 for m in maps if W['mapWord'].lower() in m.lower()) > 1: Wn('mapWord "%s" matches more than one map' % W['mapWord'])

# ---- week + lesson: last teaching lesson of the week (planning table) ----
pace = json.load(open(os.path.join(KIT, 'pacing-g3.json'), encoding='utf-8'))
days = pace['weeks'].get(str(W['week']), [])
teach = [c for c in days if not re.search(r'\.(CC|SA)$', c)]
if not teach: F('week %s has no teaching lesson in the planning table' % W['week'])
elif W['lesson'] != teach[-1]: F('VR goes on the last teaching lesson of week %s (%s), not %s' % (W['week'], teach[-1], W['lesson']))
if not re.match(r'^%s VR · ' % re.escape(W['lesson']), W['canvasName']): F('canvasName must look like "<lesson code> VR · <Title>"')
if W.get('scope') not in ('review', 'lesson'): F('scope must be "review" or "lesson" (asked every run)')

# ---- the build ----
steps = W['vr']['steps']
if len(steps) != 5: F('VR path needs exactly 5 steps (has %d)' % len(steps))
models = [m for g in W['vr']['groups'] for m in g['models']]
if not 4 <= len(models) <= 6: F('4 to 6 model kinds (has %d)' % len(models))
if not 1 <= len(W['vr']['groups']) <= 2: F('1 or 2 model groups')
pieces = sum(m.get('count', 0) for m in models)
if pieces > 12: F('12 pieces or fewer (has %d)' % pieces)
for m in models:
    if m['name'] not in objs: F('model name not in vr-assets.csv (exact): ' + m['name'])
    if not m.get('word'): F('model without a search word: ' + m['name'])
    elif m['word'].lower() not in m['name'].lower(): F('search word "%s" is not part of "%s"' % (m['word'], m['name']))
    if not m.get('count'): F('model without a count: ' + m['name'])
if '@CANVAS@' not in json.dumps(steps): F('a step must name the Canvas assignment (@CANVAS@)')
ex = W['vr'].get('extra', {})
for w in re.findall(r'class=\\?"vr-word\\?">([^<]+)<', json.dumps(ex)):
    if not any(w.lower() in o.lower() for o in objs): F('extra-stop search word not in vr-assets: ' + w)
if re.search(r'\bfind\b', json.dumps(W['vr']), re.I) and 'Find a table' not in json.dumps(W['vr']): Wn('"find" in the VR path: students place models, never find them')

# ---- voice: brief, step1-5, extra, postcard; no done/badge clip ----
need = ['brief', 'step1', 'step2', 'step3', 'step4', 'step5', 'extra', 'postcard']
for c in need:
    if c not in W['voice']: F('missing voice line: ' + c)
for c, t in W['voice'].items():
    if c not in need: F('extra voice clip not allowed (no done/badge clip): ' + c)
    n = len(t.split())
    if not 8 <= n <= 25: Wn('voice %s is %d words (aim 8-25)' % (c, n))
    if not os.path.exists(os.path.join(wdir, 'audio', 'opti-%s.mp3' % c)): Wn('audio not recorded yet: ' + c)
if W['opti']['brief'] != W['voice']['brief'] or W['opti']['postcard'] != W['voice']['postcard']: F('Opti bubble text must match the voice line')

# ---- Postcard Day ----
S = W['postcard']
if S['write']['min'] < 20: F('Postcard writing minimum is 20 words')
if len(S['write']['frames']) != 2: F('Postcard needs exactly 2 sentence frames')
for r in S.get('rounds', []):
    a, b = r['a'], r['b']
    want = '<' if a['n'] * b['d'] < b['n'] * a['d'] else ('>' if a['n'] * b['d'] > b['n'] * a['d'] else '=')
    if r['sign'] != want: F('round "%s": the right sign is %s, not %s' % (r['title'], want, r['sign']))
    for p in (a, b):
        if str(p['d']) not in S['names']: F('no fraction name for denominator %s' % p['d'])

# ---- numbers: no IP / CC / SA (or lesson) number pairs ----
used = set()
for r in S.get('rounds', []): used |= {'%d/%d' % (r['a']['n'], r['a']['d']), '%d/%d' % (r['b']['n'], r['b']['d'])}
for group in W.get('bannedNumbers', []):
    g = set(group.split())
    if len(g) > 1 and g <= used: F('banned number pair used: ' + group)
    if len(g) == 1 and g <= used: F('banned number used: ' + group)
if not W.get('bannedNumbers'): F('bannedNumbers is empty: list the IP/CC/SA numbers')

# ---- images + credits ----
imgs = set()
def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'img' and isinstance(v, str): imgs.add(v)
            walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(W)
for k in imgs:
    if not os.path.exists(os.path.join(wdir, 'img', k + '.jpg')): F('image file missing: ' + k)
    if k not in cred: F('no credit for image: ' + k)
for m in models:
    if not m.get('alt'): F('model without alt text: ' + m['name'])
if not W['hook'].get('alt'): F('hook image without alt text')

# ---- banned words + dashes + multiple choice ----
txt = json.dumps({k: v for k, v in W.items() if k not in ('id', 'bannedNumbers')}, ensure_ascii=False)
for bad in ['bonus', 'notebook', 'go back', 'multiple choice']:
    if re.search(bad, txt, re.I): F('banned word: ' + bad)
txt_nomodel = txt
for m in models: txt_nomodel = txt_nomodel.replace(m['name'], '')
if re.search(r' [—–] |—|–', txt_nomodel): F('dash in student text')
if S.get('options') or S.get('choices'): F('Postcard Day game must not be multiple choice')

# ---- built page: reading load per path ----
if len(sys.argv) > 2:
    s = open(sys.argv[2], encoding='utf-8').read()
    s = re.sub(r'(?s)<details class="vr-help".*?</details>', '', s)
    s = re.sub(r'(?s)<style.*?</style>|<script.*?</script>|<svg.*?</svg>|<footer.*?</footer>|<textarea.*?</textarea>|<div class="bub">.*?</div>|<span class="vr-word">.*?</span>|<div class="vr-video".*?</video></div></div>|<div class="vr-badge".*?</div></div>|<div class="wl-details".*?</div>', '', s)
    def wc(x): return len(re.findall(r"[A-Za-z0-9’']+", html.unescape(re.sub(r'<[^>]+>', ' ', x))))
    a = s.find('<section class="vr-pane on"'); b = s.find('<section class="vr-pane" id="vr-post"')
    top, vr, st = wc(s[:a]), wc(s[a:b]), wc(s[b:])
    print('reading words: top %d + Field Trip %d = %d; top + Postcard Day %d = %d (game text added by the engine not counted)' % (top, vr, top + vr, st, top + st))
    for name, n in (('Field Trip', top + vr), ('Postcard Day', top + st)):
        if n > 520: F('%s reading load %d words (limit ~450)' % (name, n))
        elif n > 450: Wn('%s reading load %d words (aim <= 450)' % (name, n))

print('pieces: %d · kinds: %d · week %s = %s · VR lesson %s' % (pieces, len(models), W['week'], ', '.join(days), W['lesson']))
for m in warns: print('warn:', m)
for m in fails: print('FAIL:', m)
print('%d FAIL, %d warn' % (len(fails), len(warns)))
sys.exit(1 if fails else 0)
