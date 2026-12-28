import sys,json;sys.path.insert(0,'/home/claude/ipa');from list import R,judge,T,I,V,seen
S2={json.loads(l)['k']:json.loads(l)['h'] for l in open('/home/claude/ipa/second.jsonl')}
def agree():
    out=[]
    for w,v in R.items():
        for k,b,h1 in v:
            if k not in S2:continue
            W,S=judge(T[k][0],S2[k])
            for i,a in S.items():
                if W[i]!=w:continue
                sub=[e+x[0] for e,x in a if e and e in V and x and x[0] in V and x[0]!=e and x[1][I[x[0]]]>=.5 and x[1][I[e]]<=.2] if True else []
                hit=[x for x,_ in b if x in sub]
                if hit:out.append((w,k,hit,h1,' '.join(x[1][0] for e,x in a if x),i))
    return out
if __name__=='__main__':
    A=agree();print(len(S2),len(A))
    for w,k,hit,h1,h2,i in A:print(w,hit,'|',h1,'|',h2,'|',T[k][1])
