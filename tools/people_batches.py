# 27 Dec 2026: each person of the stories speaks with his or her own voice (tools/nr_cast.js: CAST), the same in Hebrew and Palestinian Arabic.
# Usage: python3 tools/people_batches.py <studymaps.org/languages/data> 1-4#2=Miriam 1-4#3=Noam ...   writes tts_text/languages/people/<Name>_a1.txt (Arabic), <Name>_h1.txt (Hebrew) and people.tsv (file, line, language, key, text).
# The voice reads a text of its own: hard g (gol, gulle) written with gaf; for the names in QAF hamza in place of qaf, for those in JIM also zhe in place of jim (they said g). The learner sees the ordinary text; the key is made from the ordinary text.
import json,hashlib,sys,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from he_say import say
S=json.load(open(sys.argv[1].rstrip('/')+('' if sys.argv[1].endswith('.json') else '/stories.json'),encoding='utf-8'));O='tts_text/languages/people/';os.makedirs(O,exist_ok=True)
key=lambda t:hashlib.sha1(' '.join(t.replace('*','').split()).encode()).hexdigest()[:12]
QAF={'Nadia','Yusuf','Daniel'};JIM={'Yusuf','Daniel'}
def voice(t,p):
    t=re.sub('غ(?=ول|ُلِ?ّ|ُلّ|ْلال)','گ',t)
    if p in JIM:t=t.replace('ج','ژ')
    if p in QAF:
        V='[\u064b-\u0652]*'
        t=re.sub('(?<=ا)ق(?=[ِ])','ئ',t);t=re.sub('(?<=[اوي])ق','ء',t)                                   # waʾef, sāʾat, bitsūʾ, ṭarīʾ
        t=re.sub('(?<=[\u0621-\u0652])ق(?=ِ)','ئ',t);t=re.sub('(?<=[\u0621-\u0652])ق(?=ُ|و)','ؤ',t);t=t.replace('قِ','إِ').replace('ق','أ').replace('أا','آ').replace('أَا','آ')
    return t
old=[l for l in open(O+'people.tsv',encoding='utf-8')] if os.path.exists(O+'people.tsv') else []
new=[]
for a in sys.argv[2:]:
    k,p=a.split('=');L=[m for q in 'ebm' for m in S[k][q]]
    for c,l in(('a','arp'),('h','he')):
        T=[m[l].replace('*','') for m in L];f=f'{p}_{c}1'
        open(O+f+'.txt','w',encoding='utf-8').write('\n'.join(voice(t,p) if l=='arp' else say(t) for t in T)+'\n');old=[x for x in old if not x.startswith(f+'\t')];new+=[f'{f}\t{i+1}\t{l}\t{key(t)}\t{t}\n' for i,t in enumerate(T)]
    print(p,len(L))
open(O+'people.tsv','w',encoding='utf-8').write(''.join(old+new))
