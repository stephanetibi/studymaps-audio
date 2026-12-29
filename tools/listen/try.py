import json,glob,re,subprocess,sys,os,shutil
sys.path.insert(0,'/home/claude/ipa')
import numpy as np,torch,onnxruntime as o
from transformers import Wav2Vec2ForCTC
FLT='silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.1,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse,asetpts=N/SR/TB'
A='/home/claude/try/a/';I=json.load(open('/home/claude/studymaps-audio/tools/listen/try1.json'))
s1=o.InferenceSession('/home/claude/ipa/m.onnx');V1={v:k for k,v in json.load(open('/home/claude/ipa/vocab.json')).items()}
m2=Wav2Vec2ForCTC.from_pretrained('/home/claude/ipa/x').eval();V2={v:k for k,v in json.load(open('/home/claude/ipa/x/vocab.json')).items()}
def hear(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
    x=np.concatenate([np.zeros(4000,np.float32),x,np.zeros(4000,np.float32)]);x=(x-x.mean())/(x.std()+1e-7);R=[]
    with torch.no_grad():L=[(s1.run(None,{s1.get_inputs()[0].name:x[None]})[0][0].argmax(-1),V1),(m2(torch.from_numpy(x)[None]).logits[0].argmax(-1).numpy(),V2)]
    for p,V in L:
        r='';q=-1
        for i in p:
            if i!=q and V[int(i)] not in('<pad>','|'):r+=V[int(i)]
            q=i
        R.append(r)
    return R
seen=set()
for x in I:
    if x['k'] not in seen:
        seen.add(x['k']);src=f"/home/claude/studymaps-audio/audio/languages/he/{x['k'][:2]}/{x['k']}.mp3";shutil.copy(src,A+x['k']+'_o.mp3');print('\n'+x['t'],'\n  old',*hear(src),sep='  ')
    f=[g for g in glob.glob(f"/tmp/tz/{x['v']}/*.mp3") if re.search(rf"TRY1_0*{x['n']}_",g)][0];d=A+x['k']+'_'+x['q']+'.mp3'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',FLT,'-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','48k',d]);print('  '+x['q'],x['z'],*hear(d),sep='  ')
