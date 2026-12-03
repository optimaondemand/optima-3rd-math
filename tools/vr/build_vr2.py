#!/usr/bin/env python3
"""G3 Math VR v2 (Parts 3 to 6 rules): weeks/<WW>/week.json -> one page, plus the Canvas text.

  python3 build_vr2.py weeks/17/week.json out/G3-Math-Week-17-VR.html            (preview: everything inline)
  python3 build_vr2.py weeks/17/week.json ../../vr-17.html --repo                 (repo page: assets referenced)

Repo mode expects, from the repo root: assets/vr/base.css, assets/vr/vr.css (week 19 kit, unchanged),
assets/vr/vr2.css, assets/vr/vr2.js, assets/vr/optima-logo.png, images/storybook/opti-owl.png, images/vr-canvas-help-*.jpg.
Every model picture is drawn here. No photos, no audio (audio budget 0). Answer keys come from calc_vr.py.
"""
import base64, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calc_vr

KIT = os.path.dirname(os.path.abspath(__file__))
E = html.escape
VIDEO = 'https://www.youtube-nocookie.com/embed/slDH-WN4scY?rel=0'   # newest submission-flow video (same as the week 19 pilot)

UI = {
    'of': 'of', 'stepsDone': 'steps done', 'pile': 'Recheck pile', 'next': 'Next', 'ok': 'Yes!',
    'notYet': 'Not yet.', 'backOfPile': 'Next card', 'recheck': 'Recheck round', 'card': 'Card',
    'okSort': 'Yes! Now pick why.', 'why': 'Why does', 'goesIn': 'go in', 'sortStep1': 'Pick the side.',
    'sortStep2': 'Pick why.', 'cleanRun': 'Start again.', 'tryAgain': 'Start again',
    'flipMeta': 'Find the pairs', 'okPair': 'A pair!', 'noPair': 'Not a pair.',
    'startRecheck': 'Start Recheck', 'gameDoneMeta': 'Game done', 'gameDone': 'Your Recheck pile is empty!',
    'lW8': '8 words', 'lMath': 'math word', 'lWhy': 'because or shows', 'lOwn': 'own words', 'lW6': '6 words',
    'lCap': 'capital', 'lEnd': 'end mark', 'wordsWord': 'words', 'lPick': 'picked', 'lW10': '10 words', 'lNum': 'number',
    'lBoth': 'both', 'lW14': '14 words', 'lBecause': 'because', 'pickOne': 'Pick one',
    'unlocked': 'Unlocked!', 'locked': 'Locked until every checklist item is done:',
    'pcLine': 'Postcard Day', 'weekWord': 'Week', 'hGame': 'Game', 'hNotes': 'Build it in words', 'hSent': 'My 2 sentences',
    'hEv': 'Explain my evidence', 'hRf': 'Reflection', 'evAnswer': 'Answer', 'evHow': 'How I know',
    'rf1': 'Something I noticed', 'rf2': 'Next time I will', 'pressCopy': 'Press Ctrl+C (Cmd+C on a Mac).',
    'copied': 'Copied! Now paste it into Canvas.',
}
# which UI strings a student can see on each path (copy-only words are not on the page)
UI_COPY_ONLY = {'pcLine', 'weekWord', 'hGame', 'hNotes', 'hSent', 'hEv', 'hRf', 'evAnswer', 'evHow', 'rf1', 'rf2'}
UI_VR = {'of', 'stepsDone'}
UI_BY_GAME = {'sort': {'okSort', 'why', 'goesIn', 'sortStep1', 'sortStep2'}, 'order': {'cleanRun', 'tryAgain'},
              'flip': {'flipMeta', 'okPair', 'noPair', 'startRecheck'}}


def ui_post(game_type):
    allg = set().union(*UI_BY_GAME.values())
    return [v for k, v in UI.items() if k not in UI_COPY_ONLY and k not in ('stepsDone',)
            and (k not in allg or k in UI_BY_GAME.get(game_type, set()))]
MATH_WORDS = ('row rows column columns group groups equal equals times multiply product total sum add adds added plus minus subtract '
              'take away left difference fraction fractions numerator denominator whole part parts piece pieces slice slices half halves third thirds '
              'fourth fourths sixth sixths eighth eighths more less greater compare same size simplest area perimeter unit units square side sides '
              'border around inside length long longer short shorter wide angle angles corner corners vertex triangle triangles circle radius diameter '
              'center across symmetry fold match matching meter meters centimeter centimeters cm liter liters milliliter milliliters ml mL beaker '
              'minute minutes hour hours noon midnight a.m. p.m. clock dollar dollars cent cents change price count skip jump hop hops array model '
              'number line sign line segment straight double twice tens ones hundred').split()


