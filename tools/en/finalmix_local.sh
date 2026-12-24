# usage: finalmix.sh video.mp4 bed.ogg "CUTS" out.mp4   (local version of mix_promo.sh: sfx+bed, loudnorm)
V=$1; BED=$2; CUTS=$3; OUT=$4; W=$(dirname $OUT)
T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V)
python3 - "$T" "$CUTS" "$OUT.sfx.wav" <<'PY'
import sys,numpy as np,wave
T=float(sys.argv[1]);cuts=[float(x) for x in sys.argv[2].split(',') if x.strip()];sr=44100
out=np.zeros(int(T*sr)+sr,dtype=np.float32);rng=np.random.default_rng(7)
d=int(.42*sr);n=rng.standard_normal(d).astype(np.float32)
f=np.fft.rfft(n);fr=np.fft.rfftfreq(d,1/sr);f*=np.exp(-((fr-2500)/2200)**2);w=np.fft.irfft(f,d).astype(np.float32)
env=np.concatenate([np.linspace(0,1,int(d*.55))**2,np.linspace(1,0,d-int(d*.55))**1.5]).astype(np.float32);w=w*env;w/=np.abs(w).max()+1e-9
for c in cuts:
  s=int(max(0,c-.30)*sr);out[s:s+d]+=w*.22
bd=int(.7*sr);tt=np.arange(bd)/sr;boom=(np.sin(2*np.pi*(110*tt-50*tt*tt))*np.exp(-tt*6)).astype(np.float32);hit=rng.standard_normal(int(.08*sr)).astype(np.float32)*np.linspace(1,0,int(.08*sr))**2
out[int(.03*sr):int(.03*sr)+bd]+=boom*.55;out[int(.03*sr):int(.03*sr)+len(hit)]+=hit*.18
pcm=(np.clip(out,-1,1)*32767).astype(np.int16)
wf=wave.open(sys.argv[3],'wb');wf.setnchannels(1);wf.setsampwidth(2);wf.setframerate(sr);wf.writeframes(pcm.tobytes());wf.close()
PY
ffmpeg -v error -y -i $V -i $BED -i $OUT.sfx.wav -filter_complex "[1:a]aresample=44100,apad,atrim=0:$T[b];[2:a]atrim=0:$T,apad,atrim=0:$T[fx];[b][fx]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aformat=channel_layouts=stereo[a]" -map 0:v -map "[a]" -t $T -c:v copy -c:a aac -b:a 160k -movflags +faststart $OUT && rm $OUT.sfx.wav && ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT
