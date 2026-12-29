# three spellings of a pointed Hebrew word
import re,sys,unicodedata
sys.path.insert(0,'/home/claude/ipa')
from judge import g2p
N=lambda s:unicodedata.normalize('NFC',s)
C=lambda w:re.findall('([\u05d0-\u05ea])([\u05b0-\u05c7]*)',w)
VOW='\u05b0\u05b1\u05b2\u05b3\u05b4\u05b5\u05b6\u05b7\u05b8\u05b9\u05ba\u05bb\u05c7'
def h(w):
    L=C(w);o=[];ch='\u05b6' in w or '\u05b8' in w
    for i,(c,m) in enumerate(L):
        nx=L[i+1] if i+1<len(L) else ('','')
        m=m.replace('\u05b6','\u05b5') if '\u05b6' in m else m if ch else m.replace('\u05b5','\u05b6')
        m=m.replace('\u05b8','\u05b7')
        if '\u05b4' in m and nx[0]!='י':o.append(c+m+'י');continue
        if c!='ו' and '\u05b9' in m and nx[0]!='ו':o.append(c+m.replace('\u05b9','')+'ו\u05b9');continue
        if c!='ו' and '\u05bb' in m:o.append(c+m.replace('\u05bb','')+'וּ');continue
        o.append(c+m)
    r=''.join(o)
    if r.endswith('וֹה'):r=r[:-1]
    return N(r)
KEEP={'פה','לא','זאת','ראש','כל'}
def p(w):
    L=C(w);o=[]
    for i,(c,m) in enumerate(L):
        nx=L[i+1] if i+1<len(L) else ('','')
        o.append(c)
        if c!='ו' and('\u05b9' in m or '\u05bb' in m) and nx[0] not in('ו','א'):o.append('ו')
        if '\u05b4' in m and nx[0]!='י' and '\u05bc' in nx[1] and i>0-(c not in 'בלמהכש'):o.append('י')
    b=''.join(c for c,_ in L)
    return b if b in KEEP else ''.join(o)
def l(w):
    G=g2p(w);o=''
    for i,x in enumerate(G):
        o+={'x':'kh','S':'sh','j':'y','?':'e' if i==1 else ''}.get(x,x)
    if o.endswith('h') and not o.endswith(('kh','sh')):o=o[:-1]
    return o
if __name__=='__main__':
    import json
    S={}
    for q in open('/root/old.jsonl'):
        d=json.loads(q);S.setdefault(N(d['w']),[]).append((d['c'],d['big']))
    for w,c in S.items():print(w,h(w),p(w),l(w),c[:3],end=' | ')
