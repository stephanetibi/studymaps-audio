# Written Arabic of the bridge: are the case endings heard? (2 Jan 2027, asked by Stéphane: Modern Standard Arabic is spoken without them.)
# extra(text without the last vowels, [[sound, ...], ...]) -> words after which a vowel or -n is heard that the text does not show
import re
C=dict(zip('ءأإؤئبتثجحخدذرزسشصضطظعغفقكلمنهوي','ʔʔʔʔʔbtθʒħxdðrzsʃsdtðʕɣfqklmnhwj'));V={'\u064e':'a','\u064f':'u','\u0650':'i','\u064b':'an','\u064c':'un','\u064d':'in'}
def ipa(w):
    w=re.sub('[^\u0621-\u0652\u0670\u0671]','',w);w=re.sub('^ٱ','ا',w);o='';i=0
    while i<len(w):
        c=w[i]
        if c in C:
            n=w[i+1:i+2];nx=w[i+2:i+3]
            if c=='و' and i and w[i-1]=='\u064f' and (not n or n not in V and n not in '\u0651'):o+=''
            elif c=='ي' and i and w[i-1]=='\u0650' and (not n or n not in V and n not in '\u0651'):o+=''
            elif c=='ل' and i<3 and w[:i].endswith('ا') and w[i+1:i+2] and w[i+1] in 'تثدذرزسشصضطظن':pass
            else:o+=C[c]
        elif c=='آ':o+='ʔa'
        elif c=='ا' and i==0:o+='ʔa'
        elif c=='ى' and not o.endswith(('a','an')):o+='a'
        elif c=='ة':o+='T'
        elif c in V:o+=V[c]
        i+=1
    return o
SAME=[set('aɑæɐɛeəʌ'),set('iɪeyɨ'),set('uʊoɔɯ'),set('tT'),set('hħ'),set('kqgɡ'),set('ʒdɟ'),set('θtsfv'),set('ðdvz'),set('rɹɾ'),set('xχh'),set('ɣɹrq'),set('ʔ'),set('bpm'),set('ʕʔa'),set('nm'),set('dt')]
VOW=set('aɑæɐɛeəʌiɪyɨuʊoɔɯ')
def sub(a,b):return 0 if a==b else .25 if any(a in s and b in s for s in SAME) else 1.2 if (a in VOW)!=(b in VOW) else .8
def extra(t,H):
    W=[x for x in t.split() if re.search('[\u0621-\u064a]',x)];R=[]
    E=[];end={}
    for n,w in enumerate(W):
        p=ipa(w)
        if p.endswith('T'):p=p[:-1]+('t' if n+1<len(W) and re.match('(غُرْفَة|كَعْكَة)',re.sub('^وَ','',w)) else '')
        E+=list(p);end[len(E)]=n
    for h in H:
        S=[c for x in h for c in re.sub('[\u02d0\u032a\u02e4\u02b7\u02b0 ]','',x)];a,b=len(E),len(S);INF=9e9
        D=[[0]*(b+1) for _ in range(a+1)];P={}
        for i in range(a+1):
            for j in range(b+1):
                if not i and not j:continue
                o=[]
                if i and j:o.append((D[i-1][j-1]+sub(E[i-1],S[j-1]),0))
                if i:o.append((D[i-1][j]+(.35 if E[i-1] in VOW or E[i-1]=='ʔ' else .8),1))
                if j:o.append((D[i][j-1]+(.45 if i in end else .8),2))
                D[i][j],P[i,j]=min(o)
        i,j=a,b;X={}
        while i or j:
            k=P[i,j]
            if k==2:
                if i in end and (S[j-1] in VOW or S[j-1]=='n' or S[j-1]=='t'):X.setdefault(end[i],[]).insert(0,S[j-1])
                j-=1
            elif k==0:i-=1;j-=1
            else:i-=1
        R.append({W[n]:''.join(x) for n,x in X.items() if any(c in VOW for c in x)})
    return R
