"""Tournage DrawWise (version Pro débloquée dans les préférences, pour montrer toutes les analyses).

    python3 shoot_drawwise.py fr|en dossier_sortie
"""
import json, sys
sys.path.insert(0, '/home/claude/promo')
from rec import Session

lang, out = sys.argv[1], sys.argv[2]
loc = {'fr': 'fr-FR', 'en': 'en-US'}[lang]
st = {'flutter.state': json.dumps(json.dumps({'pro': True, 'lang': 'auto', 'theme': 'light'}))}
NAV = {'home': 49, 'stats': 146, 'gen': 244, 'grids': 341}


def num_xy(n):                      # feuille « Vérifier une grille »
    c, r = (n - 1) % 10, (n - 1) // 10
    return 30 + c * 36.4, 485 + r * 36.4


with Session('/home/claude/drawwise/build/web', loc, storage=st, slow=4) as s:
    s.wait(3)
    s.mark('home'); s.wait(2.0)
    s.scroll(195, 500, 2600, 1.4, 0.6)
    s.scroll(195, 500, -2600, 0.9, 0.3)
    s.tap(NAV['stats'], 813, 0.6); s.mark('heat'); s.wait(1.8)
    s.tap(195, 141, 1.0); s.mark('menu'); s.wait(1.0)
    s.tap(100, 381, 1.2); s.mark('pairs')
    s.scroll(195, 500, 1800, 1.4, 0.7)
    s.tap(NAV['gen'], 813, 0.5); s.mark('gen'); s.wait(1.0)
    s.tap(195, 609, 2.2); s.shot(f'{out}/{lang}_gen.png')
    s.tap(344, 770, 0.9)                                   # enregistre la 1re grille
    s.tap(NAV['grids'], 813, 0.5); s.mark('grids'); s.wait(1.0)
    s.tap(195, 146, 0.9); s.mark('check')
    for n in (7, 13, 22, 35, 41):
        x, y = num_xy(n); s.tap(x, y, 0.3)
    s.tap(112, 710, 0.5)                                   # numéro Chance 3
    s.tap(195, 803, 2.4); s.mark('result')
    s.scroll(195, 600, 700, 1.0, 1.4); s.shot(f'{out}/{lang}_check.png')
    s.page.keyboard.press('Escape'); s.wait(0.5)
    s.tap(NAV['home'], 813, 0.5); s.tap(195, 91, 1.0); s.mark('euro')
    s.tap(100, 139, 2.6); s.shot(f'{out}/{lang}_euro.png')
    s.mark('end')
s.to_mp4(f'{out}/{lang}.mp4')
json.dump(s.marks_json(), open(f'{out}/{lang}_marks.json', 'w'), indent=1)
print(s.marks_json(), round(s.t_end, 1), len(s.frames))
