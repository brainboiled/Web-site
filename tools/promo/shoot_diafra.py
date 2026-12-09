"""Tournage Diafra (version complète débloquée dans les préférences de la copie web).

    python3 shoot_diafra.py fr|en dossier_sortie
"""
import json, sys
sys.path.insert(0, '/home/claude/promo')
from rec import Session

lang, out = sys.argv[1], sys.argv[2]
loc = {'fr': 'fr-FR', 'en': 'en-US'}[lang]
st = {'flutter.premium': 'true'}

with Session('/tmp/df_web/build/web', loc, storage=st, slow=4) as s:
    s.wait(3)
    s.mark('onb'); s.wait(1.0)
    s.tap(195, 272, 0.6)                  # « je connais les bases »
    s.tap(195, 530, 0.7); s.tap(100, 620, 0.8)   # marque : Sony
    s.tap(195, 588, 0.8); s.tap(195, 175, 0.8)   # modèle : A7 IV
    s.tap(195, 661, 1.2)                  # Commencer
    s.mark('lessons'); s.wait(1.2)
    s.scroll(195, 500, 2400, 1.6, 0.6)
    s.scroll(195, 500, -2400, 0.9, 0.3)
    s.tap(195, 408, 0.6); s.mark('lesson'); s.wait(1.8)  # leçon 2 : l'ouverture
    s.scroll(195, 500, 500, 0.9, 0.8)
    s.page.go_back(); s.wait(0.6)
    s.tap(325, 813, 1.6); s.tap(65, 546, 0.6)            # simulateur, sans la visite guidée
    s.mark('sim'); s.wait(1.0)
    s.drag(150, 491, 300, 491, 1.2, 1.4); s.mark('zoom')           # bague de zoom : 50 -> 28 mm
    s.tap(186, 32, 1.0); s.mark('ex'); s.wait(1.4)                    # exercices guidés
    s.tap(195, 690, 1.0); s.mark('cascade'); s.wait(1.2)              # « Eau soyeuse »
    s.drag(30, 730, 180, 730, 1.8, 1.4); s.mark('slow')               # vitesse 1/500 -> 1/8 : l'eau devient voile
    s.drag(170, 668, 240, 668, 1.1, 2.2); s.mark('ok')                # diaphragme fermé de 2 IL : bien exposé
    s.shot(f'{out}/{lang}_ok.png')
    s.mark('end')
s.to_mp4(f'{out}/{lang}.mp4')
json.dump(s.marks_json(), open(f'{out}/{lang}_marks.json', 'w'), indent=1)
print(s.marks_json(), round(s.t_end, 1), len(s.frames))
