"""Tournage Origins : partie avancée (premières civilisations, « Les temps humains » débloqués),
générée par tool/promo_save_test.dart dans la copie web (/tmp/or_save.json).

    python3 shoot_origins.py fr|en dossier_sortie
"""
import json, sys
sys.path.insert(0, '/home/claude/promo')
from rec import Session

lang, out = sys.argv[1], sys.argv[2]
loc = {'fr': 'fr-FR', 'en': 'en-US'}[lang]
save = open('/tmp/or_save.json').read()
st = {'flutter.origines.save.v2': json.dumps(save), 'flutter.origines.premium.v1': 'true',
      'flutter.origines.tour_seen': 'true', 'flutter.origines.cloud_asked': 'true',
      'flutter.origines.lang': json.dumps(lang)}

with Session('/tmp/or_web/build/web', loc, storage=st, slow=6) as s:
    s.wait(3)
    s.mark('lab'); s.wait(1.6)
    s.mark('fuse1'); s.drag(270, 330, 95, 335, 1.1, 0.2)          # rivière + agriculture
    s.mark('card1'); s.wait(3.4)
    s.tap(353, 383, 0.8)                                            # ferme la carte
    s.mark('fuse2'); s.drag(270, 170, 95, 175, 1.1, 0.2)          # arbre + poterie
    s.mark('card2'); s.wait(3.4); s.shot(f'{out}/{lang}_card2.png')
    s.tap(353, 383, 0.8)
    # fiche de l'élément : appui long sur la roue (posée à la place de la poterie)
    s.page.mouse.move(90, 170); s.page.mouse.down(); s.wait(0.2); s.page.mouse.up()
    s.mark('sheet'); s.wait(1.8)
    s.scroll(195, 500, 900, 1.4, 1.6); s.shot(f'{out}/{lang}_sheet.png')
    s.page.keyboard.press('Escape'); s.wait(0.8)
    s.tap(316, 716, 0.6); s.mark('journal'); s.wait(1.6)           # journal des origines
    s.scroll(195, 450, 1400, 1.6, 1.4); s.shot(f'{out}/{lang}_journal.png')
    s.mark('end')
s.to_mp4(f'{out}/{lang}.mp4')
json.dump(s.marks_json(), open(f'{out}/{lang}_marks.json', 'w'), indent=1)
print(s.marks_json(), round(s.t_end, 1), len(s.frames))
