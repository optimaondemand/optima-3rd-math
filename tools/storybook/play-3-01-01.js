const {chromium}=require('playwright');const fs=require('fs');
const VW=+process.argv[2]||1150, TOUCHTAP=process.argv[3]==='tap', STEPS=process.argv[4]==='os';
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:VW,height:950}});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error'&&!/Failed to load|ERR_|CORS/.test(m.text()))errs.push(m.text())});
await p.route(/googleapis|gstatic|githubusercontent/,r=>r.abort());
await p.route(/github\.io\/optima-4th-math\/manipulatives\/(.*)/,r=>{const f=r.request().url().split('/manipulatives/')[1].split('?')[0];const fp='/mnt/user-data/uploads/optima-4th-math/manipulatives/'+f;if(STEPS&&fs.existsSync(fp))r.fulfill({path:fp,contentType:'text/javascript'});else r.abort();});
await p.goto('file:///home/claude/g3sb/repo/math-lesson-3-01-01-place-value-part-1.html');await p.addStyleTag({content:'html{scroll-behavior:auto!important}*{animation:none!important}'});await p.waitForTimeout(900);
const J=n=>`section[data-job="${n}"]`;
const mid=async s=>{const e=typeof s==='string'?await p.$(s):s;if(!e)throw new Error('none '+s);const r=await e.boundingBox();return [r.x+r.width/2,r.y+r.height/2]};
async function dnd(a,z,dx){ if(TOUCHTAP){const cen=s=>p.evaluate(s=>document.querySelector(s).scrollIntoView({block:'center'}),s);await cen(a);await p.click(a);await p.waitForTimeout(20);{const zh=(await (await p.$(z)).boundingBox()).height;await p.evaluate(({s,h})=>{const r=document.querySelector(s).getBoundingClientRect();scrollBy(0,r.top-300)},{s:z});const bb=await (await p.$(z)).boundingBox();await p.click(z,{force:true,position:/hd-line/.test(z)?{x:bb.width-6,y:bb.height-6}:{x:24,y:20}})};return;}
 let A=await mid(a),Z=await mid(z); const lo=Math.min(A[1],Z[1]),hi=Math.max(A[1],Z[1]); if(lo<150||hi>930){await p.evaluate(d=>scrollBy(0,d),hi-900);await p.waitForTimeout(30);A=await mid(a);Z=await mid(z);} if(Z[1]<150)Z[1]=150;
 await p.mouse.move(...A);await p.mouse.down();await p.mouse.move(A[0]+12,A[1]-12,{steps:2});await p.mouse.move(Z[0],Math.max(5,Z[1]),{steps:4});await p.mouse.up();await p.waitForTimeout(15);}
