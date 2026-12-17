# StopWise — charte graphique

StopWise montre les bornes de recharge en temps réel : sur une carte au téléphone, et dans la voiture avec Android Auto (CarPlay plus tard). Elle signale les bornes dont les données sont approximatives et indique ce qu'on peut faire à pied pendant la recharge. Elle est éditée par **BrainBoiled**.

Fichiers de l'icône : `assets/icone/` du dépôt StopWise (dessin vectoriel `stopwise-icone.svg`, calques Android, PNG 1024 et 512). Copies web : `assets/apps/stopwise-icon-192.png` et `-1024.png`. Planches : `identite/`.

## Le nom

- On écrit **StopWise** : S et W majuscules, en un mot, comme les autres applis Wise (RingWise, DrawWise, PingWise).
- « Stop » pour l'arrêt recharge, « Wise » pour le bon choix de borne.
- Signature : **« La bonne borne, au bon moment. »**
- Éditeur : « une appli BrainBoiled ». Contact : stopwise@brainboiled.com.
- Identifiant Android et iOS : `com.BrainBoiled.StopWise`. Serveur : `stopwise.brainboiled.com`.

## L'icône

- **Le symbole** : une prise de recharge blanche marquée d'un éclair jaune, au centre d'un **octogone turquoise** (le panneau stop du nom), sur un fond charbon.
- **Compatible Android et iPhone** : le fond va jusqu'aux bords, sans cadre ni ombre dessinés. Le symbole tient dans le cercle central, parce qu'Android découpe l'icône en rond et iOS en carré arrondi.
- **Android** : icône adaptative (fond `#151B20` et premier plan séparés), et calque monochrome pour les icônes à thème d'Android 13 et plus.
- **iPhone** : PNG 1024 × 1024 sans transparence.
- Icône en 2D, comme toutes les applis BrainBoiled.
- On ne redessine pas l'icône, on ne la recolore pas, et on n'y ajoute ni texte ni le logo BrainBoiled.

## Les couleurs

| Rôle | Jeton | Valeur | Contraste |
|---|---|---|---|
| Signature : nom, boutons, titres des captures | `turquoise` | `#22D3EE` | 9,6:1 sur charbon |
| Secondaire : éclair, accents rares | `jaune-eclair` | `#FFD43B` | 12,2:1 sur charbon |
| Fond de la marque, mode sombre de l'appli | `charbon` | `#151B20` | — |
| Cartes et panneaux (sombre) | `surface` | `#1F2930` | — |
| Bordures, séparateurs (sombre) | `surface-haute` | `#2A363F` | décoratif |
| Texte sur fond sombre | `texte` | `#E9F4F6` | 15,5:1 |
| Texte secondaire sur fond sombre | `texte-2` | `#9FB1B8` | 7,8:1 |
| Accent sur fond clair (mode clair) | `turquoise-fonce` | `#0E7490` | 5,4:1 sur blanc |
| Fond du mode clair | `clair` | `#F4F8F9` | texte charbon 16,2:1 |

Le turquoise est assez loin du vert de MorseTree (`#3DDC84`) : plus de 40° d'écart de teinte. Il ne ressemble à aucune autre signature de la famille.

### Actualisation de l'opérateur

La couleur des pastilles (carte, liste, fiche) dit depuis quand l'opérateur de la station a envoyé ses dernières données. Le chiffre est le nombre de points libres ; le liseré détache la pastille du fond de carte.

| Âge des données | Jeton | Pastille | Chiffre |
|---|---|---|---|
| moins de 15 min | `frais-15min` | `#15803D` vert | blanc (5,0:1) |
| moins de 1 h | `frais-1h` | `#4D7C0F` vert olive | blanc (5,0:1) |
| moins de 12 h | `frais-12h` | `#EAB308` jaune | blanc (choix assumé : contraste 2,2:1, lu en gras) |
| moins de 24 h | `frais-24h` | `#A16207` doré | blanc (4,9:1) |
| plus de 24 h | `frais-ancien` | `#B91C1C` rouge | blanc (6,5:1) |
| station saturée | `frais-saturee` | `#6D28D9` violet | blanc (7,1:1) |
| pas de mise à jour opérateur | `frais-aucune` | blanche, liseré `#64748B`, « ? » | ardoise |

« Plus de 24 h » passe avant « saturée » : une station annoncée pleine depuis la veille n'est pas une information fiable.

Dans la voiture, Android Auto n'affiche que quelques couleurs : vert (moins de 1 h), jaune (moins de 24 h), rouge (plus de 24 h), violet (saturée), gris (pas de mise à jour).

Pour les horaires des lieux, « Ouvert » s'écrit en vert `#22C55E` et « Fermé » en rouge `#F87171` sur fond sombre.

## La typographie

- **Exo 2**, en Bold et SemiBold, pour le nom et les titres. Ses formes techniques et arrondies évoquent l'électrique sans être froides.
- **Inter** pour le texte de l'appli, très lisible d'un coup d'œil en voiture. L'écran Android Auto utilise la police de la voiture.
- **Urbanist** sur le site, la voix commune BrainBoiled.

## Les formes

- **L'octogone** du panneau stop est le motif de la marque. On le retrouve dans l'icône, et on peut l'utiliser pour les en-têtes et les illustrations du store.
- Coins arrondis de 14 px. Les boutons principaux sont pleins, en turquoise avec le texte en charbon ; les boutons secondaires sont au trait.
- La carte occupe l'écran : les panneaux s'ouvrent par le bas, et on n'empile pas de menus.

## L'appli

- Apparence **automatique** par défaut, avec le choix clair, sombre ou automatique dans les réglages.
- **Mode sombre** : fond charbon, surfaces `surface`, accent turquoise.
- **Mode clair** : fond `clair`, accent `turquoise-fonce`.
- Thème Material 3 généré à partir du turquoise.

## Le ton

- Le tutoiement, comme les autres applis BrainBoiled. Des phrases courtes, qu'on comprend d'un coup d'œil.
- Les textes de la voiture tiennent sur une ligne.
- On dit ce qu'on sait, et on signale ce dont on n'est pas sûr : « Données approximatives », « Horaires inconnus ». On n'affiche jamais une disponibilité inventée.

## Les visuels du store

Ils suivent le gabarit commun de `BRAND.md` :
- **image de présentation** 1024 × 500 : l'icône à gauche, « StopWise » en turquoise, le sous-titre en `texte`, sur un dégradé horizontal `#0F3A40` → charbon ;
- **6 captures** 1080 × 1920 par langue, avec de vrais écrans : la carte, la fiche, les services avec leurs horaires, l'écran Android Auto ;
- **icône** 512 × 512.

## Le site

- Page à créer : `brainboiled.com/stopwise/`, avec le bloc `[data-app="stopwise"]` dans `assets/css/brainboiled.css` (fond charbon, signature turquoise).
- Mentions des données : « Données : base nationale IRVE (transport.data.gouv.fr), Overture Maps, OpenStreetMap, AllThePlaces ».
