# Clips of an odd length (tools/he_redo.tsv) again, with a full stop added: python3 tools/he_redo_batches.py E 901 [other voice: S]
# takes the clips whose batch has voice E, writes HE_E901... (or HE_S901... with the other voice); the manifest maps them to the same keys.
import sys
v,n=sys.argv[1],int(sys.argv[2]);w=sys.argv[3] if len(sys.argv)>3 else v
R=[l.rstrip('\n').split('\t') for l in open('tools/he_redo.tsv',encoding='utf-8')];R=[r for r in R if r[0][2]==v];O='tts_text/languages/he/';m=[]
for b in range(0,len(R),100):
    nm=f'HE_{w}{n+b//100}';P=R[b:b+100];open(O+nm+'.txt','w',encoding='utf-8').write('\n'.join(r[4].replace('،',',').rstrip('.!?')+('?' if r[4].endswith('?') else '.') for r in P)+'\n')
    m+=[f'{nm}\t{i+1}\t{r[2]}\t{r[4]}\n' for i,r in enumerate(P)];print(nm,len(P))
open(O+'manifest_HE.tsv','a',encoding='utf-8').write(''.join(m))
