# 30 Dec 2026: the story of Tom (books tom, tom2) in his own voice (nr_cast.js: Tom = Sadaltager), Hebrew and Palestinian Arabic.
# Many of his lines are the same words as Clara's, so his key = SHA-1 of the text + U+2063 (invisible sign; books.js adds it for ids that begin with tom).
# Usage: python3 tools/tom_batches.py <studymaps.org/languages/data>   writes tts_text/languages/people/Tom_h1.txt, Tom_a1.txt ... (100 lines each), appended to people.tsv; process_people.py as before.
import json,sys,re,os,hashlib,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from he_say import say
src=open('tools/people_batches.py',encoding='utf-8').read();a=src.index('QAF={');b=src.index('old=[');exec(src[a:b]);QAF.add('Tom')
O='tts_text/languages/people/';LD=sys.argv[1].rstrip('/');X='\u2063';key=lambda t:hashlib.sha1((' '.join(t.replace('*','').split())+X).encode()).hexdigest()[:12]
old=open(O+'people.tsv',encoding='utf-8').read();have={l.split('\t')[3] for l in old.splitlines()};new=[]
for c,l in(('h','he'),('a','arp')):
    T=[]
    for f in sorted(glob.glob(LD+'/books/tom*.json')+glob.glob(LD+'/books/diary.json')):
        for ch in json.load(open(f,encoding='utf-8'))['ch']:
            for L in ch['l'].values():
                for m in L:
                    t=' '.join(m[l].replace('*','').split())
                    if t and key(t) not in have:have.add(key(t));T.append(t)
    n=max([0]+[int(x) for x in re.findall('^Tom_'+c+r'(\d+)\t',old,re.M)])
    for i in range(0,len(T),100):
        n+=1;f=f'Tom_{c}{n}';B=T[i:i+100];open(O+f+'.txt','w',encoding='utf-8').write('\n'.join(voice(t,'Tom') if l=='arp' else say(t) for t in B)+'\n')
        new+=[f'{f}\t{j+1}\t{l}\t{key(t)}\t{t}\n' for j,t in enumerate(B)];print(f,len(B))
open(O+'people.tsv','w',encoding='utf-8').write(old+''.join(new))
