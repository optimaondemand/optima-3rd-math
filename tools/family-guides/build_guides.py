#!/usr/bin/env python3
"""Build G3 family guides for Units 10-15 in the style of parent-guide-unit-9.html.
Run from anywhere: python3 g3_guides.py <repo>  (writes parent-guide-unit-<U>.html into the repo root)."""
import sys, os, re

REPO = sys.argv[1]
TPL = open(os.path.join(REPO, 'parent-guide-unit-9.html'), encoding='utf-8').read()
HEAD = TPL[:TPL.index('<body>')]

def F(n, d):
    return f'<span class="frac"><span class="num">{n}</span><span class="den">{d}</span></span>'

HOW_COMMON = [
    ('🗂️', '<strong>Three tabs, in order:</strong> Warm-Up → Lesson → Show What You Know. The Lesson tab has three stops: <strong>Learn it</strong>, <strong>Practice together</strong> (fixing common mix-ups) and <strong>On your own</strong>.'),
    ('📖', '<strong>Opti opens a storybook.</strong> Each lesson starts with Opti, the Optima owl, and a page of real art from long ago. Opti\'s notes have a play button so your student can listen, and the lesson works on one step at a time.'),
    ('🔨', '<strong>The work is in "Jobs."</strong> Each job is one step. Jobs marked <strong>✏️ Write</strong> ask for a sentence or two, and some lessons end with an optional bonus.'),
    ('👀', '<strong>"What am I looking at?"</strong> buttons explain every picture and tool in plain words.'),
    ('💡', '<strong>Stuck?</strong> Each job has a <strong>Need a hint?</strong> button, a link to an online tool, and often a tip from a Math Crew classmate.'),
    ('🎛️', '<strong>Buttons at the top:</strong> 🔊 Read aloud reads the page, 🎵 Music plays background music, ✨ Motion turns animations on or off, and Standards shows the Florida standards for the lesson.'),
    ('💾', '<strong>Answers save as your student works,</strong> but only on that device. Switching computers or clearing the browser loses them.'),
    ('📋', '<strong>Turning in:</strong> at the bottom of Show What You Know, press <strong>Gather my answers</strong>, then <strong>Copy</strong> (or <strong>Print or save as PDF</strong>). Open the lesson\'s assignment in Canvas, paste the answers or upload the PDF, and press <strong>Submit</strong>.'),
    ('✏️', '<strong>Practice, the concept check and the unit check</strong> are linked in the Canvas module after the lessons they go with.'),
]

def vr_card(v):
    return f'''<section class="card">
  <div class="card-head"><span class="ico">🥽</span><h2>VR Day: {v['name']}</h2><span class="tag">Week {v['week']} · about 15 minutes</span></div>
  <p>This goes with Lesson {v['lesson']}. {v['story']}</p>
  <div class="two">
    <div class="box b-sky"><span class="k">🚌 Field Trip (with a headset)</span>
      <ol class="vr">
        <li>Read the trip ticket and the list of models to bring out.</li>
        <li>In the headset, open the On-Demand app and go to <strong>{v['map']}</strong>.</li>
        <li>{v['build']}</li>
        <li>Take one photo of the build and send it to Canvas from the headset. Look for the green <strong>Submitted</strong> tag.</li>
      </ol>
      <p class="note">First time only: connect Canvas at xr.optimaed.com. Photos also save to My Files there, so they can be uploaded by hand if the headset send doesn't work.</p>
    </div>
    <div class="box b-sage"><span class="k">📮 Postcard Day (no headset)</span>
      <ol class="vr">
        <li>Build the same thing right on the page.</li>
        <li>Finish every item on the checklist.</li>
        <li>Write a short postcard to Opti about what you built and why it works.</li>
        <li>Press <strong>Copy my postcard</strong>, open the Canvas assignment, choose <strong>Text Entry</strong>, paste and press <strong>Submit Assignment</strong>.</li>
      </ol>
    </div>
  </div>
  <p class="note">A <strong>Having trouble in VR?</strong> drawer on the page has step-by-step pictures and a how-to video.</p>
</section>
'''

