import re
base=open('/home/claude/kit/tools/storybook/lesson-3-15-02.src.html').read()
head=base[:base.index('<div class="sb-prog"')]
tail=base[base.index('<script type="application/json" id="sb-data">'):]
head=head.replace('Making $10 · Grade 3 Math Lesson 3.15.02','Place Value, Part 1 · Grade 3 Math Lesson 3.01.01').replace('</head>','<style>.sb .sb-q .sb-ans{width:92px}.sb .sb-q .sb-ans.s{width:56px}.pvc{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;max-width:560px;margin:8px 0;text-align:center;font-weight:900}.pvc b{border-radius:10px 10px 0 0;padding:6px 2px;color:#fff;font-size:clamp(11px,2.6vw,16px)}.pvc div{border:2px solid #D9DEEA;border-top:0;border-radius:0 0 10px 10px;padding:6px 2px;background:#fff}.pvc big{display:block;font-size:34px;line-height:1.1}.ways{display:grid;gap:8px;max-width:640px;margin:8px 0}.ways div{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline;border:1.5px solid #E4D8BF;border-radius:12px;padding:8px 14px;background:#fff}.ways i{font-style:normal;font-weight:900;font-size:14px;color:#2E5480;min-width:120px}.ways b{font-size:21px;color:#0E1C42}.chartq{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;max-width:460px;text-align:center;font-weight:900;font-size:clamp(12px,2.6vw,16px)}.chartq label{display:grid;gap:4px;justify-items:center;min-width:0}.sb .sb-q .chartq .sb-ans{width:100%;max-width:72px;margin:0;box-sizing:border-box}figure.sb-fig img.whole{height:auto;max-height:none;object-fit:contain;width:100%}</style>\n</head>')
def step(h,p='',q='',need='',cue='',write='',chips='',btn=None):
    s='    <div class="sb-step"'+(f' data-need="{need}"' if need else '')+(f" data-cue='{cue}'" if cue else '')+f'><h4>{h}</h4>'
    if p: s+=f'<p>{p}</p>'
    if q: s+=f'\n      <div class="sb-q">{q}</div>'
    if write: s+=write
    if chips: s+='<div class="sb-chips2">Remember to tell: '+''.join(f'<span>{c}</span>' for c in chips)+'</div>'
    if q or write: s+=f'\n      <div class="sb-help"><button type="button" class="sb-btn check">{"Done" if write and not q else "Check"}</button></div><div class="sb-fb" aria-live="polite"></div>'
    return s+'</div>\n'
def w(id,label,ph,ask): return f'<label class="sb-write-l" for="{id}">{ask}</label><textarea class="sb-write" id="{id}" data-req data-label="{label}" placeholder="{ph}"></textarea>'
import json
def job(n,title,story,look,steps,models,hints,tool,who,tip,pay='',before='',after=''):
    h=json.dumps(hints,ensure_ascii=False).replace("'","&#39;")
    return f'''<section class="sb-card sb-job" data-job="{n}">
  <div class="sb-jh"><span class="sb-jn">JOB {n}</span><div><h3>{title}</h3><span class="sb-kind">🔨 Do · ✏️ Write</span></div><span class="sb-donechip"></span></div>
  {before}<p class="sb-story">{story}</p>
  <div class="sb-ctx"><div class="sb-ctx-h">👀 What am I looking at?</div><p>{look}</p></div>
  <div class="sb-steps">
{"".join(steps)}    <div class="sb-locked"></div>
  </div>
  {models}
  <div class="sb-help"><button type="button" class="sb-btn ghost" data-hints='{h}'>💡 Need a hint?</button>{{{{TOOL:{tool}}}}}<button type="button" class="sb-btn ghost sb-tipbtn" data-tip="#tip-{n}">💬 {who.capitalize()} has a tip</button></div>
  <div class="sb-hintbox"></div>
  <div class="sb-tip" id="tip-{n}" data-who="{who}">{tip}</div>
  {f'<div class="sb-payoff" data-after-job="{n}"><p style="margin:0">{pay}</p></div>' if pay else ''}{after}
</section>
'''
def opti(slot,t,after=''): return f'<div class="sb-opti" data-slot="{slot}"{after}>{t}</div>\n'
def val(n,h): return f'[[n:{n}|{n:,}~{h}]]' if n>999 else f'[[n:{n}~{h}]]'
COL=[('Thousands','#7C4DFF','#fff'),('Hundreds','#2F6FDE','#fff'),('Tens','#23915A','#fff'),('Ones','#F08A24','#0E1C42')]
def chart(d,vals): return '<div class="pvc">'+''.join(f'<div style="padding:0;border:0;background:none"><b style="display:block;background:{c};color:{k}">{n}</b><div><big>{x}</big>{v}</div></div>' for (n,c,k),x,v in zip(COL,d,vals))+'</div>'

