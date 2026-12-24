# 24 Dec 2026: NaturalReader zips ARPBnnn.zip (Separate Files, Filename + Index + Speaker) -> audio/languages/arp/<key>.mp3
# Silence at both ends trimmed (-45 dB), 0.1 s kept, mono 24 kHz 48 kbps. Key from tts_text/languages/arp/manifest_ARP.tsv.
import sys, os, re, zipfile, subprocess, tempfile, glob
from concurrent.futures import ThreadPoolExecutor
man = {}
for line in open('tts_text/languages/arp/manifest_ARP.tsv', encoding='utf-8'):
    b, i, k, t = line.rstrip('\n').split('\t'); man[(b.replace('_', ''), int(i))] = k
os.makedirs('audio/languages/arp', exist_ok=True)
def one(job):
    src, dst = job
    flt = 'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.1,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,areverse'
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', flt, '-ac', '1', '-ar', '24000', '-c:a', 'libmp3lame', '-b:a', '48k', dst])
    return r.returncode
for z in sys.argv[1:]:
    tmp = tempfile.mkdtemp(); zipfile.ZipFile(z).extractall(tmp); jobs = []
    for f in glob.glob(tmp + '/*.mp3'):
        m = re.match(r'(ARPB\d{3})_(\d+)_', os.path.basename(f))
        if not m: continue
        k = man.get((m.group(1), int(m.group(2))))
        if k: jobs.append((f, f'audio/languages/arp/{k}.mp3'))
    with ThreadPoolExecutor(4) as ex: bad = sum(1 for r in ex.map(one, jobs) if r)
    exp = sum(1 for (b, i) in man if b == os.path.basename(z)[:7])
    print(os.path.basename(z), len(jobs), 'of', exp, 'bad', bad)
