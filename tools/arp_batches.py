# 24 Dec 2026: Palestinian Arabic example sentences and story lines of studymaps.org/languages, in batches of 100 lines
# for NaturalReader (voice Sulafat with the Palestinian speaking instruction). Key of a sentence: sha1(text)[:12].
import json, glob, hashlib, sys, os
LD = sys.argv[1]   # studymaps.org/languages/data
T = []
for f in sorted(glob.glob(f'{LD}/arp/ch*.json')):
    for w in json.load(open(f, encoding='utf-8')):
        for m in w.get('m') or []:
            x = m.get('x'); xs = x if isinstance(x, list) else [x] if x else []
            for e in xs:
                if e.get('t'): T.append(e['t'])
for v in json.load(open(f'{LD}/stories.json', encoding='utf-8')).values():
    for m in v['m']:
        if m.get('arp'): T.append(m['arp'])
seen, L = set(), []
for t in T:
    t = ' '.join(t.split())
    k = hashlib.sha1(t.encode('utf-8')).hexdigest()[:12]
    if k not in seen: seen.add(k); L.append((k, t))
done = set(os.path.basename(p)[:12] for p in glob.glob('audio/languages/arp/*.mp3'))
L = [x for x in L if x[0] not in done]
out = 'tts_text/languages/arp'; man = []
for b in range(0, len(L), 100):
    n = f'ARP_B{b // 100 + 1:03d}'
    open(f'{out}/{n}.txt', 'w', encoding='utf-8').write('\n'.join(t for _, t in L[b:b + 100]) + '\n')
    man += [(n, i + 1, k, t) for i, (k, t) in enumerate(L[b:b + 100])]
with open(f'{out}/manifest_ARP.tsv', 'w', encoding='utf-8') as f:
    for r in man: f.write('\t'.join(map(str, r)) + '\n')
print(len(L), 'sentences', (len(L) + 99) // 100, 'batches')
