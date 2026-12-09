"""Tournage MorseTree (version complète : copie web compilée avec MORSETREE_PRO=true).

    python3 shoot_morsetree.py fr|en dossier_sortie

Écoute : Chromium lit un faux micro (fichier WAV de morse fait par morsewav.py). Pour le ralenti ×4, le WAV
est 4 fois plus lent et 4 fois plus grave (175 Hz, 3,75 mots/min) et la copie web multiplie la fréquence
d'échantillonnage du décodeur par 4 (--dart-define=PROMO_SLOW=4, ligne sampleRate de listen_controller.dart) :
l'appli entend 700 Hz à 15 mots/min, comme dans la vidéo remise à vitesse normale.
"""
import json, os, subprocess, sys
sys.path.insert(0, '/home/claude/promo')
from rec import Session
from PIL import Image, ImageChops, ImageStat

lang, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
loc = {'fr': 'fr-FR', 'en': 'en-US'}[lang]
HERE = os.path.dirname(os.path.abspath(__file__))
SLOW = 4
WRITE = {'fr': 'BONJOUR', 'en': 'HELLO'}[lang]
HEAR = {'fr': 'SALUT', 'en': 'HI ALL'}[lang]
NAV = {'key': 60, 'text': 150, 'listen': 240, 'learn': 330}
Y = 808
TRAIT, POINT, KY = 100, 290, 680
CODE = {'S': '...', 'O': '---'}

wav = f'/tmp/mt_{lang}.wav'
# 1 s de silence au début (4 s réelles), puis le message au ralenti
subprocess.run(['python3', os.path.join(HERE, 'morsewav.py'), HEAR, str(15 / SLOW), wav,
                str(0.6 * SLOW), str(700 / SLOW)], check=True, stdout=subprocess.DEVNULL)


def letter_shown(s):
    """lettre demandée en mode Émettre (T ou E), par comparaison avec deux modèles"""
    p = '/tmp/mt_q.png'
    s.shot(p)
    im = Image.open(p).resize((390, 844)).crop((10, 555, 55, 615)).convert('L')
    d = {k: ImageStat.Stat(ImageChops.difference(
        im, Image.open(os.path.join(HERE, 'cfg', f'morsetree_{k}.png')).convert('L'))).mean[0] for k in 'TE'}
    return min(d, key=d.get)


with Session('/tmp/mt_web/build/web', loc, slow=SLOW, slow_timers=True,
             storage={'flutter.helpSeen': 'true', 'flutter.reviewAsked': 'true'},
             args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream',
                   f'--use-file-for-fake-audio-capture={wav}%noloop']) as s:
    s.wait(3)
    # 1. Manipuler : SOS au manipulateur
    s.mark('key')
    for ch in 'SOS':
        for c in CODE[ch]:
            s.tap(TRAIT if c == '-' else POINT, KY, 0.16)
        s.wait(1.05)
    s.tap(195, 746, 0.8)
    # 2. Écrire : le message joué sur la carte
    s.tap(NAV['text'], Y, 0.7); s.mark('text')
    s.tap(195, 669, 0.3); s.type(WRITE, 0.12)   # « En direct » : chaque lettre est jouée sur la carte
    s.wait(4.2)
    # 3. Écouter : faux micro
    s.tap(NAV['listen'], Y, 0.5); s.mark('listen')
    s.tap(48, 705, 0.2)
    s.wait(5.4)
    s.tap(48, 705, 0.6)
    # 4. Apprendre : mode Émettre, trois signes
    s.tap(NAV['learn'], Y, 0.8); s.mark('learn')
    s.tap(290, 746, 0.9)
    for _ in range(2):
        k = letter_shown(s)
        s.tap(TRAIT if k == 'T' else POINT, KY, 1.3)
    # 5. Les neuf cartes
    s.tap(NAV['key'], Y, 0.6); s.mark('cards')
    for _ in range(3):
        s.touch_drag(330, 270, 60, 270, 0.25, 0.15)
    for x in (194, 252):   # points sous la carte : universelle, puis japonais
        s.tap(x, 494, 0.9)
    # 6. Réglages : thème clair
    s.tap(357, 22, 0.9); s.mark('settings')
    s.tap(137, 251, 1.2)
    s.tap(347, 64, 1.6)
    s.mark('end')
s.to_mp4(f'{out}/{lang}.mp4')
json.dump(s.marks_json(), open(f'{out}/{lang}_marks.json', 'w'), indent=1)
print(s.marks_json(), round(s.t_end, 1), len(s.frames))
