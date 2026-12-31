# 24 Dec 2026: Hebrew texts of studymaps.org/languages in batches of 100 lines, one voice per batch.
# HE_E### = Enceladus (man), HE_S### = Sulafat (woman). Usage: python3 tools/he_batches.py <studymaps.org/languages/data>
# Voice: a sentence with "I" (ani) follows the gender of its participle or adjective; otherwise the two voices take turns.
# A headword follows the gender of the noun (masculine: man, feminine: woman); verb headwords: man. A story: one voice.
# Verb tables: feminine forms by the woman, masculine forms by the man, common forms by turns (one voice per verb).
import json,glob,hashlib,sys,re,os,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from he_say import say   # qamats katan: the voice gets כֹּל for כָּל
LD=sys.argv[1].rstrip('/')+'/';O='tts_text/languages/he/'
J=lambda f:json.load(open(f,encoding='utf-8'))
norm=lambda t:' '.join(str(t).replace('*','').replace('|','').split())
key=lambda t:hashlib.sha1(t.encode('utf-8')).hexdigest()[:12]
raw=lambda t:re.sub('[{}*]','',t)
W=[w for f in sorted(glob.glob(LD+'he/ch*.json')) for w in J(f)]
VT=[(f,t) for f in sorted(glob.glob(LD+'verbs/he/*.json')) if os.path.basename(f) not in('k.json','i.json','st.json') for t in J(f)]
V=[v for _,t in VT for v in t['v']]
MAS,FEM=set(),set()
for v in V:
    n=raw(v['n']).split() if isinstance(v['n'],str) else []
    if len(n)==4:MAS|={n[0],n[2]};FEM|={n[1],n[3]}
for w in W:
    if str(w.get('pos','')).startswith('adj'):
        MAS.add(w['w']);b=w['w'];FEM.add((b[:-1] if b.endswith('ה') else b)+'ָה')
bare=lambda t:re.sub(r'[.,!?;:"״“”„()\u2026]','',t)
def ani(t):   # 29 Dec 2026: also after "I was / would" (hayiti); stops at another person
    T=[bare(x) for x in t.split()];nk=lambda x:re.sub('[\u0591-\u05c7]','',x)
    for i,x in enumerate(T):
        if nk(x) in('אני','ואני','שאני','כשאני','אם־אני','הייתי','והייתי','כשהייתי'):
            for y in T[i+1:i+5]:
                if nk(y) in('את','של','הוא','היא','הם','הן','שהוא','שהיא','אתה'):break
                if y in FEM and y not in MAS:return 'S'
                if y in MAS and y not in FEM:return 'E'
    return None
turn=lambda s:'ES'[int(hashlib.md5(s.encode()).hexdigest(),16)%2]
seen={};R={'E':[],'S':[]};C=collections.Counter()
def add(t,v,kind):
    t=norm(t)
    if not re.search('[\u05d0-\u05ea]',t):return
    k=key(t)
    if k in seen:return
    seen[k]=v;R[v].append((k,t));C[kind,v]+=1
def sent(t,kind):add(t,ani(norm(t)) or turn(norm(t)),kind)
# 1. stories
for sid,s in J(LD+'stories.json').items():
    L=[m.get('he') for m in s['m'] if m.get('he')];g=[ani(norm(x)) for x in L];g=[x for x in g if x]
    v=max('ES',key=g.count) if g else turn(sid)
    for x in L:add(x,v,'story')
    for m in (s.get('e') or [])+(s.get('b') or []):add(m['he'],v,'story')   # its easier versions, same voice
# 1b. grammar units
for b in sorted(glob.glob(LD+'books/*.json')):   # the library (29 Dec 2026)
    if not b.endswith(('/i.json','/tom.json','/tom2.json')):   # Tom: tools/tom_batches.py
        for c in J(b)['ch']:
            for L in c['l'].values():
                for m in L:m['he'] and add(m['he'],'S' if b.endswith(('aesop.json','clara.json','clara2.json','diary.json')) else 'E','sentence')   # one voice tells a book
if os.path.exists(LD+'he/gr.json'):
    for u in J(LD+'he/gr.json')['units']:
        for x in [e['he'] for r in u['rules'] for e in r['e']]+[c['he'].replace('____',c['o'][0]) for c in u['choose']]+[o['he'] for o in u['order']]+[b['he'] for b in u.get('box') or []]+[z for v in u['say'] for z in(v['q'],v['a'])]:sent(x,'grammar')
