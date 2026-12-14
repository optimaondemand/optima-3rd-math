# python align.py clip.mp3 "script" out.json  -> word times (pocketsphinx forced alignment, no credits)
import sys, json, re, subprocess
from pocketsphinx import Decoder
mp3, script, out = sys.argv[1:4]
raw = subprocess.run(['ffmpeg','-v','error','-i',mp3,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
NUM={'2,500':'two thousand five hundred','1790':'seventeen ninety','1792':'seventeen ninety two','1795':'seventeen ninety five','60s':'sixties','\u00d7':'times','=':'equals','\u2014':''}
ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS='_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
def say(n):
    if n<20: return ONES[n]
    if n<100: return TENS[n//10]+('' if n%10==0 else ' '+ONES[n%10])
    if n<1000: return ONES[n//100]+' hundred'+('' if n%100==0 else ' '+say(n%100))
    return say(n//1000)+' thousand'+('' if n%1000==0 else ' '+say(n%1000))
disp = script.split()
spoken=[]
for w in disp:
    k=w.strip('.,!?;:\'"')
    s=NUM[k] if k in NUM else (say(int(k.replace(',',''))) if re.fullmatch(r'[\d,]+',k) else re.sub(r"[^a-z' -]","",w.lower().replace('-',' ')))
    spoken.append(s.split())
flat=[t for s in spoken for t in s]
d = Decoder(samprate=16000, bestpath=False)
PH={'opti':'AA P T IY','hoo':'HH UW','pythagoras':'P IH TH AE G ER AH S','numerators':'N UW M ER EY T ER Z','numerator':'N UW M ER EY T ER',"euclid's":'Y UW K L IH D Z',"checker's":'CH EH K ER Z','scalene':'S K EY L IY N','rhombus':'R AA M B AH S','equilateral':'IY K W AH L AE T ER AH L','parallelogram':'P EH R AH L EH L AH G R AE M','rhombuses':'R AA M B AH S IH Z','quadrilateral':'K W AA D R AH L AE T ER AH L','trapezoid':'T R AE P AH Z OY D','trapezoids':'T R AE P AH Z OY D Z','rhombi':'R AA M B AY',"rectangle's":'R EH K T AE NG G AH L Z','tiler':'T AY L ER',"tiler's":'T AY L ER Z','tesserae':'T EH S ER IY','tessera':'T EH S ER AH','squarer':'S K W EH R ER','squarest':'S K W EH R AH S T','papyrus':'P AH P AY R AH S','tielman':'T IY L M AH N','geoboard':'JH IY OW B AO R D','pachelbel':'P AA K AH L B EH L','susato':'S UW S AA T OW'}
for t in set(flat):
    if d.lookup_word(t) is None:
        assert t in PH, 'add phones for '+t
        d.add_word(t, PH[t], True)
d.set_align_text(' '.join(flat))
d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
seg=[(s.word,s.start_frame/100,(s.end_frame+1)/100) for s in d.seg()]
seg=[s for s in seg if s[0] not in ('<s>','</s>','<sil>','sil','[NOISE]','(NULL)')]
seg=[(re.sub(r'\(\d+\)$','',w),a,b) for w,a,b in seg]
assert len(seg)==len(flat),(len(seg),len(flat),seg[-5:])
i=0; words=[]
for w,s in zip(disp,spoken):
    part=seg[i:i+len(s)]; i+=len(s)
    if not part:  # silent token (a dash): sits at the end of the word before it
        p=words[-1]['e'] if words else (seg[i][1] if i<len(seg) else 0)
        words.append({'w':w,'t':p,'e':p}); continue
    words.append({'w':w,'t':round(part[0][1],2),'e':round(part[-1][2],2)})
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3],capture_output=True,text=True).stdout)
json.dump({'dur':dur,'words':words},open(out,'w'))
print(dur, ' '.join(f"{x['w']}@{x['t']}" for x in words))
