"""Génère les pages de catalogue (images de référence pour Higgsfield Genjutsu).

Chaque chiffre vient de produits/<produit>/fiche.md (fiche Shopify).
Rendu : python3 catalogue-genjutsu/src/pages.py  ->  catalogue-genjutsu/references/*.png
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "references"
W, H = 1500, 2000

# (fichier, titre, sous-titre, lignes de dimensions, finitions [(nom, couleur)], hauteur image max)
PAGES = [
    ("1-arche", "ARCHE", "Étagère murale en bois · 1 ou 2 niveaux",
     ["2 niveaux : 35 cm × 21,5 cm", "1 niveau : 30 cm × 19,8 cm"],
     [("Bois", "#D8B78C")], 860),
    ("2-triangle", "TRIANGLE", "Étagères en bois massif · lot de 2",
     ["Planches : 40 × 17,5 cm", "Hauteur : 29 cm"],
     [("Bois massif", "#9C6B3E"), ("Métal noir", "#1F1C1A")], 760),
    ("3-blanc-bois", "BLANC & BOIS", "Étagères murales 80 cm · lot de 2",
     ["80 × 16,5 × 20 cm (L × P × H)", "Tablette : 80 × 15 cm"],
     [("Blanc", "#FFFFFF"), ("Bois", "#C9A27A")], 760),
    ("4-industrielle", "INDUSTRIELLE", "Étagère murale 9 cases · métal noir",
     ["87,5 × 18 × 100 cm (L × P × H)", "9 cases de 27,5 × 18 cm"],
     [("Métal noir", "#1F1C1A")], 820),
    ("5-zigzag", "ZIGZAG", "Étagère d'angle murale · 5 niveaux",
     ["Hauteur : 126 cm", "20 × 20 cm · 20 cm entre deux niveaux"],
     [("Chêne clair", "#C9A27A"), ("Gris", "#9A9792"), ("Blanc", "#FFFFFF")], 900),
    ("6-cubes", "5 CUBES", "Étagère murale blanche",
     ["86 × 49,5 × 10,2 cm (H × L × P)"],
     [("Blanc", "#FFFFFF")], 880),
]

CSS = f"""
@font-face {{ font-family: Inter; src: local('Inter'); }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:{W}px; height:{H}px; background:#F5F0E8; color:#3A2F2A;
  font-family: Inter, sans-serif; position:relative; overflow:hidden; }}
.logo {{ position:absolute; top:90px; left:50%; transform:translateX(-50%); width:120px; }}
.brand {{ position:absolute; top:228px; width:100%; text-align:center; font-size:26px;
  letter-spacing:9px; font-weight:500; }}
h1 {{ position:absolute; top:320px; width:100%; text-align:center; font-weight:300;
  font-size:128px; letter-spacing:10px; line-height:1; }}
.sub {{ position:absolute; top:480px; width:100%; text-align:center; font-size:36px;
  letter-spacing:5px; font-weight:400; text-transform:uppercase; }}
.prod {{ position:absolute; left:50%; bottom:{H-1440}px; transform:translateX(-50%);
  display:flex; justify-content:center; align-items:flex-end; }}
.prod img {{ display:block; max-width:1180px; object-fit:contain;
  filter: drop-shadow(0 28px 30px rgba(44,36,32,.18)); }}
.shadow {{ position:absolute; left:50%; top:1435px; width:900px; height:70px; transform:translateX(-50%);
  background: radial-gradient(ellipse at center, rgba(44,36,32,.22), rgba(44,36,32,0) 70%); }}
.rule {{ position:absolute; top:1540px; left:120px; right:120px; height:2px; background:#C8A27C; }}
.col {{ position:absolute; top:1590px; }}
.col h2 {{ font-size:32px; font-weight:600; letter-spacing:2px; margin-bottom:22px; }}
.col p {{ font-size:32px; line-height:1.5; font-weight:400; }}
.dims {{ left:120px; width:720px; }}
.fin {{ left:900px; width:480px; }}
.sw {{ display:flex; gap:34px; }}
.sw div {{ text-align:center; font-size:24px; }}
.sw span {{ display:block; width:84px; height:84px; border-radius:50%; margin:0 auto 12px;
  border:2px solid rgba(58,47,42,.25); }}
.num {{ position:absolute; bottom:70px; right:120px; font-size:28px; letter-spacing:3px; }}
.site {{ position:absolute; bottom:70px; left:120px; font-size:26px; letter-spacing:3px; }}
"""


def page_html(i, p):
    key, title, sub, dims, fins, hmax = p
    sw = "".join(f'<div><span style="background:{c}"></span>{n}</div>' for n, c in fins)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<img class="logo" src="img/logo-em-hd.png">
<div class="brand">ÉTAGÈRES MURALES</div>
<h1>{title}</h1>
<div class="sub">{sub}</div>
<div class="shadow"></div>
<div class="prod"><img src="img/{key}.png" style="max-height:{hmax}px"></div>
<div class="rule"></div>
<div class="col dims"><h2>DIMENSIONS</h2><p>{'<br>'.join(dims)}</p></div>
<div class="col fin"><h2>FINITIONS</h2><div class="sw">{sw}</div></div>
<div class="site">etageres-murales.fr</div>
<div class="num">{i:02d}</div>
</body></html>"""


END = f"""<!doctype html><html><head><meta charset="utf-8"><style>
* {{ margin:0; padding:0; }}
body {{ width:{W}px; height:{H}px; background:#3A2F2A; display:flex; flex-direction:column;
  align-items:center; justify-content:center; gap:60px; font-family:Inter, sans-serif; }}
.em {{ width:260px; }} .txt {{ width:1100px; }}
p {{ color:#C8A27C; font-size:34px; letter-spacing:6px; }}
</style></head><body>
<img class="em" src="img/logo-em-hd.png"><img class="txt" src="img/logo-texte-hd.png">
<p>ETAGERES-MURALES.FR</p></body></html>"""


def main():
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        pg = b.new_page(viewport={"width": W, "height": H})
        docs = [(f"page-{p[0]}", page_html(i + 1, p)) for i, p in enumerate(PAGES)]
        docs.append(("page-7-fin", END))
        for name, html in docs:
            f = ROOT / f"_{name}.html"
            f.write_text(html, encoding="utf-8")
            pg.goto(f.as_uri())
            pg.wait_for_load_state("networkidle")
            pg.screenshot(path=str(OUT / f"{name}.png"))
            f.unlink()
            print("ok", name)
        b.close()


if __name__ == "__main__":
    main()
