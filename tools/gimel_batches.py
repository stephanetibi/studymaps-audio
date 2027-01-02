# The Gimel projects (studymaps.org/languages data/x/g_<id>.json) as batches HE_E/HE_S of at most 100 lines: python3 tools/gimel_batches.py <data dir> <first number> <id> [id...]
import json,sys,hashlib,re,os,subprocess
sys.path.insert(0,'tools');from he_say import say
D=sys.argv[1].rstrip('/')+'/x/g_';N=int(sys.argv[2]);key=lambda t:hashlib.sha1(' '.join(t.split()).encode()).hexdigest()[:12]
HK={os.path.basename(x)[:-4] for x in subprocess.run(['git','ls-files','audio/languages/he'],capture_output=True,text=True).stdout.split('\n')}
M='tts_text/languages/he/manifest_HE.tsv';HK|={l.split('\t')[2] for l in open(M) if l.count('\t')>2 and int(re.sub(r'\D','',l.split('\t')[0]) or 0)>=1099}   # waiting for their recording
R={'E':[],'S':[]};seen=set();n=0
def he(m,v=None):
    global n
    t=m['he'];k=key(t)
    if k in HK or k in seen:return
    seen.add(k);e=m.get('en','')
    if 'a man says it' in e:v='E'
    elif 'a woman says it' in e:v='S'
    if v not in('E','S'):n+=1;v='ES'[n%2]
    R[v].append((k,say(t)))
for i in sys.argv[3:]:
    g=json.load(open(D+i+'.json'))
    for k in('title','story','heard','life','talk','true','root','word','cult','say'):
        for m in g['hd'].get(k,[])+g[k]:he(m,m.get('v'))
    for c in g['cards']:
        for m in [m for r in c['r'] for m in r['l']]+c['say']:he(m)
    for m in g['own']:he(m)
out={}
for v,l in R.items():
    for j in range(0,len(l),100):
        nm=f'HE_{v}{N+j//100}';out.setdefault('he'+v,[]).append(str(N+j//100))
        open(f'tts_text/languages/he/{nm}.txt','w').write('\n'.join(t for _,t in l[j:j+100])+'\n')
        for x,(k,t) in enumerate(l[j:j+100],1):open(M,'a').write(f'{nm}\t{x}\t{k}\t{t}\n')
print({k:len(v) for k,v in R.items()},json.dumps([[k,v] for k,v in out.items()]))
