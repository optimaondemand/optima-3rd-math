# keep-OUT scan for 3.15.01: IP-3-15-01 answers (+ in-between steps) and givens, the rest of the Ch15 IPs/CC/SA,
# and the DM 3B Ch15 keep-OUT list, against everything a student can see or hear (text, data-a, hints, glossary, aria, tips, scripts).
import re, html, json, sys
s = open(sys.argv[1]).read()
s = re.sub(r'<script src=[^>]*></script>', '', s)
m = re.search(r'<script type="application/json" id="sb-data">(.*?)</script>', s, re.S)
gl = ' '.join(g['t'] + ' ' + g['d'] for g in json.loads(m.group(1))['glossary']) if m else ''
s = re.sub(r'<script[\s\S]*?</script>', ' ', s)
s = re.sub(r'<input[^>]*data-a="([^"|]*)[^"]*"[^>]*>', r' \1 ', s)
blob = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(data-hints|data-hint|data-miss|aria-label|alt|title|placeholder|data-ok)=(["\'])(.*?)\2', r'> \3 <', s))) + ' ' + gl
blob = re.sub(r'\s+', ' ', blob)
blob = re.sub(r'\$\s*(\d+)\s*\.\s*(\d\d)\b', r'$\1.\2', blob)              # "$ 8 . 28" (split answer boxes) → "$8.28"
blob = re.sub(r'(\d)\s+¢', r'\1¢', blob)
blob = re.sub(r'\$\s+(\d)', r'$\1', blob)
def money(t):  # "$3.63" or "363¢" or "$7"
    if t.startswith('$'): return r'(?<![\d.])\$' + re.escape(t[1:]) + (r'(?![\d])(?!\.\d)' if '.' not in t else r'(?!\d)')
    n = t[:-1]; alt = n.replace(',', ''); alt2 = (alt[:-3] + ',' + alt[-3:]) if len(alt) > 3 else alt
    return r'(?<![\d,.])(?:' + re.escape(alt) + '|' + re.escape(alt2) + r')¢'
def words(t): return re.escape(t)
L = {
 'IP-01 answers': '$3.63 363¢ $6.26 626¢ $2.45 $6.08 $0.90 315¢ 704¢ $5.05 $1.35 135¢ $3.60 $3.53 $0.63 $6.20 $0.26',
 'IP-01 givens': '245¢ 608¢ 90¢ $3.15 $7.04 $10.00 $4.75 $3.09 $3.90 $5.5',
 'IP-01 words': ['four dollars and seventy-five cents', 'five dollars and five cents'],
 'IP-02..04': '$0.35 $0.65 $6.40 $3.60 $8.75 $1.25 $2.15 $7.85 $7.30 $2.70 $4.60 $5.40 $6.60 $5.25 $4.75 $3.45 $2.30 $5.75 $4.65 $1.50 $6.15 $2.85 $3.40 $6.25 $6.99 $9.44 $2.75 $3.60 $6.35 $2.50 $0.75 $4.50 $3.80 $1.45 $5.25 $4.125 $5.45 $6.20 $3.50 $2.70 $4.35 $5.65 $5.00 $1.99 $3.01 $8.50 $2.75 $1.85 $4.40 $3.75 $4.80 $4.00 $3.25 $2.75',
 'CC-3-15': '$7.53 372¢ $3.72 $6.05 605¢ $8.40 $4.50 $4.05 $5.40 $0.60 $0.40 $3.85 $6.15 $6.70 $3.30 $2.9 $2.90',
 'SA-3-15': '$11.81 509¢ $5.09 $7.60 $7.06 $0.45 $0.55 $4.80 $5.20 $3.15 $6.85 $5.35 $2.40 $7.75 $3.75 $4.65 $8.40 $4.50 $2.85 $7.35 $9.40 $3.20 $6.20 $7.00 $2.65 $4.35 $5.60 $1.25 $3.15 $6.00 $2.50 $3.50 $3.45 $4.75 $1.30',
 'DM notes/opener': '$50.94 5,094¢ 43¢ $0.43 $7.95 $17.80 $9.60 $26.80 $27.40 $18.00 20¢ $9.40 $27.80 40¢ $7.65 $19.60 $12.60 $11.95 $19.00 60¢ $7.05 $11.60 35¢ $0.83 83¢ $2.79 21¢ 29¢ 31¢ 41¢',
 'DM L1': '$16 75¢ 12¢ $1.12 $17.12 1,712¢ $17.00 1,700¢ 700¢ $2.45 245¢ 460¢ $4.60 $21.30 2,130¢ $62.05 6,205¢ $23.05 2,305¢ 2,300¢ $12.99 1,299¢ $40.90 4,090¢ $0.31 31¢ $31 3,100¢ 1,543¢ $15.43 820¢ $8.20 2,006¢ $20.06 42¢ $0.42 3¢ $0.03 85¢ 15¢ 57¢ 71¢ 29¢ $0.60 $0.40 $0.35 $0.65 $0.04 $0.96 $0.91 $0.09',
 'DM L1 workbook': '$2.02 202¢ $6.60 660¢ $3.00 300¢ $0.98 $3.27 $0.82 82¢ $1.23 123¢ $6.83 683¢ $12.33 1,233¢ $46.05 4,605¢ $0.58 $0.71 $0.92 $0.08 $14.68 1,468¢ 6,125¢ $61.25 $18.08 1,808¢ 3,004¢ $30.04 $2.10 $8.50 $25.00 $1.20 $3.75',
 'DM L2-L6 (chapter)': '$7.65 $2.35 765¢ 235¢ $9.99 $9.15 643¢ $3.57 $9.25 $0.75 $7.35 $2.65 $5.71 $4.29 $6.04 $3.96 $4.91 $5.09 $5.62 $3.38 $4.46 $5.54 $29.40 $9.80 $38.40 $39.20 $9.20 $39.40 $6.85 $46.85 $2.40 $32.40 $8.75 $16.50 $25.25 $20.60 $15.65 $36.25 $24.50 $12.95 $37.45 $18.87 $35.68 $54.55 $18.50 $12.50 $11.65 $6.35 $11.50 $14.90 $33.40 $6.60 $25.10 $12.30 $27.95 $24.65 $14.85 $34.45 $8.55 $17.75 $23.85 $41.60 $89.45 $6.55 $13.43 $24.55 $11.60 $36.15 $12.38 1,238¢ $7.05 705¢ 1,887¢ $28.52 2,852¢ $30.20 3,020¢ 510¢ $5.10 1,204¢ $12.04 2,710¢ $27.10 3,550¢ $35.50',
 'DM whole dollars (route values)': '$7 $8 $9 $3 $2',
}
tot = hits = 0; route = []
for k, items in L.items():
    items = items.split() if isinstance(items, str) else items
    for t in dict.fromkeys(items):
        tot += 1; f = money(t) if (t.startswith('$') or t.endswith('¢')) else words(t)
        ms = [mm.start() for mm in re.finditer(f, blob, re.I)]
        if ms: hits += 1; print(f'HIT [{k}] "{t}" x{len(ms)}:', ' | '.join('…' + blob[max(0, i - 45):i + len(t) + 25] + '…' for i in ms[:3]))
print(f'\n{hits} hits / {tot} tokens')
