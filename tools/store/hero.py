"""Image App Store « en-tête de la page produit + résultats de recherche ».

Une seule image universelle de 5244 × 2950 px (16:9, PNG sans transparence),
qu'Apple recadre en 21:9 pour l'en-tête (3840 × 1646) et en 3:2 pour les
résultats de recherche. Tout le contenu reste donc dans la zone commune aux
deux recadrages (marges : 410 px à gauche et à droite, 351 px en haut et en bas).

Usage : python3 hero.py <dépôt de l'appli> <captures brutes> <dossier du kit>
Pour chaque langue de la fiche Apple : nom et sous-titre de kit.json, trois
captures de shots.json (les 1re, 2e et 3e, ou la clé « hero » de shots.json),
écrit « App Store/<langue>/entete-et-recherche-5244x2950.png ».
"""
import json, os, re, sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(__file__))
from build_kit import APPLE_LOCALE, shots_lang  # noqa: E402

W, H = 5244, 2950
SAFE_X, SAFE_Y = 410, 351


def fit(d, text, path, size, maxw):
    while size > 40:
        f = ImageFont.truetype(path, size)
        if d.textlength(text, font=f) <= maxw:
            return f
        size -= 6
    return ImageFont.truetype(path, size)


def hero(cfg, shots, name, subtitle, lang):
    ja = lang == 'ja'
    im = Image.new('RGB', (W, H), tuple(cfg['bg']))
    d = ImageDraw.Draw(im)
    top_c, bg = cfg.get('bg_top', cfg['bg']), cfg['bg']
    for y in range(H):
        k = max(0.0, 1 - y / H)
        d.line([(0, y), (W, y)], fill=tuple(int(bg[i] + (top_c[i] - bg[i]) * k) for i in range(3)))
    tfp = cfg['cjk_bold'] if ja else cfg['title_font']
    sfp = cfg['cjk_regular'] if ja else cfg['body_font']
    if lang in cfg.get('fonts_by_lang', {}):
        tfp, sfp = cfg['fonts_by_lang'][lang]
    # Texte à gauche, téléphones à droite, dans la zone sûre.
    text_w = 1900
    x0 = SAFE_X + 80
    tf = fit(d, name, tfp, 260, text_w)
    sf = fit(d, subtitle, sfp, 120, text_w)
    block = tf.size + 60 + sf.size
    y = (H - block) // 2
    d.text((x0, y), name, font=tf, fill=tuple(cfg['accent']))
    d.text((x0, y + tf.size + 60), subtitle, font=sf, fill=tuple(cfg['text']))
    # Trois captures en éventail.
    ph = H - 2 * SAFE_Y - 120
    area_x = x0 + text_w + 120
    area_w = W - SAFE_X - 60 - area_x
    imgs = [Image.open(p).convert('RGB') for p in shots]
    pw = int(imgs[0].width * ph / imgs[0].height)
    gap = (area_w - pw) // max(1, len(imgs) - 1) if len(imgs) > 1 else 0
    b, r = 22, 90
    # Gauche, droite, puis celle du milieu (plus grande) par-dessus.
    for i in ([0, 2, 1] if len(imgs) == 3 else range(len(imgs))):
        sh = imgs[i]
        h = ph - (0 if i == 1 or len(imgs) != 3 else 140)
        w = int(sh.width * h / sh.height)
        sh = sh.resize((w, h), Image.LANCZOS)
        x = area_x + i * gap + (pw - w) // 2
        yy = (H - h) // 2
        d.rounded_rectangle([x - b, yy - b, x + w + b, yy + h + b], radius=r + b,
                            fill=tuple(cfg.get('bezel', [8, 8, 10])), outline=tuple(cfg['frame']), width=5)
        mask = Image.new('L', (w, h), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, w, h], radius=r, fill=255)
        im.paste(sh, (x, yy), mask)
    return im


def main(repo, gold, kit_dir):
    k = json.load(open(os.path.join(repo, 'store', 'kit.json'), encoding='utf-8'))
    cfg = json.load(open(os.path.join(repo, 'store', 'shots.json'), encoding='utf-8'))
    pick = cfg.get('hero', cfg['shots'][:3])
    for lc, v in k['listing'].items():
        if 'apple' not in v:
            continue
        lg = shots_lang(lc, v)
        shots = [os.path.join(gold, f'{lg}_{s}.png') for s in pick]
        a = v['apple']
        im = hero(cfg, shots, re.split(r'\s*[:：]', a['name'])[0].strip(), a['subtitle'], lg)
        out = os.path.join(kit_dir, 'App Store', APPLE_LOCALE[lc], 'entete-et-recherche-5244x2950.png')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        im.save(out, optimize=True)
    print('ok', kit_dir)


if __name__ == '__main__':
    main(*sys.argv[1:4])
