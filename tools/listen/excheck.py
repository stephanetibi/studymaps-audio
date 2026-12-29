import sys;sys.path.insert(0,'/home/claude/ipa');from score import *
K=json.load(open('/root/cand.json'));T=json.load(open('/home/claude/ipa/texts.json'));F=open('/root/ex_checked.jsonl','a')
for k in K:
    t=N(T[k][0]);H=hear(f'/home/claude/heaud/{k[:2]}/{k}.mp3');v=[x for x in vflag(t,H) if cost(t,x[0],H)[0]>1.6]
    F.write(json.dumps({'k':k,'t':T[k][0],'v':v},ensure_ascii=False)+'\n');F.flush()
