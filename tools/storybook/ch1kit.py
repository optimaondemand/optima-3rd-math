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
BOTH=set()
def job(n,title,story,look,steps,models,hints,tool,who,tip,pay='',before='',after=''):
    h=json.dumps(hints,ensure_ascii=False).replace("'","&#39;")
    return f'''<section class="sb-card sb-job" data-job="{n}"{" data-both=\"1\"" if n in BOTH else ""}>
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

import html as H
def J(o): return H.escape(json.dumps(o,ensure_ascii=False),quote=True)
def T(mod,flag,**a):
    return '<div data-mod="hands-%s" data-flag="%s" data-for="%s" '%(mod,flag,flag)+' '.join('data-%s="%s"'%(k.rstrip('_'),(H.escape(str(v),quote=True) if not isinstance(v,(list,tuple)) else J(v))) for k,v in a.items())+'></div>\n  '
def mat(flag,name,target,kind='discs',**a): return T('mat',flag,name=name,kind=kind,target=target,**a)
def cover(flag,name,a,b,**x): return T('cover',flag,name=name,a=a,b=b,**x)
def slots(flag,name,rows,cards,answer,hint=[],**x): return T('slots',flag,name=name,rows=rows,cards=cards,answer=answer,hint=hint,**x)
def trays(flag,name,tr,cards,answer,hint=[],**x): return T('sort',flag,name=name,trays=tr,cards=cards,answer=answer,hint=hint,**x)
def pins(flag,name,a,b,parts,p,lab='ends',**x): return T('nl',flag,name=name,a=a,b=b,parts=parts,lab=lab,pins=p,**x)
def strips(flag,name,a,b,parts,st,step_,lab='ends',**x): return T('nl',flag,name=name,a=a,b=b,parts=parts,lab=lab,strips=st,step=step_,**x)
def cardsj(flag,name,cards,target,do='join',**x): return T('cards',flag,name=name,do=do,cards=','.join(map(str,cards)),target=target,**x)
def jump(flag,name,a,b,tick,lab,frm,strips,**x): return T('jump',flag,name=name,a=a,b=b,tick=tick,lab=','.join(map(str,lab)),from_=frm,strips=strips,**x)
def bar(flag,name,rows,st,want,hint=[],**x): return T('bar',flag,name=name,rows=rows,strips=st,want=want,hint=hint,**x)
def bond(flag,name,w,a,b,cards,answer,hint=[],**x):
    tpl='<div class="hd-bond"><svg viewBox="0 0 340 226" preserveAspectRatio="none" aria-hidden="true"><path d="M170,52L75,170M170,52L265,170" stroke="#6B46C1" stroke-width="4"/></svg>'+''.join(f'<div class="{c}">{v}</div>' for c,v in (('w',w),('a',a),('b',b)))+'</div>'
    return T('slots',flag,name=name,tpl=tpl,cards=cards,answer=answer,hint=hint,**x)
def paper(flag,name,k,**x): return T('draw',flag,name=name,free=k,**x)
def words(flag,name,ws,target,num,**x): return T('words',flag,name=name,words='|'.join(ws),target='|'.join(target),num=num,**x)
def groups(flag,name,do,g,want,**x): return T('groups',flag,name=name,do=do,g=g,want=want,**x)
def arr(flag,name,r,c,strips,**x): return T('array',flag,name=name,r=r,c=c,strips=strips,**x)
def split(flag,name,r,c,**x): return T('split',flag,name=name,r=r,c=c,**x)
def n(v,h): return val(v,h)
def wd(v,h): return f'[[w:{v}~{h}]]'
def line(a,b,k,labs,pts=[],w=560,alt=''):
    X=lambda v:36+(v-a)/(b-a)*(w-72); s=f'<svg viewBox="0 0 {w} 96" role="img" aria-label="{alt}" style="width:100%;max-width:{w}px"><line x1="18" x2="{w-18}" y1="50" y2="50" stroke="#0E1C42" stroke-width="3"/>'
    for i in range(k+1):
        v=a+(b-a)*i/k; s+=f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{41 if i%k else 37}" y2="{59 if i%k else 63}" stroke="#0E1C42" stroke-width="{2 if i%k else 3}"/>'
    s+='<g font-weight="900" text-anchor="middle" font-size="15" fill="#0E1C42">'+''.join(f'<text x="{X(v):.1f}" y="84">{v:,}</text>' for v in labs)+'</g>'
    for v,t in pts: s+=f'<circle cx="{X(v):.1f}" cy="50" r="8" fill="#6B46C1" stroke="#fff" stroke-width="2"/><text x="{X(v):.1f}" y="30" text-anchor="middle" font-weight="900" font-size="16" fill="#4C2F93">{t}</text>'
    return s+'</svg>'
def card(k,h,b): return f'<div class="sb-card"><span class="sb-k">{k}</span><h3>{h}</h3>{b}</div>\n'
def P(t): return f'<p style="margin:6px 0 0">{t}</p>'
def crew(h,a,b,c,d,ask='Which way helps you most? Why?',i='w-crew'):
    return card('The Math Crew',h,'<div class="sb-crew">'+''.join(f'<div class="sb-mate" data-who="{w}"><span>{t}</span></div>' for w,t in (('atlas',a),('hazel',b),('felix',c),('cora',d)))+f'</div><label class="sb-write-l" for="{i}">{ask}</label><textarea class="sb-write" id="{i}" data-label="Which Crew way helps me most" placeholder="I like … because …"></textarea>')
def ways(rows): return '<div class="ways">'+''.join(f'<div><i>{a}</i><b>{b}</b></div>' for a,b in rows)+'</div>'
REI=('sb-counting-table-1503.jpg','A woodcut print from 1503. A woman stands between a man writing digits and a man moving counters on a table.','Two ways to work with numbers, from a book printed in 1503.','Typus Arithmeticae, woodcut from Gregor Reisch, Margarita Philosophica (1503), Typ 520.03.736, Houghton Library, Harvard University, public domain, via Wikimedia Commons.')
MAS=('sb-massys-1514.jpg','A painting from 1514. A man at a green table weighs and counts gold coins while his wife turns the page of a book.','A husband and wife count coins, painted in 1514.','Quentin Massys, The Moneylender and His Wife (1514), Musée du Louvre, Paris, public domain, via Wikimedia Commons.')
ROM=('sb-romweg-1500.jpg','A road map printed about 1500, with many town names, rivers and lines of dots for the roads.','The road map to Rome, printed about 1500.','Erhard Etzlaub, Das ist der Rom-Weg (Nuremberg, about 1500), public domain, via Wikimedia Commons.')
MUS='Tielman Susato, Pavane "Mille Regretz," from his book of dances (Antwerp, 1551). Played by David Hernández Romero. CC BY 3.0, via Wikimedia Commons.'
STD={'1.2':'<b>MA.3.NSO.1.2</b> Compose and decompose four-digit numbers in multiple ways using thousands, hundreds, tens and ones. Demonstrate each composition or decomposition using objects, drawings and expressions or equations.','1.1':'<b>MA.3.NSO.1.1</b> Read and write numbers from 0 to 10,000 using standard form, expanded form and word form.','1.3':'<b>MA.3.NSO.1.3</b> Plot, order and compare whole numbers up to 10,000.','1.4':'<b>MA.3.NSO.1.4</b> Round whole numbers from 0 to 1,000 to the nearest 10 or 100.','4':'<b>MA.4.NSO.1.4</b> Round whole numbers from 0 to 10,000 to the nearest 10, 100 or 1,000.','ar':'<b>MA.3.AR.3.3</b> Identify, create and extend numerical patterns.'}
CH=dict(n=1,unit=1,title='The Counting Table',icon='🔢',music='susato-mille-regretz.mp3',cap="A quiet lute piece, printed in 1551. Press play if you'd like to rest and listen.",mus=None,css='')
def page(d):
    MUS=CH['mus'] or globals()['MUS']
    BOTH.clear(); BOTH.update(d.get('both',()))
    u=d['id']; L=int(u[-2:]); t=d['title']; img,alt,cap,cred=d['art']; j=d['jobs']; S=d['scr']; sl='%02d-%02d'%(CH['unit'],L)
    pl='{{IMG:%s}}'%img; det,dalt,dcap,dcred=d['detail']
    b=f'''<div class="sb-prog" aria-label="Progress"><span class="k">{CH['icon']} {CH['title'].upper()}</span><span class="bar"><i></i></span><span class="n">0 of 8 jobs</span></div>
