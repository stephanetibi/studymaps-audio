# two listening programs judge one word in a new recording: (cost, notes) ; lower = better
import sys,json,subprocess,unicodedata,re
sys.path.insert(0,'/home/claude/ipa')
import numpy as np,torch,onnxruntime as o
from transformers import Wav2Vec2ForCTC
from judge import judge
torch.set_num_threads(2)
s1=o.InferenceSession('/home/claude/ipa/m.onnx');V1={v:k for k,v in json.load(open('/home/claude/ipa/vocab.json')).items()}
m2=Wav2Vec2ForCTC.from_pretrained('/home/claude/ipa/x').eval();V2={v:k for k,v in json.load(open('/home/claude/ipa/x/vocab.json')).items()}
CL={'a':'a ɑ æ ʌ aː ɑː ɐ a.','e':'e ɛ ə eː ɛː ɜ ᵻ','i':'i ɪ iː','o':'o ɔ oː ɔː ɒ','u':'u ʊ uː'}
IX=[{c:[i for i,t in V.items() if t in x.split()] for c,x in CL.items()} for V in(V1,V2)]
def hear(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
    x=np.concatenate([np.zeros(4000,np.float32),x,np.zeros(4000,np.float32)]);x=(x-x.mean())/(x.std()+1e-7);R=[]
    g=s1.run(None,{s1.get_inputs()[0].name:x[None]})[0][0];p=np.exp(g-g.max(1,keepdims=True));p/=p.sum(1,keepdims=True)
    with torch.no_grad():P2=m2(torch.from_numpy(x)[None]).logits[0].softmax(-1).numpy()
    for p,V,I in((p,V1,IX[0]),(P2,V2,IX[1])):
        r=[];q=-1
        for j,i in enumerate(p.argmax(1)):
            if i!=q and V[int(i)] not in('<pad>','|'):r.append([V[int(i)],round(j*.02-.25,2)]+[round(float(p[max(0,j-1):j+2,I[c]].sum(1).max()),2) for c in 'aeiou'])
            q=i
        R.append(r)
    return R
N=lambda s:unicodedata.normalize('NFC',s)
_C={}
def J2(t,h):
    k=(t,str(h))
    if k not in _C:
        if len(_C)>8:_C.clear()
        _C[k]=judge(t,h)
    return _C[k]
def cost(t,w,H):
    """t: pointed text, w: pointed word or None for the whole sentence"""
    tot=0;nt=[]
    for h in H:
        W,S=J2(t,h);c=0;best=[]
        for i,a in S.items():
            if w and W[i]!=w:continue
            z=0;n=''
            for e,x in a:
                if e and e in 'aeiou':
                    k='aeiou'.index(e)+2
                    if x is None:z+=.6;n+=e+'- '
                    elif x[0]!=e:
                        pe=x[1][k];z+=(1-pe)*(1 if x[0] in 'aeiou' else .6);n+=e+x[0]+f'{pe} '
                elif e and e!='?':
                    if x is None:z+=.15 if e in 'hj' else .25;n+=e+'- '
                    elif x[0]!=e:z+=.15 if {e,x[0]} in ({'t','d'},{'b','p'},{'b','v'},{'r','x'},{'s','z'},{'g','k'},{'f','v'}) else .2 if {e,x[0]}=={'m','n'} else .9;n+=e+x[0]+' '
                elif e is None and x and x[0] in 'aeiou':z+=.3;n+='+'+x[0]+' '
            c=max(c,z) if w else c+z;best.append(n)
        tot+=c;nt.append('/'.join(best))
    return round(tot,2),nt
def vflag(t,H):
    """words in which both programs surely hear the same wrong vowel"""
    R=[]
    for h in H:
        W,S=J2(t,h);s=set()
        for i,a in S.items():
            for n,(e,x) in enumerate(a):
                if e and e in 'aeiou' and x and x[0] in 'aeiou' and x[0]!=e and x[1]['aeiou'.index(e)+2]<=.12:s.add((W[i],e+x[0]))
        R.append(s)
    return sorted(R[0]&R[1])
