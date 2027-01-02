# 2 Jan 2027: texts of the three trials (studymaps.org/languages data/x): Hebrew HE_E/HE_S, Palestinian ARP_B, written Arabic ar/AR_001 (last vowels left out, as the page shows them in grey). python3 tools/trials_batches.py <data dir> <nE> <nS> <nARP>
import json,sys,glob,hashlib,re,os,subprocess
sys.path.insert(0,'tools');from he_say import say
D=sys.argv[1].rstrip('/')+'/x/';nE,nS,nA=sys.argv[2:5];key=lambda t:hashlib.sha1(' '.join(t.split()).encode()).hexdigest()[:12]
G=set(subprocess.run(['git','ls-files','audio/languages'],capture_output=True,text=True).stdout.split('\n'));HK={os.path.basename(x)[:-4] for x in G if '/he/' in x};AK={os.path.basename(x)[:-4] for x in G if '/arp' in x}
R={'E':[],'S':[],'arp':[],'ar':[]};seen=set();n=0
KEEP=re.compile('^(?:وَ|فَ)?(هُوَ|هِيَ|أَنْتَ|أَنْتِ|مَعَ|عِنْدَ|بَيْنَ|تَحْتَ|خَلْفَ|قُرْبَ|فَوْقَ|لَيْسَ|هَذِهِ|هَؤُلَاءِ|إِنَّ|أَنَّ|أَيِّ|هَلِ|مِنَ|ذَلِكَ|فَجْأَةً|ثُمَّ)$')
bare=lambda s:re.sub('[\u0621-\u0652\u0670\u0671]+',lambda m:m[0] if KEEP.match(m[0]) or re.search('ك\u0651?[\u064e\u0650]$',m[0]) and len(m[0])>3 else re.sub('[\u064b-\u0650]$','',m[0]),s)
FEM=re.compile('חֲדָשָׁה|רְעֵבָה|אוֹהֶבֶת|רוֹצָה|מְחַפֶּשֶׂת|מַסְכִּימָה|נִשְׁאֶרֶת|אוֹכֶלֶת');MAS=re.compile('רוֹצֶה|אֲנִי גָּר|אֲנִי לֹא אוֹכֵל|אֲנִי עוֹבֵד|שׁוֹתֶה|חָדָשׁ|נִשְׁאָר|מַסְכִּים|אֲנִי דָּוִד')
def he(t,v=None):
    global n
    k=key(t)
    if k in HK or k in seen:return
    seen.add(k)
    if not v:n+=1;v='S' if FEM.search(t) else 'E' if MAS.search(t) else 'ES'[n%2]
    R[v].append((k,say(t)))
def arp(t):
    k=key(t)
    if k in AK or k in seen:return
    seen.add(k);R['arp'].append((k,t))
def ar(t):
    t=bare(t);k=key(t)
    if k not in seen:seen.add(k);R['ar'].append((k,t))
for f in sorted(glob.glob(D+'two_*.json')):
    for c in json.load(open(f)):
        for m in [m for r in c['r'] for m in r['l']]+c['say']:
            he(m['he'])
            if m.get('arp'):arp(m['arp'])
H=json.load(open(D+'health.json'))
for k,v in H.items():
    if k=='own':[he(m['he'].replace('־','')) if 0 else he(m['he']) for m in v]
    elif k=='cards':[he(m['he']) for c in v for m in [m for r in c['r'] for m in r['l']]+c['say']]
    elif isinstance(v,list):[he(m['he'],m['v']) for m in v]
    elif k=='t':[he(m['he'],m['v']) for m in v.values()]
for f in sorted(glob.glob(D+'bridge_*.json')):
    b=json.load(open(f))
    for m in b['l']+b['c']+b['w']+b['q']:arp(m['arp']);ar(m['ar'])
    for x in b['x']:ar(x[0])
O='tts_text/languages/'
for p,l in((f'he/HE_E{nE}',R['E']),(f'he/HE_S{nS}',R['S'])):
    open(O+p+'.txt','w').write('\n'.join(t for _,t in l)+'\n')
    for i,(k,t) in enumerate(l,1):open(O+'he/manifest_HE.tsv','a').write(f"{'HE_E'+nE if 'HE_E' in p else 'HE_S'+nS}\t{i}\t{k}\t{t}\n")
open(O+f'arp/ARP_B{nA}.txt','w').write('\n'.join(t for _,t in R['arp'])+'\n')
os.makedirs(O+'ar',exist_ok=True);open(O+'ar/AR_001.txt','w').write('\n'.join(t for _,t in R['ar'])+'\n')
json.dump(R,open('/root/trials_audio.json','w'),ensure_ascii=False);print({k:len(v) for k,v in R.items()})
for i,(k,t) in enumerate(R['arp'],1):open(O+'arp/manifest_ARP.tsv','a').write(f"ARP_B{nA}\t{i}\t{k}\t{t}\n")
