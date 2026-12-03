#!/usr/bin/env python3
"""G3 Math VR kit (Field Trip with Opti): weeks/<WW>/week.json -> one page.

  python3 build_vr.py weeks/19/week.json out/G3-Math-Week-19-VR-mockup.html      (mockup: everything inline)
  python3 build_vr.py weeks/19/week.json ../../vr-19.html --repo                  (repo: assets referenced)

Ported 9 Nov 2026 from the G3 science kit (optima-3rd-science/tools/vr). Repo mode expects, from the repo root:
  assets/vr/base.css (= shared/wf-lesson.css), assets/vr/vr.css, assets/vr/vr.js, assets/vr/optima-logo.png
  images/storybook/opti-owl.png                         (storybook Opti)
  assets/vr-<W>/img/<key>.jpg, assets/vr-<W>/audio/opti-<clip>.mp3
  images/vr-canvas-help-*.jpg                           (help drawer, same as G4 / G3 science)
The engine holds no week words. All words live in week.json. Math models are drawn here (draw: {d} or {sign}).
"""
import base64, html, json, math, os, sys

KIT = os.path.dirname(os.path.abspath(__file__))
E = html.escape
DCOL = {1: '#0E1C42', 2: '#6B46C1', 3: '#B05E09', 4: '#8A6A00', 5: '#4E7A1A', 6: '#2F6FDE', 7: '#B03A2E', 8: '#A23B8C',
        9: '#2E7D6B', 10: '#117E7E', 11: '#8C2F6E', 12: '#5B6478'}  # same colors as the Math Tools library


def kitfile(*cands):
    for c in cands:
        p = os.path.join(KIT, c)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(cands[0])


def b64(path, mime):
    with open(path, 'rb') as f:
        return 'data:%s;base64,%s' % (mime, base64.b64encode(f.read()).decode())


def wedge(cx, cy, r, a0, a1):
    x0, y0 = cx + r * math.sin(a0), cy - r * math.cos(a0)
    x1, y1 = cx + r * math.sin(a1), cy - r * math.cos(a1)
    big = 1 if a1 - a0 > math.pi else 0
    return 'M%.1f %.1f L%.1f %.1f A%d %d 0 %d 1 %.1f %.1f Z' % (cx, cy, x0, y0, r, r, big, x1, y1)


def draw(spec, alt):
    """A clean drawn model for a model card (labeled 'A model' in its alt and caption)."""
    if 'd' in spec:
        d = spec['d']; c = DCOL.get(d, '#5B6478')
        return ('<svg viewBox="0 0 160 120" role="img" aria-label="%s"><rect width="160" height="120" fill="#F5F2FB"/>'
                '<circle cx="80" cy="62" r="48" fill="#fff" stroke="#cfc8e0" stroke-dasharray="4 4"/>'
                '<path d="%s" fill="%s" stroke="#fff" stroke-width="2"/></svg>' % (E(alt), wedge(80, 62, 48, -math.pi / d, math.pi / d), c))
    s = spec['sign']
    pts = '60,30 104,60 60,90' if s == '>' else '100,30 56,60 100,90'
    return ('<svg viewBox="0 0 160 120" role="img" aria-label="%s"><rect width="160" height="120" fill="#F5F2FB"/>'
            '<polyline points="%s" fill="none" stroke="#6B46C1" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></svg>' % (E(alt), pts))


