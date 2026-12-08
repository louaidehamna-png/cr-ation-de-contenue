#!/usr/bin/env bash
# Assemble la vidéo finale : gabarit fond vert « carton camion » (vidéo d'un créateur, non versionnée)
# incrusté sur le motion design, son d'origine jusqu'à 5,95 s puis nos bruitages, sans musique.
# Usage (depuis la racine du dépôt) : bash carton-camion/assembler.sh <hook_camion.mp4>
# Pré-requis : carton-camion/renders/md.mp4 (npx hyperframes render carton-camion -o carton-camion/renders/md.mp4)
set -euo pipefail
SRC="$1"; P=carton-camion
python3 outils/mix-bruitages.py "$P" 19
# Son : ambiance et bruits du carton d'origine (0 à 5,95 s, fondu court), puis bruitages seuls.
# La musique du gabarit (jingle de fin vers 13,7 s) n'est jamais reprise.
ffmpeg -v error -y -i "$SRC" -i "$P/assets/audio/bruitages.wav" -filter_complex \
"[0:a]atrim=0:5.95,asetpts=N/SR/TB,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=out:st=5.7:d=0.25,apad[o];\
[o][1:a]amix=inputs=2:normalize=0,atrim=0:19,alimiter=limit=0.9[a]" -map "[a]" -ar 48000 "$P/assets/audio/mix.wav"
# Image : gabarit gardé jusqu'à l'image 401 (13,37 s, la carte de fin du créateur est retirée),
# traversée du carton de 12,9 à 13,37 s (zoom centré sur y=1146 : la bande verte 498-1584 remplit l'écran),
# vert #02EF04 détouré, motion design dessous, puis en plein écran.
ffmpeg -v error -y -i "$P/renders/md.mp4" -i "$SRC" -i "$P/assets/audio/mix.wav" -filter_complex \
"[1:v]trim=end_frame=402,setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,\
zoompan=z='if(lt(on,387),1,1+0.85*pow(min(1,(on-387)/13),2))':x='540-540/zoom':y='1146-1146/zoom':d=1:s=1080x1920:fps=30,\
chromakey=0x02EF04:0.17:0.06,format=gbrap,despill=type=green:mix=0.6:expand=0.1[k];\
[0:v][k]overlay=0:0:eof_action=pass,format=yuv420p[v]" \
-map "[v]" -map 2:a -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart -t 19 \
"$P/renders/carton-camion.mp4"
echo "ok $P/renders/carton-camion.mp4"
