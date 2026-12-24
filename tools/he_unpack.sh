#!/bin/bash
# he_unpack.sh p1.tar ...: parts converted on the Mac (process_he.py) into audio/languages/he; lists odd clips in tools/he_redo.tsv; prints progress
cd "$(dirname "$0")/.."
for t in "$@"; do tar xf $t && cat audio/redo_*.tsv >> tools/he_redo.tsv 2>/dev/null; rm -f audio/redo_*.tsv; done
sort -u tools/he_redo.tsv -o tools/he_redo.tsv
python3 - <<'P'
import os,subprocess,collections
F=set(subprocess.run(['git','ls-files','audio/languages/he'],capture_output=True,text=True).stdout.split())
R={l.split('\t')[2] for l in open('tools/he_redo.tsv',encoding='utf-8')}
c=collections.Counter();n=collections.Counter()
for l in open('tts_text/languages/he/manifest_HE.tsv',encoding='utf-8'):
    b,i,k,t=l.rstrip('\n').split('\t');n[b]+=1;f=f'audio/languages/he/{k[:2]}/{k}.mp3'
    if f in F or os.path.exists(f) or k in R:c[b]+=1
full=[b for b in n if c[b]==n[b]];part=[(b,c[b]) for b in n if 0<c[b]<n[b]]
print(len(full),'batches complete; last',full[-3:],'; partly',part[:10],'; odd clips',len(R))
P