def build(week_path, out_path, repo=False):
    wdir = os.path.dirname(os.path.abspath(week_path))
    W = json.load(open(week_path, encoding='utf-8'))
    wk = W['week']
    credits = json.load(open(os.path.join(wdir, 'credits.json'), encoding='utf-8'))
    used = []

    def img(key):
        if key not in used:
            used.append(key)
        if repo:
            return 'assets/vr-%s/img/%s.jpg' % (wk, key)
        return b64(os.path.join(wdir, 'img', key + '.jpg'), 'image/jpeg')

    def help_img(name):
        if repo:
            return 'images/' + name
        return b64(kitfile('images/' + name, '../../images/' + name), 'image/jpeg')

    clips = {}
    for c in W['voice']:
        p = os.path.join(wdir, 'audio', 'opti-%s.mp3' % c)
        if os.path.exists(p):
            clips[c] = ('assets/vr-%s/audio/opti-%s.mp3' % (wk, c)) if repo else b64(p, 'audio/mpeg')

    def play(c):
        if c in clips:
            return '<button class="vr-play" type="button" data-clip="%s" aria-label="Listen to Opti">🔊 Opti</button>' % c
        return ''

    canvas = E(W['canvasName'])

    # ---------- models ----------
    mb = []
    for g in W['vr']['groups']:
        mb.append('<div class="vr-group"><h4>%s</h4><div class="vr-models">' % E(g['title']))
        for m in g['models']:
            pic = draw(m['draw'], m['alt']) if m.get('draw') else '<img src="%s" alt="%s" loading="lazy">' % (img(m['img']), E(m['alt']))
            mb.append('<div class="vr-model"><div class="vr-pic">%s<span class="vr-cnt">× %d</span></div><div><b>%s</b><small>%s</small>'
                      '<span class="vr-word">%s</span></div></div>' % (pic, m['count'], E(m['say']), '', E(m['word'])))
        mb.append('</div></div>')
    models_html = ''.join(mb)

    # ---------- steps ----------
    steps = []
    n = len(W['vr']['steps'])
    for i, s in enumerate(W['vr']['steps']):
        if s.get('where'):
            steps.append('<div class="vr-where">%s</div>' % E(s['where']))
        body = s['html'].replace('@MODELS@', models_html).replace('@CANVAS@', canvas)
        steps.append('<div class="vr-step" data-step="%d"><button class="vr-chk" type="button" aria-label="Mark step %d done" aria-pressed="false"></button>'
                     '<div><div class="sn">Step %d of %d · %s %s</div><div class="st">%s</div></div></div>'
                     % (i, i + 1, i + 1, n, E(s['title']), play(s.get('clip', '')), body))
        ex = W['vr'].get('extra')
        if ex and ex['after'] == i + 1:
            steps.append('<div class="vr-extra"><span class="vr-tag">VR only</span><b>Extra stop, if you have time</b> %s<div class="st">%s</div></div>'
                         % (play(ex.get('clip', '')), ex['html']))

    # ---------- hook: trip ticket ----------
    h = W['hook']
    rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (E(a), E(b)) for a, b in h['rows'])
    hook = ('<div class="wl-card"><div class="wl-look"><b>👀 What am I looking at?</b> %s</div>'
            '<div class="vr-ticket"><div class="stub">🚌<span>Trip %s</span></div><div class="body"><div class="hd"><b>%s</b><span>%s</span></div><table>%s</table>'
            '<div class="ph"><figure><img src="%s" alt="%s"><figcaption>%s</figcaption></figure>'
            '<div class="vr-note"><small>Note from Opti</small>%s</div></div></div></div></div>'
            % (h['look'], wk, E(h['head']), E(h['sub']), rows, img(h['img']), E(h['alt']), E(h['cap']), E(h['note'])))

    opti_img = 'images/storybook/opti-owl.png' if repo else b64(kitfile('shared/opti-owl.png'), 'image/png')

    def opti(text, clip):
        return ('<div class="wl-opti"><img src="%s" alt="Opti the owl"><div class="bub"><b class="who">Opti · Trip Guide</b>%s %s</div></div>'
                % (opti_img, E(text), play(clip)))

    # ---------- VR pane ----------
    B = W['badge']
    vr = ('<section class="vr-pane on" id="vr-trip" aria-label="Field Trip">'
          '<div class="wl-card"><div class="vr-kick">Field Trip · about 10 minutes</div><h3 class="vr-h3">%s</h3>'
          '<div class="wl-look"><b>👀 What am I looking at?</b> %s</div>'
          '<div class="vr-job"><span><span class="n">1</span>Build it on the trip</span><i>→</i><span><span class="n">2</span>Take the trip photo</span><i>→</i><span><span class="n">3</span>Send it to Canvas</span></div>'
          '<div class="vr-prog" aria-live="polite"><span id="vr-prog-t">0 of %d steps done</span> · tap the box when you finish a step<div class="bar"><i id="vr-prog-b"></i></div></div>'
          '%s'
          '<div class="vr-full">⭐ <b>Full points:</b> %s</div>'
          '<label class="vr-done"><input type="checkbox" id="vr-sent"> Photo sent!</label>'
          '<div class="vr-badge" id="vr-badge" role="status"><span class="em">%s</span><div><b>%s patch earned!</b>%s</div></div>'
          '%s</div></section>'
          % (E(W['title']), W['vr']['look'], n, ''.join(steps), E(W['vr']['full']), B['emoji'], E(B['name']), E(B['line']), help_drawer(W, help_img)))

    # ---------- Postcard Day pane ----------
    S = W['postcard']
    wr = S['write']
    wframes = ''.join('<div class="vr-lead">%s</div><textarea data-w="%d" aria-label="%s" placeholder="%s"></textarea>'
                      % (E(f['lead']), i, E(f['lead']), E(f['starter'])) for i, f in enumerate(wr['frames']))
    chips = ''.join('<button type="button">%s</button>' % E(c) for c in wr['chips'])
    post = ('<section class="vr-pane" id="vr-post" aria-label="Postcard Day">'
            '<div class="wl-card"><div class="vr-kick">%s</div><h3 class="vr-h3">%s</h3>%s'
            '<div class="wl-look"><b>👀 What am I looking at?</b> %s</div><div class="wl-do"><b>What to do:</b> %s</div>'
            '<div id="vr-game"></div>'
            '<div id="vr-write" hidden><div class="vr-postcard"><div class="pc-l"><div class="vr-gstep">✉️ Your postcard to Opti</div>'
            '<div class="wl-look"><b>👀 What am I looking at?</b> A <b>postcard</b> is a short note from a trip. Finish both sentences in your own words. Tap a word to add it.</div>'
            '<div class="vr-chips">%s</div><div class="vr-frames-w">%s</div>'
            '<div class="vr-count" id="vr-count">0 of %d words</div></div>'
            '<div class="pc-r"><div class="vr-stamp" id="vr-stamp">✔ %s</div><div class="pc-to">To: Opti<br>Pie Night Table</div></div></div></div>'
            '<div class="vr-full">⭐ <b>Full points:</b> %s</div>'
            '<div class="vr-gather"><b>📄 My answers</b><div style="margin:6px 0">First name: <input type="text" id="vr-name" maxlength="20" autocomplete="given-name"></div>'
            '<div class="ok-name" id="vr-name-msg"></div>'
            '<button class="vr-pdf" type="button" id="vr-pdf">📄 Download my answers (PDF)</button>'
            '<div style="font-size:15.5px">Choose <b>Save as PDF</b>, then upload that file to the Canvas assignment.</div></div>'
            '</div></section>'
            % (E(S['kicker']), E(S['title']), opti(W['opti']['postcard'], 'postcard'), S['look'], E(S['do']), chips, wframes, wr['min'], E(W['stamp']), E(S['full'])))

    game = {'type': 'pies', 'rounds': S['rounds'], 'names': S['names'], 'signWords': S['signWords'], 'piece': S['piece'], 'undo': S['undo'],
            'colors': DCOL, 'min': wr['min'], 'frames': [f['lead'] for f in wr['frames']]}
    cfg = {'pre': W['id'], 'clips': clips, 'game': game, 'canvas': W['canvasName'], 'title': W['title'], 'week': wk,
           'lesson': W['lesson'], 'stamp': W['stamp'], 'video': 'assets/video/teacher/g3math-vr-%s.mp4' % wk if repo else ''}

    paths = ('<div class="vr-paths" role="group" aria-label="Pick your path">'
             '<button class="vr-path" type="button" data-path="vr-trip" aria-pressed="true"><span class="ic">🚌</span><span><b>Field Trip (VR)</b><small>Earn the %s patch</small></span></button>'
             '<button class="vr-path" type="button" data-path="vr-post" aria-pressed="false"><span class="ic">📮</span><span><b>No headset today? Postcard Day</b><small>Do it on your computer</small></span></button></div>'
             % E(B['name']))

    video = '<div class="vr-video" id="vr-video" hidden><div class="wl-card"><div class="vr-kick">From your teacher</div><video controls preload="none"></video></div></div>'

    cred = []
    for k in used:
        c = credits[k]
        cred.append('%s: <a href="%s" target="_blank" rel="noopener">%s</a>, %s (%s)'
                    % (E(k), E(c['url']), E(c['title'].replace('File:', '')), E(c['artist'] or 'unknown'), E(c['license'])))
    credits_html = ('<footer class="vr-credits"><b>Photo credits</b> (Wikimedia Commons): ' + '; '.join(cred)
                    + '. Fraction circle and sign pictures are drawn models. Opti the owl © Optima Academy Online.</footer>')

    logo = 'assets/vr/optima-logo.png' if repo else b64(kitfile('shared/optima-logo.png'), 'image/png')
    header = ('<div class="header"><div class="header-brand"><div class="header-logo"><img src="%s" alt="Optima Academy"></div>'
              '<div><div class="header-org">Optima Academy Online</div><div class="header-sub">An Education Experience Company</div></div></div>'
              '<div class="header-title">%s VR: %s</div><div class="header-badge"><span>%s</span><span>Week %s · VR Field Trip</span></div></div>'
              % (logo, E(W['lesson']), E(W['title']), W['emoji'], wk))
    details = ''.join('<span>%s</span>' % E(d) for d in W['details'])
    top = ('<div class="wl-top"><div class="wl-hdr"><button class="wl-pill" id="wl-details-btn" aria-expanded="false">Activity details ▾</button></div>'
           '<div class="wl-details" id="wl-details">%s</div></div>' % details)

    if repo:
        css = '<link rel="stylesheet" href="assets/vr/base.css"><link rel="stylesheet" href="assets/vr/vr.css">'
        js = '<script src="assets/vr/vr.js"></script>'
    else:
        base = open(kitfile('shared/wf-lesson.css'), encoding='utf-8').read()
        css = '<style>%s</style><style>%s</style>' % (base, open(os.path.join(KIT, 'engine', 'vr.css'), encoding='utf-8').read())
        js = '<script>%s</script>' % open(os.path.join(KIT, 'engine', 'vr.js'), encoding='utf-8').read()

    page = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<!-- G3 Math VR · Week %s · built by tools/vr/build_vr.py from weeks/%s/week.json. Edit the JSON, not this file. -->'
            '<title>%s VR · %s</title>%s</head><body class="g3m-vr"><div class="page-wrap">%s%s<main class="vr">%s%s%s%s%s</main>%s</div>'
            '<script>window.VR=%s;</script>%s</body></html>'
            % (wk, wk, E(W['lesson']), E(W['title']), css, header, top, hook, opti(W['opti']['brief'], 'brief'), video, paths,
               vr + post, credits_html, json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/'), js))
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    open(out_path, 'w', encoding='utf-8').write(page)
    missing = [k for k in used if k not in credits]
    print('built', out_path, '%.1f MB' % (len(page) / 1e6), 'clips:', len(clips), 'of', len(W['voice']), 'missing credits:', missing)


def help_drawer(W, help_img):
    m = E(W['map'])
    def s(n, img, title, text):
        return '<div class="vr-hs"><img src="%s" alt="%s" loading="lazy"><div class="t"><b class="k">%s</b><b>%s</b><br>%s</div></div>' % (help_img(img), E(title), n, E(title), text)
    return ('<details class="vr-help" id="vr-help"><summary><span>🛟 Having trouble in VR?<small>Steps with pictures, and a how-to video</small></span></summary><div class="in">'
            '<div class="vid"><iframe data-src="https://www.youtube-nocookie.com/embed/slDH-WN4scY?rel=0" title="How-to video: Optima On-Demand and Canvas" allowfullscreen></iframe></div>'
            '<p style="font-size:15px">These pictures come from other maps. Your map will be <b>%s</b>, but the buttons are the same.</p>'
            '<h5>🖥️ First time only: connect Canvas (on your computer)</h5>'
            + s(1, 'vr-canvas-help-01-login.jpg', 'Log in', 'Go to <b>xr.optimaed.com</b>. Log in with your VR login.')
            + s(2, 'vr-canvas-help-02-authorize.jpg', 'Connect to Canvas', 'Click <b>Connect to Canvas</b>. Log in to Canvas, then click <b>Authorize</b>. You will see <b>Canvas connection completed</b>.')
            + s(3, 'vr-canvas-help-03-connected.jpg', 'Find our class', 'Click <b>Canvas</b> on the left and pick our class. You only do this one time.')
            + '<h5>📄 Only if the assignment has a file</h5>'
            + s(4, 'vr-canvas-help-04-upload.jpg', 'Get the file ready', 'Open the assignment. Click <b>Open in Canvas</b> to download the file. Then click <b>My Files</b> and <b>Upload File</b>.')
            + '<h5>🥽 In the headset</h5>'
            + s(5, 'vr-canvas-help-05-explore.jpg', 'Explore tab', 'Click <b>Explore</b>. Type the map name in <b>Filter environments</b>.')
            + s(6, 'vr-canvas-help-06-begin-solo.jpg', 'Begin Solo', 'Click the map, then click <b>Begin Solo</b>.')
            + s(7, 'vr-canvas-help-07-canvas.jpg', 'Read the assignment', 'Press the <b>top button on your right controller</b>. Click the <b>Canvas</b> tab and pick our assignment. Tip: point at a mint side grip and squeeze to pull the tablet to your hand.')
            + s(8, 'vr-canvas-help-08-models.jpg', 'Bring out the models', 'Click <b>Models</b>. Type the gray word in the search box. Click a model to bring it out.')
            + s(9, 'vr-canvas-help-08b-move.jpg', 'Move and resize', 'Grab a model with the <b>palm trigger</b>. Use <b>both</b> palm triggers to make it bigger or smaller.')
            + s(10, 'vr-canvas-help-09-placed.jpg', 'Need a file?', 'Click <b>Library</b>, then <b>Files</b>. Pick your file to place it.')
            + s(11, 'vr-canvas-help-10-camera.jpg', 'Take a photo', 'Click <b>Library</b>, then <b>Camera</b>. Move the tablet until your build fits. Click <b>Take photo</b>.')
            + s(12, 'vr-canvas-help-11-choose.jpg', 'Pick your photo', 'Click the <b>Canvas</b> tab and pick our assignment. Click <b>Choose from My Files</b>, pick your newest photo, then <b>Use this file</b>.')
            + s(13, 'vr-canvas-help-12-submitted.jpg', 'Submit to Canvas', 'Click <b>Submit to Canvas</b>. Look for the green <b>Submitted</b> tag. To leave, press the <b>Meta button</b>, then click <b>Quit</b>.')
            + '<h5>🔁 Didn’t work in VR? Two other ways</h5>'
            + s(14, 'vr-canvas-help-13-portal-submit.jpg', 'Use the website', 'Go to <b>xr.optimaed.com</b> and click <b>Canvas</b>. Pick our assignment, click <b>Choose from My Files</b>, pick your photo and submit it.')
            + '<p style="font-size:15px">Your photos save to <b>My Files</b> at xr.optimaed.com. You can also download your photo there and upload it to the Canvas assignment yourself.</p>'
            '</div></details>') % m


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    build(a[0], a[1], repo='--repo' in sys.argv)
