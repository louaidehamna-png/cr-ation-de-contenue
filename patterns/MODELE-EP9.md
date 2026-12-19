# Le modèle de l'ép. 9 (Copeau, « Quelle cheville pour quel mur ? »)

Le Reel le plus vu : **20 894 vues** sur Instagram au 19/12/2026, 1,7 % d'enregistrements (153 à 13 h), 26 abonnés gagnés,
partages 0,3 % (« supérieur »). Sur TikTok, 593 vues à 14 h : il a crevé le plafond des ~250 vues, avec 82 % de
spectateurs encore là à 1 s et 14,3 s de visionnage moyen. Après une première vague, Instagram l'a relancé en 2e vague
grâce aux enregistrements. La rétention reste à plat vers 43 % de 9 à 19 s, pendant que le tableau se remplit.

Le fichier source a été retrouvé dans l'historique et remis dans `copeau-ep9-chevilles/index.html`, avec
`assets/hook-lib.js` et `assets/hook.css`. Il manque les polices, gsap, le logo et l'audio : ils sont restés sur le PC.

## Le texte (voix Nicolas Narrator, 22,9 s, vidéo 23,9 s)

> Même cheville partout ? Regarde la poussière du premier trou. Ton mur ? Placo, brique ou béton ? Réponds en un mot.
> Poussière blanche : c'est du placo. Cheville métallique qui s'ouvre. Poussière rouge : de la brique. Cheville longue.
> Poussière grise, ça force : du béton. Cheville classique. Enregistre avant le magasin. Envoie ça à celui qui met la
> même cheville partout.

## La recette, temps par temps

| Temps | Ce qui se passe | Rôle |
| --- | --- | --- |
| 0 – 1,7 s | **3 mots** à l'écran (« même cheville partout ? ») pendant que l'équerre s'arrache du placo, tampon « ça lâche », poussière, secousse | La panne est grosse et en cours dès 0,0 s |
| 1,8 – 3,5 s | « Regarde la poussière du 1er trou » : mur mystère « ? », la perceuse fait un trou | **Un seul indice, visible par tous**, qui va tout trier (la boucle ouverte) |
| 3,8 – 7,4 s | « Ton mur ? » : les 3 cartes placo / brique / béton tombent l'une après l'autre | Les 3 cas annoncés. Les cartes deviennent la 1re colonne du tableau (objet-pont) |
| 7,7 – 11,6 s | Cas 1 : perçage → poussière blanche → « c'est du placo » → la cheville métallique s'ouvre derrière | Indice → diagnostic → solution montrée en mécanisme satisfaisant. Le tableau se remplit |
| 11,3 s | Sticker « à enregistrer » | Donne la raison d'enregistrer au moment où on comprend que c'est une référence |
| 11,8 – 14,6 s | Cas 2 : poussière rouge → brique → cheville longue | Même rythme, plus vite |
| 14,8 – 18,6 s | Cas 3 : poussière grise + « ça force ! » → béton → cheville classique | Même rythme, plus vite |
| 18,8 – 22,3 s | Le tableau passe plein écran : « enregistre avant le magasin » | Le tableau est **utile au moment de l'achat** |
| 20,7 – 23,9 s | « Envoie ça à celui qui met la même cheville partout » + annonce de l'épisode suivant | Partage ciblé, fin ~1 s après la voix |

## Les ingrédients à garder à chaque fois

1. **Le hook en 3 mots, sous forme de question, qui pointe une erreur que tout le monde fait** (« même X partout ? »).
2. **Un seul indice qu'on voit** (une couleur, un bruit, une forme), qui trie 3 cas. Chaque ligne du tableau tient en
   3 ou 4 mots : « si tu vois ça → prends ça ».
3. **3 cas**, chacun en indice → diagnostic → solution concrète et nommée, montrée en train de marcher.
4. **Un tableau qui sert de référence plus tard**, lié à un moment d'achat ou d'action (« avant le magasin »).
5. **« À enregistrer » vers 11 s** et **« envoie ça à celui qui… »** en fin.
6. **Caméra qui bouge tout le temps** (poussées lentes, zoom franc sur chaque solution) et un événement toutes les
   0,5 s.
7. 22 à 24 s, bruitages courts et discrets, aucun chiffre qui ne vienne pas d'une fiche Shopify.

## Ce qu'on ne recopie pas

- La carte « réponds en 1 mot / ↓ en commentaire » (6,5 – 7,4 s) : à l'ép. 11, les cartes question ont coûté environ
  10 points de rétention entre 1 et 8 s, et l'ép. 9 a eu 0 commentaire malgré elle. On garde les 3 cartes qui tombent
  (elles annoncent les cas), et la question passe dans le commentaire épinglé.
- L'ouverture de l'ép. 9 perdait plus de monde que celle de l'ép. 7 (34,5 % d'abandon contre 28,4 %). La panne doit
  être reconnue en 1 s : un objet du quotidien, cadré gros.
