# Record again the texts whose recording may have a wrong vowel (he_say.py): new batches HE_E1001.., same keys. Stories first. Run once: python3 tools/he_respell.py <languages/data>
import sys,os,json,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from he_say import say
O='tts_text/languages/he/';M=O+'manifest_HE.tsv';R=[l.split('\t') for l in open(M,encoding='utf-8').read().splitlines()]
S=json.load(open(sys.argv[1]+'/stories.json'));st={' '.join(m['he'].replace('*','').split()) for s in S.values() for m in (s.get('m') or [])+(s.get('e') or [])}
D={'E':{},'S':{}}
for b,i,k,t in R:
    if say(t)!=t:
        for v in 'ES':D[v].pop(k,None)
        D[b[3]][k]=t
man=''
for v in 'ES':
    N=sorted(D[v].items(),key=lambda x:x[1] not in st);print(v,len(N),'stories',sum(t in st for _,t in N))
    for a in range(0,len(N),100):
        nm=f'HE_{v}{1001+a//100}';open(O+nm+'.txt','w',encoding='utf-8').write('\n'.join(say(t.replace('،',',')) for _,t in N[a:a+100])+'\n');man+=''.join(f'{nm}\t{n+1}\t{k}\t{t}\n' for n,(k,t) in enumerate(N[a:a+100]))
open(M,'a',encoding='utf-8').write(man)
