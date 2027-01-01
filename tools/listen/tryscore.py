# tryscore.py <part> <parts> <out.jsonl>: marks every attempt of mkvar.py and the clip now on the site (q = "old"); files in try/ (branch "try"), list try/list.json = [[key, text, [words], q, file], ...]
import sys,json,os
sys.argv,ARG=[sys.argv[0],'0','1'],sys.argv[1:]
sys.path[:0]=['/home/claude/ipa','/home/claude/studymaps-audio/tools/listen'];import torch;from cons import *
torch.set_num_threads(1);P,NP=int(ARG[0]),int(ARG[1]);F=open(ARG[2],'w')
for n,(k,t,w,q,f) in enumerate(json.load(open('try/list.json'))):
    if n%NP!=P:continue
    p=f'audio/languages/he/{k[:2]}/{k}.mp3' if q=='old' else 'try/'+f
    try:
        t=N(t).replace('\u05bd','');H=hear(p);c=[z for z in cflag(t,H) if z[1][1]!='-'];r=[len(c)+len(vflag(t,H)),max(cost(t,N(z).replace('\u05bd',''),H)[0] for z in w),round(cost(t,None,H)[0],2),round(os.path.getsize(p)/6000,2)]
    except Exception as e:r=[99,99,99,str(e)[:60]]
    F.write(json.dumps([k,q,f,r])+'\n');F.flush()
