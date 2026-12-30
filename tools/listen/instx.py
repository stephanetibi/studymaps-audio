import sys,json,collections,shutil,os;sys.path[:0]=['/home/claude/ipa','/home/claude/studymaps-audio/tools'];from score import *;from he_say import say
nm=sys.argv[1];G=collections.defaultdict(list);R='';left=[]
A='/home/claude/studymaps-audio/audio/languages/he/'
for l in open(f'/root/{nm}_s.jsonl'):
    x=json.loads(l);x['m']=max(c[0] for c in x['c']);G[x['k']].append(x)
for k,v in G.items():
    v=[x for x in v if not x['long']]
    if not v:left.append(k);continue
    v.sort(key=lambda x:(bool(x['v']) and x['m']<=1.6,x['m']));b=v[0]
    if b['m']>1.6:
        t=N(b['t']);H=hear(A+k[:2]+'/'+k+'.mp3');o=max(cost(t,w,H)[0] for w in b['w'])
        if o-b['m']<.6:left.append(k);continue
    d=A+k[:2]+'/'+k+'.mp3';os.makedirs(os.path.dirname(d),exist_ok=True);shutil.copy(f"/home/claude/try/b/{k}_{b['q']}.mp3",d)
    R+=f"{k}\t{'T' if b['f'].startswith('Tom') else b['f'][2]}\t{say(b['u'])}\t{b['t']}\n"
open('/home/claude/studymaps-audio/tools/he_fixed.tsv','a',encoding='utf-8').write(R);open('/root/left.txt','a').write('\n'.join(left)+'\n');print('installed',R.count('\n'),'left as they were',len(left))
