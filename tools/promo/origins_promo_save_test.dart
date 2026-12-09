// Génère une sauvegarde de partie avancée pour le tournage de la vidéo (copie temporaire, jamais commitée).
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:origines/models/models.dart';
import 'package:origines/services/services.dart';

Map<String, dynamic> saveUpTo(GameContent c, String lastEra, int periods) {
  final era = c.eras.firstWhere((e) => e.id == lastEra);
  final keep = era.periods.take(periods).map((p) => p.id).toSet();
  final disc = <String>[
    for (final e in c.elements)
      if (c.eras.indexWhere((x) => x.id == e.eraId) < era.index || keep.contains(e.periodId)) e.id,
  ];
  final set = disc.toSet();
  final found = [
    for (final r in c.recipes)
      if (r.results.every(set.contains) && set.contains(r.a) && (r.b == null || set.contains(r.b)) &&
          (r.trigger == null || set.contains(r.trigger)))
        r.key,
  ];
  return {
    'disc': disc, 'order': disc.reversed.where((id) => !c.byId(id)!.isTrigger).toList(), 'found': found,
    'mix': <String>[], 'fusions': found.length + 40, 'moves': found.length + 135,
    'at': {for (var i = 0; i < disc.length; i++) if (!c.startIds.contains(disc[i])) disc[i]: (i * 1.25).round() + 3},
    'right': false, 'lab': <Object>[], 'help': 'easy',
  };
}

void main() {
  test('save', () async {
    TestWidgetsFlutterBinding.ensureInitialized();
    TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger.setMockMessageHandler('flutter/assets', (m) async {
      final key = Uri.decodeFull(utf8.decode(m!.buffer.asUint8List()));
      final f = File('build/unit_test_assets/$key');
      if (f.existsSync()) return ByteData.view(f.readAsBytesSync().buffer);
      if (key.startsWith('assets/data/i18n/')) return ByteData.view(Uint8List.fromList(utf8.encode('{}')).buffer);
      return null;
    });
    final c = await loadContent('fr');
    final eras = [for (final e in c.eras) '${e.id}:${e.periods.length}'];
    File('/tmp/or_eras.txt').writeAsStringSync(eras.join('\n'));
    final era = const String.fromEnvironment('ERA', defaultValue: 'paleozoique');
    final n = int.parse(const String.fromEnvironment('PER', defaultValue: '3'));
    final save = saveUpTo(c, era, n);
    final set = (save['disc'] as List).cast<String>().toSet();
    final next = c.eras.firstWhere((e) => e.id == era).periods[n].id;
    final rs = c.recipes.where((r) => r.b != null && r.trigger == null &&
        r.results.any((id) => c.byId(id)!.periodId == next) && set.contains(r.a) && set.contains(r.b!) && r.a != r.b).toList();
    final r = rs.first;
    final r2 = rs.firstWhere((x) => {x.a, x.b}.intersection({r.a, r.b}).isEmpty && !x.results.any(r.results.contains));
    final extra = <String>[for (final id in (save['order'] as List).cast<String>()) if (!{r.a, r.b, r2.a, r2.b}.contains(id)) id].take(1).toList();
    save['lab'] = [
      {'e': r.a, 'x': 90.0, 'y': 330.0},
      {'e': r.b!, 'x': 270.0, 'y': 330.0},
      {'e': r2.a, 'x': 90.0, 'y': 170.0},
      {'e': r2.b!, 'x': 270.0, 'y': 170.0},
      {'e': extra[0], 'x': 180.0, 'y': 480.0},
    ];
    File('/tmp/or_save.json').writeAsStringSync(json.encode(save));
    File('/tmp/or_recipe.txt').writeAsStringSync('${r.a} + ${r.b} -> ${r.results} ; ${r2.a} + ${r2.b} -> ${r2.results} ; extra $extra');
  });
}