def build(u):
    d = UNITS[u]
    rows = []
    for r in d['rows']:
        if r[0] == 'chk':
            rows.append(f'      <tr class="chk-row"><td class="ln">Check<span>{r[1]}</span></td><td colspan="2"><span class="ttl">{r[2]}</span> <span class="small">{r[3]}</span></td></tr>')
        else:
            lid, short, ttl, small, eg, egs = r
            rows.append(f'      <tr><td class="ln">{lid}<span>{short}</span></td><td><span class="ttl">{ttl}</span><br><span class="small">{small}</span></td><td class="hide-sm"><span class="eg">{eg}</span><div class="small">{egs}</div></td></tr>')
    chips = ''.join(f'<span class="chip">{c}</span>' for c in d['chips'])
    how = '\n'.join(f'    <li><span class="i">{i}</span><span>{t}</span></li>' for i, t in HOW_COMMON[:2] + d.get('how_extra', []) + HOW_COMMON[2:])
    words = '\n'.join(f'    <div class="word"><b>{w}</b><span>{m}</span></div>' for w, m in d['words'])
    mist = '\n'.join(f'    <li><strong>{a}</strong> {b}</li>' for a, b in d['mist'])
    home = '\n'.join(f'    <li><strong>{a}</strong> {b}</li>' for a, b in d['home'])
    stops = '\n'.join(f'    <div class="stop{(" " + c) if c else ""}">{t}<div class="bx"></div></div>' for t, c in d['tracker'])
    vrs = ''.join(vr_card(v) for v in d['vr'])
    title = f"Unit {u} Family Guide · 3rd Grade Math · Optima Academy Online"
    head = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', HEAD, flags=re.S)
    return f'''{head}<body>
<div class="wrap">

<header class="head">
  <div class="brand"><img alt="" src="https://raw.githubusercontent.com/optimaondemand/optima-assets/eeb0b335630058906d52f478028361d352253a93/images/Optima%20Final%20Circle%20-%20Owl%20Only.png"><div><b>Optima Academy Online</b><small>An Education Experience Company</small></div></div>
  <h1>Unit {u} Family Guide: {d['name']}</h1>
  <p class="sub">{d['sub']}</p>
  <div class="chips"><span class="chip lead">3rd Grade Math · Unit {u}</span>{chips}</div>
  <button class="print-btn" type="button" onclick="window.print()">🖨️ Print this guide</button>
</header>

<div class="book" aria-label="Opti's storybook, open to Chapter {u}">
  <div class="book-in">
    <div class="pg">
      <figure class="plate"><img src="images/storybook/{d['img']}" alt="{d['alt']}"><figcaption>{d['cap']}</figcaption></figure>
    </div>
    <div class="pg r">
      <div class="chap">Chapter {u}</div>
      <div class="chap-t">{d['chap']}</div>
      <div class="orn" aria-hidden="true"></div>
      <p class="chap-s">{d['where']}</p>
      <div class="chap-l">{d['story']}</div>
    </div>
  </div>
  <img class="owl" src="images/storybook/opti-owl.png" alt="Opti the owl, sitting on the open book">
</div>

<section class="card">
  <div class="card-head"><span class="ico">🧭</span><h2>How the Lesson Pages Work</h2></div>
  <ul class="how">
{how}
  </ul>
</section>

<section class="card">
  <div class="card-head"><span class="ico">🗺️</span><h2>This Unit at a Glance</h2></div>
  <p>{d['glance']}</p>
  <div class="two">
    <div class="box b-gold"><span class="k">The big idea</span><p style="margin:0">{d['big']}</p></div>
    <div class="box b-sky"><span class="k">{d['box2'][0]}</span><p style="margin:0">{d['box2'][1]}</p></div>
  </div>
</section>

<section class="card">
  <div class="card-head"><span class="ico">📅</span><h2>Lesson by Lesson</h2></div>
  <table class="days">
    <thead><tr><th>Lesson</th><th>What we learn</th><th class="hide-sm">An example</th></tr></thead>
    <tbody>
{chr(10).join(rows)}
    </tbody>
  </table>
</section>

{vrs}
<section class="card">
  <div class="card-head"><span class="ico">📐</span><h2>How We Teach It</h2></div>
  {d['teach']}
</section>

<section class="card">
  <div class="card-head"><span class="ico">🔤</span><h2>Words to Know</h2></div>
  <div class="words">
{words}
  </div>
</section>

<section class="card">
  <div class="card-head"><span class="ico">⚠️</span><h2>Mix-Ups to Watch For</h2></div>
  <p class="small">These are the mix-ups your student fixes in each lesson's "Practice together" stop.</p>
  <ul class="mist">
{mist}
  </ul>
</section>

<section class="card">
  <div class="card-head"><span class="ico">🏠</span><h2>Try It at Home</h2></div>
  <ol class="home">
{home}
  </ol>
  <p class="note">The best question to ask at home: <strong>{d['bestq']}</strong></p>
</section>

<section class="card">
  <div class="card-head"><span class="ico">✅</span><h2>Unit {u} Tracker</h2><span class="tag">Chapter {u} · {d['chap']}</span></div>
  <p class="small">Check off each stop as your student finishes it.</p>
  <div class="tracker">
{stops}
  </div>
</section>

<p class="foot">Optima Academy Online · 3rd Grade Math · Unit {u} Family Guide</p>
<p class="credit">{d['credit']} Opti the owl © Optima Academy Online.</p>
</div>
</body>
</html>
'''

def rule(lines):
    return '<div class="rule">' + ''.join(f'<div>{l}</div>' for l in lines) + '</div>'

