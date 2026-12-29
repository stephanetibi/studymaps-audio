# listening check: every text -> sounds heard, with the probability of each vowel class; resumable
import sys,os,json,subprocess,hashlib,re,numpy as np,onnxruntime as o
P,NP=int(sys.argv[1]),int(sys.argv[2]);LD='/home/claude/studymaps.org/languages/data/';AU='/home/claude/heaud/'
J=lambda f:json.load(open(LD+f,encoding='utf-8'))
norm=lambda t:' '.join(str(t).replace('*','').replace('|','').split());key=lambda t:hashlib.sha1(t.encode()).hexdigest()[:12]
T=[]
for u in J('he/gr.json')['units']:
    for x in [e['he'] for r in u['rules'] for e in r['e']]+[c['he'].replace('____',c['o'][0]) for c in u['choose']]+[q['he'] for q in u['order']]+[b['he'] for b in u.get('box') or []]+[z for v in u['say'] for z in(v['q'],v['a'])]:T.append((x,f"grammar {u['id']}"))
for sid,s in J('stories.json').items():
    for i,m in enumerate(s['m'],1):
        if m.get('he'):T.append((m['he'],f'story {sid} picture {i}'))
    for i,m in enumerate((s.get('e') or []),1):T.append((m['he'],f'story {sid} picture {i} (easy)'))
D={}
for t,w in T:
    t=norm(t);D.setdefault(key(t),(t,w))
for l in open('/home/claude/studymaps-audio/tts_text/languages/he/manifest_HE.tsv',encoding='utf-8'):
    a=l.rstrip('\n').split('\t')
    if len(a)>3 and ' ' in a[3].strip():D.setdefault(a[2],(a[3],'example'))
if P<0:print(len(D),sum(os.path.exists(f'{AU}{k[:2]}/{k}.mp3') for k in D));json.dump(D,open('/home/claude/ipa/texts.json','w'),ensure_ascii=False);sys.exit()
so=o.SessionOptions();so.intra_op_num_threads=1
s=o.InferenceSession('/home/claude/ipa/m.onnx',so);V={v:k for k,v in json.load(open('/home/claude/ipa/vocab.json')).items()}
CL={'a':'a ɑ æ ʌ aː ɑː ɐ a.','e':'e ɛ ə eː ɛː ɜ ᵻ','i':'i ɪ iː','o':'o ɔ oː ɔː ɒ','u':'u ʊ uː'};IX={c:[i for i,t in V.items() if t in x.split()] for c,x in CL.items()}
out=f'/home/claude/ipa/heard_{P}.jsonl';done={json.loads(l)['k'] for g in(0,1) if os.path.exists(f'/home/claude/ipa/heard_{g}.jsonl') for l in open(f'/home/claude/ipa/heard_{g}.jsonl')};F=open(out,'a')
LIM=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
for n,k in enumerate(json.load(open('/home/claude/ipa/order.json'))[:LIM]):
    f=f'{AU}{k[:2]}/{k}.mp3'
    if n%NP!=P or k in done or not os.path.exists(f):continue
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
    x=np.concatenate([np.zeros(4000,np.float32),x,np.zeros(4000,np.float32)]);x=(x-x.mean())/(x.std()+1e-7)
    g=s.run(None,{s.get_inputs()[0].name:x[None]})[0][0];p=np.exp(g-g.max(1,keepdims=True));p/=p.sum(1,keepdims=True);r=[];q=-1
    for j,i in enumerate(p.argmax(1)):
        if i!=q and V[i] not in('<pad>','|'):r.append([V[i],round(j*.02-.25,2)]+[round(float(p[max(0,j-1):j+2,IX[c]].sum(1).max()),2) for c in 'aeiou'])
        q=i
    F.write(json.dumps({'k':k,'h':r},ensure_ascii=False)+'\n');F.flush()
