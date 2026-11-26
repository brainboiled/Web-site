# DrawWise — charte graphique

DrawWise rassemble les statistiques de tous les tirages du Loto français et de l'EuroMillions et propose un générateur de grilles selon des règles choisies par le joueur. Elle est éditée par **BrainBoiled**.

L'identité reprend les **couleurs des tirages** : le bleu nuit des émissions, le rouge des numéros, l'or de l'étoile. Elle part de l'icône retenue sur Canva (dossier BrainBoiled › DrawWise).

## Le nom

- On écrit **DrawWise** : D et W majuscules, en un mot, avec cette casse partout.
- Titre sur le store (voir `docs/play-store.md` du dépôt) : « DrawWise : stats Loto & Euro ».
- Éditeur : « une appli BrainBoiled ».
- Ne jamais reprendre les logos ni les noms de marque de la FDJ au-delà de la simple désignation des jeux (Loto, EuroMillions).

## Le logo et l'icône

- **Symbole** : trois boules blanches numérotées 7, 14 et 21 en rouge, qui montent sur des barres de graphique, avec une étoile dorée au-dessus, sur fond bleu nuit.
- **Icône** : `assets/icon/icon.png` du dépôt DrawWise (copies web : `assets/apps/drawwise-icon-192.png` et `-1024.png`) ; avant-plan de l'icône adaptative : `assets/icon/foreground.png`.

## Les couleurs

| Rôle | Jeton | Valeur |
|---|---|---|
| Fond de l'icône, barre d'appli | `bleu-tirage` | `#062F6A` |
| Fond de la marque, site | `nuit` | `#0B1630` |
| Bas des dégradés | `nuit-profonde` | `#060E22` |
| Couleur signature : étoile, boutons, titres des captures | `or-etoile` | `#FFCA2E` |
| Numéros, alertes | `rouge-boule` | `#DE0214` |
| Texte clair | `creme` | `#F5EDDD` |
| Texte secondaire | `gris-ticket` | `#B9BFCC` |
| Boules de numéros | `blanc-boule` | `#FFFFFF` |
| Numéros froids, graphiques | `bleu-froid` | `#3B7BD9` |

Contraste : or sur nuit 11,7:1, crème sur nuit 15,4:1. Le rouge sert aux numéros sur boule blanche, pas au texte sur fond sombre.

## La typographie

- **Barlow Condensed** Bold (700) pour le nom, les titres et les numéros.
- **Urbanist** pour le texte (voix commune BrainBoiled).

## Le ton et les règles

- Factuel et honnête : les statistiques décrivent le passé, elles ne changent pas les chances d'un tirage. Ne jamais promettre de gain ni parler de « méthode gagnante ».
- Mention « 18+ » et « Jouez avec modération » sur le site et la fiche store.
- Tutoiement, comme dans l'appli.

## Le site

- Page : `brainboiled.com/drawwise/` (bloc `[data-app="drawwise"]` de `assets/css/brainboiled.css`).
- Contact : drawwise@brainboiled.com.
