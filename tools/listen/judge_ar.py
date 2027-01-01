# Palestinian Arabic: compares the sounds heard with the transliteration (2 Jan 2027). judge(tr, h) -> words, per word the pairs (expected, heard)
import re,collections,unicodedata
L={'ʾ':'?','ʿ':'','ḥ':'H','ḫ':'x','ġ':'G','ṭ':'t','ḍ':'d','ṣ':'s','ẓ':'z','š':'S','j':'j','ž':'j','ṯ':'T','ḏ':'D','ḷ':'l','ᴳ':'g','ᴶ':'j','c':'S'}
VW={'a':'a','ā':'a','ɑ':'a','ᾱ':'a','ᵃ':'a','ä':'a','i':'i','ī':'i','e':'e','ē':'e','u':'u','ū':'u','o':'o','ō':'o'}
def g2p(w):
    o=[]
    for c in unicodedata.normalize('NFC',w.lower()):
        if c in 'ᵉᵒᵘ':o.append('~')          # helping vowel: may be heard or not
        elif c in VW:o.append(VW[c])
        elif c in L:o+=[L[c]] if L[c] else []
        elif c in 'bdfghklmnqrstvwyzpT':o.append('j_' if c=='y' else c)
    r=[]
    for c in o:
        if r and r[-1]==c and c not in 'aeiou':continue
        r.append(c)
    return r
NM={}
for c,x in {'a':'a ɑ æ ʌ aː ɑː ɐ a.','e':'e ɛ ə eː ɛː ɜ ᵻ','i':'i ɪ iː y ɨ','o':'o ɔ oː ɔː ɒ','u':'u ʊ uː','r':'ɾ r ɹ ʁ','G':'ɣ','x':'x χ ç','H':'ħ','q':'q','S':'ʃ ɕ s̪','j':'ʒ ɟ','g':'ɡ g ɡʲ','v':'v β ʋ','w':'w','j_':'j','h':'h ɦ','T':'θ','D':'ð','?':'ʔ ʕ'}.items():
    for y in x.split():NM[y]=c
DP={'aɪ':'a j_','eɪ':'e j_','oʊ':'o','əʊ':'o','aʊ':'a w','ɔɪ':'o j_','ts':'t s','tʃ':'t S','dʒ':'j','aɪɚ':'a j_ r'}
def norm(h):
    o=[]
    for t in h:
        y=t[0];z=DP.get(y) or NM.get(y) or NM.get(y.rstrip('ːʲˤʰ')) or NM.get(y[0]) or y[0]
        for q in z.split():
            if q!='?':o.append((q,t))
    return o
V=set('aeiou');S={}
for p,c in {'ei':.15,'ou':.15,'ae':.35,'ao':.6,'ai':.9,'td':.3,'bp':.3,'bv':.5,'kg':.4,'kq':.3,'gq':.3,'fv':.3,'sz':.3,'mn':.3,'Hx':.2,'Hh':.2,'xh':.3,'Gr':.2,'Gx':.3,'Gg':.4,'jS':.3,'Dz':.4,'Dd':.4,'Tt':.4,'Ts':.4,'sS':.5,'vw':.3,'rl':.5,'kx':.5,'jg':.5,'jd':.5,'iu':.9}.items():S[frozenset(p)]=c
S[frozenset(('i','j_'))]=.3;S[frozenset(('e','j_'))]=.5;S[frozenset(('u','w'))]=.3;S[frozenset(('o','w'))]=.3;S[frozenset(('j','j_'))]=.8
def sub(a,b):
    if a==b:return 0
    if a=='~':return .1 if b in V else 9
    if a=='?':return .5 if b in 'gkq' else 9
    f=frozenset((a,b))
    if f in S:return S[f]
    return 9 if (a in V)!=(b in V) else 1.0
dele=lambda a:0 if a in '~?' else .25 if a in('h','H','w','j_') else .6 if a in V else .7
ins=lambda b:.5 if b in('e','j_','w','h','H') else .7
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
    return R[::-1],D[n][m]/max(1,n)
def judge(t,h):
    W=[w for w in re.split(r'[\s/]+',re.sub(r'[.,!?;:"“”«»()\[\]*]','',t).replace('-','')) if w];E=[(p,i) for i,w in enumerate(W) for p in g2p(w)];H=norm(h);R,c=align(E,H);Z=collections.defaultdict(list);cur=0
    for e,j in R:
        if e is not None:cur=E[e][1]
        Z[cur].append((E[e][0] if e is not None else None,H[j] if j is not None else None))
    return W,Z,c
LO=[set(x) for x in('td','bp','bv','kq','fv','sz','mn','Hx','Hh','xh','Gr','Gx','Gg','Gq','jS','Dz','Dd','Tt','Ts','TD','rl','nl','dr','vw','TS','Hr','xk','hr','wm')]+[{'j','j_'},{'w','r'},{'n','j_'},{'l','j_'}]
LONG=set('āīūēōᾱ')
def flags(t,Hs):
    """wrong sounds that every program of Hs hears at the same place: (word, expected>heard); '-' = a long vowel or an inner consonant that nobody hears"""
    R=[]
    for h in Hs:
        W,Z,c=judge(t,h);s={}
        for i,a in Z.items():
            n=-1;lw=[VW[q] for q in W[i].lower() if q in VW] ;lg=[q in LONG for q in W[i].lower() if q in VW];v=-1;E=[e for e,_ in a if e]
            for m,(e,x) in enumerate(a):
                if not e:continue
                n+=1;y=x[0] if x else None
                if e in V:v+=1
                if e=='?':
                    if y and y in 'gkq':s[W[i],n]='ʾ>'+('g' if y!='q' else 'q')
                elif e in V:
                    k={'a':'ae','e':'ie','i':'ie','o':'ou','u':'ou'}
                    if y is None:
                        if v<len(lg) and lg[v]:s[W[i],n]=e+'>-'
                    elif y in('j_','w') and v<len(lg) and lg[v] and any(not q[0] and q[1] and q[1][0] in V for q in a[max(0,m-1):m+2]):s[W[i],n]=e+'>'+y[0]+'a'
                    elif y in V and y not in k[e] and not(e=='a' and y=='o') and sum(x[1]['aeiou'.index(q)+2] for q in k[e])<=.15:s[W[i],n]=e+'>'+('u' if y in 'ou' else 'i' if y in 'ei' else 'a')
                elif e!='~' and y is None:
                    if 0<n<len(E)-1 and e not in('h','H','w','j_','l','r','n'):s[W[i],n]=e+'>-'
                elif e!='~' and y not in V and e!=y and not any({e,y}<=q for q in LO):s[W[i],n]=e+'>'+y
        R.append(s)
    return sorted((k[0],'/'.join(dict.fromkeys(r[k] for r in R))) for k in set(R[0]).intersection(*R[1:]))
