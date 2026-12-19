# Ce qu'on retient du tuto Higgsfield « faceless Shorts » (19/12/2026)

Sources lues : le skill `faceless-shorts-scriptwriter` (SKILL.md, story-shapes.md, examples.md) et le skill
`higgsfield-code-video-pipeline-v2`, envoyés par l'utilisateur. L'article du blog Higgsfield et la bibliothèque
faceless-shorts-library.higgsfield.app n'ont pas pu être ouverts (réseau de la session) : rien ici ne vient d'eux.

Leur format : un Short d'environ 61 s, en anglais, qui raconte une histoire vraie (histoire, science, « comment ça
marche »), en 9 phrases, avec des bonshommes 2D dans un monde 3D, du 8-bit ou de la 3D. Le nôtre : une astuce de 20 à
24 s en motion design pop, en français, sans visage ni corps. On ne copie pas leur format, on prend ce qui marche
chez nous aussi.

## Ce qui confirme notre modèle de l'ép. 9

| Leur règle | Chez nous |
| --- | --- |
| **Un objet au centre**, qu'on peut montrer du doigt (pas un nom, pas une idée) | La cheville, le foret, la vis |
| **Une seule question, répondue tard** : le titre et la 1re phrase la posent, la réponse arrive dans le dernier tiers | Le hook « même X partout ? », le tableau complet à la fin |
| **Du neuf toutes les ~10 s** dans leur format long | Chez nous, toutes les 0,5 s (règle d'or n° 2) |
| **Chaque phrase montre une cause et un effet**, avec une chose précise à l'écran à cette seconde | Indice → diagnostic → solution qu'on voit marcher |
| **Le hook dit l'enjeu, jamais le sujet** : ouvrir dans le moment le plus bizarre, avant toute explication | La panne grosse et en cours à 0,0 s |
| **La dernière phrase appartient au spectateur** : où il retrouve l'objet, quoi regarder la prochaine fois | « Enregistre avant de percer / avant le magasin » |

## Ce qu'on peut ajouter

1. **Les 4 sortes de hook**, pour varier d'un épisode à l'autre au lieu de reformuler le même :
   - l'enjeu (« Ton étagère va tomber cette nuit. ») ;
   - le geste bizarre d'abord (« Il perce à côté de son trou. Exprès. ») ;
   - le compte à rebours (« Dans 3 secondes, la cheville lâche. ») ;
   - « ça te concerne » (« Toutes tes vis ont une tête en croix. Elles n'en avaient pas. »).
   Si un hook ne marche pas, on change de sorte, on ne le réécrit pas.
2. **Une relance juste après le milieu**, là où l'attention baisse : fausse fin (« C'est réglé ! … Non. »), retour sur
   l'image du début, ou « mais le pire, c'est… ». Chez nous, ça tombe vers 11–13 s, au cas 2.
3. **Écrire la pause** : « … » avant le mot qui doit claquer, 2 ou 3 par script, pas plus.
4. **Titres** de moins de 50 caractères, l'objet au centre : « Pourquoi ton [objet] [fait un truc bizarre] ? »,
   « Ton [objet] est [bizarre] exprès ». Le titre ne donne jamais la réponse.
5. **Vérifier chaque fait** et noter ce qui est mis en scène. Ne jamais reprendre la version virale d'une histoire
   sans la vérifier : la vraie est souvent plus étrange.
6. **Ne pas reprendre une histoire déjà vue partout** (ex. les joints de dilatation des rails, les fenêtres d'avion
   rondes) : si c'est la première idée qui vient, chercher la deuxième.
7. **Une seule chose testée à la fois**, jugée sur 2 ou 3 vidéos.

### Le test du téléphone (article Higgsfield)

Avant de publier, regarder le rendu **sur le téléphone**, son allumé, et répondre à trois questions : est-ce qu'on
suit l'explication, est-ce qu'on lit chaque texte à temps, est-ce qu'on entend chaque mot ? Un seul non, et on
corrige avant de poster.

### Leurs trois styles, et le nôtre

L'article propose trois looks : bonshommes plats dans un décor 3D, pixel art 8 bits, tout en 3D. Le 8 bits est
dessiné uniquement par le code (comme nos films) et sert à passer de l'objet entier au petit détail qui explique tout.
C'est exactement notre zoom de caméra : on garde notre style pop, mais le principe « de l'ensemble au détail qui
répond » devient la règle des plans serrés.

## Ce qu'on ne prend pas

- Les bonshommes 2D avec visages et corps : notre règle reste « mains seulement ».
- Le format de 61 s : chez nous, 20–23 s marche mieux. Un test plus long (30–35 s) se fait une seule fois, comme
  expérience, pas en remplacement.
- Les promesses de vues ou de revenus : le skill lui-même dit que son nom n'est pas une garantie.

## Le pipeline Higgsfield, adapté à nous

| Leur outil | Ce qu'on en ferait |
| --- | --- |
| Voix ElevenLabs V4 (par Higgsfield) | On l'a déjà, par le connecteur ElevenLabs |
| GPT Image 2 : éléments à fond transparent | Accessoires plats dans notre style pop (outils, objets) ou photos produits détourées |
| Meshy image vers 3D | **Une étagère de la boutique en 3D**, à faire tourner dans une vidéo : utile pour la conversion |
| Rendu par le code (Blender, WebGL) | On le fait déjà avec HyperFrames |

Leur méthode de travail colle à la nôtre : minuter l'animation sur la vraie voix, image fixe puis court test avant le
film entier, vérifier le rendu final et pas seulement le log.

## Une deuxième série possible : « Pourquoi ton… ? »

La forme « le défaut qui est une qualité » et « l'accident qui a créé la règle » colle bien à l'univers Étagère
Murale : une histoire vraie autour d'un objet de la maison, qui finit sur « la prochaine fois, regarde ton… ». Idées à
vérifier avant d'écrire : pourquoi les vis ont une tête en croix, d'où vient la plaque de plâtre, pourquoi une
équerre est un triangle. Aucune n'est vérifiée pour l'instant (pas de recherche web possible dans cette session).
