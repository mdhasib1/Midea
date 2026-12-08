# Run inside the ElevenLabs sandbox (creative_execute_sandbox). Inputs in /workspace/in: video.mp4, voice.mp3 (narrator),
# music.mp3, and for the phone-call skit also voice_a.mp3 (the caller). Put the MIXENV line printed by make_video.py
# in front of this script, e.g.:  export H_AT=0.15 R_AT=2.6 A_AT=3.7 B_AT=6.4 M_AT=9.9;
# Optional voice_h.mp3 = the spoken scroll-stopping hook (narrator voice) played first at H_AT; the ringtone starts at R_AT.
# Caller voice gets a phone-line filter, a ringtone plays while the phone rings, music starts only after the skit
# and stays quiet under the narrator. Without voice_a.mp3 it works like the old single-voice mix.
cd /workspace/in && V=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4) && A=$(ffprobe -v error -show_entries format=duration -of csv=p=0 voice.mp3) && \
if [ -f voice_a.mp3 ]; then : ${A_AT:=1.2} ${B_AT:=4.0} ${M_AT:=7.0}; else A_AT=0; B_AT=0.5; M_AT=0; fi && \
T=$(python3 -c "print(round(max($V, $B_AT+$A+1.5),2))") && PAD=$(python3 -c "print(round(max(0,$T-$V),2))") && \
BMS=$(python3 -c "print(int($B_AT*1000))") && AMS=$(python3 -c "print(int($A_AT*1000))") && MMS=$(python3 -c "print(int($M_AT*1000))") && FO=$(python3 -c "print($T-1.5)") && \
if [ -f voice_a.mp3 ]; then
  EXTRA="-i voice_a.mp3 -f lavfi -i aevalsrc=0.22*sin(2*PI*880*t)*lt(mod(t\,0.5)\,0.18)+0.18*sin(2*PI*1320*t)*gte(mod(t\,0.5)\,0.2)*lt(mod(t\,0.5)\,0.38):s=44100:d=0.95"
  : ${R_AT:=0.1} ${H_AT:=0.15}; RMS=$(python3 -c "print(int($R_AT*1000))"); HMS=$(python3 -c "print(int($H_AT*1000))")
  FC="[3:a]highpass=f=320,lowpass=f=3300,acompressor=threshold=0.1:ratio=3,volume=1.15,adelay=$AMS|$AMS,apad,atrim=0:$T[ca];[4:a]adelay=$RMS|$RMS,apad,atrim=0:$T[ring];[vn][ca]amix=inputs=2:duration=first:normalize=0,asplit=2[vo][sc];"
  if [ -f voice_h.mp3 ]; then
    EXTRA="$EXTRA -i voice_h.mp3"
    FC="[3:a]highpass=f=320,lowpass=f=3300,acompressor=threshold=0.1:ratio=3,volume=1.15,adelay=$AMS|$AMS,apad,atrim=0:$T[ca];[4:a]adelay=$RMS|$RMS,apad,atrim=0:$T[ring];[5:a]volume=1.1,adelay=$HMS|$HMS,apad,atrim=0:$T[hv];[vn][ca][hv]amix=inputs=3:duration=first:normalize=0,asplit=2[vo][sc];"
  fi
  TAIL="[vo][duck][ring]amix=inputs=3:duration=first:normalize=0"
else
  EXTRA=""; FC="[vn]asplit=2[vo][sc];"; TAIL="[vo][duck]amix=inputs=2:duration=first:normalize=0"
fi && \
ffmpeg -v error -y -i video.mp4 -i voice.mp3 -stream_loop -1 -i music.mp3 $EXTRA -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=$PAD[v];[1:a]adelay=$BMS|$BMS,apad,atrim=0:$T[vn];${FC}[2:a]atrim=0:$T,volume=0.12,afade=t=in:d=1,adelay=$MMS|$MMS,apad,atrim=0:$T,afade=t=out:st=$FO:d=1.5[mu];[mu][sc]sidechaincompress=threshold=0.02:ratio=6:attack=20:release=400[duck];${TAIL},loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map "[v]" -map "[a]" -t $T -c:v libx264 -preset veryfast -crf 21 -c:a aac -b:a 160k -movflags +faststart "$OUT/mixed.mp4" && ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/mixed.mp4"
