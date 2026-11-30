# keep-OUT scan: IP-3-14-05 answers + givens + DM L6, against everything a student can see or hear (text, data-a, hints, glossary, aria, tips, scripts).
import re, html, json, sys
s = open(sys.argv[1]).read()
s = re.sub(r'<script src=[^>]*></script>', '', s)
s = re.sub(r'<input[^>]*data-a="([^"]*)"[^>]*>', r' \1 ', s)
blob = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(data-hints|data-hint|aria-label|alt|title|placeholder)=(["\'])(.*?)\2', r'> \3 <', s)))
blob = re.sub(r'\s+', ' ', blob)
dur = lambda d: r'(?<![\d:])(?<!h )(?<!hours )' + re.escape(d) + r'(?![\d])'          # a duration on its own, not the minutes inside "2 h 45 min"
tim = lambda t: r'(?<![\d:])' + re.escape(t) + r'(?![\d])'
L = {
 'IP answers': [('2 h 45 min', dur), ('45 min', dur), ('1:15 p.m.', tim), ('5:05 p.m.', tim), ('1:20 p.m.', tim), ('5 min longer', dur), ('1 h 30 min', dur), ('12:55', tim), ('4:25', tim), ('12:45', tim)],
 'IP givens': [(t, tim) for t in ['10:30', '1:15', '11:45', '12:30', '9:45', '3:50', '11:40', '12:50', '1:35', '1:40', '2:20', '11:30', '1:00 p.m.']] +
              [(d, dur) for d in ['3 h 30 min', '35 min', '40 min', '1 h 15 min', '25 min', '30 min']],
 'DM L6': [('6 h 15 min', dur), ('6:15', tim), ('10:00 p.m.', tim), ('9:45 p.m.', tim), ('3 h 30 min', dur), ('2:30 p.m.', tim), ('2 h 20 min', dur), ('11:00 a.m.', tim), ('9:40', tim)],
}
tot = hits = 0
for k, items in L.items():
    for t, f in items:
        tot += 1; ms = [m.start() for m in re.finditer(f(t), blob)]
        if ms: hits += 1; print(f'HIT [{k}] "{t}" x{len(ms)}:', ' | '.join('…' + blob[max(0, i - 50):i + len(t) + 30] + '…' for i in ms[:4]))
print(f'\n{hits} hits / {tot} tokens')
