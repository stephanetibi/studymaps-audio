# 30 Dec 2026: from checked clips (jsonl: k, t, b, v) to variants for the voice. mkvar.py <name> <number> file.jsonl ... -> /root/<name>.json, HE_[ES]TRY<number>.txt; mkvar.py <name> tom<number> ... -> people/Tom_t<number>.txt (Tom's voice)
import json,sys,re
sys.path[:0]=['/home/claude/studymaps-audio/tools/listen','/home/claude/studymaps-audio/tools'];from variants import h,p,l,N;from he_say import say
nm,no=sys.argv[1:3];tom=no.startswith('tom');J=[];L={'E':[],'S':[]};c=0
for f in sys.argv[3:]:
    for x in open(f):
        x=json.loads(x);w=sorted({a for a,_ in x['v'] if not(a.startswith(('וַ','וְ')) and _[0]=='a' or a=='יוּסֵף' or a=='יֵשׁ')})
        if not w:continue
        c+=1;v='E' if tom else x['b'][3];seen=set()
        for q,g in(('h',h),('p',p),('l',l)):
            u=N(x['t'])
            for a in w:u=u.replace(N(a),g(N(a)),1)
            if u in seen or u==N(x['t']):continue
            seen.add(u);L[v].append(say(u));J.append({'k':x['k'],'t':x['t'],'v':v,'w':w,'q':q,'u':u,'n':len(L[v])-1})
O='tts_text/languages/'
for j in J:
    b=j['n']//100;j['n']=j['n']%100+1;j['f']=f'Tomt{int(no[3:])+b}' if tom else f'HE{j["v"]}TRY{int(no)+b}'
for v in L:
    for b in range(0,len(L[v]),100):open(O+(f'people/Tom_t{int(no[3:])+b//100}.txt' if tom else f'he/HE_{v}TRY{int(no)+b//100}.txt'),'w',encoding='utf-8').write('\n'.join(L[v][b:b+100])+'\n');print(v,b//100,len(L[v][b:b+100]))
json.dump(J,open(f'/root/{nm}.json','w'),ensure_ascii=False);print(c,'clips')
