#!/usr/bin/env python3
"""Piste de bruitages seule (pas de musique) pour un projet vidéo.

Usage : python3 outils/mix-bruitages.py <projet> <durée_s> [vitesse]
(vitesse > 1 : version accélérée, temps divisés, sortie bruitages-x<vitesse>.wav ; les sons ne sont pas déformés)
Lit <projet>/assets/audio/sfx-events.json : [["nom", secondes, volume], ...]
« nom » = un fichier de .claude/skills/media-use/audio/assets/sfx/<nom>.mp3 (licence Pixabay)
         ou <projet>/assets/audio/<nom>.wav (ex. toc-sourd, toc-creux).
Écrit <projet>/assets/audio/bruitages.wav (48 kHz stéréo, limiteur à 0,9).
"""
import json, subprocess, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
proj = (root / sys.argv[1]).resolve(); total = float(sys.argv[2])
speed = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
total /= speed
sfx = root / ".claude/skills/media-use/audio/assets/sfx"
events = json.loads((proj / "assets/audio/sfx-events.json").read_text())
args, chains = [], []
for i, (name, t, vol) in enumerate(events):
    f = proj / "assets/audio" / f"{name}.wav"
    if not f.exists():
        f = sfx / f"{name}.mp3"
    if not f.exists():
        sys.exit(f"bruitage introuvable : {name}")
    args += ["-i", str(f)]
    ms = int(round(t / speed * 1000))
    chains.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms},volume={vol}[a{i}]")
mix = "".join(f"[a{i}]" for i in range(len(events)))
fc = ";".join(chains) + f";{mix}amix=inputs={len(events)}:normalize=0,apad,atrim=0:{total},alimiter=limit=0.9[out]"
out = proj / "assets/audio" / ("bruitages.wav" if speed == 1 else f"bruitages-x{speed:g}.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", fc, "-map", "[out]", "-ar", "48000", str(out)], check=True)
print("ok", out.relative_to(root), len(events), "bruitages")
