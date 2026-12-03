#!/usr/bin/env python3
"""Rules check for one G3 MATH VR v2 week (Parts 3 to 6). Must print 0 FAIL.
  python3 check_vr2.py weeks/17/week.json out/G3-Math-Week-17-VR.html
"""
import csv, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calc_vr
from build_vr2 import UI, ui_post as UIPOST

KIT = os.path.dirname(os.path.abspath(__file__))
fails, warns, info = [], [], []
F = fails.append
Wn = warns.append

wp, page_path = sys.argv[1], sys.argv[2]
W = json.load(open(wp, encoding='utf-8'))
P = W['postcard']
G = P['game']

# ---------------- the app's asset list: exact names only
rows = list(csv.reader(open(os.path.join(KIT, 'vr-assets.csv'), encoding='utf-8-sig')))[1:]
maps = {r[0] for r in rows if r[1] == 'Location'}
objs = {r[0] for r in rows if r[1] == 'IFX Object'}
if W['map'] not in maps: F('map not in vr-assets.csv (exact name): ' + W['map'])
if W['mapWord'].lower() not in W['map'].lower(): F('mapWord must be part of the map name')
others = [m for m in maps if W['mapWord'].lower() in m.lower()]
if len(others) > 1: Wn('mapWord "%s" matches %d maps: %s' % (W['mapWord'], len(others), ', '.join(sorted(others))))

# ---------------- week and lesson
pace = json.load(open(os.path.join(KIT, 'pacing-g3.json'), encoding='utf-8'))
days = pace['weeks'].get(str(W['week']), [])
teach = [c for c in days if not re.search(r'\.(CC|SA)$', c)]
if not teach or W['lesson'] != teach[-1]: F('VR goes on the last teaching lesson of week %s (%s), not %s' % (W['week'], teach[-1] if teach else '?', W['lesson']))
if not re.match(r'^%s VR · ' % re.escape(W['lesson']), W['canvasName']): F('canvasName must look like "<lesson> VR · <Title>"')
if W.get('scope') not in ('lesson', 'review'): F('scope must be lesson or review')

# ---------------- models
models = [m for g in W['vr']['groups'] for m in g['models']]
extra = W['vr'].get('extra')
allm = models + ([extra['model']] if extra else [])
if not 2 <= len(W['vr']['groups']) <= 3: F('2 or 3 model groups (has %d)' % len(W['vr']['groups']))
# Porter, 3 Dec 2026 (same rule as G4): the build is a model, not a number sentence. More objects are fine;
# numerals and signs are a label of 3 pieces at most.
NUMSIGN = ('Number ', 'Plus Sign', 'Minus Sign', 'Equal Sign', 'Multiplication Sign', 'Divide Sign', 'Divide Bar', 'Greater Than',
           'Less Than', 'Approximate', 'Degrees', 'Dollar Sign')
if not 3 <= len(models) <= 8: F('3 to 8 different models (has %d)' % len(models))
label = sum(m['count'] for m in models if m['name'].startswith(NUMSIGN) and not m['name'].startswith(('Number Line', 'Numbered')))
if label > 3: F('numerals and signs are a label only: 3 pieces at most (has %d)' % label)
pieces = sum(m['count'] for m in models)
if pieces > 24: F('24 pieces or fewer (has %d)' % pieces)
elif pieces > 20: Wn('%d pieces: check the photo fits and the build stays near 15 minutes' % pieces)
for m in allm:
    if m['name'] not in objs: F('model not in vr-assets.csv (exact): ' + m['name'])
    if not m.get('word') or m['word'].lower() not in m['name'].lower(): F('search word "%s" is not part of "%s"' % (m.get('word'), m['name']))
    if not m.get('count'): F('model without a count: ' + m['name'])
    hits = [o for o in objs if m['word'].lower() in o.lower()]
    if len(hits) > 6: Wn('search word "%s" finds %d models (headset check): %s' % (m['word'], len(hits), ', '.join(sorted(hits)[:8])))
if len({m['name'] for m in models}) != len(models): F('a model is listed twice')

