# 24 Dec 2026: checks by sound that each NaturalReader zip holds the batch its name says (words with s, sh, ts, z sounds must have strong high frequencies; clip length must follow text length). Usage: python3 tools/check_zip_matches_text.py ARPX*.zip
import os,sys,glob,re,zipfile,tempfile,shutil,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from check_audio_features import *

def feats(z):
    zf=zipfile.ZipFile(z);r={}
    for n in zf.namelist():
        m=re.search(r'_(\d+)_[^_]*\.mp3$',n)
        if m:
            d=miniaudio.decode(zf.read(n),output_format=miniaudio.SampleFormat.FLOAT32,nchannels=1,sample_rate=24000);p='/tmp/_x%d'%os.getpid()
            r[int(m[1])]=fx(np.frombuffer(d.samples,dtype=np.float32))
    return [r.get(i+1) for i in range(max(r))]
def fx(x):
    e=np.abs(x);w=np.where(e>.006)[0]
    if len(w)<3000:return None
    x=x[w[0]:w[-1]];n=600;m=len(x)//n;SS=np.abs(np.fft.rfft(x[:m*n].reshape(m,n)*np.hanning(n),axis=1))**2;f=np.fft.rfftfreq(n,1/24000)
    hi=SS[:,f>3500].sum(1);tot=SS.sum(1)+1e-9;v=hi*(hi/tot>.5)
    return [float(np.log10(np.sort(v)[-3:].mean()/np.sort(tot)[-5:].mean()+1e-5)),len(x)/24000]
def score(F,T):   # agreement with a batch text: sibilants and length
    a=[((f[0]>-.4)==(sib(t)>0)) for f,t in zip(F,T) if f]
    X=[f[1] for f in F if f];Y=[len(re.sub('[\u064b-\u0650\u0652]','',t)) for f,t in zip(F,T) if f]
    return float(np.mean(a))+.3*float(np.corrcoef(X[:len(Y)],Y)[0,1])
def one(z):
    F=feats(z);M=man();b=int(re.search(r'ARP[BX](\d+)',z)[1])
    C={x:round(score(F,[t for _,_,t in M[x]]),2) for x in set(range(b-3,b+4))|{869,870,871,872,482,483} if x in M and len(M[x])==len(F)}
    o=sorted(C,key=C.get,reverse=True);o=o+[0,0];C[0]=0;return os.path.basename(z),b,o[0],C[o[0]],o[1],C[o[1]],C.get(b)
if __name__=='__main__':
    with Pool(2) as p:R=p.map(one,sorted(sys.argv[1:]),chunksize=4)
    ok=[r for r in R if r[1]==r[2] and r[3]>r[5]+.06 and r[3]>.8];print('own text best',len(ok),'of',len(R))
    for r in R:
        if r not in ok:print(r)
    json.dump(R,open('/tmp/zres.json','w'))
