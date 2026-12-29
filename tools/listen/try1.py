# trial (29 Dec 2026): a misread word respelled in three ways: h other vowel signs, p no vowel signs, l Latin letters
import json
T=[('b6f9a343b3ab','פֹּה','פּוֹ','פה','po'),('9e2561930344','גֶּשֶׁם','גֵּשֵׁם','גשם','geshem'),('a08da985f8f2','בָּרֶגֶל','בָּרֵגֵל','ברגל','baregel'),('2dd36df0089c','רוֹצֶה','רוֹצֵה','רוצה','rotse'),('335995de54ee','שׁוּב','שׁוּבְ','שוב','shuv'),('c7168154fa69','נִכְבֶּה','נִיכְבֵּה','נכבה','nikhbe'),('5ded4b6b266c','הַחַלּוֹן','הָחָלוֹן','החלון','ha-khalon'),('e95eed74af38','קָפֶה','קָפֵה','קפה','kafe'),('2b71dd360680','קָפֶה','קָפֵה','קפה','kafe'),('59889865b990','מְשַׂחֵק','מְשָׂחֵק','משחק','mesakhek'),('260ba097bddc','סִמְסִם','סִימְסִים','סמסם','Simsim'),('2166e2192452','אָמָל','אַמַל','אמל','Amal')]
import unicodedata
N=lambda s:unicodedata.normalize('NFC',s)
M={}
for l in open('tts_text/languages/he/manifest_HE.tsv',encoding='utf-8'):
    a=l.rstrip('\n').split('\t');M[a[2]]=a
B={'E':[],'S':[]};out=[]
for k,w,h,p,l in T:
    a=M[k];v='E' if k=='2dd36df0089c' else a[0][3];t=N(a[3]);assert N(w) in t,(k,t)
    for q,z in(('h',h),('p',p),('l',l)):
        B[v].append(t.replace(N(w),z));out.append({'k':k,'w':w,'q':q,'z':z,'v':v,'n':len(B[v]),'t':a[3]})
for v in B:open(f'tts_text/languages/he/HE_{v}TRY1.txt','w',encoding='utf-8').write('\n'.join(B[v])+'\n');print(v,len(B[v]))
json.dump(out,open('tools/listen/try1.json','w'),ensure_ascii=False)
