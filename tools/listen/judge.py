import json,re,sys,glob,unicodedata,collections
sys.path.insert(0,'/home/claude/studymaps-audio/tools')
from he_say import say
T=json.load(open('/home/claude/ipa/texts.json'))
P={'א':'','ב':'v','ג':'g','ד':'d','ה':'h','ו':'v','ז':'z','ח':'x','ט':'t','י':'j','כ':'x','ך':'x','ל':'l','מ':'m','ם':'m','נ':'n','ן':'n','ס':'s','ע':'','פ':'f','ף':'f','צ':'c','ץ':'c','ק':'k','ר':'r','ש':'S','ת':'t'}
VW={'\u05b7':'a','\u05b8':'a','\u05b2':'a','\u05b6':'e','\u05b5':'e','\u05b1':'e','\u05b4':'i','\u05b9':'o','\u05ba':'o','\u05c7':'o','\u05b3':'o','\u05bb':'u'}
def g2p(w):
    L=re.findall('([\u05d0-\u05ea])([\u05b0-\u05c7]*)(?:[\'׳])?',w);o=[];n=len(L)
    for i,(c,m) in enumerate(L):
        v=[VW[x] for x in m if x in VW];sh='\u05b0' in m;dg='\u05bc' in m
        last=i==n-1
        if c=='ו':
            if dg and not v and not sh and i>0 and not any(x in VW for x in L[i-1][1]) and '\u05b0' not in L[i-1][1]:o.append('u');continue
            if i==0 and dg:o.append('u');continue
            if v==['o'] and i>0 and not [x for x in L[i-1][1] if x in VW] and '\u05b0' not in L[i-1][1]:o.append('o');continue
            if not m and i>0 and [x for x in L[i-1][1] if x in VW] and VW[[x for x in L[i-1][1] if x in VW][-1]] in 'ou' :continue
        if c=='י' and not m and i>0:
            pv=[VW[x] for x in L[i-1][1] if x in VW]
            if pv and pv[-1] in 'ie':
                continue
            if pv and pv[-1]=='a' and i+2==n and L[i+1]==('ו',''):continue
        if c=='ה' and last and not dg and not v:continue
        if c=='א' and not v:continue
        p={'ב':'b','כ':'k','פ':'p','ך':'k'}.get(c,P[c]) if dg and c in 'בכפך' else P[c]
        if c=='ש' and '\u05c2' in m:p='s'
        if last and c in 'חעה' and v==['a'] and i>0 and o and o[-1] in 'eiou':o.append('a');o+=[p] if p else [];continue
        if p:o+=['t','s'] if p=='c' else [p]
        o+=v
        if sh:o.append('?')     # sheva: e or nothing
    return o
NM={}
for c,x in {'a':'a ɑ æ ʌ aː ɑː ɐ','e':'e ɛ ə eː ɛː ɜ ᵻ','i':'i ɪ iː y','o':'o ɔ oː ɔː ɒ','u':'u ʊ uː','r':'ɾ r ʁ ɹ ɡʲ ɣ','x':'x χ ħ ç q','S':'ʃ s̪ ʒ ɕ','g':'ɡ g','v':'v w β ʋ','ts':'ts','j':'j','h':'h ɦ ʔ'}.items():
    for y in x.split():NM[y]=c
def norm(h):
    o=[]
    for t in h:
        y=t[0]
        if y in('aɪ','aɪɚ'):o+=[('a',t),('j',t)]
        elif y=='eɪ':o+=[('e',t),('j',t)]
        elif y in('oʊ','əʊ'):o.append(('o',t))
        elif y=='aʊ':o+=[('a',t),('u',t)]
        elif y=='ɔɪ':o+=[('o',t),('j',t)]
        elif y=='ts':o+=[('t',t),('s',t)]
        elif y=='tʃ':o+=[('t',t),('S',t)]
        elif y=='dʒ':o+=[('d',t),('S',t)]
        else:
            z=NM.get(y) or NM.get(y.rstrip('ːʲ')) or y[0]
            if z in 'h':continue
            o.append((z,t))
    return o
V='aeiou';SIM={frozenset('ei'):.5,frozenset('ou'):.4,frozenset('ao'):.9,frozenset('ae'):.8,frozenset('bv'):.4,frozenset('bp'):.4,frozenset('td'):.3,frozenset('kg'):.4,frozenset('kx'):.4,frozenset('fv'):.4,frozenset('sS'):.5,frozenset('zs'):.3,frozenset('mn'):.3,frozenset('rx'):.4,frozenset('rl'):.5,frozenset('fp'):.5,frozenset('ji'):.4,frozenset('zS'):.5}
def sub(a,b):
    if a==b:return 0
    if a=='?':return .1 if b=='e' else .8 if b in V else 9
    if (a in V)!=(b in V) and frozenset((a,b)) not in SIM:return 9
    return SIM.get(frozenset((a,b)),1.0)
dele=lambda a:0 if a=='?' else .3 if a in 'hj' else .8 if a in V else .7
ins=lambda b:.5 if b in 'ej' else .8 if b in V else .7
def align(E,H):
    n,m=len(E),len(H);D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1):D[i][0]=D[i-1][0]+dele(E[i-1][0])
    for j in range(1,m+1):D[0][j]=D[0][j-1]+ins(H[j-1][0])
    for i in range(1,n+1):
        for j in range(1,m+1):D[i][j]=min(D[i-1][j-1]+sub(E[i-1][0],H[j-1][0]),D[i-1][j]+dele(E[i-1][0]),D[i][j-1]+ins(H[j-1][0]))
    i,j=n,m;R=[]
    while i or j:
        if i and j and abs(D[i][j]-D[i-1][j-1]-sub(E[i-1][0],H[j-1][0]))<1e-9:R.append((i-1,j-1));i-=1;j-=1
        elif i and abs(D[i][j]-D[i-1][j]-dele(E[i-1][0]))<1e-9:R.append((i-1,None));i-=1
        else:R.append((None,j-1));j-=1
    return R[::-1]
def judge(t,h):
    W=[w for w in re.findall('[\u05d0-\u05ea][\u0591-\u05c7\u05d0-\u05ea\'׳״"]*',unicodedata.normalize('NFC',say(t)).replace('\u05bd','').replace('־',' '))]
    E=[(p,i) for i,w in enumerate(W) for p in g2p(w) if p!='h'];H=norm(h);R=align(E,H);S=collections.defaultdict(list);cur=0
    for e,j in R:
        if e is not None:cur=E[e][1]
        S[cur].append((E[e][0] if e is not None else None,H[j] if j is not None else None))
    return W,S
if __name__=='__main__':
    C=collections.Counter();tot=collections.Counter();n=0
    for f in glob.glob('/home/claude/ipa/heard_*.jsonl'):
        for l in open(f):
            d=json.loads(l);W,S=judge(T[d['k']][0],d['h']);n+=1
            for i,a in S.items():
                for e,x in a:
                    if e and e in V:
                        tot[e]+=1
                        if x is None:C[e+'→-']+=1
                        elif x[0]!=e:C[e+'→'+x[0]]+=1
                    if e and e not in V and x and e!='?' and x[0]!=e:C[e+'→'+x[0]]+=1
    print(n,tot);print(C.most_common(45))
