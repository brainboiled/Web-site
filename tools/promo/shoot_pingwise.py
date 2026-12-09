"""Tournage PingWise (mode démonstration : données fictives, affiché par l'appli ; Pro débloqué dans la copie web).

    python3 shoot_pingwise.py fr|en dossier_sortie
"""
import json, sys
sys.path.insert(0, '/home/claude/promo')
from rec import Session

lang, out = sys.argv[1], sys.argv[2]
loc = {'fr': 'fr-FR', 'en': 'en-US'}[lang]
NAV = {'points': 39, 'stats': 117, 'match': 195, 'agenda': 273, 'pro': 351}
Y = 813

with Session('/tmp/pw_web/build/web', loc, slow=4) as s:
    s.wait(3)
    s.mark('points'); s.wait(2.2)
    s.scroll(195, 500, 1100, 1.3, 0.9)
    s.tap(NAV['stats'], Y, 0.6); s.mark('stats'); s.wait(1.2)
    s.scroll(195, 500, 650, 1.0, 1.4)
    s.tap(NAV['match'], Y, 0.6); s.mark('match'); s.wait(1.4)
    s.scroll(195, 500, 700, 1.1, 1.3)
    s.tap(NAV['agenda'], Y, 0.6); s.mark('agenda'); s.wait(2.0)
    s.tap(NAV['pro'], Y, 0.6); s.mark('pro'); s.wait(1.0)
    s.tap(195, 136, 0.8); s.tap(285, 800, 0.8)
    s.tap(195, 92, 0.4); s.type('Dupont', 0.05); s.wait(0.3)
    s.tap(195, 319, 1.0); s.mark('live')
    for who in 'MMAMMAMM':
        s.tap(102 if who == 'M' else 288, 276, 0.45)
    s.wait(0.6); s.shot(f'{out}/{lang}_live.png')
    s.page.go_back(); s.wait(0.6); s.page.go_back(); s.wait(0.6)
    s.tap(195, 200, 0.8); s.mark('conseil'); s.wait(1.4)
    s.scroll(195, 500, 1500, 1.2, 0.5)
    s.tap(195, 486, 0.8); s.mark('fiche'); s.wait(2.4); s.shot(f'{out}/{lang}_fiche.png')
    s.mark('end')
s.to_mp4(f'{out}/{lang}.mp4')
json.dump(s.marks_json(), open(f'{out}/{lang}_marks.json', 'w'), indent=1)
print(s.marks_json(), round(s.t_end, 1), len(s.frames))
