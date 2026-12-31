# 26 Dec 2026: every Palestinian text of studymaps.org/languages that has no recording yet (word cards, headwords, verb sentences, all verb forms), in batches of 100 lines.
# "Recorded" = the key stands in languages/data/arp/aud.json or in the manifest. Works without the audio files in the folder (arp_batches.py does not).
# A form whose sound is the same as an old one (final hamza now on ya: بيفاجئ, was بيفاجأ) goes to arp_alias.tsv instead.
# Usage: python3 tools/arp_new_batches.py <studymaps.org/languages/data> [write]
import json,glob,hashlib,sys,re,os
LD=sys.argv[1].rstrip('/');J=lambda f:json.load(open(f,encoding='utf-8'));T=[]
src=open('tools/arp_batches.py',encoding='utf-8').read();a=src.index('T = []');b=src.index('seen, L = set()');exec(src[a:b])
for st in J(LD+'/stories.json').values():T+=[m['arp'].replace('*','') for q in 'ebm' for m in st.get(q) or []]   # all versions of the stories
if os.path.exists(LD+'/arp/talk.json'):T+=[x[q]['arp'] for x in J(LD+'/arp/talk.json')['x'] for q in('a','af','b','bf','bt','btf') if q in x]   # Talk page
if os.path.exists(LD+'/arp/gr.json'):   # grammar units
    for u in J(LD+'/arp/gr.json')['units']:T+=[e['arp'] for r in u['rules'] for e in r['e']]+[c['arp'].replace('____',c['o'][0]) for c in u['choose']]+[o['arp'] for o in u['order']]+[b['arp'] for b in u.get('box') or []]+[z for v in u['say'] for z in(v['q'],v['a'])]
for b in glob.glob(LD+'/books/*.json'):   # the library (29 Dec 2026)
    if not b.endswith(('/i.json','/tom.json','/tom2.json')):T+=[m['arp'] for c in J(b)['ch'] for L in c['l'].values() for m in L if m['arp']]
if os.path.exists(LD+'/arp/desc.json'):T+=[x['t'] for x in J(LD+'/arp/desc.json').values()]   # descriptions of words (31 Dec 2026)
for f in sorted(glob.glob(LD+'/verbs/arp/vx/*.json')):
    for s in J(f).values():T+=[x[0].replace('*','') for x in s]
for f in 'I II III IV V VI VII VIII IX X'.split():
    for t in J(f'{LD}/verbs/arp/{f}.json'):
        for v in t['v']:
            for k in('p','b','y','i','a'):T+=[re.sub('[{}]','',x.split('/')[0]) for x in (v.get(k) or '').split() if x!='-']
key=lambda t:hashlib.sha1(t.encode('utf-8')).hexdigest()[:12]
O='tts_text/languages/arp/';old=open(O+'manifest_ARP.tsv',encoding='utf-8').read()
done=set(J(LD+'/arp/aud.json'))|{l.split('\t')[2] for l in old.splitlines()};al=open('tools/arp_alias.tsv',encoding='utf-8').read();done|={key(l.split('\t')[0]) for l in al.splitlines() if '\t' in l}
if os.path.exists('tts_text/languages/people/people.tsv'):done|={c for l in open('tts_text/languages/people/people.tsv',encoding='utf-8') for c in l.rstrip('\n').split('\t') if re.fullmatch('[0-9a-f]{12}',c)}|{key(' '.join(c.split())) for l in open('tts_text/languages/people/people.tsv',encoding='utf-8') for c in l.rstrip('\n').split('\t')}   # said by the people themselves
R=[];A=[]
for t in T:
    t=' '.join(t.split());k=key(t)
    if k in done or not re.search('[\u0621-\u064a]',t):continue
    done.add(k);o=t.replace('ئ','أ') if 'ئ' in t else re.sub('(?<=سْتَأْ)ذ','ظ',t)   # istaʾẓan, now written with dhal
    if o!=t and ' ' not in t and key(o) in done:A.append(f'{t}\t{o}\n')
    else:R.append((k,t))
n=max(int(m) for m in re.findall(r'^ARP_B(\d+)\t',old,re.M));man=[];print(len(R),'to record, batches',n+1,'to',n+(len(R)+99)//100,'; aliases',len(A));print([t for _,t in R][-40:])
if 'write' in sys.argv:
    for b in range(0,len(R),100):
        nm=f'ARP_B{n+b//100+1:03d}';open(O+nm+'.txt','w',encoding='utf-8').write('\n'.join(t for _,t in R[b:b+100])+'\n');man+=[f'{nm}\t{i+1}\t{k}\t{t}\n' for i,(k,t) in enumerate(R[b:b+100])]
    open(O+'manifest_ARP.tsv','w',encoding='utf-8').write(old+''.join(man));open('tools/arp_alias.tsv','a',encoding='utf-8').write(''.join(A))
