import sys,json,subprocess,numpy as np,onnxruntime as o
s=o.InferenceSession('/home/claude/ipa/m.onnx');V={v:k for k,v in json.load(open('/home/claude/ipa/vocab.json')).items()}
def ipa(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
    x=np.concatenate([np.zeros(4000,np.float32),x,np.zeros(4000,np.float32)]);x=(x-x.mean())/(x.std()+1e-7)
    p=s.run(None,{s.get_inputs()[0].name:x[None]})[0][0].argmax(-1);r=[];q=-1
    for i in p:
        if i!=q and V[i] not in('<pad>','|'):r.append(V[i])
        q=i
    return ' '.join(r)
if __name__=='__main__':
    for f in sys.argv[1:]:print(f[-16:],ipa(f))
