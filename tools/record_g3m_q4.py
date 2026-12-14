#!/usr/bin/env python3
"""Record the G3 math Q4 list (3.12.02-3.15.04). Opti, eleven_v4, one API call per clip, never retried.
Skips clips whose mp3 exists. Key only from ELEVENLABS_API_KEY."""
import os, sys, json, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g3m_q4_list as g
ROOT = g.ROOT; OUT = os.path.join(ROOT, 'audio', 'storybook')
VOICE = 'LRkukhGJZOFsyrZCwQaZ'; MODEL = 'eleven_v4'
key = os.environ.get('ELEVENLABS_API_KEY') or sys.exit('ELEVENLABS_API_KEY is not set')
used = {}; failed = []
for x in g.build():
    clips = {}
    for k in ('notes', 'video', 'words'): clips.update(x[k])
    for name, text in clips.items():
        path = os.path.join(OUT, name + '.mp3')
        if os.path.exists(path): print('skip', name); continue
        req = urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/%s?output_format=mp3_44100_128' % VOICE,
            data=json.dumps({'text': text, 'model_id': MODEL}).encode(),
            headers={'xi-api-key': key, 'Content-Type': 'application/json', 'Accept': 'audio/mpeg'})
        try:
            audio = urllib.request.urlopen(req, timeout=180).read()
        except urllib.error.HTTPError as e:
            print('FAILED', name, e.code, e.read()[:150]); failed.append(name)
            if e.code in (401, 402, 429): break
            continue
        except Exception as e:
            print('FAILED', name, e); failed.append(name); continue
        open(path, 'wb').write(audio); used[x['u']] = used.get(x['u'], 0) + len(text)
        print('ok', name, len(text), flush=True)
    else: continue
    break
print('credits by unit:', used, 'total', sum(used.values())); print('failed:', failed)
