"""Tournage FlowDay (copie web faite par flowday_web.py : journée de démonstration, 8 h 40, Pro débloqué).

    python3 shoot_flowday.py fr|en dossier_sortie
"""
import json, os, sys
sys.path.insert(0, '/home/claude/promo')
from rec import Session

lang, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
loc = {'fr': 'fr-FR', 'en': 'en-US'}[lang]
NAV = {'now': 49, 'day': 146, 'cal': 244, 'set': 341}
Y = 813
NEW = {'fr': 'Appeler mamie', 'en': 'Call grandma'}[lang]
storage = {
    'flutter.onboarding_done': 'true', 'flutter.first_launch': 'false',
    'flutter.initial_permissions_requested': 'true',
    'flutter.name': json.dumps({'fr': 'Léa', 'en': 'Emma'}[lang]),
    'flutter.theme_color': str(0xFF7F77DD), 'flutter.theme_mode': '1',
    'flutter.locale': json.dumps(lang),
    'flutter.google_signin_declined': 'true', 'flutter.review_requested': 'true',
}

with Session(f'/tmp/fd_web/build/web_{lang}', loc, slow=4, storage=storage) as s:
    s.wait(4)
    # 1. Maintenant : l'activité en cours et son compte à rebours
    s.mark('now'); s.wait(2.4)
    s.scroll(195, 500, 420, 1.2, 0.8)
    # 2. Planning de la journée
    s.tap(NAV['day'], Y, 0.8); s.mark('day')
    s.scroll(195, 500, 900, 1.8, 0.6)
    s.scroll(195, 500, -900, 1.0, 0.4)
    # 3. Nouvelle activité
    s.tap(195, 738, 0.9); s.mark('add')
    s.tap(300, 97, 0.3); s.type(NEW, 0.07); s.wait(0.4)
    s.tap(195, 160, 0.3)                           # ferme le clavier
    s.touch_drag(58, 486, 58, 36, 1.2, 0.5)       # heure : 18 h
    s.touch_drag(240, 486, 240, 270, 0.9, 0.5)    # durée : 30 min
    s.tap(333, 475, 1.0)                           # alarme…
    s.tap(342, 594, 0.7)                           # … 5 min avant (OK)
    s.tap(195, 726, 1.2)                           # « Ajouter à ma journée »
    s.scroll(195, 500, 1500, 1.4, 1.4)
    # 4. Agenda
    s.tap(NAV['cal'], Y, 0.8); s.mark('cal')
    s.tap(195, 200, 1.6)
    # 5. Réglages : thème jour, vert
    s.tap(NAV['set'], Y, 0.8); s.mark('theme')
    s.tap(95, 321, 0.8)
    s.tap(195, 435, 0.9)
    s.tap(NAV['now'], Y, 2.2)
    s.mark('end')
s.to_mp4(f'{out}/{lang}.mp4')
json.dump(s.marks_json(), open(f'{out}/{lang}_marks.json', 'w'), indent=1)
print(s.marks_json(), round(s.t_end, 1), len(s.frames))