SCR=dict(
 warm='Hoo! Look at this picture. It comes from a book printed in 1503. One man writes digits. The other man moves counters on a table. They are both working with numbers! On his table, where a counter sits tells what it is worth. Our digits work the same way. Today we build numbers in the thousands.',
 think='You know ones, tens, and hundreds. What comes next? Pick up hundreds blocks and stack them flat until you have a cube.',
 thinkdone='Ten hundreds make one thousand. It is the same rule every time. Ten of one place make one of the next place.',
 learn='Welcome to the Lesson. A four-digit number has four places: thousands, hundreds, tens, and ones. The digit tells how many. The place tells how much each one is worth.',
 practice='Two jobs. First, write one number three ways. Then find out how the same digit can be worth different amounts.',
 own='Now you try. Watch for a zero, because it has a job to do. Then draw a number with squares, lines, and dots.',
 swyk='Last stop. Count some stickers, then help Sam fix a mistake. Say the place of each digit as you work.',
 end='You did it! A digit tells how many, and its place tells how much. Next time, we will make the same number in more than one way.')
art='{{IMG:sb-counting-table-1503.jpg}}'; det='{{IMG:sb-counting-table-detail.jpg}}'
B=f'''<div class="sb-prog" aria-label="Progress"><span class="k">🔢 THE COUNTING TABLE</span><span class="bar"><i></i></span><span class="n">0 of 8 jobs</span></div>
<div class="sb-wrap">
<header class="sb-head">
  <div class="sb-brand"><img alt="" src="https://raw.githubusercontent.com/optimaondemand/optima-assets/eeb0b335630058906d52f478028361d352253a93/images/Optima%20Final%20Circle%20-%20Owl%20Only.png"><div><b>Optima Academy Online</b><small>An Education Experience Company</small></div></div>
  <h1 class="sb-title">Place Value, Part 1</h1>
  <div class="sb-chips">
    <span class="sb-chip lead">Lesson 3.01.01 · Unit 1 · Lesson 1</span>
    <button type="button" class="sb-chip" id="sb-read">🔊 Read aloud</button>
    <button type="button" class="sb-chip" data-pop="#sb-std" aria-expanded="false">Standards ▾</button>
    <button type="button" class="sb-chip" id="sb-music" aria-pressed="false">🎵 Music: off</button>
    <button type="button" class="sb-chip" id="sb-motion" aria-pressed="true">✨ Motion: on</button>
  </div>
  <div class="sb-pop" id="sb-std"><b>MA.3.NSO.1.1</b> Read and write numbers from 0 to 10,000 using standard form, expanded form and word form.<br><b>MA.3.NSO.1.2</b> Compose and decompose four-digit numbers in multiple ways using thousands, hundreds, tens and ones. Demonstrate each composition or decomposition using objects, drawings and expressions or equations.<br><b>MA.K12.MTR.2.1</b> Show your thinking in more than one way. <b>MTR.5.1</b> Use patterns and structure.</div>
</header>

<div class="sb-book" aria-label="Opti's storybook, open to Chapter 1">
  <div class="sb-book-in">
    <div class="sb-pg"><figure class="sb-plate"><img src="{art}" alt="A woodcut print from 1503. A woman stands between two tables. On the left a man writes digits. On the right a man moves round counters along lines drawn on his table."><figcaption>Two ways to work with numbers, from a book printed in 1503.</figcaption></figure></div>
    <div class="sb-pg r"><div class="sb-chap">Chapter 1</div><div class="sb-chap-t">The Counting Table</div><div class="sb-orn" aria-hidden="true"></div><p class="sb-chap-s">Freiburg, Germany · 1503</p><div class="sb-chap-l">Lesson 1 · Place Value, Part 1</div></div>
  </div>
  <img class="sb-owl" src="{{{{IMG:opti-owl.png}}}}" alt="Opti the owl, sitting on the open book">
</div>

<div class="sb-intro">
  <div class="sb-card sb-eq"><span class="sb-k">Essential Question</span><h3>How does a digit get its value?</h3>{chart('4326',['4,000','300','20','6'])}<p style="margin:4px 0 0">The digit tells <b>how many</b>. Its place tells <b>how much each one is worth</b>.</p></div>
  <div class="sb-card sb-obj"><span class="sb-k">Today's Objectives</span><h3>You will…</h3><ul><li>Build four-digit numbers with blocks and discs.</li><li>Tell the <b>value</b> of each digit.</li><li>Write a number in <b>standard form</b>, <b>expanded form</b> and <b>word form</b>.</li></ul></div>
</div>

<div class="sb-tabs" role="tablist" aria-label="Lesson sections">
  <button class="sb-tab" role="tab" data-tab="warmup" aria-controls="tab-warmup">🔍 Warm-Up <span class="ck">✓</span></button>
  <button class="sb-tab" role="tab" data-tab="learn" aria-controls="tab-learn">📐 Lesson <span class="ck">✓</span></button>
  <button class="sb-tab" role="tab" data-tab="swyk" aria-controls="tab-swyk">🌟 Show What You Know <span class="ck">✓</span></button>
</div>

<!-- WARM-UP -->
<section class="sb-panel tab-panel" id="tab-warmup" role="tabpanel">
{opti('warm-1',SCR['warm'])}
<div class="sb-video pq-vslot" data-slot="warm"><video controls preload="metadata" playsinline poster="assets/video/g3math-01-01-warm.jpg" src="assets/video/g3math-01-01-warm.mp4"></video><div class="cap">🎬 The Counting Table</div></div>
<div class="sb-card">
  <span class="sb-k">From the book</span>
  <h3>Digits and counters</h3>
  <p style="margin:0 0 8px"><b>Today's math:</b> a digit's place tells what the digit is worth.</p>
  <div class="sb-art"><figure class="sb-fig"><img class="whole" src="{det}" alt="A close-up of the counting table from 1503: a hand sets round counters on four lines. The bottom line is marked with a star."><figcaption>Each line on the table is a place, like the columns on your mat. The line with the star is for thousands.<small>From Gregor Reisch, Margarita Philosophica, 1503. Houghton Library, Harvard University. Public domain, via Wikimedia Commons.</small></figcaption></figure></div>
</div>
<div class="video-placeholder-wrap">
<!-- slot: g3math-01-01 -->
<div class="video-placeholder-inner"><div class="vp-label">🎬 Welcome Video</div><div class="vp-slot">g3math-01-01</div><div class="vp-notes"><b>Teacher recording notes:</b> Students build four-digit numbers with base-ten blocks and number discs, tell the value of each digit, and write numbers in standard, expanded and word form. Stress <b>the digit tells how many, the place tells how much each is worth</b>, and that a 0 holds a place. Watch for students who say the 4 in 4,326 is worth 4, and who read 7,050 as 7,000 + 500.</div></div>
</div>
<div class="fluency-box">
  <div class="fluency-head"><div class="fluency-head-icon">⏱️</div><div><div class="fluency-head-label">FACT WARM-UP</div><div class="fluency-head-title">Add and Subtract 0, 1 and 2</div></div></div>
  <div class="fluency-body"><p class="fluency-instructions">Type each answer, then check. You can fix any answer and check again.</p>
    <div class="fluency-grid" id="fluencyGrid">{''.join(f'<div class="fluency-item"><span class="fluency-q">{q} =</span><input class="fluency-input" data-answer="{a}" inputmode="numeric" autocomplete="off" aria-label="{q}"></div>' for q,a in [('5 + 0',5),('5 + 1',6),('5 + 2',7),('9 − 0',9),('9 − 1',8),('9 − 2',7),('7 + 1',8),('7 − 2',5),('4 + 2',6),('10 − 1',9)])}</div>
    <div class="sb-help"><button type="button" class="sb-btn check" data-fluency-check>Check my answers</button></div><div class="sb-fb" aria-live="polite"></div></div>
</div>
<div class="sb-card sb-qgroup" data-done="review" data-ok="✓ Yes! The 4 is in the tens place, so it is worth 40.">
  <span class="sb-k">Remember from 2nd grade</span>
  <h3>Build 342</h3>
  <p>Drag blocks from the box onto the mat until it shows <b>342</b>. Press <b>Check my mat</b>.</p>
  <div data-mod="hands-mat" data-kind="blocks" data-target="342" data-name="r342"></div>
  <div class="sb-q" style="margin-top:12px">In 342, the digit 3 is worth [[n:300~3 hundreds blocks are on the mat. Count by hundreds.]], the digit 4 is worth [[n:40~4 tens blocks are on the mat. Count by tens.]], and the digit 2 is worth [[n:2~2 ones blocks are on the mat.]].</div>
  <div class="sb-help"><button type="button" class="sb-btn check">Check</button></div><div class="sb-fb" aria-live="polite"></div>
</div>
'''
B+=job(1,'Think: What Comes After Hundreds?','10 ones make 1 ten. 10 tens make 1 hundred. What do <b>10 hundreds</b> make?','Hundreds blocks. Each one is a flat square made of 100 ones. Lay them flat, one on top of another, the way you would on your desk.',[
 step('Stack hundreds blocks','Drag hundreds blocks from the box and stack them. Stop when your stack is a cube, as tall as it is wide. Press <b>Check my stack</b>.',need='stack',cue='[data-p="s"]'),
 step('Count the layers',q='The cube has [[n:10~Count the layers from the bottom to the top.]] hundreds blocks. This cube is <b>1 thousand</b>. We write it <b>1,000</b>.'),
 step('Find the pattern',q='10 ones = 1 [[w:ten~The tall, thin block is made of 10 ones.]]<br>10 tens = 1 [[w:hundred~The flat square block is made of 10 tens.]]<br>10 hundreds = 1 [[w:thousand~It is the cube you just built.]]'),
 step('Tell what you see',write=w('w-think','What Comes After Hundreds?','Each time, 10 of one place make …','What stays the same each time you go to a bigger place?')),
],'<div data-mod="hands-stack" data-name="stack" data-flag="stack" data-for="stack"></div>',["A hundreds block is 10 ones wide. How many layers make it 10 ones tall?","Count the layers as you stack: 1 hundred, 2 hundreds, 3 hundreds…","The stack needs 10 layers."],'blocks','atlas','I count out loud every time I set one down. That way I don\'t lose track.','<b>10 hundreds make 1 thousand.</b> Ten of one place always make one of the next bigger place.',before=opti('think-1',SCR['think']),after=opti('think-done',SCR['thinkdone'],' data-after="1"'))
B+=f'''<div class="sb-next"><button type="button" class="sb-btn gold" data-go-tab="learn" data-go-st="1">Next: the Lesson →</button></div>
</section>

<!-- LESSON -->
<section class="sb-panel tab-panel" id="tab-learn" role="tabpanel">
<div class="sb-path" role="list">
  <button type="button" class="sb-pstep" data-st="1" role="listitem"><span class="num">1</span><span><b>Learn it</b><small>Learn + Your Turn</small></span></button>
  <button type="button" class="sb-pstep" data-st="2" role="listitem"><span class="num">2</span><span><b>Practice together</b><small>2 jobs</small></span></button>
  <button type="button" class="sb-pstep" data-st="3" role="listitem"><span class="num">3</span><span><b>On your own</b><small>2 jobs</small></span></button>
</div>
<div class="sb-station" data-st="1">
{opti('learn-1',SCR['learn'])}
<div class="sb-video pq-vslot" data-slot="learn">{{{{LEARNVIDEO}}}}<div class="cap">🎬 A Digit and Its Place</div></div>
<div class="sb-card"><span class="sb-k">Learn</span><h3>Four places</h3>
  <p style="margin:0">Look at <b>2,538</b>. Each digit sits in its own place.</p>{chart('2538',['2,000','500','30','8'])}
  <p style="margin:6px 0 0">The digit <b>5</b> is in the hundreds place. It means 5 hundreds, so its <b>value</b> is <b>500</b>.</p></div>
<div class="sb-card"><span class="sb-k">Learn</span><h3>Three ways to write a number</h3>
  <div class="ways"><div><i>Standard form</i><b>2,538</b></div><div><i>Expanded form</i><b>2,000 + 500 + 30 + 8</b></div><div><i>Word form</i><b>two thousand, five hundred thirty-eight</b></div></div>
  <p style="margin:6px 0 0">The number is the same all three times. In word form, we don't say "and."</p></div>
<div class="sb-card"><span class="sb-k">The Math Crew</span><h3>Four ways to think about 2,538</h3>
  <div class="sb-crew"><div class="sb-mate" data-who="atlas"><span>I put 2 thousands, 5 hundreds, 3 tens and 8 ones on my mat.</span></div><div class="sb-mate" data-who="hazel"><span>I draw a chart and write one digit in each place.</span></div><div class="sb-mate" data-who="felix"><span>I look at the place of each digit: 5 in the hundreds place is 500.</span></div><div class="sb-mate" data-who="cora"><span>I add to check: 2,000 + 500 + 30 + 8 = 2,538.</span></div></div>
  <label class="sb-write-l" for="w-crew">Which way helps you most? Why?</label><textarea class="sb-write" id="w-crew" data-label="Which Crew way helps me most" placeholder="I like … because …"></textarea></div>
'''
B+=job(2,'Your Turn: Build 4,326','Build <b>4,326</b> with blocks. Then pull the number apart to see what each digit is worth.','A <b>place-value mat</b> and a box of <b>base-ten blocks</b>. A cube is 1,000, a flat square is 100, a long block is 10 and a small cube is 1. The mat will not count for you. You count.',[
 step('Build the number','Drag blocks from the box onto the mat until it shows <b>4,326</b>. Press <b>Check my mat</b>.',need='mat',cue='[data-p="s-3"]'),
 step('Pull the cards apart','Drag each card off the stack and lay it on the table. Start with the shortest card, on top. Press <b>Check my cards</b>.',need='apart',cue='.hd-stand .hd-card:last-child'),
 step('Tell the value of each digit',q=f'The 4 is worth {val(4000,"4 thousands. Look at the longest card.")}. The 3 is worth {val(300,"3 hundreds.")}. The 2 is worth {val(20,"2 tens.")}. The 6 is worth {val(6,"6 ones.")}.'),
 step('Write it in expanded form',q=f'4,326 = {val(4000,"Start with the thousands.")} + {val(300,"Now the hundreds.")} + {val(20,"Now the tens.")} + {val(6,"Now the ones.")}'),
],'<div data-mod="hands-mat" data-kind="blocks" data-target="4326" data-name="m4326" data-flag="mat" data-for="mat"></div>\n  <div data-mod="hands-cards" data-do="apart" data-cards="4000,300,20,6" data-target="4326" data-name="c4326" data-flag="apart" data-for="apart" data-ok="Each card shows what one digit is worth."></div>',["Read the number from left to right: 4 thousands, 3 hundreds, 2 tens, 6 ones.","The first digit tells how many thousands cubes to set down.","Each card shows one digit and its value. Read the card out loud."],'blocks','cora','I touch each column and count it before I press Check.','<b>4,326 = 4,000 + 300 + 20 + 6.</b> The digit tells how many. The place tells how much.')
B+=f'''<div class="sb-next"><button type="button" class="sb-btn gold" data-next-st="2">Next station: Practice together →</button></div>
</div>
<div class="sb-station" data-st="2">
{opti('practice-1',SCR['practice'])}'''
B+=job(3,'One Number, Three Ways','A number has <b>5 thousands, 1 hundred, 7 tens and 9 ones</b>. Write it three ways.','<b>Place-value cards.</b> Each card shows what one digit is worth. When you lay a shorter card on a longer one, the zeros hide underneath. There are extra cards you will not need.',[
 step('Stack the cards','Drag the cards you need onto the stack: <b>5 thousands, 1 hundred, 7 tens and 9 ones</b>. Press <b>Check my stack</b>.',need='cards',cue='.hd-table .hd-card'),
 step('Write standard form and expanded form',q=f'Standard form: {val(5179,"Read the digits on your stack from left to right.")}<br>Expanded form: {val(5000,"5 thousands.")} + {val(100,"1 hundred.")} + {val(70,"7 tens.")} + {val(9,"9 ones.")}'),
 step('Lay out the word form','Drag the word cards onto the line so they say your number. Press <b>Check my words</b>.',need='words',cue='.hd-table .hd-word'),
],'<div data-mod="hands-cards" data-do="join" data-cards="500,9,5000,700,70,100,90" data-target="5179" data-name="c5179" data-flag="cards" data-for="cards" data-ok="Now read the number on your stack."></div>\n  <div data-mod="hands-words" data-words="hundred|and|seventy-nine|five|ninety-seven|thousand,|one" data-target="five|thousand,|one|hundred|seventy-nine" data-num="5,179" data-name="w5179" data-flag="words" data-for="words"></div>',["5 thousands is 5,000. Which card says that?","Look at the length of the card. Thousands cards are the longest.","Read your stack out loud, one place at a time. The words go in the order you say them."],'pvcards','felix','Say it out loud first. Then find the words you said.','<b>Standard, expanded and word form</b> all name the same number.')
B+=job(4,'Same Digit, Different Value','The digit 4 shows up <b>three times</b> in <b>4,244</b>. Is it worth the same each time?','A place-value mat and <b>number discs</b>. All the discs are the same size, so read the number on each disc to know what it is worth.',[
 step('Build the number','Drag discs from the box onto the mat until it shows <b>4,244</b>. Press <b>Check my mat</b>.',need='mat',cue='[data-p="s-3"]'),
 step('Compare the 4s',q=f'The 4 in the thousands place is worth {val(4000,"Count the thousands discs by thousands.")}.<br>The 4 in the tens place is worth {val(40,"Count the tens discs by tens.")}.<br>The 4 in the ones place is worth {val(4,"Count the ones discs.")}.'),
 step('Tell why',write=w('w-same','Same Digit, Different Value','The 4s are not worth the same because …','Each 4 looks the same. Why is each one worth a different amount?'),chips=['the place of each 4','the value of each 4']),
],'<div data-mod="hands-mat" data-kind="discs" data-target="4244" data-name="m4244" data-flag="mat" data-for="mat"></div>',["There are 4 discs in three of the columns. What is written on them?","4 thousands discs: 1,000, 2,000, 3,000, 4,000. Now count the tens discs.","A digit's value comes from its place."],'discs','hazel','I point to a column and say its name, like "4 tens." Then I say how much that is.','<b>The same digit can have different values.</b> Its place decides.')
B+=f'''<div class="sb-next"><button type="button" class="sb-btn gold" data-next-st="3">Next station: On your own →</button></div>
</div>
<div class="sb-station" data-st="3">
{opti('own-1',SCR['own'])}'''
B+=job(5,'A Zero Has a Job','Build <b>6,204</b>. One place has a zero. What does your mat look like there?','The place-value mat and number discs again. Think about what 0 tens looks like before you start.',[
 step('Build the number','Drag discs from the box onto the mat until it shows <b>6,204</b>. Press <b>Check my mat</b>.',need='mat',cue='[data-p="s-3"]'),
 step('Fill in the chart',p='Write one digit in each place.',q='<div class="chartq">'+''.join(f'<label>{n}[[n:{d}~{h}]]</label>' for (n,_,_),d,h in zip(COL,'6204',['Count the thousands discs.','Count the hundreds discs.','There are no tens discs. Which digit means none?','Count the ones discs.']))+'</div>'),
 step('Write expanded form',p='You can leave out the place that has none.',q=f'6,204 = {val(6000,"6 thousands.")} + {val(200,"2 hundreds.")} + {val(4,"4 ones.")}'),
 step('Tell what the zero does',write=w('w-zero','A Zero Has a Job','The 0 tells us … Without it, the number would say …','Jay left out the zero and wrote <b>624</b>. What is the job of the 0 in 6,204?')),
],'<div data-mod="hands-mat" data-kind="discs" data-target="6204" data-name="m6204" data-flag="mat" data-for="mat"></div>',["Read the digits from left to right and name each place.","The 0 is in the tens place. That means no tens discs.","Without the 0, the 6 would slide into the hundreds place."],'discs','cora','I still say the zero when I check: 6 thousands, 2 hundreds, no tens, 4 ones.','<b>A 0 holds a place.</b> It says there are none there, and it keeps the other digits where they belong.')
def draw_ex():
    return '''<svg viewBox="0 0 560 130" role="img" aria-label="A drawing of 1,132: one big square, one small square, three lines and two dots" style="width:100%;max-width:560px"><g fill="none" stroke="#27303F" stroke-width="3" stroke-linecap="round"><rect x="28" y="12" width="82" height="82" rx="3"/><rect x="190" y="34" width="40" height="40" rx="2"/><path d="M322 30v48M340 30v48M358 30v48"/></g><g fill="#27303F"><circle cx="470" cy="54" r="6"/><circle cx="494" cy="54" r="6"/></g><g font-weight="900" font-size="15" text-anchor="middle" fill="#0E1C42"><text x="69" y="120">1 thousand</text><text x="210" y="120">1 hundred</text><text x="340" y="120">3 tens</text><text x="482" y="120">2 ones</text></g></svg>'''
