# 24 Dec 2026: after process_arp.py: copies for new spellings with the same sound (arp_alias.tsv), list of clips of an odd length (removed, tools/arp_redo.tsv).
import os,shutil,hashlib,re
K=lambda t:hashlib.sha1(' '.join(t.split()).encode()).hexdigest()[:12]
n=m=0
for l in open('tools/arp_alias.tsv',encoding='utf-8'):
    if '\t' not in l:continue
    a,b=l.rstrip('\n').split('\t')[:2];ka,kb=K(a),K(b);s=f'audio/languages/arpv/{kb[0]}/{kb}.mp3';d=f'audio/languages/arpv/{ka[0]}/{ka}.mp3'
    if os.path.exists(s) and not os.path.exists(d):os.makedirs(os.path.dirname(d),exist_ok=True);shutil.copy(s,d);n+=1
    elif not os.path.exists(s):m+=1
R=[]
for l in open('tts_text/languages/arp/manifest_ARP.tsv',encoding='utf-8'):
    b,i,k,t=l.rstrip('\n').split('\t');f=f'audio/languages/arpv/{k[0]}/{k}.mp3'
    if os.path.exists(f):
        s=os.path.getsize(f)*8/48000;c=len(re.sub('[\u064b-\u0652]','',t))
        if s<.35 or s>1.3+.16*c:R.append((s,k,t,f))
open('tools/arp_redo.tsv','w',encoding='utf-8').write(''.join(f'{k}\t{s:.2f}\t{t}\n' for s,k,t,f in sorted(R)))
for s,k,t,f in R:os.remove(f);print(round(s,2),t)
print('alias copies',n,'source missing',m,'odd',len(R))
