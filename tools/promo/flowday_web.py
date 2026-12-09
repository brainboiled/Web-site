"""Copie web de FlowDay pour le tournage (jamais commitée dans le dépôt de l'appli).

    python3 flowday_web.py <dépôt FlowDay> <copie> fr|en

- Journée de démonstration (activités, prénom) reprise de tool/store_shots_test.dart, posée aujourd'hui.
- Horloge de l'appli (clock) réglée sur 8 h 40 le jour du tournage, puis elle avance normalement.
- Version Pro débloquée (pas d'iCloud ni de Calendrier de l'iPhone sur le web).
- Platform.isAndroid / isIOS (dart:io, absent du web) remplacés par false : réglages Android masqués.
Puis : flutter build web --release --dart-define=PROMO_LANG=<langue>
"""
import os, re, shutil, subprocess, sys

src, dst, lang = sys.argv[1], sys.argv[2], sys.argv[3]
shutil.rmtree(dst, ignore_errors=True)
shutil.copytree(src, dst, ignore=shutil.ignore_patterns('build', '.dart_tool', '.git'))
L = os.path.join(dst, 'lib')

for root, _, files in os.walk(L):
    for f in files:
        if f.endswith('.dart'):
            p = os.path.join(root, f)
            s = open(p, encoding='utf-8-sig').read()
            t = s.replace('Platform.isAndroid', 'false').replace('Platform.isIOS', 'false')
            if t != s:
                open(p, 'w', encoding='utf-8').write(t)

p = os.path.join(L, 'data', 'pro_service.dart')
s = open(p, encoding='utf-8').read()
s = s.replace('if (kDebugMode && SettingsStore.getIsProDebug())', 'if (true)')
open(p, 'w', encoding='utf-8').write(s)

# Journée de démonstration
test = open(os.path.join(dst, 'tool', 'store_shots_test.dart'), encoding='utf-8').read()
a = test.index('/// Noms des activités')
b = test.index('/// Heure de la scène')
demo = test[a:b].replace('DateTime(2026, 11, 23)', 'DateTime(clock.now().year, clock.now().month, clock.now().day)')
open(os.path.join(L, 'promo_seed.dart'), 'w', encoding='utf-8').write(f"""// Copie de tournage seulement.
import 'package:clock/clock.dart';
import 'package:hive_flutter/hive_flutter.dart';
import 'models/task.dart';
import 'data/task_store.dart';

const lang = String.fromEnvironment('PROMO_LANG', defaultValue: 'fr');

{demo}
Future<void> promoSeed() async {{
  final box = Hive.box<Task>(TaskStore.boxName);
  await box.clear();
  for (final t in demoDay()) {{
    await box.put(t.id, t);
  }}
}}
""")

p = os.path.join(L, 'main.dart')
s = open(p, encoding='utf-8-sig').read()
s = s.replace("import 'dart:io';", "import 'promo_seed.dart';\nimport 'package:flutter/foundation.dart';")
s = s.replace('void main() async {', '''void main() {
  final t0 = DateTime.now();
  final scene = DateTime(t0.year, t0.month, t0.day, 8, 40);
  withClock(Clock(() => scene.add(DateTime.now().difference(t0))), _main);
}

void _main() async {''', 1)
s = s.replace('    await TaskStore.init();\n', '    await TaskStore.init();\n    await promoSeed();\n', 1)
open(p, 'w', encoding='utf-8').write(s)
print('ok', dst)
