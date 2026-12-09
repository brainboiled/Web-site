# Origins Kitchen — charte graphique

Origins Kitchen est un jeu de la famille Origins : on part des produits bruts et, en mélangeant, on retrouve les **vraies recettes** de cuisine, avec pourquoi elles marchent et d'où elles viennent. Les déclencheurs d'Origins deviennent des **ustensiles** (colonne sur le côté) et des **techniques** (barre du bas : poêler, bouillir, frire, enfourner, refroidir…). Chaque découverte donne une recette reproductible, dosée, dans sa version traditionnelle. Il est édité par **BrainBoiled**.

La disposition de l'écran est celle d'Origins : la famille doit se reconnaître au premier coup d'œil. Seul l'habillage change, et le joueur le choisit au premier lancement parmi **trois styles** (modifiables dans les réglages, sans perdre la partie). La marque (site, store, vidéos) reprend le premier, **Nature morte**, celui de l'icône.

## Le nom

- On écrit **Origins Kitchen**, en deux mots, dans toutes les langues : jamais traduit. Identifiant : `com.BrainBoiled.OriginsKitchen`.
- Éditeur : « un jeu BrainBoiled ».

## Le logo et l'icône

- **Symbole** : une toque de chef en lin, un épi de blé et du basilic, dans un hublot de laiton riveté, sur un fond brun de nature morte.
- **Icône** : `assets/brand/icon-1024.png` du dépôt OriginsKitchen.
- **Logo avec le nom** : l'icône suivie de « Origins Kitchen » en IM Fell English, couleur `laiton`.
- Ne pas aplatir le hublot ni remplacer la peinture par un pictogramme.

## Les couleurs de la marque (style Nature morte)

| Rôle | Jeton | Valeur |
|---|---|---|
| Fond de la marque, site | `brun-noir` | `#110B07` |
| Surfaces, cartes | `plan-de-travail` | `#1E150D` |
| Bas des dégradés | `fond-bas` | `#0A0604` |
| Couleur signature : nom, boutons, titres des captures | `laiton` | `#D9A65B` |
| Découvertes, lumière | `laiton-clair` | `#F3D08E` |
| Texte sur fond sombre | `parchemin` | `#EFE6D3` |
| Texte secondaire | `parchemin-passe` | `#B3A58E` |
| Accent secondaire (fraîcheur, liens) | `basilic` | `#8DB255` |

Contraste : laiton sur brun-noir 8,9:1, parchemin 15,8:1.

Parenté voulue avec Origins (or gravé `#D9B25F` sur nuit bleue) : même famille de métal, mais un fond brun chaud au lieu du bleu nuit, et le vert basilic en second. Diafra (or vif sur brun, Roboto) reste à part par sa police et son or plus jaune.

## Les trois styles du jeu

| | Nature morte | Carnet de chef | Goûter |
|---|---|---|---|
| Fond | brun-noir, lumière dorée | papier parchemin ligné, taches légères | crème semé de vermicelles |
| Couleurs | laiton `#D9A65B` sur `#110B07` | encre brune `#3B2A1C` sur `#EFE3C8`, rouille `#9A5A2A` | chocolat `#5A2A10` sur crème `#FFF0D9`, orange `#FF6B2C`, framboise `#FF5D8F` |
| Titres | IM Fell English (gravure) | TeX Gyre Chorus (manuscrit) | Archivo Black, penché, ombre chocolat |
| Texte | EB Garamond / petites capitales | Crimson Text / italique d'annotation | Poppins / capitales grasses |
| Médaillons | anneau doré | anneau de laiton, intérieur papier | anneau orange, liseré blanc, une couleur par technique |
| Cartes | filet doré et liseré | fiche de papier un peu penchée | autocollant cerné de chocolat, ombre pleine |

Le code : `lib/theme/app_theme.dart` (classe `Look`), `lib/ui/style_picker.dart`. Chaque style a ses icônes (`assets/icons/<style>/`, `assets/ui/<style>/`), faites sur Canva : pistes C (nature morte), D (carnet de chef), E (goûter).

## La typographie

- **IM Fell English** : nom et titres de la marque (et du style Nature morte).
- **EB Garamond** : textes des recettes dans le style Nature morte.
- Sur le site, le texte courant reste en Urbanist (voix commune BrainBoiled) ; les titres sont en IM Fell English.
- Japonais : Noto Serif JP.

## Formes et espacements

- Médaillons ronds pour les produits et les recettes ; cartes à filet fin (1 px).
- Arrondis du site : 16 px.

## Le ton

- Gourmand et précis, un peu moins sérieux qu'Origins (c'est de la cuisine) : on explique pourquoi ça marche (la chimie, le geste), d'où vient la recette quand on le sait.
- Recettes traditionnelles, sans revisite ; pas de religion ni de politique.

## Les visuels du store

- **Icône** 512 × 512.
- **Image de présentation** 1024 × 500 : dégradé `plan-de-travail` → `fond-bas`, lumière dorée, icône à gauche, « Origins Kitchen » en `laiton` (IM Fell English), sous-titre en `parchemin`.
- **Captures** : titre en `laiton`, sous-titre en `parchemin`, écran réel dans un téléphone ; on montre les trois styles.

## L'éditeur

Origins Kitchen est édité par BrainBoiled. Mention « un jeu BrainBoiled » sur le site et en fin de description du store ; jamais de logo BrainBoiled dans l'icône ni sur les captures.

Planches : `identite/originskitchen-identite-1.png` (logo), `-2` (couleurs), `-3` (typographie).
