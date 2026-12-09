# Origins Tech — charte graphique

Origins Tech est un jeu de la famille Origins : on reconstruit les inventions humaines pièce par pièce, des premières matières premières (pierre, bois, argile, herbe sèche, eau, gibier) aux technologies d'aujourd'hui. Même geste qu'Origins (tirer un élément, le poser sur un autre), plus technique : des **ateliers** (feu, four, forge, moulin…) servent de déclencheurs. Il est édité par **BrainBoiled**.

L'identité est celle d'un **plan d'ingénieur qui traverse les époques** : grille millimétrée, traits de construction, cotes et cartouche, tracés sur un support qui change avec le temps (paroi ocre, terre cuite, parchemin, papier à dessin, bleu d'architecte, circuit imprimé, écran). Toute l'interface suit l'époque, boîtes de dialogue et icônes comprises. Le logo résume ce voyage : une roue dentée dont chaque secteur est une matière (pierre, bois, cuivre, acier, circuit) autour d'un biface.

## Le nom

- On écrit **Origins Tech**, en deux mots, dans toutes les langues : jamais traduit. Le dépôt et l'identifiant s'écrivent d'un seul tenant : `brainboiled/OriginsTech`, `com.BrainBoiled.OriginsTech`.
- Nom affiché sous l'icône : « Origins Tech » (Android et iOS).
- Éditeur : « un jeu BrainBoiled ».

## Le logo et l'icône

- **Symbole** : roue dentée en secteurs de matières successives (pierre, bois, cuivre, acier, circuit vert) ; au centre, un biface dans un hublot de cuivre riveté ; fond brun d'atelier.
- **Icône** : `tools/icons/logo_1024.png` du dépôt OriginsTech (icônes Android et iOS déjà générées). `assets/brand/icon-1024.png` est encore l'ancien logo (engrenage et puce sur plan bleu) : à remplacer.
- **Logo avec le nom** : l'icône suivie de « Origins Tech » en Saira Stencil One, couleur `cuivre`.
- L'ancien logo (engrenage et puce sur plan bleu) n'est plus utilisé nulle part.
- Ne jamais redessiner la roue en aplat ni changer l'ordre des matières.

## Les couleurs

Couleurs de la marque (site, store, vidéos), prises du logo et de la première époque du jeu :

| Rôle | Jeton | Valeur |
|---|---|---|
| Fond de la marque, site | `paroi` | `#1C1108` |
| Surfaces, cartes | `atelier` | `#2B1A0D` |
| Bas des dégradés | `nuit` | `#100A05` |
| Couleur signature : nom, boutons, titres des captures | `cuivre` | `#E8894A` |
| Crayon des annotations, mise en avant | `ocre` | `#FFC46B` |
| Texte sur fond sombre, trait du plan | `trait` | `#F0D3A8` |
| Filets, trait discret | `trait-discret` | `#8A6440` |
| Accent secondaire (l'avenir : électronique) | `circuit` | `#9EC984` |

Contraste : cuivre sur paroi 7,2:1, trait sur paroi 12,9:1.

Dans le jeu, la palette change avec l'époque (`lib/theme/app_theme.dart`) : Préhistoire (paroi ocre), Antiquité (terre cuite), Moyen Âge (parchemin à l'encre brune), temps modernes (papier à dessin), révolution industrielle (bleu d'architecte), électronique (circuit imprimé), numérique (écran). Chaque époque a son fond, ses panneaux, son trait, son trait discret et son crayon.

Le cuivre reste à l'écart des signatures voisines : l'orange de RingWise (`#FF6A2B`) est sur un charbon froid en Barlow Condensed ; le cuivre d'Origins Tech est sur un brun chaud, avec un logo au pochoir.

## La typographie

- **Saira Stencil One** : le logo et le nom (lettres au pochoir, marquées comme sur une caisse d'atelier).
- **Rajdhani SemiBold** : titres (écrans, cartes, captures).
- **IBM Plex Mono** : étiquettes, cotes, noms des ateliers.
- **Barlow** : texte des explications.
- Sur le site, le texte courant reste en Urbanist (voix commune BrainBoiled) ; les titres sont en Rajdhani.
- Japonais : Noto Sans JP.
Toutes sous licence OFL, dans `assets/fonts/` du dépôt.

## Formes et espacements

- Médaillons d'éléments : icônes isométriques colorées, **cadre fin** propre à chaque époque (jamais de gros encadrement).
- Cartes : filet fin du trait de l'époque, coins à peine arrondis (6 px), traits de construction et cotes en décor.
- Arrondis du site : 16 px, pour rester dans la famille BrainBoiled.

## Le ton

- Celui d'un ingénieur passionné d'histoire : précis, concret, on explique comment ça marche.
- Aucun élément ne sort de nulle part : chaque matière a son origine dans l'arbre, chaque recette est vérifiée historiquement.
- Pas de religion ni de politique.

## Les visuels du store

- **Icône** 512 × 512 (`tools/icons/logo_play_512.png`).
- **Image de présentation** 1024 × 500 : dégradé `atelier` → `nuit`, grille millimétrée discrète, logo à gauche, « Origins Tech » en `cuivre` (Saira Stencil One), sous-titre en `trait`.
- **Captures** : titre en `cuivre` (Rajdhani), sous-titre en `trait`, écran réel dans un téléphone.

## L'éditeur

Origins Tech est édité par BrainBoiled. Mention « un jeu BrainBoiled » sur le site et en fin de description du store ; jamais de logo BrainBoiled dans l'icône ni sur les captures.

Planches : `identite/originstech-identite-1.png` (logo), `-2` (couleurs), `-3` (typographie).
