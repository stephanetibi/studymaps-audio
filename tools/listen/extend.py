import sys,json,re,glob,base64
sys.path.insert(0,'/home/claude/ipa');from judge import judge,T
HW='[\u05d0-\u05ea][\u0591-\u05c7\u05d0-\u05ea\'׳״"]*';O='/home/claude/hear/'
D=json.load(open(O+'items.json'));M=json.load(open(O+'audio.json'));need={k for d in D for k in d['all']}
H={}
for f in glob.glob('/home/claude/ipa/heard_*.jsonl'):
    for l in open(f):
        d=json.loads(l)
        if d['k'] in need:H[d['k']]=d['h']
sw=lambda w:re.sub('[\u0591-\u05af]','',w);bad=0
for d in D:
    have={x['k'] for x in d['x']};e0,h0=d['id'][0],d['id'][1]
    for k in d['all']:
        if k in have:continue
        have.add(k);t=T[k][0];W,S=judge(t,H[k])
        c=[i for i in S if sw(W[i])==sw(d['w']) and any(x for _,x in S[i])]
        c.sort(key=lambda i:not any(e==e0 and x and x[0]==h0 for e,x in S[i]))
        if not c:bad+=1;continue
        i=c[0];tm=[x[1][1] for _,x in S[i] if x];nx=[x[1] for x in H[k] if x[1]>max(tm)+.001]
        toks=t.replace('־','־ ').split();n=-1;ti=0
        for j,z in enumerate(toks):
            m=len(re.findall(HW,z))
            if n<i<=n+m:ti=j
            n+=m
        d['x'].append({'k':k,'a':round(min(tm),2),'b':round(min(nx[0] if nx else 99,max(tm)+.35),2),'t':toks,'i':ti,'s':T[k][1]})
        M[k]=base64.b64encode(open(f'/home/claude/studymaps-audio/audio/languages/he/{k[:2]}/{k}.mp3','rb').read()).decode()
    d['n']=len(d['x'])
json.dump(D,open(O+'items.json','w',encoding='utf-8'),ensure_ascii=False);json.dump(M,open(O+'audio.json','w'))
print(len(D),sum(d['n'] for d in D),len(M),'missing',bad)