const now=n=>`${J(n)} .sb-step.now`;
const fill=async(root,vals)=>{const ins=await p.$$(root+' .sb-ans');if(ins.length!==vals.length)console.log('!! boxes',root,ins.length,vals.length);for(let i=0;i<vals.length;i++)await ins[i].fill(String(vals[i]));};
const chk=async n=>{await p.click(now(n)+' .sb-btn.check');await p.waitForTimeout(120)};
const msg=m=>p.textContent(m+' .hd-msg');
const shot=async(s,n)=>{const e=await p.$(s);if(!await e.isVisible())return;await p.evaluate(e=>e.scrollIntoView({block:'center'}),e);await p.waitForTimeout(150);await e.screenshot({path:`shots/${VW}-${n}.png`})};
const mat=async(m,num)=>{for(const [i,d] of [...String(num)].entries()){const e=String(num).length-1-i;for(let k=0;k<+d;k++)await dnd(`${m} [data-p="s-${e}"]`,`${m} [data-z="${e}"]`);}};
const hand=async n=>console.log(' hand j'+n,await p.evaluate(s=>{const h=document.querySelector(s+' .sb-hand');return h?h.dataset.step+' → '+h.dataset.t:'none'},J(n)));
const ck=async m=>{await p.click(m+' .hd-check');await p.waitForTimeout(60);return msg(m)};
const M=(n,f)=>`${J(n)} [data-for="${f}"]`;
await p.screenshot({path:`shots/${VW}-top.png`});
const R='.sb-qgroup[data-done="review"]';
if(!STEPS){
await mat(R+' [data-mod]',342);console.log('342',await ck(R+' [data-mod]'));await fill(R,[300,40,2]);await p.click(R+' .sb-help .sb-btn.check');console.log(await p.textContent(R+' .sb-fb'));await shot(R,'review');
// job1
await hand(1);const s1=M(1,'stack');for(let i=0;i<6;i++)await dnd(s1+' [data-p="s"]',s1+' [data-z="spot"]');console.log('6:',await ck(s1));await shot(J(1),'j1a');
for(let i=0;i<5;i++)await dnd(s1+' [data-p="s"]',s1+' [data-z="spot"]');console.log('11:',await ck(s1));await dnd(s1+' [data-p="top"]',s1+' [data-z="box"]');console.log('10:',await ck(s1));await shot(s1,'j1b');
await fill(now(1),[9]);await chk(1);console.log(await p.textContent(now(1)+' .sb-fb'));await fill(now(1),[10]);await chk(1);await fill(now(1),['ten','hundred','thousand']);await chk(1);await p.fill('#w-think','ten makes next');await chk(1);
await p.click('.sb-tab[data-tab="learn"]');await p.waitForTimeout(500);await p.waitForTimeout(200);console.log('music hidden on lesson:',await p.evaluate(()=>getComputedStyle(document.querySelector('#sb-music')).display));
// job2
await hand(2);const m2=M(2,'mat');await dnd(m2+' [data-p="s-2"]',m2+' [data-z="3"]');console.log('wrong col:',await ck(m2));await shot(m2,'j2wrong');await dnd(m2+' [data-p="m-3-0"]',m2+' [data-z="2"]');
await mat(m2,4226);await shot(m2,'j2');console.log('ok?',await ck(m2));await shot(m2,'j2');
await hand(2);const c2=M(2,'apart');console.log('stacked:',await ck(c2));await shot(J(2),'j2cards0');for(let i=0;i<4;i++)await dnd(c2+' .hd-stand .hd-card:last-child',c2+' .hd-table');console.log(await ck(c2));await shot(c2,'j2cards');
await fill(now(2),['4','300','20','6']);await chk(2);console.log(await p.textContent(now(2)+' .sb-fb'));await fill(now(2),['4,000','300','20','6']);await chk(2);await fill(now(2),[4000,300,20,6]);await chk(2);
await p.click('[data-next-st="2"]');await p.waitForTimeout(500);
// job3
await hand(3);const c3=M(3,'cards'),C=(m,v,t)=>dnd(`${m} [aria-label^="The ${v} card"]`,m+(t||' .hd-stand'));await C(c3,'500');console.log(await ck(c3));await C(c3,'100');console.log('clash:',await msg(c3));await C(c3,'500',' .hd-table');for(const v of ['9','5,000','70','100'])await C(c3,v);console.log(await ck(c3));await shot(c3,'j3');
await fill(now(3),['5,179',5000,100,70,9]);await chk(3);const w3=M(3,'words'),W=(t)=>dnd(`${w3} .hd-table [aria-label="Word card: ${t}"]`,w3+' .hd-line');
for(const t of ['five','thousand,'])await W(t);console.log('words',await ck(w3));for(const t of ['one','hundred','and','seventy-nine'])await W(t);
console.log('and:',await ck(w3));await dnd(w3+' .hd-line [aria-label="Word card: and"]',w3+' .hd-table');console.log(await p.$$eval(w3+' .hd-line .hd-word',e=>e.map(x=>x.textContent)));await shot(w3,'j3w');console.log(await ck(w3));
// 4
const m4=M(4,'mat');await mat(m4,4244);console.log(await ck(m4));await shot(m4,'j4');await fill(now(4),[4000,40,4]);await chk(4);await p.fill('#w-same','place');await chk(4);
await p.click('[data-next-st="3"]');await p.waitForTimeout(500);const m5=M(5,'mat');await mat(m5,6204);await dnd(m5+' [data-p="s-1"]',m5+' [data-z="1"]');console.log('zero:',await ck(m5));await shot(m5,'j5z');await dnd(m5+' [data-p="m-1-0"]',m5+' [data-z="box"]');console.log(await ck(m5));await fill(now(5),[6,2,0,4]);await shot(J(5),'j5');await chk(5);await fill(now(5),[6000,200,4]);await chk(5);await p.fill('#w-zero','holds');await chk(5);
const cv=M(6,'draw')+' canvas';await p.evaluate(s=>document.querySelector(s).scrollIntoView({block:'center'}),cv);const r=await (await p.$(cv)).boundingBox();const q=r.width/4;
const rect=async(x,y,s)=>{await p.mouse.move(x,y);await p.mouse.down();for(const [a,b] of [[s,0],[s,s],[0,s],[0,0]])await p.mouse.move(x+a,y+b,{steps:3});await p.mouse.up()};
await rect(r.x+8,r.y+20,60);await rect(r.x+8,r.y+110,60);for(let i=0;i<3;i++)await rect(r.x+q+10+i*22,r.y+30,15);console.log('partial:',await ck(M(6,'draw')));
await p.mouse.move(r.x+2*q+30,r.y+30);await p.mouse.down();await p.mouse.move(r.x+2*q+30,r.y+90,{steps:4});await p.mouse.up();for(let i=0;i<4;i++)await p.mouse.click(r.x+3*q+20+i*15,r.y+50);console.log(await ck(M(6,'draw')));await shot(J(6),'j6');await fill(now(6),[2,3,1,4]);await chk(6);await fill(now(6),[2000,300,10,4]);await chk(6);
await p.click('.sb-tab[data-tab="swyk"]');await p.waitForTimeout(500);const m7=M(7,'mat');await mat(m7,4706);console.log(await ck(m7));await fill(now(7),[4706,4000,700,6]);await chk(7);await fill(now(7),['hundreds',700]);await chk(7);
const s8=M(8,'sam'),f8=M(8,'fix');await C(s8,'7,000');await C(s8,'500');console.log(await ck(s8));await shot(J(8),'j8');await fill(now(8),['7,500']);await chk(8);await C(f8,'7,000');await C(f8,'50');console.log(await ck(f8));await fill(now(8),[7000,50]);await chk(8);await p.fill('#w-sam','tens place');await chk(8);
const Bn='.sb-qgroup[data-done="bonus"]';await fill(Bn,[1,2,4,1,'1,241']);await p.click(Bn+' .sb-btn.check');console.log(await p.textContent(Bn+' .sb-fb'));await shot(Bn,'bonus');
console.log(await p.textContent('.sb-prog .n'));await p.click('[data-journal="gather"]');console.log((await p.inputValue('#sb-journal-out')).slice(0,900));
await p.reload();await p.waitForTimeout(700);console.log('after reload',await p.textContent('.sb-prog .n'),await p.$$eval(M(4,'mat')+' [data-p^="m-"]',e=>e.length));
}else{for(const t of ['warmup','learn','swyk']){await p.click(`.sb-tab[data-tab="${t}"]`);await p.waitForTimeout(400);console.log(t,await p.$$eval(`#tab-${t} .osm-row:not([hidden]) .t`,e=>e.map(x=>x.textContent)));}await p.click('.sb-tab[data-tab="warmup"]');await p.waitForTimeout(300);await p.screenshot({path:`shots/${VW}-os.png`,fullPage:true});}
console.log('hscroll',await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth),'errs',errs);await b.close();})().catch(e=>{console.error('FAIL',e.message);process.exit(1)});
