# G3 Math VR kit (`tools/vr/`) — one weekly VR page (Field Trip with Opti)

Goes with the **last teaching lesson of the week** (skill `g3-math-vr-activity`). Ported 9 Nov 2026 from the
G3 science kit (`optima-3rd-science/tools/vr/`); the science kit is untouched.

```
python3 check_vr.py weeks/WW/week.json                                   # rules (0 FAIL)
python3 build_vr.py weeks/WW/week.json out/G3-Math-Week-WW-VR-mockup.html
python3 check_vr.py weeks/WW/week.json out/G3-Math-Week-WW-VR-mockup.html   # + reading load per path
node playtest_vr.js out/G3-Math-Week-WW-VR-mockup.html 1150 out/pt       # needs playwright (cloud container)
node playtest_vr.js out/G3-Math-Week-WW-VR-mockup.html 420 out/pt
python3 build_vr.py weeks/WW/week.json ../../vr-WW.html --repo           # live page (assets referenced)
```
playtest prints one line: errors [], steps 5, badge true, help 14/14, game n/n, words ✓, stamp true, pdf ok, sideways false.

- `engine/vr.css`, `engine/vr.js`: no week words. Repo copies: `assets/vr/vr.css`, `assets/vr/vr.js`;
  `shared/wf-lesson.css` → `assets/vr/base.css`; `shared/optima-logo.png` → `assets/vr/optima-logo.png`.
  Opti = `images/storybook/opti-owl.png` (already in the repo).
- `weeks/WW/`: week.json, credits.json, img/<key>.jpg (≤1280 px, q≈62–70), audio/opti-<clip>.mp3
  (brief, step1–5, extra, postcard; no done/badge clip). Repo copies: `assets/vr-WW/`.
- Math models on the model cards are **drawn** by build_vr.py (`draw: {"d": 8}` = a fraction circle slice in the
  Math Tools library color; `draw: {"sign": "<"}`), so most weeks need only the hook photo.
- Postcard Day game types: `pies` (week 19: build each plate slice by slice, then drag/tap the sign). Add a new
  mechanic DATA-driven next to it and re-run every earlier week's playtest.
- `vr-assets.csv` + `vr-context.md`: the app's asset list and working context (copied from
  `optima-3rd-ela/Planning docs/`). The checker needs exact map and model names from the CSV.
- `pacing-g3.json`: G3 weeks from the planning table (4 days, CC/SA count). The checker uses it to make sure the
  VR sits on the week's last teaching lesson.
- `bannedNumbers` in week.json: IP/CC/SA (and lesson) fractions. A pair listed together may not both appear.
- Help drawer images: `images/vr-canvas-help-*.jpg` at the repo root (copied from optima-4th-science).
- Pilot: week 19, 3.09.04 VR · Pie Night (Optima Sydney Restaurant).

## v2 (weeks 17, 18, 20 to 32) · built 2 Dec 2026 · Parts 3 to 6 rules
Week 19 stays on v1 (above). Weeks 17, 18 and 20 to 32 use v2, which has its own engine files so the week 19 page keeps working.

```
python3 build_vr2.py weeks/WW/week.json out/G3-Math-Week-WW-VR.html        # preview, everything inline
python3 check_vr2.py weeks/WW/week.json out/G3-Math-Week-WW-VR.html        # must print 0 FAIL
python3 -m http.server 8765 --bind 127.0.0.1                               # playtest needs http (clipboard)
node playtest_vr2.js http://127.0.0.1:8765/out/G3-Math-Week-WW-VR.html 1150 out/pt   # also 420 and 375
python3 build_vr2.py weeks/WW/week.json ../../vr-WW.html --repo            # live page
```
- `engine/vr2.js`, `engine/vr2.css` → repo copies `assets/vr/vr2.js`, `assets/vr/vr2.css`. These load after `assets/vr/base.css` and `assets/vr/vr.css`.
- `calc_vr.py`: every answer key comes from code (`calc` expressions plus mistakes written as expressions). week.json never holds an answer.
- Game types: `deck` (4 choices), `odd` (4 tiles), `sort` (two-way plus why, 3 reasons), `order` (clean run), `flip` (memory pairs, then every pair rechecked).
  They all share one Recheck round: a card missed the first time comes back, and a wrong answer in Recheck sends it to the back of the pile. Choices reshuffle every time.
- Postcard Day: game, a note per model (the extra one too), 2 sentences, Explain your evidence, and a 2-sentence reflection. The stamp and the **Copy my postcard** button stay locked until all 5 are done.
  If the clipboard is blocked, the page selects the text and says "Press Ctrl+C (Cmd+C on a Mac)."
- No photos and no audio (audio budget 0). Every model picture is a drawing made in build_vr2.py.
- `"allowVideo": true` in a week's `vr` block turns on the "or ONE video of 30 seconds or less" turn-in line, once the headset check confirms video works.