B+=f'<div class="sb-card"><span class="sb-k">Learn</span><h3>How to draw a number</h3><p style="margin:0 0 6px">You can draw blocks quickly. Here is <b>1,132</b>. Use a <b>big square</b> for a thousand, a <b>small square</b> for a hundred, a <b>line</b> for a ten and a <b>dot</b> for a one.</p>{draw_ex()}</div>\n'
B+=job(6,'On Your Own: Draw 2,314','Show <b>2,314</b> with a drawing, then write it in expanded form.','A place-value chart you can draw on. Use your finger, a mouse or a pen. You can also draw it on paper in your math journal and check the box under the chart.',[
 step('Draw the number','Draw <b>2,314</b> in the chart with big squares, small squares, lines and dots. Press <b>My drawing is done</b>.',need='draw',cue='canvas'),
 step('Count your drawing',q='I drew [[n:2~Look at the digit in the thousands place.]] big squares, [[n:3~Look at the digit in the hundreds place.]] small squares, [[n:1~Look at the digit in the tens place.]] line and [[n:4~Look at the digit in the ones place.]] dots.'),
 step('Write expanded form',q=f'2,314 = {val(2000,"2 big squares.")} + {val(300,"3 small squares.")} + {val(10,"1 line.")} + {val(4,"4 dots.")}'),
],'<div data-mod="hands-draw" data-target="2314" data-name="d2314" data-flag="draw" data-for="draw"></div>',["Start with the thousands. How many big squares?","2 big squares, 3 small squares. What does the 1 tell you to draw?","If your count doesn\u2019t match a digit, erase and fix that part."],'whiteboard','hazel','I line up my dots so they are easy to count.')
B+=f'''<div class="sb-next"><button type="button" class="sb-btn gold" data-go-tab="swyk">Next: Show What You Know →</button></div>
</div>
</section>

<!-- SHOW WHAT YOU KNOW -->
<section class="sb-panel tab-panel" id="tab-swyk" role="tabpanel">
{opti('swyk-1',SCR['swyk'])}'''
B+=job(7,'The Sticker Shop','A shop has <b>4 boxes of 1,000</b> stickers, <b>7 packs of 100</b> stickers and <b>6 loose stickers</b>. How many stickers are there?','The place-value mat and number discs. Decide which discs show the boxes, the packs and the loose stickers.',[
 step('Show the stickers','Drag discs onto the mat to show all the stickers. Press <b>Check my mat</b>.',need='mat',cue='[data-p="s-3"]'),
 step('Write the number',q=f'Standard form: {val(4706,"Are there any tens? Hold that place with a 0.")} stickers<br>Expanded form: {val(4000,"4 boxes of 1,000.")} + {val(700,"7 packs of 100.")} + {val(6,"6 loose stickers.")}'),
 step('Tell the value',q=f'The digit 7 is in the [[w:hundreds~Say the places from right to left: ones, tens, …]] place. It is worth {val(700,"7 hundreds.")}.'),
],'<div data-mod="hands-mat" data-kind="discs" data-target="4706" data-name="m4706" data-flag="mat" data-for="mat" data-ok="Your discs show every box, pack and loose sticker."></div>',["Which disc is worth the same as one box?","There are no packs of 10. What does that column look like?","Write one digit for every place, even the empty one."],'discs','atlas','I match each kind of package to a disc before I start.')
B+=job(8,'Help Sam Fix It','Sam says <b>7,050 = 7,000 + 500</b>. Is Sam right? Use the cards to find out.','Two sets of place-value cards. First stack the cards Sam used. Then stack the cards that really make 7,050.',[
 step('Stack Sam\'s cards','Drag <b>7,000</b> and <b>500</b> onto the stack. Press <b>Check my stack</b>.',need='sam',cue='.hd-table .hd-card'),
 step('Read the stack',q=f'Sam\'s cards make {val(7500,"Read the digits on the stack from left to right.")}, not 7,050.'),
 step('Fix it','Drag the cards that make <b>7,050</b> onto the stack. Press <b>Check my stack</b>.',need='fix',cue='.hd-table .hd-card'),
 step('Write it',q=f'7,050 = {val(7000,"The 7 is in the thousands place.")} + {val(50,"The 5 is in the tens place.")}'),
 step('Tell Sam',write=w('w-sam','Help Sam Fix It','Sam, the 5 is in the … place, so …','Tell Sam what went wrong. Use the name of a place.'),chips=['the place of the 5','the value of the 5']),
],'<div data-mod="hands-cards" data-do="join" data-cards="500,7000" data-target="7500" data-name="sam" data-flag="sam" data-for="sam" data-ok="Now read the number on the stack."></div>\n  <div data-mod="hands-cards" data-do="join" data-cards="700,5,7000,500,50" data-target="7050" data-name="fix" data-flag="fix" data-for="fix" data-ok="The stack reads 7,050."></div>',["Find the 5 in 7,050. Which place is it in?","Places from right to left: ones, tens, hundreds, thousands.","5 tens is 50."],'pvcards','felix','I cover the other digits with my hand and look at one place at a time.','<b>The 5 in 7,050 is in the tens place, so it is worth 50.</b> 7,050 = 7,000 + 50.')
B+=f'''<div class="sb-card sb-qgroup" data-done="bonus" data-ok="✓ You just read a counting table from 1503!">
  <span class="sb-k">Bonus · optional</span><h3>Read the table from 1503</h3>
  <p>Look at the counters on the <b>right side</b> of the table. The line with the star is for <b>thousands</b>. The next line up is hundreds, then tens, and the top line is ones.</p>
  <figure class="sb-fig" style="max-width:560px"><img class="whole" src="{det}" alt="The counting table. On the right side there is 1 counter on the starred line, 2 on the next line up, 4 on the next, and 1 on the top line."></figure>
  <div class="sb-q">[[n:1~Look at the bottom line, the one with the star.]] thousand, [[n:2~Look one line up from the star.]] hundreds, [[n:4~Look two lines up from the star.]] tens, [[n:1~Look at the top line.]] one. The number is {val(1241,"Write one digit for each line, starting with the star.")}.</div>
  <div class="sb-help"><button type="button" class="sb-btn check">Check</button></div><div class="sb-fb" aria-live="polite"></div>
</div>
<div class="sb-card"><span class="sb-k">How to turn in</span><h3>Turn in your work</h3>
  <ol class="sb-steps4"><li>Check the list below. Jobs 1 to 8 are required. The Bonus is optional.</li><li>Press <b>📋 Gather my answers</b>, then <b>📋 Copy</b>. Or press <b>🖨️ Print or save as PDF</b>.</li><li>Open this lesson's assignment in Canvas.</li><li>Paste your answers (or upload your PDF), then press <b>Submit</b>.</li></ol></div>
<div class="sb-card sb-journal"><span class="sb-k">Math journal</span><h3>All my answers</h3>
  <div class="sb-help"><button type="button" class="sb-btn" data-journal="gather">📋 Gather my answers</button><button type="button" class="sb-btn ghost" data-journal="copy">📋 Copy</button><button type="button" class="sb-btn ghost" data-journal="download">⬇️ Download as text</button><button type="button" class="sb-btn ghost" data-journal="print">🖨️ Print or save as PDF</button></div>
  <textarea id="sb-journal-out" readonly aria-label="All my answers">Press Gather my answers to collect everything here.</textarea><p class="sb-saved">Your answers and your work on this page save on this device as you go.</p></div>
<div class="sb-card"><span class="sb-k">Checklist</span><h3>Before you turn in</h3><ul class="sb-check">{''.join(f'<li><span class="bx"></span><span>{t}</span></li>' for t in ['I finished Jobs 1 to 8.','I can tell the value of each digit in a four-digit number.','I can write a number in standard, expanded and word form.','I know what a 0 does in a number.','I tried the Bonus. <span class="opt">(optional)</span>'])}</ul></div>
<div class="sb-card"><span class="sb-k">Coming up next</span><h3>Place Value, Part 2</h3><p>Today you built each number one way. Next time you will trade pieces and build the <b>same number</b> in more than one way.</p></div>
{opti('end-1',SCR['end'])}<div class="sb-card sb-listen" data-src="susato-mille-regretz.mp3"><img src="{art}" alt="The 1503 picture of two ways to work with numbers" style="object-fit:cover;background:#FBF6EA"><div style="flex:1"><span class="sb-k">Listening corner · optional</span><h3>Music from the 1500s</h3><p style="margin:2px 0">A quiet lute piece, printed in 1551. Press play if you'd like to rest and listen.</p><div class="meter"><i></i></div><div class="sb-row"><button type="button" class="sb-btn play">▶ Play the music</button><button type="button" class="sb-btn ghost stop">■ Stop</button><span class="time" style="font-weight:800;color:#5B6478">0:00</span></div><p class="sb-credits">Tielman Susato, Pavane "Mille Regretz," from his book of dances (Antwerp, 1551). Played by David Hernández Romero. CC BY 3.0, via Wikimedia Commons.</p></div></div>
</section>
<footer class="sb-foot footer"><b>🏫 Optima Academy Online</b><br>Math · Grade 3 · Lesson 3.01.01 · Unit 1<br><span style="font-size:12px">Art: Typus Arithmeticae, woodcut from Gregor Reisch, Margarita Philosophica (1503), Typ 520.03.736, Houghton Library, Harvard University, public domain, via Wikimedia Commons. Music: Tielman Susato, Pavane "Mille Regretz," played by David Hernández Romero, CC BY 3.0, via Wikimedia Commons.</span></footer>
</div>

'''
open('src/lesson-3-01-01.html','w').write(head+B+tail)
json.dump(SCR,open('/tmp/scr.json','w'))
t=0
for k,v in SCR.items(): t+=len(v); print(k,len(v))
print('opti total',t)
# build.py
b=open('build.py').read()
if "'3.01.01'" not in b:
    b=b.replace("TOOLS = {","TOOLS = {\n 'blocks': ('blocks', {\"c\": {}}, 'Base-Ten Blocks', 'Open the Base-Ten Blocks. Drag blocks onto the mat and build any number you like.'),\n 'discs': ('discs', {\"hi\": 3, \"lo\": 0, \"c\": {}}, 'Number Discs', 'Open the Number Discs. Drag discs onto the mat and read the number they make.'),\n 'pvcards': ('pvcards', {\"n\": \"2538\", \"apart\": 0}, 'Place-Value Cards', 'Open the Place-Value Cards. Pull the cards apart to see what each digit is worth.'),",1)
    G=[('place value','What a digit is worth because of where it sits in a number.',1,[]),('digit','One of the symbols 0, 1, 2, 3, 4, 5, 6, 7, 8 and 9. We use digits to write numbers.',1,['digits']),('value','How much something is worth. In 342, the value of the 4 is 40.',1,['values']),('standard form','The usual way to write a number with digits, like 2,538.',1,[]),('expanded form','A number written as the sum of the value of each digit, like 2,000 + 500 + 30 + 8.',1,[]),('word form','A number written in words, like two thousand, five hundred thirty-eight.',1,[]),('thousand','10 hundreds. We write it 1,000.',1,['thousands']),('base-ten blocks','Blocks for ones, tens, hundreds and thousands. Each one is 10 times as big as the one before.',0,[]),('number discs','Round pieces with 1, 10, 100 or 1,000 written on them.',0,[]),('counters','Small round pieces used for counting.',0,['counter'])]
    g=[dict(t=a,d=d,**({'key':True} if k else {}),**({'alt':al} if al else {})) for a,d,k,al in G]
    b=b.replace("\nL = {\n","\nL = {\n '3.01.01': dict(page='math-lesson-3-01-01-place-value-part-1.html', title='Place Value, Part 1', video='g3math-01-01-learn', music='susato-mille-regretz.mp3', hands=True, audioReady=False,\n   glossary="+repr(g)+"),\n",1)
    b=b.replace('"audioReady": True','"audioReady": c.get("audioReady", True)')
    # hands tools: one extra file, only on pages that use it
    b=b.replace("""            h = h.replace('{{JS}}', '<script>' + js + '</script>')""","""            h = h.replace('{{JS}}', '<script>' + js + '</script>' + ('<script>' + HANDS + '</script>' if c.get('hands') else ''))""")
    b=b.replace("""sb.js?v=%s"></script>' % ver)""","""sb.js?v=%s"></script>' % ver + ('\\n<script src="assets/storybook/sb-hands.js?v=%s"></script>' % hashlib.md5(HANDS.encode()).hexdigest()[:8] if c.get('hands') else ''))""")
    b=b.replace("ver = hashlib","HANDS = open(R + 'repo/assets/storybook/sb-hands.js').read() if os.path.exists(R + 'repo/assets/storybook/sb-hands.js') else ''\nver = hashlib",1)
    open('build.py','w').write(b)
