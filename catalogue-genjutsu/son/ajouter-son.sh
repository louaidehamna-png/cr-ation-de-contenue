#!/usr/bin/env bash
# Pose les bruitages (sans musique) sur la vidéo sortie de Genjutsu.
# Usage : bash son/ajouter-son.sh <video-genjutsu.mp4> [sortie.mp4]
# Tout son d'origine de la vidéo (musique comprise) est retiré.
set -euo pipefail
IN="$1"; OUT="${2:-${IN%.*}-bruitages.mp4}"
DIR="$(cd "$(dirname "$0")" && pwd)"
ffmpeg -y -i "$IN" -i "$DIR/bruitages.wav" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -shortest "$OUT"
echo "OK : $OUT"
