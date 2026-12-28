import sys,json,re,shutil,os,glob,collections,unicodedata
sys.path.insert(0,'/home/claude/ipa');from both import agree,S2;from list import *
from judge import g2p,norm
HW='[\u05d0-\u05ea][\u0591-\u05c7\u05d0-\u05ea\'׳״"]*'
H1={json.loads(l)['k']:json.loads(l)['h'] for f in glob.glob('/home/claude/ipa/heard_*.jsonl') for l in open(f)}
LAT={'x':'kh','S':'sh','j':'y','ts':'ts','r':'r','g':'g'}
def spell(P):return re.sub('ɯ|ʌ|ɾ','',''.join(LAT.get(p,p) for p in P)).replace('ɑ','a').replace('ø','e').replace('ɨ','i').replace('ʊ','u')
bare=lambda w:re.sub('[\u0591-\u05c7]','',w)
G=collections.OrderedDict()
for w,k,hit,h1,h2,i in agree():
    # normal contractions and variants are no mistakes
    if re.match('שלשתם|כששלשתם',bare(w)):continue
    P=[p for p in g2p(w) if p!='h'];hit2=[]
    for x in hit:
        ok=False
        for n,p in enumerate(P):
            if p==x[0]:
                prev=P[n-1] if n else ''
                if x in('ae','ei','ea') and (prev in('?','e')):continue   # ve-a- said ve-
                ok=True
        if re.match('ו.?ה',bare(w)) and x=='ae' and P[:3]==['v','?','a']:ok=sum(p=='a' for p in P)>1 and False
        if re.match('[ושב]*הח',bare(w)) and x=='ea' and 'הֶ' in w:ok=False   # hekhatul said hakhatul
        if ok:hit2.append(x)
    if not hit2:continue
    t=T[k][0];W,S=judge(t,H1[k]);a=[z for z in S[i] if z[1]];
    if not a:continue
    tm=[z[1][1][1] for z in a];allt=[x[1] for x in H1[k]];nx=[x for x in allt if x>max(tm)+.001]
    exp=[];hr=[]
    for e,x in S[i]:
        if e and e!='?':exp.append(e)
        elif e=='?' and x and x[0]=='e':exp.append('e')
        if x:hr.append(x[0])
    g=G.setdefault((re.sub('[\u0591-\u05af]','',w),hit2[0]),{'w':w,'p':hit2[0],'e':collections.Counter(),'h':collections.Counter(),'x':[]})
    g['e'][spell(exp)]+=1;g['h'][spell(hr)]+=1;g['x'].append({'k':k,'a':round(min(tm),2),'b':round(min(nx[0] if nx else max(tm)+.35,max(tm)+.35),2),'t':t,'i':i,'s':T[k][1]})
big={'ao','oa','ea','uo','ai','ia','au','ua'}
L=sorted(G.values(),key=lambda g:(g['p'] not in big,-len(g['x'])))
print(len(L),sum(len(g['x']) for g in L),sum(g['p'] in big for g in L))
O='/home/claude/hear/';shutil.rmtree(O+'a');os.makedirs(O+'a');out=[];used=set()
for n,g in enumerate(L):
    X=[]
    for x in g['x'][:3 if g['p'] in big else 1]:
        toks=x['t'].replace('־','־ ').split();c=-1;ti=0
        for j,z in enumerate(toks):
            m=len(re.findall(HW,z))
            if c<x['i']<=c+m:ti=j
            c+=m
        X.append({'k':x['k'],'a':x['a'],'b':x['b'],'t':toks,'i':ti,'s':x['s']});used.add(x['k'])
    out.append({'id':f"{g['p']}_{g['x'][0]['k']}",'w':g['w'],'e':g['e'].most_common(1)[0][0],'h':g['h'].most_common(1)[0][0],'n':len(g['x']),'big':g['p'] in big,'x':X,'all':[x['k'] for x in g['x']]})
for k in used:shutil.copy(f'/home/claude/studymaps-audio/audio/languages/he/{k[:2]}/{k}.mp3',O+'a/'+k+'.mp3')
json.dump(out,open(O+'items.json','w',encoding='utf-8'),ensure_ascii=False)
print(len(used),sum(os.path.getsize(f) for f in glob.glob(O+'a/*'))//1024,'KB')
for o in out[:200]:print(o['w'],o['e'],'→',o['h'],o['n'],end=' ; ')
