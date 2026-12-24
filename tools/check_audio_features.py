import miniaudio,numpy as np,re,sys,collections,json,os
from multiprocessing import Pool
def feat(p):
    try:
        d=miniaudio.decode(open(p,'rb').read(),output_format=miniaudio.SampleFormat.FLOAT32,nchannels=1,sample_rate=24000);x=np.frombuffer(d.samples,dtype=np.float32)
        n=600;m=len(x)//n
        if m<4:return None
        S=np.abs(np.fft.rfft(x[:m*n].reshape(m,n)*np.hanning(n),axis=1))**2;f=np.fft.rfftfreq(n,1/24000)
        hi=S[:,f>3500].sum(1);tot=S.sum(1)+1e-9;v=(hi*(hi/tot>.5));lo=S[:,f<1000].sum(1)
        return [float(np.log10(np.sort(v)[-3:].mean()/ (np.sort(tot)[-5:].mean())+1e-5)),len(x)/24000]
    except Exception as e:return None
sib=lambda t:len(re.findall('[سشصزث]',t))
def corr(F,T):
    a=[(f[0],min(1,sib(t)),f[1],len(re.sub('[\u064b-\u0650\u0652]','',t))) for f,t in zip(F,T) if f]
    if len(a)<15:return None
    a=np.array(a);c=np.corrcoef(a[:,0],a[:,1])[0,1] if a[:,1].std()>0 else 0;d=np.corrcoef(a[:,2],a[:,3])[0,1]
    return round(float(c),2),round(float(d),2)
def man():
    M=collections.OrderedDict()
    for l in open('/home/claude/studymaps-audio/tts_text/languages/arp/manifest_ARP.tsv'):
        b,i,k,t=l.rstrip('\n').split('\t');M.setdefault(int(b[5:]),[]).append((int(i),k,t))
    return M
if __name__=='__main__':
    M=man();D='/tmp/allaud/audio/languages/arp/';J=[(b,i,k,t) for b,L in M.items() if b<376 or b==869 for i,k,t in L if os.path.exists(D+k+'.mp3')]
    with Pool(2) as p:F=p.map(feat,[D+x[2]+'.mp3' for x in J],chunksize=200)
    B=collections.defaultdict(lambda:([],[]))
    for x,f in zip(J,F):B[x[0]][0].append(f);B[x[0]][1].append(x[3])
    json.dump({b:[v[0],v[1]] for b,v in B.items()},open('/tmp/feat.json','w'))
    R=[(corr(*v),b,len(v[0])) for b,v in B.items()];R=[r for r in R if r[0]];R.sort()
    print([(b,)+c for c,b,n in R[:60]]);print(R[len(R)//2])
