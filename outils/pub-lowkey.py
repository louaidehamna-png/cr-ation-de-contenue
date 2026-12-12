#!/usr/bin/env python3
"""Pub « low-key » (skill etagere-murale-video-ad) : photos produit en Ken Burns sur fond brun profond,
texte blanc Inter, grain léger, transitions douces (fondu + glissé latéral). Voix off seule, pas de musique.

Usage : python3 outils/pub-lowkey.py <projet>
Lit <projet>/spec.json, écrit <projet>/index.html (1080x1920, timeline "main").
Les temps de spec.json sont ceux de la voix (timestamps ElevenLabs) ; "offset" les décale dans la vidéo.

spec.json :
{ "offset": 0.4, "duration": 19.6,
  "scenes": [ {"t": 0, "photo": "x.jpg", "pan": [0.15, 0.45], "zoom": [1.12, 1.0]}  (pan = position 0..1 du cadrage)
              {"t": 4, "cut": "cut-x.png", "h": 1050} ],             (produit détouré sous une lumière chaude)
  "end": 14.1,                                                         (début de la carte de fin)
  "texts": [ ["sub", [["Une", 0.0], ["étagère", 0.2], ...], out, top?]  (sous-titre mot à mot)
             ["name", "Étagère arche en bois", in, out]
             ["chip", "Bois", in, out, row]                            (étiquettes, row 0..3)
             ["price", "à partir de", "34,90 €", in, out]
             ["ship", "Livraison offerte en France", in, out] ],
  "brand": [["Des", 13.68], ...] }                                     (phrase de marque, carte de fin)
"""
import json, sys, html
from pathlib import Path

proj = Path(sys.argv[1]); S = json.loads((proj / "spec.json").read_text())
O = S["offset"]; D = S["duration"]; E = S["end"] + O
esc = html.escape

scenes_html, js = [], []
sc = S["scenes"]
for i, s in enumerate(sc):
    t0 = s["t"] + O if i else 0
    t1 = (sc[i + 1]["t"] + O) if i + 1 < len(sc) else E
    dur = t1 - t0 + 0.7
    sid = f"s{i}"
    if "photo" in s:
        p0, p1 = s.get("pan", [0.5, 0.5]); z0, z1 = s.get("zoom", [1.1, 1.0])
        # image carrée 1920x1920 : décalage horizontal possible de 0 à -840 px
        scenes_html.append(f'<div class="sc" id="{sid}"><img class="ph" src="assets/img/{s["photo"]}" alt=""/><div class="vig"></div></div>')
        js.append(f'tl.fromTo("#{sid} .ph",{{x:{-840*p0:.0f},scale:{z0}}},{{x:{-840*p1:.0f},scale:{z1},duration:{dur:.2f},ease:"none",immediateRender:false}},{t0:.2f});')
    else:
        h = s.get("h", 1000)
        scenes_html.append(f'<div class="sc cutsc" id="{sid}"><div class="spot"></div><img class="cut" src="assets/img/{s["cut"]}" style="height:{h}px" alt=""/></div>')
        js.append(f'tl.fromTo("#{sid} .cut",{{scale:1,y:30}},{{scale:1.07,y:-20,duration:{dur:.2f},ease:"none",immediateRender:false}},{t0:.2f});')
    if i:  # fondu + glissé latéral doux
        js.append(f'gsap.set("#{sid}",{{opacity:0}});tl.fromTo("#{sid}",{{opacity:0,x:70}},{{opacity:1,x:0,duration:.6,ease:"power2.out",immediateRender:false}},{t0-0.3:.2f});')
    if i + 1 < len(sc):
        js.append(f'tl.to("#{sid}",{{x:-50,duration:.6,ease:"power2.in"}},{t1-0.3:.2f});')

