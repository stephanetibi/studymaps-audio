# judge the recordings of three.py: usage pick.py <name> ; writes clips to /home/claude/try/b and /root/<name>_s.jsonl (resumable)
import sys,json,os,glob,re,subprocess;sys.path.insert(0,'/home/claude/ipa');from score import *
nm=sys.argv[1];O=f'/root/{nm}_s.jsonl';done={tuple(json.loads(l)[a] for a in('k','q')) for l in open(O)} if os.path.exists(O) else set();F=open(O,'a')
FLT='silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.1,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse,asetpts=N/SR/TB'
os.makedirs('/home/claude/try/b',exist_ok=True)
for x in json.load(open(f'/root/{nm}.json')):
    if (x['k'],x['q']) in done:continue
    g=glob.glob(f"/tmp/tz/{x['f']}/{x['f']}_*.mp3");f=[z for z in g if re.search(rf"{x['f']}_0*{x['n']}_",z)]
    if not f:print('missing',x['f'],x['n']);continue
    d=f"/home/claude/try/b/{x['k']}_{x['q']}.mp3";subprocess.run(['ffmpeg','-v','error','-y','-i',f[0],'-af',FLT,'-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','48k',d])
    H=hear(d);t=N(x['t']).replace('\u05bd','');x['s']=os.path.getsize(d)*8/48000
    x['c']=[cost(t,w,H) for w in x['w']]
    # the whole sentence: worst single word
    W,_=judge(t,H[0]);x['all']=sorted([(cost(t,w,H)[0],w) for w in set(W)],reverse=True)[:3]
    x['v']=vflag(t,H)
    F.write(json.dumps(x,ensure_ascii=False)+'\n');F.flush()
print('done')