# ---------------- VR path text
vr = W['vr']
if not vr['today'].startswith('Today you will'): F('VR path must open with "Today you will…"')
if not isinstance(vr['doneWhen'], list) or not all(re.search(r'\d', x) for x in vr['doneWhen']): F('Done when: a list of short items, each with a number a child can count')
VERBS = ('Build', 'Make', 'Put', 'Show', 'Lay', 'Learn', 'Start', 'Take', 'Leave', 'Add', 'Set', 'Split', 'Line', 'Fill', 'Pay', 'Mark', 'Count', 'Find', 'Place', 'Fold', 'Check', 'Cut', 'Trade', 'Push', 'Split')
for b in vr['build']:
    if not b['title'].startswith(VERBS): F('step title must say the goal with a verb: ' + b['title'])
    for l in b['lines']:
        t = re.sub(r'<[^>]+>', '', l)
        if len(re.findall(r'[.!?](\s|$)', t)) > 1: F('one action per line: ' + t)

# ---------------- game: keys computed by code, 4 choices, reasons
try:
    cards = calc_vr.build_cards(G)
except Exception as e:
    F('game keys: %s' % e); cards = []
for c in cards:
    if 'choices' in c and len(c['choices']) != 4: F('card "%s" needs 4 choices (has %d)' % (c['q'], len(c['choices'])))
    if 'reasons' in c and len(c['reasons']) != 3: F('sort card "%s" needs 3 reasons' % c['q'])
    if 'items' in c and not 3 <= len(c['items']) <= 5: F('order card needs 3 to 5 items')
if G['type'] == 'deck':
    for c in G['cards']:
        qn = {int(x) for x in re.findall(r'\d+', c['q'].replace(',', ''))}
        for n in calc_vr.ints_in(c['calc']):
            if n not in qn: F('card "%s": the number %s in the key is not on the card' % (c['q'], n))
if G['type'] not in ('deck', 'sort', 'order', 'flip', 'odd'): F('unknown game type')
if any(k in json.dumps(G) for k in ('"answer"', '"key"', '"correct"')): F('week.json must not hold a typed answer key')

# ---------------- built page
s = open(page_path, encoding='utf-8').read()
m = re.search(r'<script>window\.VR=(.*?);</script>', s, re.S)
cfg = json.loads(m.group(1).replace('<\\/', '</'))
if cfg['game']['cards'] != cards: F('answer keys in the page do not match the keys recomputed now')
names_in_cfg = cfg['models']
if names_in_cfg != [x['name'] for x in allm]: F('Postcard notes must cover every model, the extra one too')
for k, need in (('vr-today', 'Today you will'), ('vr-turnin', 'Turn in:'), ('vr-donewhen', 'Done when:')):
    if not re.search(r'id="%s"[^>]*>.*?%s' % (k, re.escape(need)), s, re.S): F('missing %s line' % need)
a = s.find('<section class="vr-pane on"'); b = s.find('<section class="vr-pane" id="vr-post"'); e = s.find('</main>')
if not (0 < a < b < e): F('page structure')
if '<details class="vr-help" id="vr-help">' not in s or '<details class="vr-help" id="vr-help" open' in s: F('help drawer must be closed by default')
for bad in ('vr-canvas-help-04-upload', 'vr-canvas-help-09-placed', 'Library</b>, then <b>Files'):
    if bad in s: F('help step that places a file or picture in the scene: ' + bad)
if 'id="pc-copy"' not in s or 'Copy my postcard' not in s: F('Copy button "Copy my postcard" missing')
for w in ('Start Assignment', 'Text Entry', 'Submit Assignment'):
    if w not in s[b:e]: F('Postcard steps must name ' + w)

# ---------------- text
def strip_html(x):
    x = re.sub(r'(?s)<style.*?</style>|<script.*?</script>|<svg.*?</svg>', ' ', x)
    x = re.sub(r'<(br|/p|/li|/div|/h\d|/tr|/td|/label|/summary|/button|/option|/small|/span)[^>]*>', '\n', x)
    return html.unescape(re.sub(r'<[^>]+>', ' ', x))
WORD = r"\$?\d+(?:[.,:/]\d+)*|[A-Za-z]\.[A-Za-z]\.|[A-Za-z’']+"
def wc(x): return len(re.findall(WORD, x))
game_strings = []
for c in cards:
    for k in ('q', 'hint', 'sum'):
        if c[k] not in game_strings: game_strings.append(c[k])
    for k in ('choices', 'bins', 'reasons', 'items'):
        game_strings += [x for x in c.get(k, []) if x not in game_strings]
