# as pick.py, but stops at the first way that is clearly right; pick2.py <name> <part> <parts> (resumable, parts run side by side)
import sys,json,os,glob,re,subprocess,collections;sys.path.insert(0,'/home/claude/ipa');import torch;from score import *;torch.set_num_threads(1)
nm,p,np_=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);O=f'/root/{nm}_s{p}.jsonl';dn=collections.defaultdict(set);ok=set()
if os.path.exists(O):
    for l in open(O):
        x=json.loads(l);dn[x['k']].add(x['q'])
        if x.get('good'):ok.add(x['k'])
F=open(O,'a');FLT='silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.1,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse,asetpts=N/SR/TB'
G=collections.OrderedDict()
for x in json.load(open(f'/root/{nm}.json')):G.setdefault(x['k'],[]).append(x)
for n,(k,v) in enumerate(G.items()):
    if n%np_!=p or k in ok:continue
    for x in v:
        if x['q'] in dn[k]:continue
        f=glob.glob(f"/tmp/tz/{x['f']}/{x['f']}_{x['n']}_*.mp3")
        if not f:print('missing',x['f'],x['n']);continue
        d=f"/home/claude/try/b/{k}_{x['q']}.mp3";subprocess.run(['ffmpeg','-v','error','-y','-i',f[0],'-af',FLT,'-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','48k',d])
        H=hear(d);t=N(x['t']).replace('\u05bd','');x['c']=[cost(t,w,H) for w in x['w']];x['v']=vflag(t,H);x['s']=os.path.getsize(d)*8/48000;x['long']=x['s']>1.3+.16*len(re.sub('[\u0591-\u05c7]','',t)) or len(H[0])>1.35*len(judge(t,H[0])[0])*6
        W,_=J2(t,H[0]);x['good']=max(c[0] for c in x['c'])<=1.2 and not x['v'] and not x['long'];x['all']=[]
        F.write(json.dumps(x,ensure_ascii=False)+'\n');F.flush()
        if x['good']:break
print('done')
