# zips <Name>a1.zip, <Name>h1.zip (tools/people_batches.py) -> audio/languages/arpv/<k>/<key>.mp3 and audio/languages/he/<kk>/<key>.mp3 (they take the place of the older recording)
import sys,os,re,zipfile,subprocess,tempfile,glob
M={}
for l in open('tts_text/languages/people/people.tsv',encoding='utf-8'):
    f,i,g,k,t=l.rstrip('\n').split('\t');M[f.replace('_',''),int(i)]=(g,k,t)
F='silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.1,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse'
for z in sys.argv[1:]:
    n=os.path.basename(z)[:-4];d=tempfile.mkdtemp();zipfile.ZipFile(z).extractall(d);c=0
    for f in glob.glob(d+'/*.mp3'):
        i=int(re.search(r'_(\d+)_',os.path.basename(f))[1]);g,k,t=M[n,i];o=f'audio/languages/arpv/{k[0]}/{k}.mp3' if g=='arp' else f'audio/languages/he/{k[:2]}/{k}.mp3'
        os.makedirs(os.path.dirname(o),exist_ok=True);subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',F,'-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','48k',o],check=True);c+=1
        s=os.path.getsize(o)*8/48000;m=len(re.sub('[\u0591-\u05c7\u064b-\u0652]','',t))
        if s<.028*m or s>1.5+.19*m:print('  odd',n,i,round(s,1),t)
    print(n,c,'of',sum(1 for a,_ in M if a==n))
