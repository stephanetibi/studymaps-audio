# drops from tools/he_redo.tsv the clips that have a right recording by now
import os,subprocess
F=set(subprocess.run(['git','ls-files','audio/languages/he'],capture_output=True,text=True).stdout.split());S={}
for l in open('tools/he_redo.tsv',encoding='utf-8'):
    k=l.split('\t')[2];f=f'audio/languages/he/{k[:2]}/{k}.mp3'
    if f not in F and not os.path.exists(f):S[k]=l
open('tools/he_redo.tsv','w',encoding='utf-8').write(''.join(S.values()));print('still odd:',len(S))
