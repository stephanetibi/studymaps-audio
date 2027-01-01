# pass.py <part> <parts> <list.json> <out.jsonl> : vowels and consonants in one pass (2 Jan 2027). The first program hears every clip; the second only those the first doubts. Resumable: every clip heard leaves a line.
# list.json = [[key, text, file], ...]; a line of the output: k, t, v (wrong vowels in both), c (wrong consonants in both), d (sound said twice or missing), p = which programs listened
import sys,json,os,subprocess
sys.path[:0]=['/home/claude/ipa','/home/claude/studymaps-audio/tools/listen']
import torch,onnxruntime as o,score as S;from cons import cflag
import numpy as np
P,NP=int(sys.argv[1]),int(sys.argv[2]);torch.set_num_threads(1);so=o.SessionOptions();so.intra_op_num_threads=1;s1=o.InferenceSession('/home/claude/ipa/m.onnx',so);IN=s1.get_inputs()[0].name
def wav(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
    x=np.concatenate([np.zeros(4000,np.float32),x,np.zeros(4000,np.float32)]);return (x-x.mean())/(x.std()+1e-7)
def dec(p,V,I):
    r=[];q=-1
    for j,i in enumerate(p.argmax(1)):
        if i!=q and V[int(i)] not in('<pad>','|'):r.append([V[int(i)],round(j*.02-.25,2)]+[round(float(p[max(0,j-1):j+2,I[c]].sum(1).max()),2) for c in 'aeiou'])
        q=i
    return r
def one(x):
    g=s1.run(None,{IN:x[None]})[0][0];p=np.exp(g-g.max(1,keepdims=True));return dec(p/p.sum(1,keepdims=True),S.V1,S.IX[0])
def two(x):
    with torch.no_grad():return dec(S.m2(torch.from_numpy(x)[None]).logits[0].softmax(-1).numpy(),S.V2,S.IX[1])
if __name__=='__main__':
    L=json.load(open(sys.argv[3]));O=sys.argv[4];done={json.loads(l)['k'] for l in open(O)} if os.path.exists(O) else set();F=open(O,'a')
    A='audio/languages/';where=lambda k:next((f for f in(f'{A}arp/{k}.mp3',f'{A}arpv/{k[0]}/{k}.mp3') if os.path.exists(f)),'') if os.environ.get('LG')=='arp' else f'{A}he/{k[:2]}/{k}.mp3'
    for n,x in enumerate(L):
        k,t=x[:2];f=x[2] if len(x)>2 else where(k)
        if n%NP!=P or k in done or not os.path.exists(f):continue
        if os.environ.get('LG')=='arp':   # the trial: both programs always, the sounds are kept (judge_ar.py compares them with the transliteration)
            try:z=wav(f);r={'k':k,'h':[one(z),two(z)]}
            except Exception as e:r={'k':k,'e':str(e)[:80]}
            F.write(json.dumps(r,ensure_ascii=False)+'\n');F.flush();continue
        t=S.N(t).replace('\u05bd','');r={'k':k,'t':t,'p':1,'v':[],'c':[]}
        try:
            x=wav(f);a=one(x);w=sum(1 for z in t if '\u05d0'<=z<='\u05ea');d=len(a)>2.6*w+6
            if d or S.vflag(t,[a,a]) or [q for q in cflag(t,[a,a]) if q[1][1]!='-']:
                H=[a,two(x)];r['p']=2;r['v']=[q for q in S.vflag(t,H) if S.cost(t,q[0],H)[0]>1.6];r['c']=[q for q in cflag(t,H) if q[1][1]!='-']
                if d:r['d']=[len(a),w]
        except Exception as e:r['e']=str(e)[:80]
        F.write(json.dumps(r,ensure_ascii=False)+'\n');F.flush()
