"""Copie web de RingWise pour le tournage (jamais commitée dans le dépôt de l'appli).

    python3 ringwise_web.py <dépôt RingWise> <copie>

- Tireur de démonstration (carabine 10 m, 8 semaines d'historique, séance du jour en cours) repris de
  tool/store_shots_test.dart, enregistré avant le démarrage.
- Version complète débloquée (AppStore.premiumDefault).
Puis : flutter build web --release --dart-define=PROMO_LANG=<langue>
"""
import os, shutil, sys

src, dst = sys.argv[1], sys.argv[2]
shutil.rmtree(dst, ignore_errors=True)
shutil.copytree(src, dst, ignore=shutil.ignore_patterns('build', '.dart_tool', '.git'))
L = os.path.join(dst, 'lib')

test = open(os.path.join(dst, 'tool', 'store_shots_test.dart'), encoding='utf-8').read()
a = test.index('/// Groupement d')
b = test.index('void main()')
demo = test[a:b]
open(os.path.join(L, 'promo_seed.dart'), 'w', encoding='utf-8').write(f"""// Copie de tournage seulement.
import 'dart:math';
import 'i18n_core.dart';
import 'scoring.dart';
import 'session.dart';
import 'sights_data.dart';
import 'store.dart';

const lang = String.fromEnvironment('PROMO_LANG', defaultValue: 'fr');

{demo}
Future<void> promoSeed() async {{
  langOverride = lang;
  AppStore.premiumDefault = true;
  await demoStore().save();
}}
""")

p = os.path.join(L, 'widgets.dart')   # Platform.environment n'existe pas sur le web
s = open(p, encoding='utf-8').read()
s = s.replace("Platform.environment.containsKey('FLUTTER_TEST')", 'false')
open(p, 'w', encoding='utf-8').write(s)

p = os.path.join(L, 'main.dart')
s = open(p, encoding='utf-8').read()
s = s.replace('void main() => runApp(const RingWiseApp());',
              'void main() async {\n  WidgetsFlutterBinding.ensureInitialized();\n  await promoSeed();\n  runApp(const RingWiseApp());\n}')
s = "import 'promo_seed.dart';\n" + s
open(p, 'w', encoding='utf-8').write(s)
print('ok', dst)
