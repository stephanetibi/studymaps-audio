# 29 Dec 2026: three-way correction. usage: three.py <name> <first number> <jobs.json>; jobs: [{k,t,v,w:[words],x:[extra spellings]}] -> TRY files + /root/<name>.json
import json,sys,os,re,unicodedata
sys.path.insert(0,'/home/claude/studymaps-audio/tools/listen');sys.path.insert(0,'/home/claude/studymaps-audio/tools')
import variants as X;from he_say import say
N=X.N;nm,n0,J=sys.argv[1],int(sys.argv[2]),json.load(open(sys.argv[3]));B={'E':[],'S':[]};out=[]
for j in J:
    j['w']=list(dict.fromkeys(j['w']));t=N(j['t']).replace('\u05bd','')
    if any(w not in t for w in j['w']):t=N(say(t))
    if any(w not in t for w in j['w']):print('skip',j['w'],t);continue
    W=[]
    if not j['w']:W.append(('o',t))
    else:
        for q in 'hpl':
            u=t
            for w in j['w']:
                assert w in u,(w,u);u=re.sub('(?<![\u05d0-\u05ea\u05b0-\u05c7])'+re.escape(w)+'(?![\u05d0-\u05ea\u05b0-\u05c7])',getattr(X,q)(w),u)
            W.append((q,u))
        for i,e in enumerate(j.get('x') or []):W.append((f'x{i}',t.replace(j['w'][0],e)))
    for q,u in W:
        if u==t and q!='o':continue
        B[j['v']].append(say(u.replace('،',',')));out.append({**{a:j[a] for a in('k','t','v','w')},'q':q,'u':u,'n':len(B[j['v']])})
O='/home/claude/studymaps-audio/tts_text/languages/he/';F={}
for v in B:
    for b in range(0,len(B[v]),100):
        f=f'HE_{v}TRY{n0+b//100}';open(O+f+'.txt','w').write('\n'.join(B[v][b:b+100])+'\n');print(f,len(B[v][b:b+100]))
for o in out:o['f']=f"HE{o['v']}TRY{n0+(o['n']-1)//100}";o['n']=(o['n']-1)%100+1
json.dump(out,open(f'/root/{nm}.json','w'),ensure_ascii=False)