texts_html = []
for k, tx in enumerate(S["texts"]):
    kind = tx[0]; tid = f"x{k}"
    if kind == "sub":
        words, out = tx[1], tx[2] + O
        top = tx[3] if len(tx) > 3 else 1180  # option : hauteur de la ligne
        spans = " ".join(f'<span id="{tid}w{j}">{esc(w)}</span>' for j, (w, _) in enumerate(words))
        texts_html.append(f'<div class="sub" id="{tid}" style="top:{top}px">{spans}</div>')
        for j, (w, t) in enumerate(words):
            js.append(f'gsap.set("#{tid}w{j}",{{opacity:0,y:24}});tl.to("#{tid}w{j}",{{opacity:1,y:0,duration:.28,ease:"power2.out"}},{t+O-0.04:.2f});')
        js.append(f'tl.to("#{tid}",{{opacity:0,y:-20,duration:.3,ease:"power2.in"}},{out:.2f});')
    elif kind == "name":
        texts_html.append(f'<div class="name" id="{tid}"><i></i>{esc(tx[1])}</div>')
        js.append(f'gsap.set("#{tid}",{{opacity:0,x:-30}});tl.to("#{tid}",{{opacity:1,x:0,duration:.4,ease:"power2.out"}},{tx[2]+O:.2f});')
        js.append(f'gsap.set("#{tid} i",{{scaleX:0}});tl.to("#{tid} i",{{scaleX:1,duration:.5,ease:"power2.out"}},{tx[2]+O:.2f});')
        js.append(f'tl.to("#{tid}",{{opacity:0,duration:.3}},{tx[3]+O:.2f});')
    elif kind == "chip":
        row = tx[4] if len(tx) > 4 else 0
        texts_html.append(f'<div class="chip" id="{tid}" style="top:{1240+row*112}px">{esc(tx[1])}</div>')
        js.append(f'gsap.set("#{tid}",{{opacity:0,x:-40}});tl.to("#{tid}",{{opacity:1,x:0,duration:.4,ease:"power3.out"}},{tx[2]+O:.2f});')
        js.append(f'tl.to("#{tid}",{{opacity:0,x:30,duration:.3,ease:"power2.in"}},{tx[3]+O:.2f});')
    elif kind == "price":
        texts_html.append(f'<div class="price" id="{tid}"><small>{esc(tx[1])}</small><b>{esc(tx[2])}</b></div>')
        js.append(f'gsap.set("#{tid} small",{{opacity:0,y:20}});tl.to("#{tid} small",{{opacity:1,y:0,duration:.3,ease:"power2.out"}},{tx[3]+O-0.25:.2f});')
        js.append(f'gsap.set("#{tid} b",{{opacity:0,y:40}});tl.to("#{tid} b",{{opacity:1,y:0,duration:.45,ease:"power3.out"}},{tx[3]+O:.2f});')
        js.append(f'tl.to("#{tid}",{{opacity:0,y:-20,duration:.3}},{tx[4]+O:.2f});')
    elif kind == "ship":
        texts_html.append(f'<div class="ship" id="{tid}">{esc(tx[1])}<i></i></div>')
        js.append(f'gsap.set("#{tid}",{{opacity:0,y:20}});tl.to("#{tid}",{{opacity:1,y:0,duration:.35,ease:"power2.out"}},{tx[2]+O:.2f});')
        js.append(f'gsap.set("#{tid} i",{{scaleX:0}});tl.to("#{tid} i",{{scaleX:1,duration:.6,ease:"power2.out"}},{tx[2]+O+0.3:.2f});')
        js.append(f'tl.to("#{tid}",{{opacity:0,duration:.3}},{tx[3]+O:.2f});')

brand = " ".join(f'<span id="b{j}">{esc(w)}</span>' for j, (w, _) in enumerate(S["brand"]))
for j, (w, t) in enumerate(S["brand"]):
    js.append(f'gsap.set("#b{j}",{{opacity:0,y:20}});tl.to("#b{j}",{{opacity:1,y:0,duration:.3,ease:"power2.out"}},{t+O-0.04:.2f});')
js.append(f'gsap.set("#end",{{opacity:0}});tl.to("#end",{{opacity:1,duration:.6,ease:"power1.inOut"}},{E-0.3:.2f});')
js.append(f'tl.fromTo("#endin",{{scale:1}},{{scale:1.06,duration:{D-E+0.3:.2f},ease:"none",immediateRender:false}},{E-0.3:.2f});')
js.append(f'gsap.set("#elogo",{{opacity:0,scale:.85}});tl.to("#elogo",{{opacity:1,scale:1,duration:.6,ease:"power2.out"}},{E-0.1:.2f});')
js.append(f'gsap.set("#eline",{{scaleX:0}});tl.to("#eline",{{scaleX:1,duration:.7,ease:"power2.out"}},{E+0.4:.2f});')
lastb = S["brand"][-1][1] + O
js.append(f'gsap.set("#eurl",{{opacity:0,y:16}});tl.to("#eurl",{{opacity:1,y:0,duration:.4,ease:"power2.out"}},{min(lastb+0.5, D-1.2):.2f});')
# grain : la texture bouge 12 fois par seconde
n = int(D * 12)
js.append(f'for(var g=0;g<{n};g++)tl.set("#grain",{{backgroundPosition:((g*73)%256)+"px "+((g*151)%256)+"px"}},g/12);')

