# Local cartoon mix (2026-12-24). Used while ElevenLabs refuses the mp4 upload: the sandbox places the voice lines at
# STARTS and exports vo.opus as text; this script builds the same piano/pad bed as mix_cartoon.sh, ducks it, -14 LUFS.
# usage: bash tools/cartoon/mix_local.sh silent.mp4 vo.opus out.mp4
V=$1; VO=$2; OUT=$3; W=$(mktemp -d)
T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
ffmpeg -v error -y -i "$VO" -ar 44100 -ac 1 "$W/vo.wav"
python3 - "$T" "$W" <<'PY'
import sys,numpy as np,soundfile as sf
T=float(sys.argv[1]);W=sys.argv[2];sr=44100;n=int(T*sr)+sr
vo=np.zeros(n,np.float32);y,_=sf.read(W+'/vo.wav',dtype='float32');m=min(n,len(y));vo[:m]=y[:m]
out=np.zeros((n,2),np.float32);f=lambda m:440*2**((m-69)/12)
prog=[[57,60,64],[53,57,60],[48,52,55],[55,59,62],[57,60,64],[50,53,57],[52,56,59],[57,60,64]]
bar=4.8;t=np.arange(int(bar*sr))/sr
def pad(ch):
  s=np.zeros_like(t)
  for m in ch:
    for d in (-0.08,0.08):s+=np.sin(2*np.pi*f(m-12)*(1+d/100)*t)*.5+np.sin(2*np.pi*f(m)*(1+d/100)*t)*.18
  return s*np.minimum(1,t/1.6)*np.minimum(1,(bar-t)/1.6)*.05
def piano(m,dur=3.0):
  tt=np.arange(int(dur*sr))/sr;s=sum(np.sin(2*np.pi*f(m)*k*tt)/k**1.6 for k in (1,2,3,4));return (s*np.exp(-tt*2.2)*np.minimum(1,tt/0.008)).astype(np.float32)*.11
i=0;pos=0.0
while pos<T:
  ch=prog[i%8];a=int(pos*sr);p=pad(ch);b=min(n,a+len(p));out[a:b,0]+=p[:b-a];out[a:b,1]+=p[:b-a]
  for j,m in enumerate([ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+12,ch[0]+24,ch[2]+12]):
    if (i+j)%5==4:continue
    s=int((pos+j*0.8)*sr)
    if s>=n:continue
    pn=piano(m);e=min(n,s+len(pn));pan=.35+.3*((j%3)/2);out[s:e,0]+=pn[:e-s]*(1-pan);out[s:e,1]+=pn[:e-s]*pan
  i+=1;pos+=bar
d=int(.33*sr);wet=np.zeros_like(out)
for r,g in ((1,.35),(2,.18),(3,.09)):wet[r*d:]+=out[:-r*d]*g
out+=wet;out/=np.abs(out).max()+1e-9
k=int(.3*sr);cs=np.cumsum(np.concatenate([[0],np.abs(vo)]));env=np.zeros(n,np.float32);env[k//2:n-k//2]=(cs[k:n+1-(k%2)]-cs[:n-k+1-(k%2)])[:n-k//2*2]/k;duck=1-.72*np.clip(env/ (np.percentile(env[env>0],60)+1e-9),0,1)
mus=out*(.22*duck)[:,None]
fade=np.ones(n,np.float32);fi=int(1.5*sr);fo=int(3*sr);fade[:fi]=np.linspace(0,1,fi);fade[-fo:]=np.linspace(1,0,fo)
mix=(mus+vo[:,None]*.9)*fade[:,None]
sf.write(W+'/mix.wav',mix[:int(T*sr)],sr)
PY
ffmpeg -v error -y -i "$V" -i "$W/mix.wav" -af loudnorm=I=-14:TP=-1.5:LRA=11 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 44100 -movflags +faststart "$OUT" && rm -rf "$W" && ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
