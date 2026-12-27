# 24 Dec 2026: NaturalReader zips HEE###.zip (Enceladus) and HES###.zip (Sulafat) -> audio/languages/he/<first two hex digits>/<key>.mp3
# Same treatment as process_arp.py. Prints the clips of an odd length: they are left out and listed in tools/he_redo.tsv (batch, line, key, seconds, text).
import sys,os,re,zipfile,subprocess,tempfile,glob,shutil
from concurrent.futures import ThreadPoolExecutor
man={}
for line in open('tts_text/languages/he/manifest_HE.tsv',encoding='utf-8'):
    b,i,k,t=line.rstrip('\n').split('\t');man[(b.replace('_',''),int(i))]=(k,t)
FLT='silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.1,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse,asetpts=N/SR/TB'
def one(job):
    src,dst,b,i,k,t=job;os.makedirs(os.path.dirname(dst),exist_ok=True)
    r=subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af',FLT,'-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','48k',dst]).returncode
    d=os.path.getsize(dst)*8/48000 if os.path.exists(dst) else 0
    n=len(re.sub('[\u0591-\u05c7]','',t))
    if r or d<0.35 or d>1.3+0.16*n or d<0.028*n:
        if os.path.exists(dst):os.remove(dst)
        return (b,i,k,d,t)
R=[]
for z in sys.argv[1:]:
    tmp=tempfile.mkdtemp();zipfile.ZipFile(z).extractall(tmp);jobs=[]
    B=re.match(r'HE[ES]\d{3,4}',os.path.basename(z)).group(0)
    for f in glob.glob(tmp+'/*.mp3'):
        m=re.match(r'(HE[ES]\d{3,4})_(\d+)_',os.path.basename(f))
        if m and (m.group(1),int(m.group(2))) in man:
            k,t=man[(m.group(1),int(m.group(2)))];jobs.append((f,f'audio/languages/he/{k[:2]}/{k}.mp3',m.group(1),int(m.group(2)),k,t))
    with ThreadPoolExecutor(4) as ex:o=[x for x in ex.map(one,jobs) if x]
    R+=o;exp=sum(1 for b,_ in man if b==B);shutil.rmtree(tmp)
    print(os.path.basename(z),len(jobs),'of',exp,'odd',len(o),'' if len(jobs)==exp else 'MISSING')
if R:
    open('tools/he_redo.tsv','a',encoding='utf-8').write(''.join(f'{b}\t{i}\t{k}\t{d:.2f}\t{t}\n' for b,i,k,d,t in R))