<div class="sb-wrap">
<header class="sb-head">
  <div class="sb-brand"><img alt="" src="https://raw.githubusercontent.com/optimaondemand/optima-assets/eeb0b335630058906d52f478028361d352253a93/images/Optima%20Final%20Circle%20-%20Owl%20Only.png"><div><b>Optima Academy Online</b><small>An Education Experience Company</small></div></div>
  <h1 class="sb-title">{t}</h1>
  <div class="sb-chips"><span class="sb-chip lead">Lesson {u} · Unit {CH['unit']} · Lesson {L}</span>
    <button type="button" class="sb-chip" id="sb-read">🔊 Read aloud</button><button type="button" class="sb-chip" data-pop="#sb-std" aria-expanded="false">Standards ▾</button><button type="button" class="sb-chip" id="sb-music" aria-pressed="false">🎵 Music: off</button><button type="button" class="sb-chip" id="sb-motion" aria-pressed="true">✨ Motion: on</button></div>
  <div class="sb-pop" id="sb-std">{d['std']}</div>
</header>
<div class="sb-book" aria-label="Opti's storybook, open to Chapter {CH['n']}"><div class="sb-book-in">
  <div class="sb-pg"><figure class="sb-plate"><img src="{pl}" alt="{alt}"><figcaption>{cap}</figcaption></figure></div>
  <div class="sb-pg r"><div class="sb-chap">Chapter {CH['n']}</div><div class="sb-chap-t">{CH['title']}</div><div class="sb-orn" aria-hidden="true"></div><p class="sb-chap-s">{d['place']}</p><div class="sb-chap-l">Lesson {L} · {t}</div></div>
