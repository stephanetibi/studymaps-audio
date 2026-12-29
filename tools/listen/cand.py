import sys,json;sys.path.insert(0,'/home/claude/ipa')
from list import R
S={json.loads(l)['k'] for l in open('/home/claude/ipa/second.jsonl')}
fx={l.split('\t')[0] for l in open('/home/claude/studymaps-audio/tools/he_fixed.tsv')}
try:dn={json.loads(l)['k'] for l in open('/root/ex_checked.jsonl')}
except:dn=set()
K={}
for w,v in R.items():
    for k,b,h in v:
        if k not in S and k not in fx and k not in dn:K.setdefault(k,[]).append(w)
json.dump(K,open('/root/cand.json','w'),ensure_ascii=False);print(len(K))