page = f"""<!doctype html>
<html lang="fr"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script>
<!-- Généré par outils/pub-lowkey.py depuis spec.json : modifier spec.json puis relancer. -->
<style>
@font-face{{font-family:"I";font-weight:400;src:url("assets/fonts/Inter-Medium.otf") format("opentype")}}
@font-face{{font-family:"I";font-weight:600;src:url("assets/fonts/Inter-SemiBold.otf") format("opentype")}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#3A2F2A}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"I",sans-serif;color:#fff;background:#3A2F2A}}
.sc{{position:absolute;inset:0;overflow:hidden;background:#3A2F2A}}
.ph{{position:absolute;left:0;top:0;width:1920px;height:1920px;object-fit:cover;transform-origin:50% 50%;
  filter:brightness(.74) contrast(1.06) saturate(.88) sepia(.12)}}
.vig{{position:absolute;inset:0;background:radial-gradient(120% 75% at 50% 42%,rgba(44,36,32,0) 40%,rgba(44,36,32,.75) 100%)}}
.spot{{position:absolute;inset:0;background:radial-gradient(60% 40% at 50% 40%,#6E5848 0%,#4A3C34 45%,#2C2420 100%)}}
.cut{{position:absolute;left:50%;top:760px;filter:drop-shadow(0 40px 50px rgba(0,0,0,.45)) brightness(.95)}}
.cutsc .cut{{translate:-50% -50%;transform:none}}
#shade{{position:absolute;left:0;right:0;bottom:0;height:1000px;background:linear-gradient(to top,rgba(28,22,19,.92) 0%,rgba(28,22,19,.7) 45%,rgba(28,22,19,0) 100%)}}
.sub{{position:absolute;left:80px;right:80px;top:1180px;font:600 80px/1.12 "I";letter-spacing:-.01em}}
.sub span{{display:inline-block}}
.name{{position:absolute;left:80px;top:1130px;font:400 36px/1 "I";letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.8)}}
.name i{{display:inline-block;width:70px;height:2px;background:rgba(255,255,255,.8);vertical-align:middle;margin-right:22px;transform-origin:0 50%}}
.chip{{position:absolute;left:80px;font:400 50px/1 "I";padding:20px 34px;border:2px solid rgba(255,255,255,.75);border-radius:60px}}
.price{{position:absolute;left:80px;top:1190px}}
.price small{{display:block;font:400 40px/1 "I";color:rgba(255,255,255,.8);margin-bottom:14px}}
.price b{{display:block;font:600 170px/1 "I";letter-spacing:-.02em}}
.ship{{position:absolute;left:80px;top:1440px;font:400 46px/1 "I"}}
.ship i{{display:block;height:2px;margin-top:16px;background:rgba(255,255,255,.75);transform-origin:0 50%}}
#end{{position:absolute;inset:0;background:radial-gradient(70% 45% at 50% 42%,#4A3C34 0%,#3A2F2A 55%,#2C2420 100%)}}
#endin{{position:absolute;inset:0;transform-origin:50% 45%}}
#elogo{{position:absolute;left:450px;top:560px;width:180px;height:180px;border-radius:24px}}
#bphrase{{position:absolute;left:90px;right:90px;top:840px;text-align:center;font:600 64px/1.2 "I"}}
#bphrase span{{display:inline-block}}
#eline{{position:absolute;left:440px;width:200px;top:1150px;height:2px;background:rgba(255,255,255,.6);transform-origin:50% 50%}}
#eurl{{position:absolute;left:0;right:0;top:1200px;text-align:center;font:400 44px/1 "I";letter-spacing:.04em;color:rgba(255,255,255,.85)}}
#grain{{position:absolute;inset:0;background:url("assets/img/grain.png");opacity:.09;mix-blend-mode:overlay;pointer-events:none}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
{''.join(scenes_html)}
<div id="shade"></div>
{''.join(texts_html)}
<div id="end"><div id="endin"><img id="elogo" src="assets/img/logo.png" alt=""/><div id="bphrase">{brand}</div><div id="eline"></div><div id="eurl">etageres-murales.fr</div></div></div>
<div id="grain"></div>
</div>
<script>
(function(){{
var tl=gsap.timeline({{paused:true}});tl.to({{}},{{duration:{D}}},0);
{chr(10).join(js)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;tl.seek(0);
}})();
</script></body></html>
"""
(proj / "index.html").write_text(page)
print("ok", proj / "index.html", len(js), "lignes d'animation")
