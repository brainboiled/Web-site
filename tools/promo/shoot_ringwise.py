"""Tournage RingWise (copie web faite par ringwise_web.py : tireur de démonstration, version complète).

    python3 shoot_ringwise.py fr|en dossier_sortie
"""
import json, os, sys
sys.path.insert(0, '/home/claude/promo')
from rec import Session

lang, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
loc = {'fr': 'fr-FR', 'en': 'en-US'}[lang]
NAV = {'session': 49, 'history': 146, 'gear': 244, 'school': 341}
Y = 813

with Session(f'/tmp/rw_web/build/web_{lang}', loc, slow=4) as s:
    s.wait(5)
    # 1. Séance : le carton compté
    s.mark('session'); s.wait(2.6)
    # 2. Statistiques de la séance (carte de chaleur)
    s.tap(259, 78, 0.6); s.mark('stats'); s.wait(1.4)
    s.scroll(195, 600, 500, 1.0, 0.8)
    # 3. Analyse : causes probables et correction du dioptre
    s.tap(251, 78, 0.6); s.mark('analyse'); s.wait(0.8)
    s.scroll(195, 600, 650, 1.1, 1.4)
    s.scroll(195, 600, 650, 1.1, 1.6)
    # 4. Historique : progression
    s.tap(NAV['history'], Y, 0.6); s.mark('history'); s.wait(1.6)
    s.scroll(195, 600, 450, 1.0, 1.0)
    # 5. Matériel : armes et munitions
    s.tap(NAV['gear'], Y, 0.6); s.mark('gear'); s.wait(2.0)
    # 6. École de tir : simulateur de visée
    s.tap(NAV['school'], Y, 0.6); s.mark('school'); s.wait(1.2)
    s.tap(195, 113, 1.0); s.mark('sim')
    for _ in range(4):
        s.tap(195, 451, 0.9)   # lâcher
        s.tap(195, 451, 0.5)   # reprendre
    s.wait(0.6)
    s.mark('end')
s.to_mp4(f'{out}/{lang}.mp4')
json.dump(s.marks_json(), open(f'{out}/{lang}_marks.json', 'w'), indent=1)
print(s.marks_json(), round(s.t_end, 1), len(s.frames))