def kitfile(*cands):
    for c in cands:
        p = os.path.join(KIT, c)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(cands[0])


def b64(path, mime):
    with open(path, 'rb') as f:
        return 'data:%s;base64,%s' % (mime, base64.b64encode(f.read()).decode())


# ---------------------------------------------------------------- model drawings (all drawn, labeled "A drawing")
import math
DCOL = {1: '#0E1C42', 2: '#6B46C1', 3: '#B05E09', 4: '#8A6A00', 5: '#4E7A1A', 6: '#2F6FDE', 7: '#B03A2E', 8: '#A23B8C',
        9: '#2E7D6B', 10: '#117E7E', 11: '#8C2F6E', 12: '#5B6478'}


def wedge(cx, cy, r, a0, a1):
    x0, y0 = cx + r * math.sin(a0), cy - r * math.cos(a0)
    x1, y1 = cx + r * math.sin(a1), cy - r * math.cos(a1)
    return 'M%.1f %.1f L%.1f %.1f A%d %d 0 %d 1 %.1f %.1f Z' % (cx, cy, x0, y0, r, r, 1 if a1 - a0 > math.pi else 0, x1, y1)


def draw(s, alt):
    o = '<svg viewBox="0 0 160 120" role="img" aria-label="%s">' % E(alt)
    t = lambda x, y, txt, sz=56, col='#3F2A86': '<text x="%d" y="%d" text-anchor="middle" font-family="Nunito,Arial" font-weight="900" font-size="%d" fill="%s">%s</text>' % (x, y, sz, col, E(txt))
    if 'rod' in s:
        w = 14 + 12 * s['len']
        o += '<rect x="%d" y="48" width="%d" height="24" rx="3" fill="%s" stroke="#00000033"/>' % (80 - w // 2, w, s['rod'])
    elif 'num' in s:
        o += t(80, 82, s['num'], 70)
    elif 'sign' in s:
        g = s['sign']
        if g == 'bar':
            o += '<rect x="40" y="56" width="80" height="9" rx="4" fill="#3F2A86"/>'
        else:
            o += t(80, 84, g, 72)
    elif 'd' in s:
        d = s['d']
        o += '<circle cx="80" cy="62" r="48" fill="#fff" stroke="#cfc8e0" stroke-dasharray="4 4"/><path d="%s" fill="%s" stroke="#fff" stroke-width="2"/>' % (wedge(80, 62, 48, -math.pi / d, math.pi / d), DCOL.get(d, '#5B6478'))
    elif 'whole' in s:
        o += '<circle cx="80" cy="62" r="48" fill="#0E1C42"/>'
    elif 'b10' in s:
        k = s['b10']
        if k == 'flat':
            o += '<rect x="35" y="15" width="90" height="90" fill="#F28C38" stroke="#9a4d10"/>' + ''.join('<line x1="%d" y1="15" x2="%d" y2="105" stroke="#9a4d10" stroke-width=".8"/>' % (35 + 9 * i, 35 + 9 * i) for i in range(1, 10)) + ''.join('<line x1="35" y1="%d" x2="125" y2="%d" stroke="#9a4d10" stroke-width=".8"/>' % (15 + 9 * i, 15 + 9 * i) for i in range(1, 10))
        elif k == 'rod':
            o += '<rect x="20" y="52" width="120" height="14" fill="#D9453B" stroke="#7a1d16"/>' + ''.join('<line x1="%d" y1="52" x2="%d" y2="66" stroke="#7a1d16" stroke-width=".8"/>' % (20 + 12 * i, 20 + 12 * i) for i in range(1, 10))
        else:
            o += '<rect x="68" y="48" width="24" height="24" fill="#9AA0A6" stroke="#555"/>'
    elif 'disc' in s:
        o += '<circle cx="80" cy="60" r="40" fill="#F2C230" stroke="#8a6a00" stroke-width="3"/>' + t(80, 74, s['disc'], 36, '#1E1A2E')
    elif 'coin' in s:
        o += '<circle cx="80" cy="60" r="38" fill="#C9CED6" stroke="#7b818a" stroke-width="4"/>' + t(80, 72, s['coin'] + '¢', 30, '#1E1A2E')
    elif 'bill' in s:
        o += '<rect x="22" y="32" width="116" height="56" rx="4" fill="#CFE8C9" stroke="#3d7a3a" stroke-width="3"/>' + t(80, 72, '$' + s['bill'], 32, '#1E5B1B')
    elif 'beaker' in s:
        h = {'50': 34, '100': 46, '250': 62, '500': 80}.get(s['beaker'], 60)
        o += '<path d="M55 %d L55 100 Q55 108 63 108 L97 108 Q105 108 105 100 L105 %d" fill="#E6F4FB" stroke="#5b8aa6" stroke-width="3"/>' % (108 - h, 108 - h) + t(80, 100, s['beaker'], 18, '#2c5a78')
    elif 'jug' in s:
        o += '<path d="M50 30 L110 30 L114 104 Q114 110 108 110 L52 110 Q46 110 46 104 Z" fill="#E6F4FB" stroke="#5b8aa6" stroke-width="3"/><path d="M114 44 Q138 50 114 80" fill="none" stroke="#5b8aa6" stroke-width="5"/>'
    elif 'shape' in s:
        c = s.get('color', '#2F6FDE'); sw = 3 if s.get('thin', True) else 7
        sh = s['shape']
        pts = {'tri': '80,18 132,102 28,102', 'righttri': '36,18 36,102 128,102', 'isos': '80,14 116,104 44,104', 'scalene': '30,100 136,100 60,26'}
        if sh in pts:
            o += '<polygon points="%s" fill="%s" fill-opacity=".35" stroke="%s" stroke-width="%d"/>' % (pts[sh], c, c, sw)
        elif sh == 'sq':
            o += '<rect x="40" y="20" width="80" height="80" fill="%s" fill-opacity=".35" stroke="%s" stroke-width="%d"/>' % (c, c, sw)
        elif sh == 'rect':
            o += '<rect x="20" y="34" width="120" height="56" fill="%s" fill-opacity=".35" stroke="%s" stroke-width="%d"/>' % (c, c, sw)
        elif sh == 'circle':
            o += '<circle cx="80" cy="60" r="%d" fill="%s" fill-opacity=".25" stroke="%s" stroke-width="%d"/>' % (s.get('r', 44), c, c, sw)
    elif 'seg' in s:
        o += '<line x1="22" y1="60" x2="138" y2="60" stroke="#1E1A2E" stroke-width="5" %s/><circle cx="22" cy="60" r="5" fill="#1E1A2E"/><circle cx="138" cy="60" r="5" fill="#1E1A2E"/>' % ('stroke-dasharray="10 8"' if s['seg'] == 'dashed' else '')
    elif 'radius' in s:
        o += '<circle cx="80" cy="60" r="44" fill="none" stroke="#cfc8e0" stroke-dasharray="4 4"/><line x1="80" y1="60" x2="124" y2="60" stroke="#B03A2E" stroke-width="5"/><circle cx="80" cy="60" r="4" fill="#1E1A2E"/>'
    elif 'diameter' in s:
        o += '<circle cx="80" cy="60" r="44" fill="none" stroke="#cfc8e0" stroke-dasharray="4 4"/><line x1="36" y1="60" x2="124" y2="60" stroke="#2F6FDE" stroke-width="5"/><circle cx="80" cy="60" r="4" fill="#1E1A2E"/>'
    elif 'clock' in s:
        o += '<circle cx="80" cy="60" r="44" fill="#fff" stroke="#3F2A86" stroke-width="5"/>' + ''.join('<circle cx="%.1f" cy="%.1f" r="2.5" fill="#3F2A86"/>' % (80 + 36 * math.sin(i * math.pi / 6), 60 - 36 * math.cos(i * math.pi / 6)) for i in range(12)) + '<line x1="80" y1="60" x2="80" y2="30" stroke="#1E1A2E" stroke-width="5"/><line x1="80" y1="60" x2="102" y2="60" stroke="#1E1A2E" stroke-width="4"/>'
    elif 'cube' in s:
        o += '<rect x="62" y="46" width="30" height="30" fill="#7FB3E6" stroke="#2c5a78" stroke-width="2"/><path d="M62 46 L72 36 L102 36 L92 46 Z M92 46 L102 36 L102 66 L92 76 Z" fill="#A9CDEF" stroke="#2c5a78" stroke-width="2"/>'
    elif 'fcw' in s:
        o += '<circle cx="80" cy="62" r="48" fill="#D9453B" stroke="#7a1d16" stroke-width="2"/>'
    elif 'obj' in s:
        O = {'basket': '<path d="M32 56h96l-12 40H44z" fill="#C99A55" stroke="#6b4a22" stroke-width="3"/><path d="M50 56q30 -40 60 0" fill="none" stroke="#6b4a22" stroke-width="5"/><path d="M40 72h80M44 86h72" stroke="#6b4a22" stroke-width="2"/>',
             'plate': '<ellipse cx="80" cy="66" rx="58" ry="24" fill="#fff" stroke="#9aa" stroke-width="3"/><ellipse cx="80" cy="64" rx="38" ry="14" fill="none" stroke="#cdd" stroke-width="2"/>',
             'table': '<rect x="24" y="44" width="112" height="14" fill="#9a6a3a" stroke="#5a3a1a" stroke-width="2"/><path d="M36 58v40M124 58v40" stroke="#5a3a1a" stroke-width="7"/>',
             'rope': '<path d="M16 60c20 -20 30 20 50 0s30 20 50 0s20 20 30 0" fill="none" stroke="#B9874B" stroke-width="9" stroke-linecap="round"/>'}
        o += O[s['obj']]
    elif 'egg' in s:
        o += '<ellipse cx="80" cy="62" rx="26" ry="34" fill="#F4E3C3" stroke="#a88a55" stroke-width="2"/>'
    return o + '</svg>'


# ---------------------------------------------------------------- page
def help_drawer(W, help_img):
    def s(n, img, title, text):
        return '<div class="vr-hs"><img src="%s" alt="%s" loading="lazy"><div class="t"><b class="k">%s</b><b>%s</b><br>%s</div></div>' % (help_img(img), E(title), n, E(title), text)
    return ('<details class="vr-help" id="vr-help"><summary><span>🛟 Having trouble in VR?<small>Steps with pictures, and a how-to video</small></span></summary><div class="in">'
            '<div class="vid"><iframe data-src="%s" title="How-to video: Optima On-Demand and Canvas" allowfullscreen></iframe></div>'
            '<p style="font-size:15px">These pictures come from other maps. Your map is <b>%s</b>. The buttons are the same.</p>'
            '<h5>🖥️ First time only: connect Canvas (on your computer)</h5>'
            % (VIDEO, E(W['map']))
            + s(1, 'vr-canvas-help-01-login.jpg', 'Log in', 'Go to <b>xr.optimaed.com</b>. Log in with your VR login.')
            + s(2, 'vr-canvas-help-02-authorize.jpg', 'Connect to Canvas', 'Click <b>Connect to Canvas</b>. Log in to Canvas, then click <b>Authorize</b>. You will see <b>Canvas connection completed</b>.')
            + s(3, 'vr-canvas-help-03-connected.jpg', 'Find our class', 'Click <b>Canvas</b> on the left and pick our class. You only do this one time.')
            + '<h5>🥽 In the headset</h5>'
            + s(4, 'vr-canvas-help-05-explore.jpg', 'Explore tab', 'Click <b>Explore</b>. Type the map name in <b>Filter environments</b>.')
            + s(5, 'vr-canvas-help-06-begin-solo.jpg', 'Begin Solo', 'Click the map, then click <b>Begin Solo</b>.')
            + s(6, 'vr-canvas-help-07-canvas.jpg', 'Read the assignment', 'Press the <b>top button on your right controller</b>. Click the <b>Canvas</b> tab and pick our assignment.')
            + s(7, 'vr-canvas-help-08-models.jpg', 'Bring out the models', 'Click <b>Models</b>. Type the gray word in <b>Filter models</b>. Click a model to bring it out.')
            + s(8, 'vr-canvas-help-08b-move.jpg', 'Move and resize', 'Grab a model with the <b>palm trigger</b>. Use <b>both</b> palm triggers to make it bigger or smaller.')
            + s(9, 'vr-canvas-help-10-camera.jpg', 'Take a photo', 'Click <b>Library</b>, then <b>Camera</b>. Move the tablet until your build fits. Click <b>Take photo</b>.')
            + s(10, 'vr-canvas-help-11-choose.jpg', 'Pick your photo', 'Click the <b>Canvas</b> tab and pick our assignment. Click <b>Choose from My Files</b>. Pick your newest photo, then click <b>Use this file</b>.')
            + s(11, 'vr-canvas-help-12-submitted.jpg', 'Submit to Canvas', 'Click <b>Submit to Canvas</b>. Look for the green <b>Submitted</b> tag. To leave, press the <b>Meta button</b>, then click <b>Quit</b>.')
            + '<h5>🔁 Didn’t work in VR? Use the website</h5>'
            + s(12, 'vr-canvas-help-13-portal-submit.jpg', 'Use the website', 'Go to <b>xr.optimaed.com</b> and click <b>Canvas</b>. Pick our assignment. Click <b>Choose from My Files</b>, pick your photo and submit it.')
            + '<p style="font-size:15px">Your photos save to <b>My Files</b> at xr.optimaed.com.</p>'
            '</div></details>')


def lines(ls):
    return '<ol class="vr-lines">%s</ol>' % ''.join('<li>%s</li>' % l for l in ls)


def build(week_path, out_path, repo=False):
    W = json.load(open(week_path, encoding='utf-8'))
    wk = W['week']
    canvas = W['canvasName']
    P = W['postcard']
    cards = calc_vr.build_cards(P['game'])
    models = [m for g in W['vr']['groups'] for m in g['models']]
    extra = W['vr'].get('extra')
    note_models = [m['name'] for m in models] + ([extra['model']['name']] if extra else [])

    def help_img(name):
        return 'images/' + name if repo else b64(kitfile('../../images/' + name, 'images/' + name), 'image/jpeg')
    opti_img = 'images/storybook/opti-owl.png' if repo else b64(kitfile('shared/opti-owl.png'), 'image/png')

    def opti(text):
        return '<div class="wl-opti"><img src="%s" alt="Opti the owl"><div class="bub"><b class="who">Opti · Trip Guide</b>%s</div></div>' % (opti_img, E(text))

    def card(m):
        say = '' if m['say'].lower() == m['word'].lower() else '<b>%s</b>' % E(m['say'])
        return ('<div class="vr-model"><div class="vr-pic">%s<span class="vr-cnt">× %d</span></div><div>%s<span class="vr-word">%s</span></div></div>'
                % (draw(m['draw'], 'A drawing of ' + m['say']), m['count'], say, E(m['word'])))
    models_html = ''.join('<div class="vr-group"><h4>%s</h4><div class="vr-models">%s</div></div>' % (E(g['title']), ''.join(card(m) for m in g['models'])) for g in W['vr']['groups'])

    # ---------- VR steps (goal titles, one action per line)
    S = []
    S.append(('🖥️ Before your headset', 'Learn your models',
              lines(['Learn the gray search word on each card.', 'Put out the number on each card.']) + models_html))
    S.append(('🥽 In VR', 'Start the trip',
              '<div class="vr-how">🔗 <b>First time?</b> <a href="https://xr.optimaed.com" target="_blank" rel="noopener">Connect Canvas</a> first.</div>'
              + lines(['Open the <b>On-Demand</b> app.', 'Click <b>Explore</b>.', 'Type <b>%s</b> in <b>Filter environments</b>.' % E(W['mapWord']),
                       'Click <b>%s</b>.' % E(W['map']), 'Click <b>Begin Solo</b>.'])))
    for i, b in enumerate(W['vr']['build']):
        pre = ['Find an open spot.', 'Press the top button on your right controller.', 'Click <b>Models</b>.'] if i == 0 else []
        tip = '<div class="vr-how">✋ Grab a model with the <b>palm trigger</b>.</div>' if i == 0 else ''
        S.append(('', b['title'], lines(pre + b['lines']) + tip))
    S.append(('', 'Take the trip photo and send it', lines([
        'Step back until you see %s.' % W['vr']['photoFit'], 'Click <b>Library</b>, then <b>Camera</b>.', 'Click <b>Take photo</b>.',
        'Click the <b>Canvas</b> tab. Pick <b>%s</b>.' % E(canvas), 'Click <b>Choose from My Files</b>, then <b>Use this file</b>.',
        'Click <b>Submit to Canvas</b>.'])))
    S.append(('✅ After', 'Leave and check', lines(['Press the <b>Meta button</b>, then click <b>Quit</b>.', 'Find your photo in Canvas.'])))
    n = len(S)
    steps = []
    for i, (where, title, body) in enumerate(S):
        if where:
            steps.append('<div class="vr-where">%s</div>' % E(where))
        steps.append('<div class="vr-step" data-step="%d"><button class="vr-chk" type="button" aria-label="Mark step %d done" aria-pressed="false"></button>'
                     '<div><div class="sn">Step %d · %s</div><div class="st">%s</div></div></div>' % (i, i + 1, i + 1, E(title), body))
        if extra and i == 1 + len(W['vr']['build']):
            steps.append('<div class="vr-extra"><span class="vr-tag">VR only</span><b>Extra stop, if you have time</b><div class="st">%s<div class="vr-models" style="max-width:300px">%s</div></div></div>'
                         % (lines(extra['lines']), card(extra['model'])))

    turn = 'ONE photo, or ONE video of 30 seconds or less where you say 1 or 2 sentences.' if W['vr'].get('allowVideo') else 'ONE photo of your build.'
    vr = ('<section class="vr-pane on" id="vr-trip" aria-label="Field Trip">'
          '<div class="wl-card"><div class="vr-kick">Field Trip (VR) · about 12 to 15 minutes</div><h3 class="vr-h3">%s</h3>'
          '<div class="vr-today" id="vr-today">%s</div>'
          '<div class="vr-turn"><div id="vr-turnin"><span class="lab">Turn in:</span> %s</div><div id="vr-donewhen"><span class="lab">Done when:</span><ul class="vr-dw">%s</ul></div></div>'
          '<div class="wl-look"><b>👀 What am I looking at?</b> %s</div>'
          '<div class="vr-prog" aria-live="polite"><span id="vr-prog-t">0 of %d steps done</span><div class="bar"><i id="vr-prog-b"></i></div></div>'
          '%s'
          '<label class="vr-done"><input type="checkbox" id="vr-sent"> I sent my photo.</label>'
          '<div class="vr-sent-msg" id="vr-sent-msg">Great trip!</div>'
          '%s</div></section>'
          % (E(W['title']), W['vr']['today'], turn, ''.join('<li>%s</li>' % x for x in W['vr']['doneWhen']), W['vr']['look'], n, ''.join(steps), help_drawer(W, help_img)))

    # ---------- Postcard Day
    G = P['game']
    checklist = ['Game, Recheck pile empty', 'Notes', '2 sentences', 'Evidence', 'Reflection']
    notes = ''.join('<div class="pc-note"><label for="pc-n-%d">%s</label><textarea id="pc-n-%d" data-model="%s"></textarea><div class="pc-lights" id="pc-nl-%d" aria-live="polite"></div></div>'
                    % (i, E(nm), i, E(nm), i) for i, nm in enumerate(note_models))
    sents = ''.join('<div class="pc-note"><label for="pc-s-%d">%d. %s</label><textarea id="pc-s-%d" data-sent="%d"></textarea><div class="pc-lights" id="pc-sl-%d"></div></div>'
                    % (i, i + 1, E(f['lead']), i, i, i) for i, f in enumerate(P['sentences']))
    s_start = '<br>'.join(E(f['starter']) for f in P['sentences'])
    post = ('<section class="vr-pane" id="vr-post" aria-label="Postcard Day">'
            '<div class="wl-card"><div class="vr-kick">Postcard Day · about 15 to 18 minutes</div><h3 class="vr-h3">%s</h3>%s'
            '<div class="wl-look"><b>👀 What am I looking at?</b> %s</div>'
                        '<div class="pc-check" id="pc-check"><h4>My list: <span id="pc-count">0 of 5</span></h4><ul>%s</ul></div>'
            '<div class="pc-sec" id="pc-game"><h4>1. Play: %s</h4><div class="pc-legend">%s</div><div id="vr-game"></div></div>'
            '<div class="pc-sec" id="pc-notes"><h4>2. Build it in words</h4><div class="pc-legend">One note for each model: where it goes and what it shows.</div>%s</div>'
            '<div class="pc-sec" id="pc-sent"><h4>3. Write 2 sentences</h4>%s'
            '<div class="pc-legend" id="pc-stot">0 of 14 words</div>'
            '<button type="button" class="pc-help" aria-controls="pc-s-help" aria-expanded="false">Need help starting?</button><div class="pc-starters" id="pc-s-help" hidden>%s</div></div>'
            '<div class="pc-sec" id="pc-ev"><h4>4. Explain your evidence</h4><div class="pc-legend">Pick one game answer. Tell how you know it is right.</div>'
            '<select id="pc-ev-pick" aria-label="Pick one game answer"><option value="">Pick one</option></select>'
            '<textarea id="pc-ev-text" aria-label="How I know it is right"></textarea><div class="pc-lights" id="pc-evl"></div></div>'
            '<div class="pc-sec" id="pc-rf"><h4>5. Reflection</h4><div class="pc-legend">Use <b>because</b> in one sentence.</div>'
            '<div class="pc-note"><label for="pc-r-0">Something I noticed…</label><textarea id="pc-r-0" data-rf="0"></textarea></div>'
            '<div class="pc-note"><label for="pc-r-1">Next time I will…</label><textarea id="pc-r-1" data-rf="1"></textarea></div><div class="pc-lights" id="pc-rfl"></div>'
            '<button type="button" class="pc-help" aria-controls="pc-r-help" aria-expanded="false">Need help starting?</button>'
            '<div class="pc-starters" id="pc-r-help" hidden>Something I noticed is that ___ because ___.<br>Next time I will ___.</div></div>'
            '<div class="pc-sec" id="pc-send"><h4>Send your postcard</h4><div class="vr-stamp2" id="pc-stamp">✔ %s</div>'
            '<button type="button" class="pc-copy" id="pc-copy" disabled>📋 Copy my postcard</button>'
            '<div class="pc-lock" id="pc-lock" aria-live="polite">Locked until every checklist item is done: 0 of 5</div>'
            '<textarea class="pc-fallback" id="pc-fallback" hidden aria-label="Your postcard text"></textarea><div class="pc-fbmsg" id="pc-fbmsg" aria-live="polite"></div>'
            '<ol class="pc-steps"><li>Press <b>Copy my postcard</b>.</li><li>Open the Canvas assignment. Press <b>Start Assignment</b>.</li>'
            '<li>Press <b>Text Entry</b>. Paste your postcard.</li><li>Press <b>Submit Assignment</b>.</li></ol></div>'
            '</div></section>'
            % (E(P['title']), opti(W['opti']['postcard']), P['look'], ''.join('<li><i></i>%s</li>' % E(c) for c in checklist),
               E(G['title']), G['do'], notes, sents, s_start, E(W['stamp'])))

    game_cfg = {'type': G['type'], 'cards': cards}
    if G['type'] == 'flip':
        game_cfg['pairs'] = [{'a': p['a'], 'b': p['b']} for p in G['pairs']]
        game_cfg['flipQ'] = G['flipQ']
    cfg = {'pre': 'g3math-vr2-%s' % wk, 'gameVersion': '%s-%d' % (wk, len(cards)), 'canvas': canvas, 'title': W['title'], 'week': wk,
           'ui': UI, 'game': game_cfg, 'models': note_models, 'mathWords': MATH_WORDS + W.get('mathWords', [])}

    paths = ('<div class="vr-paths" role="group" aria-label="Pick your path">'
             '<button class="vr-path" type="button" data-path="vr-trip" aria-pressed="true"><span class="ic">🚌</span><span><b>Field Trip (VR)</b><small>Build it in the headset</small></span></button>'
             '<button class="vr-path" type="button" data-path="vr-post" aria-pressed="false"><span class="ic">📮</span><span><b>No headset today? Postcard Day</b><small>Do it on your computer</small></span></button></div>')
    h = W['hook']
    rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (E(a), E(b)) for a, b in h['rows'])
    hook = ('<div class="wl-card"><div class="vr-ticket"><div class="stub">🚌<span>Trip %s</span></div><div class="body"><div class="hd"><b>%s</b></div>'
            '<table>%s</table><div class="vr-note"><small>Note from Opti</small>%s</div></div></div></div>' % (wk, E(h['head']), rows, E(h['note'])))
    logo = 'assets/vr/optima-logo.png' if repo else b64(kitfile('shared/optima-logo.png'), 'image/png')
    header = ('<div class="header"><div class="header-brand"><div class="header-logo"><img src="%s" alt="Optima Academy"></div>'
              '<div><div class="header-org">Optima Academy Online</div><div class="header-sub">An Education Experience Company</div></div></div>'
              '<div class="header-title">%s VR: %s</div><div class="header-badge"><span>%s</span><span>Week %s · VR Field Trip</span></div></div>'
              % (logo, E(W['lesson']), E(W['title']), W['emoji'], wk))
    details = ''.join('<span>%s</span>' % E(d) for d in W['details'])
    top = ('<div class="wl-top"><div class="wl-hdr"><button class="wl-pill" id="wl-details-btn" aria-expanded="false">Activity details ▾</button></div>'
           '<div class="wl-details" id="wl-details">%s</div></div>' % details)
    credits = ('<footer class="vr-credits">All model pictures on this page are drawings, not photos of the VR models. '
               'Opti the owl © Optima Academy Online.</footer>')
    if repo:
        css = '<link rel="stylesheet" href="assets/vr/base.css"><link rel="stylesheet" href="assets/vr/vr.css"><link rel="stylesheet" href="assets/vr/vr2.css">'
        js = '<script src="assets/vr/vr2.js"></script>'
    else:
        css = ''.join('<style>%s</style>' % open(p, encoding='utf-8').read() for p in (kitfile('shared/wf-lesson.css'), os.path.join(KIT, 'engine', 'vr.css'), os.path.join(KIT, 'engine', 'vr2.css')))
        js = '<script>%s</script>' % open(os.path.join(KIT, 'engine', 'vr2.js'), encoding='utf-8').read()
    page = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<!-- G3 Math VR v2 · Week %s · built by tools/vr/build_vr2.py from weeks/%s/week.json. Edit the JSON, not this file. -->'
            '<title>%s VR · %s</title>%s</head><body class="g3m-vr"><div class="page-wrap">%s%s<main class="vr">%s%s%s%s</main>%s</div>'
            '<script>window.VR=%s;</script>%s</body></html>'
            % (wk, wk, E(W['lesson']), E(W['title']), css, header, top, hook, opti(W['opti']['brief']), paths, vr + post, credits,
               json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/'), js))
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    open(out_path, 'w', encoding='utf-8').write(page)
    return W, cards


def canvas_text(W):
    """The Canvas assignment description (plain words, same control names as the page)."""
    models = [m for g in W['vr']['groups'] for m in g['models']]
    strip = lambda s: re.sub(r'<[^>]+>', '', s)
    L = []
    L.append(W['canvasName'])
    L.append('')
    L.append('Field Trip with Opti, week %s. Pick ONE path.' % W['week'])
    L.append('')
    L.append('PATH 1: FIELD TRIP (VR), about 12 to 15 minutes')
    L.append(strip(W['vr']['today']))
    L.append('Turn in: ' + ('ONE photo, or ONE video of 30 seconds or less where you say 1 or 2 sentences.' if W['vr'].get('allowVideo') else 'ONE photo of your build.'))
    L.append('Done when: ' + '; '.join(strip(x) for x in W['vr']['doneWhen']) + '.')
    L.append('Map: %s (type %s in Filter environments, then click Begin Solo).' % (W['map'], W['mapWord']))
    L.append('Models (type the search word in Filter models):')
    for m in models:
        L.append('  %s × %d: search "%s"' % (m['name'], m['count'], m['word']))
    for b in W['vr']['build']:
        L.append(b['title'] + ': ' + ' '.join(strip(x) for x in b['lines']))
    L.append('Send it: Library, Camera, Take photo. Then the Canvas tab, pick this assignment, Choose from My Files, Use this file, Submit to Canvas.')
    L.append('')
    L.append('PATH 2: POSTCARD DAY (no headset), about 15 to 18 minutes')
    L.append('Open the VR page for week %s and press "No headset today? Postcard Day". Do all 5 jobs on the list:' % W['week'])
    L.append('  1. Play the game until the Recheck pile is empty.')
    L.append('  2. Build it in words: one note for every model.')
    L.append('  3. Write 2 sentences.')
    L.append('  4. Explain your evidence.')
    L.append('  5. Reflection.')
    L.append('Then press Copy my postcard. Here, press Start Assignment, then Text Entry. Paste your postcard and press Submit Assignment.')
    L.append('')
    L.append('Canvas settings: Submission type Online. File Uploads ON (the VR photo). Text Entry ON (Postcard Day). File types: not restricted. Media Recording: off.')
    return '\n'.join(L)


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    W, cards = build(a[0], a[1], repo='--repo' in sys.argv)
    print('built', a[1], len(cards), 'cards')
