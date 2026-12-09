# Vidéos de présentation des applis (TikTok, Reels, Facebook, Threads)

Vraies vidéos de l'appli en marche, tournées depuis le dépôt git : l'appli est compilée pour le web
(`flutter build web`), lancée dans Chromium à taille de téléphone (390×844 points, échelle 2), pilotée
par un script (appuis, glissés, défilement) et filmée par le screencast de Chrome.

**Ralenti** : la machine ne filme que 10 à 20 images/s. `Session(..., slow=4)` ralentit l'horloge de
l'appli (requestAnimationFrame, performance.now, Date.now) : on filme au ralenti puis la vidéo est
remise à vitesse normale, ce qui donne 30 images/s fluides. Les durées passées aux fonctions sont en
secondes de vidéo finale.

1. Copie temporaire du dépôt (jamais de commit des adaptations web) : `cp -r <depot> /tmp/xx_web`,
   `flutter create . --platforms web` si besoin, `flutter build web --release`.
   - Fichiers via `dart:io` / `path_provider` (PingWise) : stockage en mémoire sous `kIsWeb`.
   - `Platform.isAndroid` → `!kIsWeb && defaultTargetPlatform == TargetPlatform.android`.
   - Version payante : poser la préférence avant le lancement (`storage={'flutter.<clé>': '<json>'}`).
   - Origins : partie avancée générée par `origins_promo_save_test.dart` (à copier dans `tool/`).
2. `python3 shoot_<appli>.py fr|en out/<appli>` → `out/<appli>/<lang>.mp4` + repères (`<lang>_marks.json`).
   Repérer les coordonnées avec `Session.shot()` avant d'écrire le script.
3. `python3 compose.py cfg/<appli>_<lang>.json final/<Appli>_<lang>.mp4` : intro (icône, accroche),
   téléphone avec les textes calés sur les repères, fin (badges officiels App Store et Google Play, site). 1080×1920, 30 i/s.

Règle : toutes les vidéos affichent les deux stores (`"badge": "stores"`, `"lang": "fr"|"en"` dans `outro`), et une vidéo n'est publiée que lorsque l'appli est disponible à la fois sur l'App Store et sur Google Play.
   Couleurs et polices : celles du site (assets/css, assets/fonts).

Textes des publications et calendrier : `posts.md`.
Copies web préparées par script : `flowday_web.py` (journée de démonstration, horloge à 8 h 40, Pro),
`ringwise_web.py` (tireur de démonstration, version complète ; `flutter create . --platforms web` dans la copie).
MorseTree : `--dart-define=MORSETREE_PRO=true --dart-define=PROMO_SLOW=4` et la ligne `sampleRate:` de
`lib/modes/listen_controller.dart` multipliée par `PROMO_SLOW` (voir shoot_morsetree.py) ; faux micro : `morsewav.py`.
`Session(..., slow_timers=True)` ralentit aussi les Timer de Dart (validation automatique de MorseTree).
Écran de fin : badges des deux stores (`"badge": "stores"`).
