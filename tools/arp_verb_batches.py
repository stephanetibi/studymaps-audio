# 24 Dec 2026: Verbs tab of studymaps.org/languages (Palestinian Arabic): sentences first, then every form of the key verbs, in batches of 100 lines.
# Usage: python3 tools/arp_verb_batches.py <studymaps.org/languages/data> [all]   ("all" = every verb, not only the key verbs)
import json,glob,hashlib,sys,re
LD=sys.argv[1];ALL='all' in sys.argv[2:];V=LD+'/verbs/arp/'
D={};T=[]
for f in 'I II III IV V VI VII VIII IX X'.split():
    for t in json.load(open(V+f+'.json',encoding='utf-8')):D[t['k']]=t['v']
nS=0
for f in sorted(glob.glob(V+'vx/*.json')):
    for s in json.load(open(f,encoding='utf-8')).values():T+=[x[0].replace('*','') for x in s]
K=[x.split('/') for x in json.load(open(V+'k.json'))];L=[D[k][int(n)] for k,n in K]
if ALL:L+=[v for d in D.values() for v in d if v not in L]
S=[' '.join(t.split()) for t in T]
for v in L:
    for k in('p','b','y','i','a'):
        S+=[re.sub('[{}]','',x.split('/')[0]) for x in v[k].split() if x!='-']
key=lambda t:hashlib.sha1(t.encode('utf-8')).hexdigest()[:12]
done=set(json.load(open(LD+'/arp/aud.json')));O='tts_text/languages/arp/';old=open(O+'manifest_ARP.tsv',encoding='utf-8').read()
done|={l.split('\t')[2] for l in old.splitlines()};R=[]
for t in S:
    k=key(t)
    if k not in done:done.add(k);R.append((k,t))
n=len(glob.glob(O+'ARP_B*.txt'));man=[]
for b in range(0,len(R),100):
    nm=f'ARP_B{n+b//100+1:03d}';open(O+nm+'.txt','w',encoding='utf-8').write('\n'.join(t for _,t in R[b:b+100])+'\n')
    man+=[f'{nm}\t{i+1}\t{k}\t{t}\n' for i,(k,t) in enumerate(R[b:b+100])]
open(O+'manifest_ARP.tsv','w',encoding='utf-8').write(old+''.join(man))
print(len(R),'lines, batches',n+1,'to',n+(len(R)+99)//100,'characters',sum(len(t) for _,t in R))
