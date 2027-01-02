# 2 Jan 2027: written Arabic (voice Charon), zip ARW001 unpacked in a folder -> audio/languages/ar/<key>.mp3; the key is that of the line in tts_text/languages/ar/AR_001.txt
import sys,glob,re,os,subprocess,hashlib
L=open(f'tts_text/languages/ar/AR_{sys.argv[2]}.txt',encoding='utf-8').read().split('\n');os.makedirs('audio/languages/ar',exist_ok=True);n=0
F='silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.1,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse,asetpts=N/SR/TB'
for f in glob.glob(sys.argv[1]+'/*.mp3'):
    i=int(re.search(r'_(\d+)_',os.path.basename(f))[1]);t=' '.join(L[i-1].split());k=hashlib.sha1(t.encode()).hexdigest()[:12];d=f'audio/languages/ar/{k}.mp3'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',F,'-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','48k',d]);s=os.path.getsize(d)*8/48000;c=len(re.sub('[\u064b-\u0652]','',t));n+=1
    if s>1.5+.16*c or s<.03*c:print('odd',i,round(s,1),t)
print(n)
