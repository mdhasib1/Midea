# Promo style (owner's chosen style 2026-12-12). Run in the ElevenLabs sandbox. Inputs in /workspace/in: video.mp4,
# voice.mp3, music.mp3. Put the CUTS line printed by render.js in front, e.g.:  export CUTS="4.19,6.08,8.04";
# Adds an impact boom at 0 s (scroll-stopping hook) and a short whoosh at every cut, music a bit livelier than the calm style but still ducked under the voice.
cd /workspace/in && T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4) && FO=$(python3 -c "print(round($T-2.5,2))") && \
python3 - "$T" "$CUTS" <<'PY'
import sys,numpy as np,soundfile as sf
T=float(sys.argv[1]);cuts=[float(x) for x in sys.argv[2].split(',') if x.strip()];sr=44100
out=np.zeros(int(T*sr)+sr,dtype=np.float32);rng=np.random.default_rng(7)
d=int(.42*sr);n=rng.standard_normal(d).astype(np.float32)
f=np.fft.rfft(n);fr=np.fft.rfftfreq(d,1/sr);f*=np.exp(-((fr-2500)/2200)**2);w=np.fft.irfft(f,d).astype(np.float32)
env=np.concatenate([np.linspace(0,1,int(d*.55))**2,np.linspace(1,0,d-int(d*.55))**1.5]).astype(np.float32);w=w*env;w/=np.abs(w).max()+1e-9
for c in cuts:
  s=int(max(0,c-.30)*sr);out[s:s+d]+=w*.22
bd=int(.7*sr);tt=np.arange(bd)/sr;boom=(np.sin(2*np.pi*(110*tt-50*tt*tt))*np.exp(-tt*6)).astype(np.float32);hit=rng.standard_normal(int(.08*sr)).astype(np.float32)*np.linspace(1,0,int(.08*sr))**2
out[int(.03*sr):int(.03*sr)+bd]+=boom*.55;out[int(.03*sr):int(.03*sr)+len(hit)]+=hit*.18
sf.write('/workspace/sfx.wav',out,sr)
PY
ffmpeg -v error -y -i video.mp4 -i voice.mp3 -stream_loop -1 -i music.mp3 -i /workspace/sfx.wav -filter_complex "[1:a]adelay=1000|1000,apad,atrim=0:$T,asplit=2[vo][sc];[2:a]atrim=0:$T,volume=0.17,afade=t=in:d=0.5,afade=t=out:st=$FO:d=2.5[mu];[mu][sc]sidechaincompress=threshold=0.02:ratio=5:attack=20:release=350[duck];[3:a]atrim=0:$T,apad,atrim=0:$T[fx];[vo][duck][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map 0:v -map "[a]" -t $T -c:v copy -c:a aac -b:a 192k -movflags +faststart "$OUT/mixed.mp4" && ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/mixed.mp4"
