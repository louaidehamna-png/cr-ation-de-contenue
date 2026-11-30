# Catalogue Étagères Murales : consigne pour Higgsfield Genjutsu

Objectif : reprendre la vidéo « Slate & Palm » (catalogue feuilleté, 15 s, 9:16) et remplacer les 6 tables basses par
6 de nos étagères, et la carte de fin par le logo Étagères Murales. Effets sonores, **pas de musique**.

## 1. Ce qu'il faut charger dans Genjutsu

- **Vidéo de mouvement (motion reference)** : la vidéo d'origine (celle avec les tables basses).
- **Images de référence**, dans cet ordre (`references/`) :
  1. `page-1-arche.png` (remplace THE SAIMAA, la table en arche)
  2. `page-2-triangle.png` (remplace THE VERONA)
  3. `page-3-blanc-bois.png` (remplace THE GRANDA, la table longue)
  4. `page-4-industrielle.png` (remplace THE NOIR LAKE, la table noire)
  5. `page-5-zigzag.png` (remplace THE VALORA)
  6. `page-6-cubes.png` (remplace THE NARA, la table blanche)
  7. `page-7-fin.png` (remplace la carte « Slate & Palm »)
- **Résolution** : 1080p (la vidéo source est en 720p ; 1080p donne une marge pour Reels/TikTok).

## 2. Le prompt (à coller s'il y a une case de texte)

```
Keep the exact camera motion, framing, timing and page-turn animation of the reference video.
Replace the "Slate & Palm" coffee-table catalogue with the "Étagères Murales" wall-shelf catalogue
shown in the reference images: one page per product, in the same order as the images
(1 ARCHE, 2 TRIANGLE, 3 BLANC & BOIS, 4 INDUSTRIELLE, 5 ZIGZAG, 6 5 CUBES).
Each wall shelf rises out of its page in 3D and floats above it with a soft shadow,
exactly like the coffee tables do in the reference video.
The shelves must look exactly like in the reference images: same shape, proportions, materials,
colours and decor objects. Do not invent or alter any product. Keep the page text and layout
from the reference images (logo, title, subtitle, dimensions, finish swatches).
The left page shows a soft, blurred warm living-room photo.
Final shot: replace the grey "Slate & Palm" end card with the dark brown end card
with the Étagères Murales logo (page 7).
Warm cream paper, dark brown text, soft natural light, premium furniture catalogue look.
No people, no faces, no hands, no animals. No music.
```

En français, si l'interface préfère : « Garde exactement le mouvement de caméra, le cadrage, le rythme et les
tournages de page de la vidéo de référence. Remplace le catalogue de tables basses « Slate & Palm » par le catalogue
d'étagères murales « Étagères Murales » des images de référence, une page par produit, dans l'ordre des images. Chaque
étagère sort de sa page en 3D et flotte au-dessus avec une ombre douce, comme les tables dans la vidéo. Les étagères
doivent être identiques aux images : même forme, mêmes matières, mêmes couleurs, mêmes objets déco. N'invente aucun
produit. Plan final : la carte brun foncé avec le logo Étagères Murales remplace la carte grise « Slate & Palm ».
Papier crème, texte brun, lumière naturelle douce. Aucune personne, aucun visage, aucun animal. Pas de musique. »

## 3. Le son (bruitages, pas de musique)

Genjutsu ne choisit pas le son. Une fois la vidéo téléchargée, poser la piste de bruitages (le son d'origine,
musique comprise, est retiré) :

```bash
bash catalogue-genjutsu/son/ajouter-son.sh chemin/vers/video-genjutsu.mp4
```

Piste `son/bruitages.wav` (14,9 s), calée sur les tournages de page de la vidéo de référence :

| Temps | Bruitage |
|---|---|
| 0,15 · 2,55 · 4,95 · 7,30 · 9,90 · 12,55 s | « toc » sourd quand l'étagère sort de la page |
| 1,30 · 3,70 · 6,05 · 8,85 · 11,65 s | « whoosh » court au tournage de page |
| 13,75 s | carillon doux sur la carte de fin |

Sons : `.claude/skills/media-use/audio/assets/sfx/` (licence Pixabay) et `vasagle-video/tuto-mur/assets/toc-sourd.wav`.

## 4. À vérifier sur le résultat

- Les étagères ressemblent aux vraies (forme, couleur). Une étagère inventée ou déformée = à refaire.
- Les textes : l'IA abîme souvent les lettres. Si les titres ou les cotes sont illisibles ou faux, ne pas publier tel
  quel (chaque chiffre doit être celui de la fiche Shopify).
- La carte de fin montre bien le logo Étagères Murales, sans reste de « Slate & Palm ».
- Aucun personnage, visage ou animal.

Chiffres repris des fiches (`produits/<produit>/fiche.md`). Pages régénérables :
`python3 catalogue-genjutsu/src/pages.py`.