UNITS = {
10: dict(
    name='Fractions, Part 2',
    sub='Equivalent fractions, simplest form, comparing fractions, and adding and taking away fractions',
    chips=['7 lessons', '2 VR days', 'Concept check after 3.10.04', 'Unit 10 Summative at the end', 'Dimensions Math 3B, Chapter 10'],
    img='sb-bach-plate.jpg', alt='A painting of Johann Sebastian Bach in a dark coat and a white wig. He holds a small page of music.',
    cap='Johann Sebastian Bach, painted in 1748', chap="Bach's Measures", where='Leipzig, Germany · about 300 years ago',
    story='This unit, Opti opens his storybook to Johann Sebastian Bach. In Bach\'s music, one measure is one whole, and he could fill it with one long note or many short ones. Your student builds and plays measures to find fractions that look different but fill the same amount of time.',
    how_extra=[('🔊', '<strong>Sound is part of the math.</strong> Your student builds rows of notes and presses Play: if two rows end on the same beat, the fractions are equal. Headphones or speakers help.')],
    glance='Your student learns that one amount can have many fraction names. They find <strong>equivalent fractions</strong> by splitting or grouping parts, write a fraction in <strong>simplest form</strong>, compare fractions whose parts are different sizes, and add and take away fractions with the same denominator, including in story problems.',
    big='<strong>Equivalent fractions name the same amount.</strong> Split every part the same way, or group the parts the same way: the numerator and the denominator change, but the shaded amount does not.',
    box2=('Two ways to compare', '<strong>Make the parts the same size</strong> by re-cutting one fraction, then count.<br><strong>Use the halfway line:</strong> a fraction less than ' + F(1, 2) + ' is smaller than a fraction more than ' + F(1, 2) + '.'),
    rows=[
        ('3.10.01', 'Equivalent fractions', 'Two fraction names for the same amount.', 'Two players share one measure: two one-third notes end on the same beat as eight one-twelfth notes. Your student splits fifths into tenths and groups tenths into fifths, and sees the shaded part never changes.', F(1, 5) + ' = ' + F(2, 10), 'Split every fifth into 2 equal pieces: 10 pieces, 2 shaded.'),
        ('3.10.02', 'Finding equivalents', 'Multiply the numerator and the denominator by the same number.', 'Splitting every part into 2 doubles both numbers. Your student finds missing numbers and uses the times table to list a fraction\'s equivalents.', F(3, 4) + ' = ' + F(9, 12), '× 3 on the top and × 3 on the bottom.'),
        ('3.10.03', 'Simplest form', 'Divide the numerator and the denominator by the same number.', 'Grouping parts into bigger parts gives a simpler name. Your student keeps dividing until no number but 1 divides both. (A Grade 4 preview.)', F(6, 16) + ' = ' + F(3, 8), '÷ 2 on the top and ÷ 2 on the bottom.'),
        ('chk', 'Concept check', 'A short concept check.', 'After lesson 3.10.04, a short check on equivalent fractions, simplest form and comparing helps the teacher catch mix-ups.'),
        ('3.10.04', 'Comparing, Part 1', 'Compare fractions with different-size parts by re-cutting one of them.', 'Your student re-cuts sixths into twelfths so both fractions use the same size parts, then compares with &lt;, &gt; or =.', F(1, 6) + ' &lt; ' + F(5, 12), F(1, 6) + ' = ' + F(2, 12) + ', and 2 twelfths is less than 5 twelfths.'),
        ('3.10.05', 'Comparing, Part 2', 'Compare fractions to the benchmark one-half, or by the missing piece.', 'Find half of the denominator to tell which side of ' + F(1, 2) + ' a fraction is on. If both are close to 1, the one with the smaller missing piece is greater.', F(3, 8) + ' &lt; ' + F(4, 6), F(3, 8) + ' is less than half; ' + F(4, 6) + ' is more than half.'),
        ('3.10.06', 'Adding and taking away', 'Add and take away fractions with the same denominator.', 'Count the pieces: the pieces stay the same size, so the denominator stays the same. To take from 1 whole, cut it into pieces first. (A Grade 4 preview.)', F(3, 11) + ' + ' + F(4, 11) + ' = ' + F(7, 11), '1 − ' + F(2, 5) + ' = ' + F(5, 5) + ' − ' + F(2, 5) + ' = ' + F(3, 5)),
        ('3.10.07', 'Story problems', 'Choose to add or take away, and solve two-step fraction problems.', 'Clue words help: "in all" says add, "left" says take away, "how much more" says find the gap. Your student also checks if an answer can be written more simply.', F(5, 8) + ' − ' + F(3, 8) + ' = ' + F(2, 8) + ' = ' + F(1, 4), 'How much more water is in one jug than the other?'),
        ('chk', 'End of unit', 'Unit 10 Summative.', 'The unit check that comes after lesson 3.10.07.'),
    ],
    vr=[
        dict(name='Bach Plays It Simple', week=20, lesson='3.10.03', map='Globe Theatre', story='Opti takes the class to an old theater, where Bach can play 4 short notes or 1 long note. Your student shows that <strong>4 eighths and 1 half</strong> are the same length.', build='Build the two rows of notes so they end at the same place.'),
        dict(name='Candle Pages', week=21, lesson='3.10.06', map='Medieval Town (Rainy)', story='In an old town on a rainy night, a copyist writes 2 sixths of a page and then 3 sixths more. Your student <strong>adds sixths</strong> by candlelight to find how much was written in all.', build='Build both parts of the page and the total.'),
    ],
    teach='<p>Your student starts with something they can see and hear: a measure of music built from note tiles. Then the same idea moves to fraction strips and number lines, and only then to written fractions. To find an equivalent fraction, they do the same thing to the top and the bottom.</p>' + rule(['Split every part into the same number of pieces: multiply the top and the bottom by the same number.', 'Group the parts the same way: divide the top and the bottom by the same number.', 'Same denominator? Add or take away the numerators. The denominator stays.']) + '<p style="margin-top:14px"><strong>The Math Crew.</strong> Each Learn stop shows four ways to see the same fraction and asks which way is most like your student\'s own thinking.</p>',
    words=[('equivalent fractions', 'fractions that name the same amount, like ' + F(1, 2) + ' and ' + F(4, 8)), ('simplest form', 'a fraction whose top and bottom can only both be divided by 1, like ' + F(3, 8)), ('numerator', 'the top number: how many parts'), ('denominator', 'the bottom number: how many equal parts make the whole'), ('benchmark', 'a helpful number to compare with, like ' + F(1, 2)), ('measure', 'in music, one whole bar of beats')],
    mist=[('Adding instead of multiplying.', 'Adding 2 to the top and bottom of ' + F(1, 3) + ' gives ' + F(3, 5) + ', which is not equivalent. Multiply both instead.'), ('Changing only one number.', 'Multiplying only the denominator makes the parts smaller but not more of them. Do the same to both.'), ('Stopping too soon.', F(4, 8) + ' can still be divided again: ' + F(2, 4) + ', then ' + F(1, 2) + '.'), ('Counting different-size pieces.', '2 sixths and 3 twelfths can\'t be compared by counting until the parts are the same size.'), ('"Bigger denominator, bigger fraction."', 'More parts in the whole makes each part smaller.'), ('Adding the denominators.', F(2, 7) + ' + ' + F(3, 7) + ' is ' + F(5, 7) + ', not ' + F(5, 14) + '. The pieces stay sevenths.')],
    home=[('Measuring cups.', 'Show that two ' + F(1, 4) + ' cups fill the same amount as one ' + F(1, 2) + ' cup.'), ('Paper strips.', 'Fold one strip into fourths and another into eighths. Shade ' + F(3, 4) + ' and find the matching number of eighths.'), ('Pizza or pie.', 'If a pizza has 8 slices and 4 are eaten, what fraction is left? Can you say it a simpler way?'), ('Half or more?', 'Name a fraction and have your student say if it is more or less than one half, and why.'), ('Clap the beat.', 'Clap one long clap, then two shorter claps in the same time. Same amount, new name.')],
    bestq='"How do you know those two fractions name the same amount?"',
    tracker=[('3.10.01 Equivalent fractions', ''), ('3.10.02 Finding equivalents', ''), ('3.10.03 Simplest form', ''), ('VR · Bach Plays It Simple', 'vr'), ('3.10.04 Comparing, Part 1', ''), ('Concept check', 'test'), ('3.10.05 Comparing, Part 2', ''), ('3.10.06 Adding and taking away', ''), ('VR · Candle Pages', 'vr'), ('3.10.07 Story problems', ''), ('Unit 10 Summative', 'test')],
    credit='Art: Elias Gottlob Haussmann, Johann Sebastian Bach, 1748, public domain.'),
11: dict(
    name='Measurement',
    sub='Meters and centimeters, kilometers, liters and milliliters, kilograms and grams, and measurement word problems',
    chips=['7 lessons', '2 VR days', 'Concept check after 3.11.04', 'Unit 11 Summative at the end', 'Dimensions Math 3B, Chapter 11'],
    img='sb-mesures-plate.jpg', alt='An old black-and-white print of three people. One pours a drink into a measuring cup, one weighs things on a balance, and a man holds up a long stick to measure a piece of cloth.',
    cap='Using the new measures, a print made in Paris in 1800', chap='The Meter of Paris', where='Paris, France · about 230 years ago',
    story='This unit, Opti opens his storybook to Paris, where the meter, the liter and the gram were invented so everyone could measure the same way. Your student measures cloth, roads, milk and flour with the new measures, just as the shopkeepers of Paris learned to.',
    glance='Your student measures length in <strong>meters and centimeters</strong> and long distances in <strong>kilometers</strong>, reads beakers in <strong>liters and milliliters</strong>, reads scales in <strong>kilograms and grams</strong>, and solves measurement word problems. They also read a thermometer in degrees.',
    big='<strong>One big unit is made of many small units.</strong> 1 m = 100 cm. 1 km = 1,000 m. 1 L = 1,000 mL. 1 kg = 1,000 g. To take away, break one big unit into small units.',
    box2=('Read the marks', 'Before reading a beaker, a scale or a thermometer, find <strong>what each mark is worth</strong>. Then count from a numbered mark.'),
    rows=[
        ('3.11.01', 'Meters and centimeters', 'One meter is 100 centimeters.', 'Your student measures things longer than a meter, writes one length two ways, and compares lengths after writing them in the same unit.', '1 m 45 cm = 145 cm', '1 m is 100 cm, plus 45 cm.'),
        ('3.11.02', 'Subtracting from meters', 'Take centimeters away from whole meters.', 'Break one meter into 100 cm, take the centimeters from it, and keep the other meters whole. Check by adding back.', '8 m − 1 m 26 cm = 6 m 74 cm', 'Break 1 m into 100 cm: 100 − 26 = 74.'),
        ('3.11.03', 'Kilometers', 'One kilometer is 1,000 meters.', 'Your student builds a kilometer from ten 100 m pieces, changes kilometers and meters both ways, and compares distances, including a winding road and a straight path.', '2,600 m = 2 km 600 m', '1,000 m make each kilometer.'),
        ('3.11.04', 'Subtracting from kilometers', 'Take meters away from whole kilometers.', 'Break one kilometer into 1,000 meters, take the meters from it, and keep the other kilometers whole.', '7 km − 2 km 640 m = 4 km 360 m', '1,000 − 640 = 360.'),
        ('chk', 'Concept check', 'A short concept check.', 'After lesson 3.11.04, a short check on meters, centimeters and kilometers.'),
        ('3.11.05', 'Liters and milliliters', 'Read a beaker; 1 liter is 1,000 milliliters.', 'Find what each mark on a beaker is worth, then count. Your student also reads a thermometer in degrees.', '1 L 250 mL = 1,250 mL', 'A full liter bottle plus 250 mL more.'),
        ('3.11.06', 'Kilograms and grams', 'Read a scale; 1 kilogram is 1,000 grams.', 'Read the marks on a scale, level a balance, and compare weights.', '2 kg 50 g = 2,050 g', 'Keep the zero: 50 g, not 500 g.'),
        ('3.11.07', 'Word problems', 'Solve measurement word problems with a bar model.', 'Read it, draw a bar model, change to one unit, then solve and write the answer in compound units.', '1 m 80 cm + 72 cm = 2 m 52 cm', '180 cm + 72 cm = 252 cm.'),
        ('chk', 'End of unit', 'Unit 11 Summative.', 'The unit check that comes after lesson 3.11.07.'),
    ],
    vr=[
        dict(name='Ribbon Shop', week=22, lesson='3.11.02', map='Old Town', story='At an old town shop, the ribbon seller cuts <strong>60 cm from 1 meter</strong>. Your student finds how much ribbon is left.', build='Build the meter of ribbon and cut 60 cm from it.'),
        dict(name='The Milk Jug', week=23, lesson='3.11.05', map='Optima Chemistry Lab', story='In a science lab, the milk seller has a 1 liter jug. Your student lines up beakers to find which ones <strong>fill exactly 1 liter</strong>.', build='Line up the beakers that make 1 liter.'),
    ],
    teach='<p>Your student measures real things on the screen first: a cloth on a meter stick, water in a beaker, flour on a scale. Then they write the measure two ways and only then calculate. To subtract from whole units, they break one big unit into small ones.</p>' + rule(['1 m = 100 cm', '1 km = 1,000 m', '1 L = 1,000 mL', '1 kg = 1,000 g']) + '<p style="margin-top:14px"><strong>Compound units.</strong> An answer like 252 cm is written the tidy way as 2 m 52 cm.</p>',
    words=[('meter (m)', 'about the width of a door; 100 centimeters'), ('centimeter (cm)', 'about the width of a fingernail'), ('kilometer (km)', '1,000 meters; used for long distances'), ('liter (L)', '1,000 milliliters; a big water bottle'), ('milliliter (mL)', 'a few drops of water'), ('kilogram (kg)', '1,000 grams; a bag of sugar'), ('gram (g)', 'about the weight of a paper clip'), ('compound units', 'a measure in two units, like 2 m 52 cm')],
    mist=[('Losing a zero.', '1 m 5 cm is 105 cm, not 15 cm. 2 kg 50 g is 2,050 g.'), ('Using 100 for everything.', 'There are 100 cm in a meter, but 1,000 m in a kilometer, 1,000 mL in a liter and 1,000 g in a kilogram.'), ('Keeping every meter.', 'In 8 m − 1 m 26 cm, one of the 8 meters is broken into 100 cm. Only 6 whole meters are left.'), ('Mixing units.', 'Change both measures to the same unit before adding, subtracting or comparing.'), ('Reading the top number.', 'Find what each mark is worth before reading a beaker or scale.')],
    home=[('Kitchen measures.', 'Look at milk, juice and water bottles. Which hold 1 liter? Which hold less?'), ('Weigh it.', 'Use a kitchen or bathroom scale to weigh things in kilograms and grams.'), ('Meter hunt.', 'Find things in your home that are longer or shorter than 1 meter.'), ('Car trip.', 'Read a road sign or map distance in kilometers. How many meters is that?'), ('Change it.', 'Say a length like 3 m 40 cm and ask how many centimeters it is.')],
    bestq='"What unit is that, and how many of the small unit make one big unit?"',
    tracker=[('3.11.01 Meters and centimeters', ''), ('3.11.02 Subtracting from meters', ''), ('VR · Ribbon Shop', 'vr'), ('3.11.03 Kilometers', ''), ('3.11.04 Subtracting from kilometers', ''), ('Concept check', 'test'), ('3.11.05 Liters and milliliters', ''), ('VR · The Milk Jug', 'vr'), ('3.11.06 Kilograms and grams', ''), ('3.11.07 Word problems', ''), ('Unit 11 Summative', 'test')],
    credit='Art: Usages des Nouvelles Mesures, L. F. Labrousse after J. P. Delion (Paris, 1800), public domain, via Wikimedia Commons.'),
12: dict(
    name='Geometry',
    sub='Circles, angles, right angles, triangles, four-sided shapes and lines of symmetry',
    chips=['7 lessons', '3 VR days', 'Unit 12 Summative at the end', 'Dimensions Math 3B, Chapter 12'],
    img='sb-athens-full.jpg', alt='A huge painting of a grand hall with arches. Many people in robes stand and talk on wide steps. In the lower right corner, a man bends over a slate with a compass.',
    cap='"The School of Athens," Raphael, 1509 to 1511', chap="Euclid's Compass", where='Alexandria, Egypt · about 300 BC',
    story='This unit, Opti opens his storybook to Euclid, the teacher in Alexandria who wrote the most famous geometry book of all time. With a compass and a straight edge, your student draws circles, finds square corners and names shapes the way Euclid did.',
    glance='Your student finds the parts of a <strong>circle</strong>, names and sizes <strong>angles</strong>, checks for <strong>right angles</strong>, builds and names <strong>triangles</strong> and <strong>four-sided shapes</strong>, and tests shapes for <strong>lines of symmetry</strong>. The unit ends by drawing circles with a compass, like Euclid.',
    big='<strong>Shapes are named by what you can check:</strong> how many sides, which sides are equal or parallel, and which corners are square.',
    box2=('The square-corner checker', 'Your student folds a scrap of paper twice to make a <strong>right-angle checker</strong> and uses it all unit to test corners: less than, equal to, or greater than a right angle.'),
    rows=[
        ('3.12.01', 'Circles', 'The center, the radius and the diameter.', 'Every point on a circle is the same distance from the center. The diameter goes through the center and is as long as 2 radii.', 'radius 4 cm → diameter 8 cm', 'diameter = 2 × radius'),
        ('3.12.02', 'Angles', 'The vertex, the rays and the size of an angle.', 'Your student checks angles with a square corner: less than, equal to, or greater than a right angle. Long rays do not make an angle bigger.', 'smaller than a right angle', 'The opening decides the size, not the length of the rays.'),
        ('3.12.03', 'Right angles', 'Find right angles and perpendicular lines.', 'Fold a right-angle checker, mark the square corners in a shape, and tell when two lines are perpendicular.', 'a door corner = a right angle', 'Both sides of the checker line up.'),
        ('3.12.04', 'Triangles', 'What makes a shape a triangle.', 'Three straight sides that meet end to end with no gaps. Your student builds triangles with rods and on a geoboard and names the sides, vertices and angles.', '3 sides, 3 vertices, 3 angles', 'A bent side or a gap means it is not a triangle.'),
        ('3.12.05', 'Properties of triangles', 'Name a triangle by its sides and by its angles.', 'Count the equal sides for one name and check the corners for the other, so one triangle gets two names.', 'two equal sides + a right angle', 'One name for the sides, one for the angles.'),
        ('3.12.06', 'Four-sided shapes', 'Name four-sided shapes by their sides and corners.', 'Check three things: parallel sides, equal sides and square corners. Name trapezoids, parallelograms, rectangles, rhombuses and squares.', 'a square is a rectangle too', '4 square corners and 4 equal sides.'),
        ('3.12.07', 'Lines of symmetry', 'Fold to test whether two halves match, then draw with a compass.', 'If both halves land on top of each other, the fold is a line of symmetry. A shape can have none, one or more. Your student ends by drawing circles with a compass to build Euclid\'s first picture.', 'a rectangle has 2 lines', 'Fold it across and down; a diagonal fold does not match.'),
        ('chk', 'End of unit', 'Unit 12 Summative.', 'The unit check that comes after lesson 3.12.07.'),
    ],
    vr=[
        dict(name='Circles in the Sky', week=24, lesson='3.12.01', map='Optima Planetarium', story='In a star theater, Opti shows how Euclid drew circles from a center point. Your student finds the <strong>radius and the diameter</strong> of a circle.', build='Build the circle and mark its radius and diameter.'),
        dict(name='Temple Triangles', week=25, lesson='3.12.04', map='Pyramids of Giza', story='At the pyramids, triangles are everywhere. Your student builds a row of triangles and explains <strong>what makes a shape a triangle</strong>.', build='Build the row of triangles.'),
        dict(name='Matching Halves', week=26, lesson='3.12.07', map='Optima Gallery', story='In an art gallery, Opti points out buildings with two halves that match. Your student finds the <strong>fold lines in 3 shapes</strong>.', build='Build the 3 shapes and show each fold line.'),
    ],
    teach='<p>Your student builds every shape before naming it: rods, rubber bands on a geoboard, paper folds and a compass. Then they check the shape with simple tools and give it a name.</p>' + rule(['A circle: every point the same distance from the center.', 'An angle: two rays that meet at a vertex.', 'A right angle fits a square corner exactly.', 'A line of symmetry: fold and both halves match.']),
    words=[('center', 'the point in the middle of a circle'), ('radius', 'a line from the center to the edge of a circle'), ('diameter', 'a line across a circle through its center; 2 radii long'), ('angle', 'the opening between two rays that meet at a point'), ('vertex', 'the point where two sides or rays meet'), ('right angle', 'a square corner'), ('perpendicular', 'two lines that meet at a right angle'), ('parallel', 'lines that never meet, always the same distance apart'), ('line of symmetry', 'a fold line that makes two matching halves')],
    mist=[('Forgetting to double.', 'If the radius is 5 cm, the diameter is 10 cm, not 5 cm.'), ('A line that misses the center.', 'A line across a circle is only a diameter if it goes through the center.'), ('Looking at the long rays.', 'An angle with long rays is not bigger. Look at the opening.'), ('An almost-square corner.', 'A corner that looks square must be checked. Use the checker.'), ('One name for a triangle.', 'Every triangle gets a name for its sides and a name for its angles.'), ('"A square is not a rectangle."', 'A square has 4 square corners, so it is a rectangle too.'), ('Folding the wrong way.', 'A rectangle\'s diagonal fold does not make matching halves.')],
    home=[('Corner hunt.', 'Fold a paper right-angle checker and test corners at home: books, doors, tables.'), ('Circle tracing.', 'Trace around a cup or plate, then find the center by folding the paper circle.'), ('Shape spotting.', 'Look for triangles and four-sided shapes on buildings, signs and bridges.'), ('Fold test.', 'Fold paper cutouts of a heart, a star or a letter of the alphabet. Which have a line of symmetry?'), ('String circle.', 'Tie a pencil to a string, hold the other end still and draw a circle.')],
    bestq='"How did you check?"',
    tracker=[('3.12.01 Circles', ''), ('VR · Circles in the Sky', 'vr'), ('3.12.02 Angles', ''), ('3.12.03 Right angles', ''), ('3.12.04 Triangles', ''), ('VR · Temple Triangles', 'vr'), ('3.12.05 Properties of triangles', ''), ('3.12.06 Four-sided shapes', ''), ('3.12.07 Lines of symmetry', ''), ('VR · Matching Halves', 'vr'), ('Unit 12 Summative', 'test')],
    credit='Art: Raphael, The School of Athens, 1509–1511, Vatican Museums, public domain, via Wikimedia Commons.'),
13: dict(
    name='Area and Perimeter',
    sub='Area with square units, area of rectangles and composite figures, perimeter, and how area and perimeter differ',
    chips=['7 lessons', '2 VR days', 'Concept check after 3.13.04', 'Unit 13 Summative at the end', 'Dimensions Math 3B, Chapter 13'],
    img='sb-roman-mosaic.jpg', alt='A Roman floor made of thousands of small square stone tiles, set in rows to make a pattern.',
    cap='A Roman floor built from small square tiles, called tesserae', chap='The Mosaic Floor', where='A Roman town · about 1,900 years ago',
    story='This unit, Opti opens his storybook to a Roman town, where floors were made of thousands of tiny square tiles. Your student lays tiles to measure the space a floor covers, and lays a border cord to measure the way around it.',
    glance='Your student measures <strong>area</strong> by covering a shape with square units, learns the units for area, finds the area of <strong>rectangles</strong> by multiplying and of <strong>composite figures</strong> by splitting them, measures <strong>perimeter</strong>, and sees how area and perimeter are different measures of the same shape.',
    big='<strong>Area is the space inside, counted in square units. Perimeter is the distance around, counted in length units.</strong>',
    box2=('Multiply, don\'t count', 'If every row has the same number of squares, <strong>rows × squares in each row</strong> gives the area of a rectangle, the same as length × width.'),
    rows=[
        ('3.13.01', 'Area', 'Measure the space a shape covers with square units.', 'Cover the shape with same-size squares, no gaps and no overlaps, and count. Two half squares make one whole square unit.', '8 squares → area 8 square units', 'Two different shapes can have the same area.'),
        ('3.13.02', 'Units of area', 'Square centimeters, square inches, square feet and square meters.', 'A count like "8 squares" needs its unit. Centimeters measure length; square centimeters measure area.', '6 cm² (6 square centimeters)', 'A big garden uses square meters.'),
        ('3.13.03', 'Area of rectangles', 'Multiply rows by squares in each row.', 'Your student sees why that is length × width, why adding the sides is not the area, and finds a missing side from the area.', '4 cm × 6 cm = 24 cm²', '24 ÷ 4 = 6 finds the missing side.'),
        ('3.13.04', 'Composite figures', 'Split an L-shape or T-shape into rectangles and add.', 'Cut across, cut down, or take the whole box minus the missing part. Different splits give the same total.', '12 + 8 = 20 square units', 'An L cut into two rectangles.'),
        ('chk', 'Concept check', 'A short concept check.', 'After lesson 3.13.04, a short check on area.'),
        ('3.13.05', 'Perimeter', 'The distance all the way around a shape.', 'Lay a cord around the edge, or add the side lengths. Perimeter is in length units, not square units.', '3 + 4 + 5 = 12 cm', 'The perimeter of a triangle.'),
        ('3.13.06', 'Perimeter of rectangles', 'A fast way around a rectangle.', 'Double the length, double the width and add, or (length + width) × 2. A square is one side × 4. Work backward to find a missing side.', '(7 + 3) × 2 = 20 m', 'A 7 m by 3 m rectangle.'),
        ('3.13.07', 'Area and perimeter', 'Two different measures of one shape.', 'Same border, different floor; same floor, different border. The rectangle closest to a square holds the most area for its border.', '6 × 6 and 9 × 4: both 36 squares', 'Perimeters 24 and 26.'),
        ('chk', 'End of unit', 'Unit 13 Summative.', 'The unit check that comes after lesson 3.13.07.'),
    ],
    vr=[
        dict(name='Mosaic Floor', week=27, lesson='3.13.04', map='Roman Villa', story='In a Roman house, Opti shows a floor made from little tiles. Your student builds an <strong>L-shaped floor from 2 parts</strong> and finds its area.', build='Build the L floor from 2 rectangles of tiles.'),
        dict(name='Court Lines', week=28, lesson='3.13.07', map='Tennis Court', story='On a tennis court, there is a floor inside and lines around it. Your student builds a floor and its border and tells <strong>which is area and which is perimeter</strong>.', build='Build the floor and lay its border.'),
    ],
    teach='<p>Your student lays tiles before multiplying and lays a cord before adding sides. Then they write the number sentence. Every area answer gets a square unit, and every perimeter answer gets a length unit.</p>' + rule(['Area of a rectangle = length × width', 'Perimeter of a rectangle = (length + width) × 2', 'Composite figure: split into rectangles, find each area, add', 'Square units for area; length units for perimeter']),
    words=[('area', 'the space a flat shape covers, in square units'), ('square unit', 'a square used to measure area, like 1 square centimeter'), ('perimeter', 'the distance all the way around a shape'), ('composite figure', 'a shape made of rectangles joined together'), ('length and width', 'the long side and the short side of a rectangle')],
    mist=[('Adding the sides to find area.', 'Adding the four sides gives the perimeter, not the area.'), ('Counting the inside for perimeter.', 'Perimeter goes around the edge, not across the inside.'), ('Leaving off the unit.', 'Area is always a number and a square unit, like 12 cm².'), ('Using the whole box.', 'For an L-shape, the whole box is too much. Take away the missing part.'), ('"Same perimeter, same area."', 'Two rectangles can share a perimeter but cover different amounts of floor.')],
    home=[('Tile hunt.', 'Count the tiles on a floor, a wall or a game board. Can you multiply instead of counting all of them?'), ('Paper squares.', 'Cut out 12 paper squares. How many different rectangles can you make?'), ('Walk the edge.', 'Walk around a rug, a table or a room and count steps. That\'s its perimeter in steps.'), ('Garden plan.', 'Plan a garden on graph paper. What is its area? How much fence goes around it?'), ('Shoebox.', 'Measure the length and width of a shoebox lid and find its area.')],
    bestq='"Is that the inside or the way around?"',
    tracker=[('3.13.01 Area', ''), ('3.13.02 Units of area', ''), ('3.13.03 Area of rectangles', ''), ('3.13.04 Composite figures', ''), ('VR · Mosaic Floor', 'vr'), ('Concept check', 'test'), ('3.13.05 Perimeter', ''), ('3.13.06 Perimeter of rectangles', ''), ('3.13.07 Area and perimeter', ''), ('VR · Court Lines', 'vr'), ('Unit 13 Summative', 'test')],
    credit='Art: Patterned Roman mosaic floor at Volubilis, Morocco, photo by FuriousYogi, CC BY-SA 4.0, via Wikimedia Commons.'),
14: dict(
    name='Time',
    sub='Seconds, minutes and hours, finding end times and start times, and time across noon and midnight',
    chips=['5 lessons', '2 VR days', 'Concept check after 3.14.03', 'Unit 14 Summative at the end', 'Dimensions Math 3B, Chapter 14'],
    img='sb-sundial-plate.jpg', alt='A carved marble sundial from the ancient world: a hollowed stone bowl with hour lines cut into its curved face like the spokes of a fan.',
    cap="A marble sundial from the ancient world. The sun's shadow crossed the carved lines to show the hour.", chap='Ancient Timekeeping', where='A Greek and Roman story · long ago',
    story='This unit, Opti opens his storybook to long ago, when people told time with sundials and water clocks. Your student reads clocks, counts on and counts back on a time line, and works out how long things take.',
    glance='Your student reads a clock to the minute, tells a.m. from p.m., learns that <strong>60 seconds make 1 minute</strong> and <strong>60 minutes make 1 hour</strong>, finds end times by counting on, finds start times by counting back, and works across <strong>noon and midnight</strong>.',
    big='<strong>Time regroups by 60, not by 100.</strong> 60 minutes make 1 hour, so 1 hour 75 minutes is really 2 hours 15 minutes.',
    box2=('Make the next hour first', 'To count on, jump to the next whole hour first, then count the rest. Or <strong>over-add</strong>: jump a little too far on purpose, then step back.'),
    rows=[
        ('3.14.01', 'Units of time', 'Read a clock, tell a.m. from p.m., and change units by 60.', 'Meet the second: 60 seconds make 1 minute, like 60 minutes make 1 hour. Days, weeks and a year too.', '135 min = 2 h 15 min', 'Two full 60s and 15 left over.'),
        ('3.14.02', 'Calculating time, Part 1', 'Count on to find an end time.', 'Make the next hour first, then count the rest. Add hours and minutes separately, and trade 60 minutes for 1 hour.', '3:40 + 35 min = 4:15', '20 minutes to 4:00, then 15 more.'),
        ('3.14.03', 'Calculating time, Part 2', 'Count on across noon.', 'From a morning time to an afternoon time, with a bar model for the morning part and the afternoon part.', '11:40 a.m. → 1:00 p.m. = 1 h 20 min', '20 minutes to noon, then 1 hour.'),
        ('chk', 'Concept check', 'A short concept check.', 'After lesson 3.14.03, a short check on units of time and counting on.'),
        ('3.14.04', 'Calculating time, Part 3', 'Count back to find a start time.', 'Over-subtract: go back a whole hour, then step forward. Check a start time by counting forward.', '5:10 − 40 min = 4:30', 'Back 1 hour to 4:10, forward 20 minutes.'),
        ('3.14.05', 'Calculating time, Part 4', 'Count back across noon and midnight, and two-step time problems.', 'Find how much time passes from the morning into the afternoon, and compare two lengths of time.', '12:20 a.m. − 50 min = 11:30 p.m.', 'Back 20 minutes to midnight, then 30 more.'),
        ('chk', 'End of unit', 'Unit 14 Summative.', 'The unit check that comes after lesson 3.14.05.'),
    ],
    vr=[
        dict(name='Noon Train', week=29, lesson='3.14.03', map='Western Town', story='At a train station in a western town, the train leaves at 11:40 a.m. and gets in at 1:00 p.m. Your student counts <strong>the ride across noon</strong>.', build='Build the time line from 11:40 a.m. to 1:00 p.m.'),
        dict(name='The Lighthouse Lamp', week=30, lesson='3.14.05', map='Lighthouse (Night)', story='At a lighthouse at night, it is 12:20 a.m. and the lamp was lit 50 minutes ago. Your student <strong>counts back past midnight</strong> to find when it was lit.', build='Build the time line back across midnight.'),
    ],
    teach='<p>Your student uses a clock and an open time line for every problem. They jump to a whole hour first, then count the rest, and only then write the answer.</p>' + rule(['60 seconds = 1 minute', '60 minutes = 1 hour', '24 hours = 1 day; 7 days = 1 week', 'a.m.: midnight to noon · p.m.: noon to midnight']),
    words=[('second', 'a very short unit of time; 60 make 1 minute'), ('a.m.', 'times from midnight to noon'), ('p.m.', 'times from noon to midnight'), ('noon', '12:00 in the middle of the day'), ('midnight', '12:00 in the middle of the night'), ('elapsed time', 'how much time passes from start to end'), ('time line', 'a number line for time, used to count on or back')],
    mist=[('Regrouping by 100.', '1 hour is 60 minutes, not 100. 4:75 is not a time; it is 5:15.'), ('Stopping at noon.', 'When counting across noon, keep going into the afternoon and switch a.m. to p.m.'), ('Counting the wrong way.', 'To find a start time, count back, not forward.'), ('Mixing hours and minutes.', 'Add hours to hours and minutes to minutes, then trade 60 minutes for 1 hour.')],
    home=[('Timer game.', 'Guess how long 1 minute is, then check with a timer.'), ('How long until?', 'Ask how long until dinner, bedtime or a favorite show, and count on together.'), ('Bus or car trip.', 'Note the start and end times of a trip and find how long it took.'), ('Recipe times.', 'If cookies go in at 4:50 and bake for 15 minutes, when do they come out?')],
    bestq='"Where is the next whole hour?"',
    tracker=[('3.14.01 Units of time', ''), ('3.14.02 Calculating time, Part 1', ''), ('3.14.03 Calculating time, Part 2', ''), ('VR · Noon Train', 'vr'), ('Concept check', 'test'), ('3.14.04 Calculating time, Part 3', ''), ('3.14.05 Calculating time, Part 4', ''), ('VR · The Lighthouse Lamp', 'vr'), ('Unit 14 Summative', 'test')],
    credit='Art: Marble sundial, National Archaeological Museum, Athens, photo by Yair-haklai, CC BY-SA 4.0, via Wikimedia Commons.'),
15: dict(
    name='Money',
    sub='Dollars and cents, making $1 and $10, and adding and subtracting money',
    chips=['4 lessons', '2 VR days', 'Concept check after 3.15.02', 'Unit 15 Summative at the end', 'Dimensions Math 3B, Chapter 15'],
    img='sb-highstreet-plate.jpg', alt='An old hand-colored engraving of a wide Philadelphia street in 1800: brick houses and tall trees on the left, horses and carts in the road, and a long row of shops and houses fading into the distance.',
    cap='High Street, Philadelphia, as it looked in 1800', chap='The First Mint', where='Philadelphia · 1792',
    story='This unit, Opti opens his storybook to Philadelphia, where the first United States Mint made the country\'s first coins in the 1790s. Your student counts the new dollars and cents, makes change, and shops at a market from long ago.',
    glance='Your student counts bills and coins and writes money with a <strong>dollar sign and a dot</strong>, changes cents into dollars and cents, finds how much more makes <strong>$1 or $10</strong>, makes change, and <strong>adds and subtracts money</strong>.',
    big='<strong>100 cents make 1 dollar.</strong> When the cents make 100 or more, trade them for a dollar. When there are not enough cents, break a dollar into 100 cents.',
    box2=('Count up to make change', 'To find the change from $10, count up from the price: make the next dollar first, then the dollars up to $10.'),
    rows=[
        ('3.15.01', 'Dollars and cents', 'Count money and write it with $ and a dot.', 'Change cents into dollars and cents and back, write money in words, and tell which amount is more.', '$3.05 = 305¢', 'Three dollars and five cents. Keep the zero.'),
        ('3.15.02', 'Making $10', 'How much more makes $1 or $10.', 'Count up from a price: the next dollar first, then the dollars. Find the change from a $10 bill with a bar model.', '$6.35 + $3.65 = $10', '65¢ makes $7, then $3 more.'),
        ('chk', 'Concept check', 'A short concept check.', 'After lesson 3.15.02, a short check on writing money and making $1 and $10.'),
        ('3.15.03', 'Adding money', 'Add two or three amounts of money.', 'Trade 100 cents for 1 dollar when the cents make 100 or more. Shortcut: add a price close to a whole dollar by over-adding.', '$1.35 + $2.40 = $3.75', 'Dollars with dollars, cents with cents.'),
        ('3.15.04', 'Subtracting money', 'Take one amount of money from another.', 'Break 1 dollar into 100 cents when there are not enough cents. Shortcut: subtract a price close to a whole dollar by over-subtracting.', '$5.00 − $3.25 = $1.75', 'Change from a $5 bill.'),
        ('chk', 'End of unit', 'Unit 15 Summative.', 'The unit check that comes after lesson 3.15.04.'),
    ],
    vr=[
        dict(name='Market Day', week=31, lesson='3.15.03', map='Colonial Williamsburg', story='At an old market town, bread costs $1.35 and cheese costs $2.40. Your student <strong>adds the two prices</strong> with money models.', build='Build both prices with bills and coins, then the total.'),
        dict(name='Change at the Bank', week=32, lesson='3.15.04', map='National Bank', story='At a big bank, Opti pays for a $3.25 book with a $5 bill. Your student finds <strong>how much change comes back</strong>.', build='Build the $5 bill, the price and the change.'),
    ],
    teach='<p>Your student counts and trades pretend bills and coins first, then uses a bar model, and only then writes the number sentence with dollars and cents lined up.</p>' + rule(['100 cents = $1', 'Write money with a dollar sign and a dot: $4.07', 'Add dollars to dollars and cents to cents', 'Count up from the price to find change']),
    words=[('dollar ($)', '100 cents'), ('cent (¢)', 'one hundredth of a dollar'), ('change', 'the money you get back when you pay more than the price'), ('bar model', 'a drawing of bars that shows the parts and the whole'), ('over-adding', 'adding a whole dollar, then taking back the extra cents')],
    mist=[('One cent digit.', '$3.5 is not a way to write money. Three dollars and five cents is $3.05.'), ('Change that is too big.', 'Check change by adding it to the price. It should make the amount paid.'), ('Copying the cents.', 'In $5.00 − $3.25, break a dollar into 100 cents first.'), ('Forgetting to trade.', '85¢ + 40¢ is 125¢, which is $1.25.'), ('"More coins, more money."', 'A few quarters can be worth more than many pennies.')],
    home=[('Coin count.', 'Empty a coin jar or a wallet and count the money together.'), ('Store change.', 'At a store, guess the change before the cashier gives it.'), ('Price tags.', 'Pick two items from a flyer or menu and add the prices.'), ('Play store.', 'Price toys at home, then shop with a $10 bill and make change.')],
    bestq='"How did you count up?"',
    tracker=[('3.15.01 Dollars and cents', ''), ('3.15.02 Making $10', ''), ('Concept check', 'test'), ('3.15.03 Adding money', ''), ('VR · Market Day', 'vr'), ('3.15.04 Subtracting money', ''), ('VR · Change at the Bank', 'vr'), ('Unit 15 Summative', 'test')],
    credit='Art: W. Birch &amp; Son, High Street, from Ninth Street, Philadelphia (1800), public domain, via Wikimedia Commons.'),
}

if __name__ == '__main__':
    for u in UNITS:
        out = os.path.join(REPO, f'parent-guide-unit-{u}.html')
        open(out, 'w', encoding='utf-8').write(build(u))
        print('wrote', out)
