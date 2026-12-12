import sys
from pathlib import Path
here=Path(__file__).parent
BELL='''<svg viewBox="0 0 300 330" class="bell"><g>
<circle cx="150" cy="30" r="20" fill="none" stroke="{st}" stroke-width="{sw}"/>
<path d="M150 50 C90 50 72 110 70 170 C68 220 52 245 30 258 L270 258 C248 245 232 220 230 170 C228 110 210 50 150 50 Z" fill="{fill}" stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"/>
<path d="M112 92 C98 120 94 150 94 190" fill="none" stroke="{hl}" stroke-width="12" stroke-linecap="round"/>
<rect x="22" y="252" width="256" height="30" rx="15" fill="{lip}" stroke="{st}" stroke-width="{sw}"/>
<ellipse cx="150" cy="304" rx="30" ry="20" fill="{clap}" stroke="{st}" stroke-width="{sw}"/>
</g></svg>'''
ARCS='''<svg viewBox="0 0 600 400" class="arcs"><g fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round">
<path d="M90 120 C60 170 60 230 90 280"/><path d="M45 85 C5 160 5 240 45 315"/>
<path d="M510 120 C540 170 540 230 510 280"/><path d="M555 85 C595 160 595 240 555 315"/></g></svg>'''
def panel(c):
    rows=""
    for i in range(4):
        trip = i==2
        rows+=f'''<div class="brk {'trip' if trip else ''}"><div class="lev"></div></div>'''
    return f'<div class="panel">{rows}</div>'
CSS='''@font-face{font-family:G;font-weight:500;src:url(../assets/fonts/Geist-Medium.woff2)}
@font-face{font-family:G;font-weight:700;src:url(../assets/fonts/Geist-Bold.woff2)}
@font-face{font-family:G;font-weight:900;src:url(../assets/fonts/Geist-Black.woff2)}
@font-face{font-family:M;font-weight:700;src:url(../assets/fonts/GeistMono-Bold.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:G}
.h{position:absolute;left:70px;right:70px;text-align:center;font:900 112px/1.0 G;letter-spacing:-.03em;text-transform:uppercase}
.bell{position:absolute;width:420px;height:462px;left:330px;top:720px;overflow:visible}
.arcs{position:absolute;width:840px;height:560px;left:120px;top:690px}
.stk{position:absolute;padding:16px 30px;font:700 46px/1 M;border-radius:14px;white-space:nowrap}
.brand{position:absolute;left:0;right:0;top:1500px;text-align:center;font:700 40px/1 G;letter-spacing:.02em}
.panel{position:absolute;left:150px;top:700px;width:500px;height:560px;border-radius:28px;display:grid;grid-template-columns:1fr 1fr;gap:26px;padding:40px}
.brk{position:relative;border-radius:16px}
.lev{position:absolute;left:50%;top:22%;width:64px;height:110px;margin-left:-32px;border-radius:12px}
.trip .lev{top:48%}
.small{position:absolute;width:280px;height:308px;left:700px;top:860px;overflow:visible}
'''
def page(style,frame):
    if style=="neon":
        G="#4ADE80";bg="background:radial-gradient(circle at 50% 50%,rgba(74,222,128,.16),transparent 55%),linear-gradient(rgba(250,250,250,.04) 2px,transparent 2px) 0 0/60px 60px,linear-gradient(90deg,rgba(250,250,250,.04) 2px,transparent 2px) 0 0/60px 60px,#111113;color:#FAFAFA"
        bell=BELL.format(st=G,sw=9,fill="#1A1A1D",hl="rgba(74,222,128,.35)",lip="#1A1A1D",clap="#1A1A1D")
        glow="filter:drop-shadow(0 0 18px rgba(74,222,128,.7)) drop-shadow(0 0 50px rgba(74,222,128,.35))"
        acc=f"background:linear-gradient(90deg,#4ADE80,#22C55E,#10B981);-webkit-background-clip:text;color:transparent"
        stk=f"background:#1A1A1D;color:{G};border:3px solid {G};box-shadow:0 0 24px rgba(74,222,128,.45)"
        arcs=ARCS.format(c=G); pnl="background:#1A1A1D;border:4px solid #2A2A2E;box-shadow:0 0 40px rgba(0,0,0,.6)"
        brk="background:#111113;border:3px solid #2A2A2E"; lev=f"background:{G};box-shadow:0 0 20px {G}"; levt="background:#FAFAFA;box-shadow:none"
        brand="color:#FAFAFA;opacity:.7"
    else:
        G="#4ADE80";ink="#111113"
        bgc="#4ADE80" if frame==1 else "#FAFAFA"
        bg=f"background:radial-gradient(rgba(17,17,19,.14) 4px,transparent 4.5px) 0 0/44px 44px,{bgc};color:{ink}"
        bell=BELL.format(st=ink,sw=10,fill="#FAFAFA",hl="#D9D9D9",lip="#FFD23F",clap="#FFD23F")
        glow=f"filter:drop-shadow(12px 12px 0 {ink})"
        acc="color:#FAFAFA;-webkit-text-stroke:0;background:#111113;padding:0 .15em;border-radius:10px" if frame==1 else "color:#10B981"
        stk=f"background:{ink};color:#FAFAFA;box-shadow:8px 8px 0 rgba(0,0,0,.25)"
        arcs=ARCS.format(c=ink); pnl=f"background:#FAFAFA;border:9px solid {ink};box-shadow:14px 14px 0 {ink}"
        brk=f"background:#E9E9E9;border:6px solid {ink}"; lev=f"background:{G};border:6px solid {ink}"; levt=f"background:#FF5A5A;border:6px solid {ink}"
        brand=f"color:{ink}"
    if frame==1:
        body=f'''<div class="h" style="top:280px">Pourquoi le</div><div class="h" style="top:410px"><span style="{acc}">disjoncteur</span></div><div class="h" style="top:540px">saute&nbsp;?</div>
{arcs}<div style="{glow}">{bell}</div>
<div class="stk" style="{stk};left:340px;top:1270px;transform:rotate(-3deg)">ÉPISODE 1</div>
<div class="brand" style="{brand}">Auressia · les petites explications</div>'''
    else:
        body=f'''<div class="h" style="top:250px;font-size:96px">trop de courant&nbsp;?</div><div class="h" style="top:470px;font-size:96px"><span style="{acc}">clac, il coupe.</span></div>
<div style="{glow}">{panel(0)}</div>
<div class="stk" style="{stk};left:420px;top:1330px;transform:rotate(3deg)">CLAC&nbsp;!</div>
<div style="{glow}">{BELL.format(**({'st':'#4ADE80','sw':9,'fill':'#1A1A1D','hl':'rgba(74,222,128,.35)','lip':'#1A1A1D','clap':'#1A1A1D'} if style=='neon' else {'st':'#111113','sw':10,'fill':'#FAFAFA','hl':'#D9D9D9','lip':'#FFD23F','clap':'#FFD23F'})).replace('class="bell"','class="small" style="transform:rotate(14deg)"')}</div>'''
    css=CSS+f".brk{{{brk}}} .lev{{{lev}}} .trip .lev{{{levt}}} .panel{{{pnl}}}"
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body style="{bg}">{body}</body></html>'
for st in ["neon","pop"]:
    for f in [1,2]:
        (here/f"sf-{st}-{f}.html").write_text(page(st,f))