</div><img class="sb-owl" src="{{{{IMG:opti-owl.png}}}}" alt="Opti the owl, sitting on the open book"></div>
<div class="sb-intro">
  <div class="sb-card sb-eq"><span class="sb-k">Essential Question</span><h3>{d['eq']}</h3>{d['eqpic']}<p style="margin:4px 0 0">{d['eqline']}</p></div>
  <div class="sb-card sb-obj"><span class="sb-k">Today's Objectives</span><h3>You will…</h3><ul>{''.join(f'<li>{o}</li>' for o in d['objs'])}</ul></div>
</div>
<div class="sb-tabs" role="tablist" aria-label="Lesson sections">
  <button class="sb-tab" role="tab" data-tab="warmup" aria-controls="tab-warmup">🔍 Warm-Up <span class="ck">✓</span></button><button class="sb-tab" role="tab" data-tab="learn" aria-controls="tab-learn">📐 Lesson <span class="ck">✓</span></button><button class="sb-tab" role="tab" data-tab="swyk" aria-controls="tab-swyk">🌟 Show What You Know <span class="ck">✓</span></button>
</div>
<section class="sb-panel tab-panel" id="tab-warmup" role="tabpanel">
{opti('warm-1',S[0])}
<div class="sb-video pq-vslot" data-slot="warm"><video controls preload="metadata" playsinline poster="assets/video/g3math-{sl}-warm.jpg" src="assets/video/g3math-{sl}-warm.mp4"></video><div class="cap">🎬 {d['film']}</div></div>
<div class="sb-card"><span class="sb-k">From the book</span><h3>{d['arth']}</h3><p style="margin:0 0 8px"><b>Today's math:</b> {d['today']}</p>
  <div class="sb-art"><figure class="sb-fig"><img class="whole" src="{{{{IMG:{det}}}}}" alt="{dalt}"><figcaption>{dcap}<small>{dcred}</small></figcaption></figure></div></div>
<div class="video-placeholder-wrap">
<!-- slot: g3math-{sl} -->
<div class="video-placeholder-inner"><div class="vp-label">🎬 Welcome Video</div><div class="vp-slot">g3math-{sl}</div><div class="vp-notes"><b>Teacher recording notes:</b> {d['notes']}</div></div>
</div>
<div class="fluency-box"><div class="fluency-head"><div class="fluency-head-icon">⏱️</div><div><div class="fluency-head-label">FACT WARM-UP</div><div class="fluency-head-title">{d['ft']}</div></div></div>
  <div class="fluency-body"><p class="fluency-instructions">Type each answer, then check. You can fix any answer and check again.</p><div class="fluency-grid" id="fluencyGrid">{''.join('<div class="fluency-item"><span class="fluency-q">%s</span><input class="fluency-input" data-answer="%d" inputmode="numeric" autocomplete="off" aria-label="%s"></div>'%((q[0],q[1],q[0].replace('___','blank')) if isinstance(q,tuple) else (q.replace('-','−')+' =',eval(q),q)) for q in d['facts'])}</div>
  <div class="sb-help"><button type="button" class="sb-btn check" data-fluency-check>Check my answers</button></div><div class="sb-fb" aria-live="polite"></div></div></div>
