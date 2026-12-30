# 30 Dec 2026 (asked by Stephane): wrong consonants too. cons.py <out.jsonl> file.jsonl ... (lines with k, t; clips in audio/languages/he)
# A word is shown when both programs hear the same other consonant, or both miss it. Pairs that the programs confuse by themselves are left out.
import sys,json,os,collections;sys.path.insert(0,'/home/claude/ipa');from score import *
LOOSE=[set(x) for x in('td','bp','bv','rx','sz','gk','fv','mn','kx','sS','zS','rl','jl','nl','dr','lr','vw','tk','pf')]
def cflag(t,H):
    R=[]
    for h in H:
        W,S=J2(t,h);s=set()
        for i,a in S.items():
            for e,x in a:
                if e and e not in 'aeiou?hj':
                    if x is None:s.add((W[i],e+'-'))
                    elif x[0]!=e and x[0] not in 'aeiou' and not any({e,x[0]}<=z for z in LOOSE):s.add((W[i],e+x[0]))
        R.append(s)
    return sorted(R[0]&R[1])
if __name__=='__main__':
    O=open(sys.argv[1],'w');C=collections.Counter();n=0
    for f in sys.argv[2:]:
        for l in open(f):
            r=json.loads(l);p='audio/languages/he/'+r['k'][:2]+'/'+r['k']+'.mp3';v=cflag(N(r['t']).replace('\u05bd',''),hear(p));n+=1
            for w,x in v:C[x]+=1
            if v:O.write(json.dumps({**r,'v':v},ensure_ascii=False)+'\n');O.flush();print(os.path.basename(f)[4:5],v,'|',r['t'],flush=True)
    print('done',n,C.most_common())
