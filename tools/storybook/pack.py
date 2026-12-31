import subprocess,shutil,os
import sys
CHN=int(sys.argv[1]) if len(sys.argv)>1 else 1
if CHN==1:
    from ch1b import L
elif CHN==4:
    from ch4b import L
elif CHN==2:
    from ch2b import L
else:
    from ch3b import L
m='manipulatives/lesson-tools.js" defer></script>'
o=open('/mnt/user-data/uploads/optima-4th-math/manipulatives/onestep-math.js').read()
for l in range(1,{1:9,2:11,3:7,4:10}[CHN]):
    b=open(f'build/g3-storybook-preview-3-0{CHN}-{l:02d}.html').read(); open(f'/mnt/user-data/outputs/math-lesson-3-0{CHN}-{l:02d}-preview.html','w').write(b.replace(m,m+'\n<script>'+o.replace('</script','<\\/script')+'</script>'))
slots=['warm-1','think-1','think-done','learn-1','practice-1','own-1','swyk-1','end-1']; out=[]; rows=[('3.01.01',2396)] if CHN==1 else []
for u,d in L.items():
    kw='. '.join(k.capitalize() for k in d['kw'])+'.'; o=sum(map(len,d['scr'])); v=[len(x.replace('\n',' ')) for x in d['lv']]; n=o+sum(v)+len(kw); rows.append((u,n))
    out.append(f"\n## AUDIO PENDING {u} {d['title']}\nthis page: {n:,} / 2,900 credits (Opti notes {o:,}, Learn video {sum(v):,}, key words {len(kw)}).\n\n**Opti notes**\n"+'\n'.join(f'- {s} ({len(t)}): {t}' for s,t in zip(slots,d['scr']))+f"\n\n**Learn video**\n- Opti opens ({v[0]}): {d['lv'][0]}\n- Claire ({v[1]}): "+d['lv'][1].replace('\n','\n  ')+f"\n- Opti closes ({v[2]}): {d['lv'][2]}\n\n**Key words** ({len(kw)}): {kw}")
tot=sum(n for _,n in rows); K='/mnt/user-data/outputs/kit/'
open(K+'g3-ch%d-scripts.md'%CHN+'','w').write(('# G3 Chapter 1 scripts, 3.01.02 to 3.01.08 (not approved yet; not recorded)\n\nRecord only in the final Q1-Q2 batch, one take per line. The 3.01.01 scripts are in `claude/g3-ch1-storybook-handoff.md`.\n' if CHN==1 else '# G3 Chapter %d scripts ('%CHN+'not approved yet; not recorded)\n\nRecord only in the final Q1-Q2 batch, one take per line.\n')+'\n'.join(out)+'\n')
open(K+'audio-pending-ch%d.md'%CHN,'w').write('# Audio pending: G3 math Q1 + Q2 (one ElevenLabs batch at the very end)\n\n| Lesson | Credits | Status |\n|---|---|---|\n'+'\n'.join(f"| {u} | {n:,} | scripts written, waiting for Bethany's approval |" for u,n in rows)+f'\n\nChapter {CHN} total: {tot:,} credits.\n')
print(tot)
