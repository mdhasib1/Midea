# Story mix (owner 2026-12-15). Run in the ElevenLabs sandbox. Inputs in /workspace/in: video.mp4, voice.mp3.
# Makes a soft, sad procedural music bed (A-minor piano + warm pad + faint rain/air), no music credits used,
# ducks it under the narrator (voice starts at 1.0 s), loudness -14 LUFS, writes $OUT/mixed.mp4.
cd /workspace/in && T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4) && \
python3 - "$T" <<'PY'
import sys,numpy as np,soundfile as sf
T=float(sys.argv[1]);sr=44100;n=int(T*sr)+sr;out=np.zeros((n,2),np.float32);rng=np.random.default_rng(3)
f=lambda m:440*2**((m-69)/12)
prog=[[57,60,64],[53,57,60],[48,52,55],[55,59,62],[57,60,64],[50,53,57],[52,56,59],[57,60,64]]  # Am F C G Am Dm E Am
bar=4.8;t=np.arange(int(bar*sr))/sr
def pad(ch):
  s=np.zeros_like(t)
  for m in ch:
    for d in (-0.08,0.08):s+=np.sin(2*np.pi*f(m-12)*(1+d/100)*t)*.5+np.sin(2*np.pi*f(m)*(1+d/100)*t)*.18
  env=np.minimum(1,t/1.6)*np.minimum(1,(bar-t)/1.6);return s*env*.05
def piano(m,dur=3.0):
  tt=np.arange(int(dur*sr))/sr;s=sum(np.sin(2*np.pi*f(m)*k*tt)/k**1.6 for k in (1,2,3,4))
  return (s*np.exp(-tt*2.2)*np.minimum(1,tt/0.008)).astype(np.float32)*.11
i=0;pos=0.0
while pos<T:
  ch=prog[i%len(prog)];a=int(pos*sr);p=pad(ch);b=min(n,a+len(p));out[a:b,0]+=p[:b-a];out[a:b,1]+=p[:b-a]
  notes=[ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+12,ch[0]+24,ch[2]+12]
  for j,m in enumerate(notes):
    if (i+j)%5==4:continue
    s=int((pos+j*0.8)*sr)
    if s>=n:continue
    pn=piano(m);e=min(n,s+len(pn));pan=.35+.3*((j%3)/2)
    out[s:e,0]+=pn[:e-s]*(1-pan);out[s:e,1]+=pn[:e-s]*pan
  i+=1;pos+=bar
air=rng.standard_normal((n,2)).astype(np.float32);k=np.ones(200)/200
air=np.stack([np.convolve(air[:,c],k,'same') for c in (0,1)],1)*.05
out+=air
d=int(.33*sr);wet=np.zeros_like(out)
for r,g in ((1,.35),(2,.18),(3,.09)):wet[r*d:]+=out[:-r*d]*g
out=out+wet
fade=np.ones(n,np.float32);fi=int(2*sr);fo=int(4*sr);fade[:fi]=np.linspace(0,1,fi);fade[-fo:]=np.linspace(1,0,fo)
out*=fade[:,None];out/=np.abs(out).max()+1e-9;out*=.6
sf.write('/workspace/music.wav',out[:int(T*sr)],sr)
PY
ffmpeg -v error -y -i video.mp4 -i voice.mp3 -i /workspace/music.wav -filter_complex "[1:a]adelay=1000|1000,apad,atrim=0:$T,asplit=2[vo][sc];[2:a]volume=0.55[mu];[mu][sc]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=500[duck];[vo][duck]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map 0:v -map "[a]" -t $T -c:v copy -c:a aac -b:a 192k -movflags +faststart "$OUT/mixed.mp4" && ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/mixed.mp4"
