import sys,json,glob,collections
sys.path.insert(0,'/home/claude/ipa');from judge import *
I={c:i+2 for i,c in enumerate('aeiou')};R=collections.defaultdict(list);seen=collections.Counter()
for f in glob.glob('/home/claude/ipa/heard_*.jsonl'):
    for l in open(f):
        d=json.loads(l);t=T[d['k']][0];W,S=judge(t,d['h'])
        for i,a in S.items():
            seen[W[i]]+=1;b=[]
            for e,x in a:
                if e and e in V and x and x[0] in V and x[0]!=e:
                    t0=x[1]
                    if len(t0[0])>1 and t0[0] in('aɪ','eɪ','oʊ','aʊ','əʊ','ɔɪ'):continue
                    if t0[I[x[0]]]>=.75 and t0[I[e]]<=.08:b.append((e+x[0],round(t0[I[x[0]]],2)))
            if b:R[W[i]].append((d['k'],b,' '.join(x[1][0] for e,x in a if x)))
if __name__=='__main__':
    print(sum(map(len,R.values())),len(R))
    for w,v in sorted(R.items(),key=lambda z:-len(z[1])):print(w,f'{len(v)}/{seen[w]}',v[0][1],v[0][2])
