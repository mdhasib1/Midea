# Cartoon voice analysis (2026-12-16). Run in the ElevenLabs sandbox with the line voices passed as inputs named
# l01.mp3, l02.mp3 ... (one per episode line id). Copies them to /workspace/v/ (mix_cartoon.sh reads them there, so
# reuse the same session_id for the mix) and prints one JSON line: {"1":{"dur":12.24,"env":"0011..."},...}
# env = loudness per 80 ms (12.5 Hz) as digits 0-9 for lip-sync; dur = seconds with trailing silence trimmed.
mkdir -p /workspace/v && cp /workspace/in/l*.mp3 /workspace/v/ && cd /workspace && python3 - <<'PY'
import glob,json,re,numpy as np,librosa
out={}
for f in sorted(glob.glob('/workspace/v/l*.mp3')):
  i=int(re.findall(r'l(\d+)\.mp3',f)[0]);y,sr=librosa.load(f,sr=22050,mono=True)
  hop=int(sr*0.08);n=max(1,len(y)//hop);rms=np.array([np.sqrt(np.mean(y[k*hop:(k+1)*hop]**2)+1e-12) for k in range(n)])
  ref=np.percentile(rms,95)+1e-9;d=np.clip(np.round(rms/ref*9),0,9).astype(int)
  last=n-1
  while last>0 and d[last]<1:last-=1
  end=min(n,last+4);out[str(i)]={'dur':round(end*0.08,2),'env':''.join(map(str,d[:end]))}
print(json.dumps(out))
PY