<div class="sb-card sb-qgroup" data-done="review" data-ok="✓ {d['rok']}"><span class="sb-k">{d['rk']}</span><h3>{d['rh']}</h3>{d['rb']}
  <div class="sb-help"><button type="button" class="sb-btn check">Check</button></div><div class="sb-fb" aria-live="polite"></div></div>
{job(1,*j[0][:9],pay=j[0][9],before=opti('think-1',S[1]),after=opti('think-done',S[2],' data-after="1"'))}
<div class="sb-next"><button type="button" class="sb-btn gold" data-go-tab="learn" data-go-st="1">Next: the Lesson →</button></div>
</section>
<section class="sb-panel tab-panel" id="tab-learn" role="tabpanel">
<div class="sb-path" role="list"><button type="button" class="sb-pstep" data-st="1" role="listitem"><span class="num">1</span><span><b>Learn it</b><small>Learn + Your Turn</small></span></button><button type="button" class="sb-pstep" data-st="2" role="listitem"><span class="num">2</span><span><b>Practice together</b><small>2 jobs</small></span></button><button type="button" class="sb-pstep" data-st="3" role="listitem"><span class="num">3</span><span><b>On your own</b><small>2 jobs</small></span></button></div>
<div class="sb-station" data-st="1">
{opti('learn-1',S[3])}<div class="sb-video pq-vslot" data-slot="learn">{{{{LEARNVIDEO}}}}<div class="cap">🎬 {d['vid']}</div></div>
{d['learn']}{job(2,*j[1][:9],pay=j[1][9])}<div class="sb-next"><button type="button" class="sb-btn gold" data-next-st="2">Next station: Practice together →</button></div></div>
<div class="sb-station" data-st="2">
{opti('practice-1',S[4])}{job(3,*j[2][:9],pay=j[2][9])}{job(4,*j[3][:9],pay=j[3][9])}<div class="sb-next"><button type="button" class="sb-btn gold" data-next-st="3">Next station: On your own →</button></div></div>
<div class="sb-station" data-st="3">
{opti('own-1',S[5])}{d.get('own','')}{job(5,*j[4][:9],pay=j[4][9])}{job(6,*j[5][:9],pay=j[5][9])}<div class="sb-next"><button type="button" class="sb-btn gold" data-go-tab="swyk">Next: Show What You Know →</button></div></div>
</section>
<section class="sb-panel tab-panel" id="tab-swyk" role="tabpanel">
{opti('swyk-1',S[6])}{job(7,*j[6][:9],pay=j[6][9])}{job(8,*j[7][:9],pay=j[7][9])}
<div class="sb-card"><span class="sb-k">How to turn in</span><h3>Turn in your work</h3><ol class="sb-steps4"><li>Check the list below. Jobs 1 to 8 are required.</li><li>Press <b>📋 Gather my answers</b>, then <b>📋 Copy</b>. Or press <b>🖨️ Print or save as PDF</b>.</li><li>Open this lesson's assignment in Canvas.</li><li>Paste your answers (or upload your PDF), then press <b>Submit</b>.</li></ol></div>
<div class="sb-card sb-journal"><span class="sb-k">Math journal</span><h3>All my answers</h3><div class="sb-help"><button type="button" class="sb-btn" data-journal="gather">📋 Gather my answers</button><button type="button" class="sb-btn ghost" data-journal="copy">📋 Copy</button><button type="button" class="sb-btn ghost" data-journal="download">⬇️ Download as text</button><button type="button" class="sb-btn ghost" data-journal="print">🖨️ Print or save as PDF</button></div><textarea id="sb-journal-out" readonly aria-label="All my answers">Press Gather my answers to collect everything here.</textarea><p class="sb-saved">Your answers and your work on this page save on this device as you go.</p></div>
<div class="sb-card"><span class="sb-k">Checklist</span><h3>Before you turn in</h3><ul class="sb-check">{''.join(f'<li><span class="bx"></span><span>{c}</span></li>' for c in ['I finished Jobs 1 to 8.']+d['check'])}</ul></div>
<div class="sb-card"><span class="sb-k">Coming up next</span><h3>{d['nexth']}</h3><p>{d['nextp']}</p></div>
{opti('end-1',S[7])}<div class="sb-card sb-listen" data-src="{CH['music']}"><img src="{pl}" alt="{alt}" style="object-fit:cover;background:#FBF6EA"><div style="flex:1"><span class="sb-k">Listening corner · optional</span><h3>{CH.get('era','Music from the 1500s')}</h3><p style="margin:2px 0">{CH['cap']}</p><div class="meter"><i></i></div><div class="sb-row"><button type="button" class="sb-btn play">▶ Play the music</button><button type="button" class="sb-btn ghost stop">■ Stop</button><span class="time" style="font-weight:800;color:#5B6478">0:00</span></div><p class="sb-credits">{MUS}</p></div></div>
</section>
<footer class="sb-foot footer"><b>🏫 Optima Academy Online</b><br>Math · Grade 3 · Lesson {u} · Unit {CH['unit']}<br><span style="font-size:12px">Art: {cred} Music: {MUS}</span></footer>
</div>

'''
    return head.replace('Place Value, Part 1 · Grade 3 Math Lesson 3.01.01',f'{t} · Grade 3 Math Lesson {u}').replace('</head>',CH['css']+'</head>')+b+tail
