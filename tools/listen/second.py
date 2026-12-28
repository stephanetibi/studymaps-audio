# second opinion of another model (xlsr-53) on the suspects
import sys,json,os,subprocess,torch,numpy as np
sys.path.insert(0,'/home/claude/ipa');from list import R
from transformers import Wav2Vec2ForCTC
m=Wav2Vec2ForCTC.from_pretrained('/home/claude/ipa/x').eval();VO={v:k for k,v in json.load(open('/home/claude/ipa/x/vocab.json')).items()}
CL={'a':'a ɑ æ ʌ aː ɑː ɐ a.','e':'e ɛ ə eː ɛː ɜ ᵻ','i':'i ɪ iː','o':'o ɔ oː ɔː ɒ','u':'u ʊ uː'};IX={c:[i for i,t in VO.items() if t in x.split()] for c,x in CL.items()}
O='/home/claude/ipa/second.jsonl';done={json.loads(l)['k'] for l in open(O)} if os.path.exists(O) else set();F=open(O,'a')
K=sorted({k for v in R.values() for k,_,_ in v});print(len(K),flush=True)
for k in K:
    if k in done:continue
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',f'/home/claude/studymaps-audio/audio/languages/he/{k[:2]}/{k}.mp3','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
    x=np.concatenate([np.zeros(4000,np.float32),x,np.zeros(4000,np.float32)]);x=(x-x.mean())/(x.std()+1e-7)
    with torch.no_grad():p=m(torch.from_numpy(x)[None]).logits[0].softmax(-1).numpy()
    r=[];q=-1
    for j,i in enumerate(p.argmax(1)):
        if i!=q and VO[i] not in('<pad>','|'):r.append([VO[i],round(j*.02-.25,2)]+[round(float(p[max(0,j-1):j+2,IX[c]].sum(1).max()),2) for c in 'aeiou'])
        q=i
    F.write(json.dumps({'k':k,'h':r},ensure_ascii=False)+'\n');F.flush()
