# consfix.py <name>: among the variants of mkvar.py takes the one in which neither program hears a wrong consonant or vowel (else the least bad, if better than the old one)
import sys,glob,shutil,subprocess,collections;sys.path[:0]=['/home/claude/studymaps-audio/tools/listen','/home/claude/studymaps-audio/tools'];from cons import *;from he_say import say
nm=sys.argv[1];A='audio/languages/he/';G=collections.OrderedDict();R=''
FLT='silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.1,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse,asetpts=N/SR/TB'
for x in json.load(open(f'/root/{nm}.json')):G.setdefault(x['k'],[]).append(x)
def sc(t,w,H):
    c=[q for q in cflag(t,H) if q[1][1]!='-'];return (len(c)+len(vflag(t,H)),max(cost(t,z,H)[0] for z in w))
for k,v in G.items():
    d=A+k[:2]+'/'+k+'.mp3';t=N(v[0]['t']).replace('\u05bd','');old=sc(t,v[0]['w'],hear(d));B=[]
    for x in v:
        f=glob.glob(f"/tmp/tz/{x['f']}/{x['f']}_{x['n']}_*.mp3")
        if not f:continue
        o=f"/home/claude/try/b/{k}_c{x['q']}.mp3";subprocess.run(['ffmpeg','-v','error','-y','-i',f[0],'-af',FLT,'-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','48k',o])
        s=os.path.getsize(o)/6000
        if s>1.3+.16*len(re.sub('[\u0591-\u05c7]','',t)):continue
        B.append((sc(t,x['w'],hear(o)),o,x))
    B.sort(key=lambda b:b[0]);ok=B and B[0][0]<old;print('OK ' if ok else 'old',old,[b[0] for b in B],v[0]['w'],v[0]['t'])
    if ok:shutil.copy(B[0][1],d);x=B[0][2];R+=f"{k}\t{'T' if x['f'].startswith('Tom') else x['f'][2]}\t{say(x['u'])}\t{x['t']}\n"
open('tools/he_fixed.tsv','a',encoding='utf-8').write(R);print('installed',R.count('\n'))