if G['type'] == 'flip': game_strings += [G['flipQ']] + [p['a'] for p in G['pairs']] + [p['b'] for p in G['pairs']]
ui_post = UIPOST(G['type'])
top_html = s[s.find('<div class="page-wrap">'):a]
top_html = re.sub(r'(?s)<div class="wl-details".*?</div></div>', '', top_html)
vr_html = re.sub(r'(?s)<details class="vr-help".*?</details>', '', s[a:b])
post_html = s[b:e]
top_t, vr_t, post_t = strip_html(top_html), strip_html(vr_html), strip_html(post_html)
load_vr = wc(top_t) + wc(vr_t) + wc(UI['of'] + ' ' + UI['stepsDone'])
load_post = wc(top_t) + wc(post_t) + sum(wc(x) for x in game_strings) + sum(wc(x) for x in ui_post)
info.append('reading load: Field Trip %d words, Postcard Day %d words (top %d)' % (load_vr, load_post, wc(top_t)))
for name, n in (('Field Trip', load_vr), ('Postcard Day', load_post)):
    if n > 600: F('%s reading load %d words (fail above 600)' % (name, n))
    elif n > 450: Wn('%s reading load %d words (aim 450 or less)' % (name, n))

help_t = strip_html(re.search(r'(?s)<details class="vr-help".*?</details>', s).group(0))
all_text = '\n'.join([top_t, vr_t, post_t, help_t] + game_strings + list(UI.values()))
no_models = all_text
for mm in sorted((objs & {x['name'] for x in allm}) | {x['word'] for x in allm}, key=len, reverse=True): no_models = no_models.replace(mm, '')
if re.search(r'[—–]|\s-\s', no_models): F('dash in student text: ' + re.search(r'.{0,30}([—–]|\s-\s).{0,30}', no_models).group(0))
BANNED = [r'\bbet\b', r'\bwager', r'\bbadge', r'\bkeeper', r'go back to', r'piece of cake', r'hang in there', r'break a leg', r'on the ball',
          r'hit the books', r'in a nutshell', r'easy as pie', r'a breeze', r'ballpark', r'\bpatch\b']
for bpat in BANNED:
    if re.search(bpat, no_models, re.I): F('banned word in student text: ' + bpat)
for brit in ('colour', 'centre', 'metre', 'litre', 'practise', 'favourite', 'grey', 'organise', 'neighbour'):
    if re.search(r'\b%s' % brit, no_models, re.I): F('British spelling: ' + brit)
post_all = post_t + '\n' + '\n'.join(game_strings) + '\n' + '\n'.join(ui_post)
for bad in ('video', 'pdf', 'download', 'record', 'timer'):
    if re.search(r'\b%s' % bad, post_all, re.I): F('Postcard Day mentions "%s"' % bad)

# sentences: none over 18 words; average 12 or fewer
sents = []
for blk in re.split(r'\n+', '\n'.join([top_t, vr_t, post_t, help_t] + game_strings)):
    blk = blk.strip()
    if not blk: continue
    blk = re.sub(r'\b([ap])\.m\.', r'\1m', blk)
    for x in re.split(r'(?<=[.!?])\s+', blk):
        n = wc(x)
        if n: sents.append((n, x.strip()))
long = [x for n, x in sents if n > 18]
for x in long: F('sentence over 18 words: ' + x[:90])
prose = [n for n, x in sents if re.search(r'[.!?]$', x) and n >= 3]
avg = sum(prose) / max(1, len(prose))
info.append('sentences: %d, average %.1f words, longest %d' % (len(prose), avg, max([n for n, _ in sents] or [0])))
if avg > 12: F('average sentence %.1f words (12 or fewer)' % avg)

print('week %s · %s · %s · %d kinds, %d pieces · game %s (%d cards)' % (W['week'], W['lesson'], W['map'], len(models), pieces, G['type'], len(cards)))
for x in info: print('info:', x)
for x in warns: print('warn:', x)
for x in fails: print('FAIL:', x)
print('%d FAIL, %d warn' % (len(fails), len(warns)))
sys.exit(1 if fails else 0)
