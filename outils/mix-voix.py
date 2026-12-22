#!/usr/bin/env python3
"""Cale une animation sur la voix off, puis mixe voix + bruitages (pas de musique).

Usage : python3 outils/mix-voix.py <projet>
Lit <projet>/assets/audio/recalage.json :
  {"offset": 0.1, "total": 19.7, "keys": [[temps_animation, temps_final], ...]}
  - la voix (assets/audio/voix.mp3, ElevenLabs) démarre à « offset » ;
  - chaque paire relie un repère de l'animation au mot de la voix qui lui correspond (temps final) ;
    entre deux repères, le temps est étiré ou resserré de façon linéaire.
Fait trois choses :
  1. réécrit le bloc RECALAGE de index.html (une timeline maître qui pilote la timeline d'origine) ;
  2. recale les bruitages (assets/audio/sfx-events.json, en temps d'animation) sur le temps final ;
  3. écrit assets/audio/mix.wav (voix + bruitages à 55 %, limiteur 0,9) et l'utilise dans index.html.
"""
import json, re, subprocess, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
proj = (root / sys.argv[1]).resolve()
cfg = json.loads((proj / "assets/audio/recalage.json").read_text())
K, total, off = cfg["keys"], float(cfg["total"]), float(cfg["offset"])
assert all(K[i][0] < K[i + 1][0] and K[i][1] < K[i + 1][1] for i in range(len(K) - 1)), "repères non croissants"

def remap(t):
    for (a0, f0), (a1, f1) in zip(K, K[1:]):
        if t <= a1:
            return f0 + (max(t, a0) - a0) * (f1 - f0) / (a1 - a0)
    return K[-1][1] + (t - K[-1][0])

# 1. index.html
html = proj / "index.html"; s = html.read_text()
block = ("/*RECALAGE*/var K=" + json.dumps(K) + ",M=gsap.timeline({paused:true});M.to({},{duration:" + str(total) + "},0);"
         "for(var i=0;i<K.length-1;i++)M.fromTo(tl,{time:K[i][0]},{time:K[i+1][0],duration:K[i+1][1]-K[i][1],ease:\"none\",immediateRender:false},K[i][1]);"
         "window.__timelines.main=M;M.seek(0);/*FIN-RECALAGE*/")
if "/*RECALAGE*/" in s:
    s = re.sub(r"/\*RECALAGE\*/.*?/\*FIN-RECALAGE\*/", lambda m: block, s, flags=re.S)
else:
    anchor = 'window.__timelines["main"]=tl;tl.seek(0);'
    assert s.count(anchor) == 1, "ancre introuvable"
    s = s.replace(anchor, anchor + "\n" + block)
s = re.sub(r'data-duration="[\d.]+"', f'data-duration="{total}"', s)
s = s.replace('src="assets/audio/bruitages.wav"', 'src="assets/audio/mix.wav"')
html.write_text(s)

# 2 + 3. mix
sfx = root / ".claude/skills/media-use/audio/assets/sfx"
events = json.loads((proj / "assets/audio/sfx-events.json").read_text())
args = ["-i", str(proj / "assets/audio/voix.mp3")]
ms = int(off * 1000)
chains = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms},volume=1.0[v]"]
for i, (name, t, vol) in enumerate(events, start=1):
    f = proj / "assets/audio" / f"{name}.wav"
    f = f if f.exists() else sfx / f"{name}.mp3"
    args += ["-i", str(f)]
    d = int(round(remap(t) * 1000))
    chains.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={d}|{d},volume={vol * 0.55:.3f}[a{i}]")
mix = "[v]" + "".join(f"[a{i}]" for i in range(1, len(events) + 1))
fc = ";".join(chains) + f";{mix}amix=inputs={len(events) + 1}:normalize=0,apad,atrim=0:{total},alimiter=limit=0.9[out]"
out = proj / "assets/audio/mix.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", fc, "-map", "[out]", "-ar", "48000", str(out)], check=True)
print("ok", proj.name, "durée", total, "s,", len(events), "bruitages recalés")