# 1c. Talk page: line A by the woman, answer by the man; af (to a woman) man, bf (by a woman) woman; a sentence with "I" follows its gender
if os.path.exists(LD+'he/talk.json'):
    for x in J(LD+'he/talk.json')['x']:
        for q,v in zip(('a','af','b','bf','bt','btf'),'SEESES'):
            if q in x:add(x[q]['he'],ani(norm(x[q]['he'])) or v,'talk')
# 2. sentences of the word cards
Ex=J(LD+'examples.json')
for w in W:
    for m in w.get('m') or []:
        e=m.get('x')
        if e and e.get('t'):sent(e['t'],'sentence')
    for i in w.get('x') or []:
        if i in Ex and Ex[i]['t'].get('he'):sent(Ex[i]['t']['he'],'sentence')
# 3. sentences of the Verbs tab
for f in sorted(glob.glob(LD+'verbs/he/vx/*.json')):
    for L in J(f).values():
        for x in L:sent(x[0],'verb sentence')
# 3b. descriptions of words (31 Dec 2026)
if os.path.exists(LD+'he/desc.json'):
    for x in J(LD+'he/desc.json').values():sent(x['t'],'description')
# 4. headwords: exactly what sayForms() of lang.js says
first=lambda x:re.split('[،,/]',str(x or ''))[0].strip()
nop=lambda s:re.sub(r'\s*\([^)]*\)?','',str(s or '')).strip() or str(s or '')   # without a note in brackets
for w in W:
    p=str(w.get('pos') or '');t=nop(w['w']);pl=nop(first(w.get('pl')));inf=nop(w.get('inf'))
    if p.startswith('noun') and re.search('[\u05d0-\u05ea]',pl):t+='، '+pl
    elif p.startswith('verb') and inf and inf!=t:t+=', '+inf
    v='E' if p.startswith('verb') else 'S' if str(w.get('gen') or '').startswith('f') else 'E' if str(w.get('gen') or '').startswith('m') else turn(t)
    add(t,v,'headword')
# 4b. the gender said after a noun (GTXT of lang.js, 27 Dec 2026)
for t in ('זָכָר','נְקֵבָה','זָכָר, רַבִּים','נְקֵבָה, רַבּוֹת','זָכָר אוֹ נְקֵבָה','נְקֵבָה אוֹ זָכָר','רַבִּים אוֹ רַבּוֹת','רַבּוֹת אוֹ רַבִּים'):add(t,'S','gender')
# 5. verb tables; p: I, you m, you f, he, she, we, you mm, you ff, they; n: m, f, mm, ff; f: I, you m, you f, he, she, we, you pl, they; i: m, f, pl; o: infinitive
FE={'p':{2,4,7},'n':{1,3},'f':{2,4},'i':{1}};CO={'p':{0,5,8},'n':set(),'f':{0,5,6,7},'i':{2}}
for v in V:
    c=turn(v['r']+raw(str(v.get('o'))))
    for q in 'pnfi':
        for i,x in enumerate((v.get(q) or '').split()):
            if x!='-':add(raw(x),c if i in CO[q] else 'S' if i in FE[q] else 'E','form')
    for x in (v.get('o') or '').split('/'):
        if x.strip(' -'):add(raw(x),c,'form')
# 25 Dec 2026: the batches are recorded, so they are never numbered again. Only texts that no batch holds yet get new batches (from 950 on), added to the manifest.
M=O+'manifest_HE.tsv';old=open(M,encoding='utf-8').read().splitlines();have={l.split('\t')[2] for l in old};PT='tts_text/languages/people/people.tsv';have|={c for l in open(PT,encoding='utf-8') for c in l.rstrip('\n').split('\t') if re.fullmatch('[0-9a-f]{12}',c)}|{key(norm(c)) for l in open(PT,encoding='utf-8') for c in l.rstrip('\n').split('\t')};top=max([949]+[int(re.match(r'HE_[ES](\d+)',l)[1]) for l in old])
man=[]
for v in 'ES':
    N=[x for x in R[v] if x[0] not in have]
    for b in range(0,len(N),100):
        nm=f'HE_{v}{top+1+b//100}'
        open(O+nm+'.txt','w',encoding='utf-8').write('\n'.join(say(t.replace('،',',')) for _,t in N[b:b+100])+'\n')
        man+=[f'{nm}\t{i+1}\t{k}\t{t}\n' for i,(k,t) in enumerate(N[b:b+100])];print(nm,len(N[b:b+100]))
open(M,'a',encoding='utf-8').write(''.join(man));print('new texts:',len(man))
