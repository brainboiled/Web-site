"""Montage d'une vidéo courte 1080x1920 (TikTok, Reels, Facebook) à partir d'un tournage live.

    python3 compose.py config.json out.mp4

config.json :
  colors   : fond, fond2, texte, gris, accent  (les couleurs de l'appli, charte du site)
  font_title, font_body : polices TTF
  icon     : icône de l'appli (PNG)
  name     : nom de l'appli ; hook / hook_sub : phrases de l'intro
  rec      : vidéo du tournage (780x1688) ; rec_start / rec_end : morceau gardé (s)
  captions : [{"t": début (s, temps du tournage), "title": "...", "sub": "..."}], chacune jusqu'à la suivante
  outro    : {"title": "...", "line": "...", "badge": "disponible" | "bientot", "site": "brainboiled.com"}
  footer   : petite mention permanente en bas (facultatif, ex. 18+)
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import json, math, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
PH_H = 1220                      # hauteur du téléphone à l'écran
PH_W = round(PH_H * 390 / 844)
PH_X = (W - PH_W) // 2
PH_Y = 500
RAD = 56
INTRO, OUTRO = 2.6, 4.0


def hexc(h, a=255):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, f, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def background(c):
    """dégradé vertical doux + halo de la couleur d'accent"""
    bg = Image.new('RGB', (W, H), hexc(c['fond'])[:3])
    top, bot = hexc(c['fond']), hexc(c['fond2'])
    grad = Image.new('RGB', (1, 256))
    for y in range(256):
        k = y / 255
        grad.putpixel((0, y), tuple(int(top[i] * (1 - k) + bot[i] * k) for i in range(3)))
    bg = grad.resize((W, H), Image.BICUBIC)
    halo = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((W * 0.1, H * 0.22, W * 0.9, H * 0.95), fill=hexc(c['accent'], 46))
    bg = bg.convert('RGBA'); bg.alpha_composite(halo.filter(ImageFilter.GaussianBlur(160)))
    return bg


class Composer:
    def __init__(self, cfg):
        self.c = cfg
        col = cfg['colors']
        self.bg = background(col)
        self.ft = lambda s: font(cfg['font_title'], s)
        self.fb = lambda s: font(cfg['font_body'], s)
        self.icon = Image.open(cfg['icon']).convert('RGBA')
        # masque arrondi et ombre du téléphone
        m = Image.new('L', (PH_W * 3, PH_H * 3), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, PH_W * 3 - 1, PH_H * 3 - 1), RAD * 3, fill=255)
        self.mask = m.resize((PH_W, PH_H), Image.LANCZOS)
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((PH_X, PH_Y + 26, PH_X + PH_W, PH_Y + PH_H + 26), RAD, fill=(0, 0, 0, 150))
        self.shadow = sh.filter(ImageFilter.GaussianBlur(34))
        ring = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ring).rounded_rectangle((PH_X - 9, PH_Y - 9, PH_X + PH_W + 9, PH_Y + PH_H + 9), RAD + 9,
                                               outline=hexc('#000000', 255), width=9)
        ImageDraw.Draw(ring).rounded_rectangle((PH_X - 10, PH_Y - 10, PH_X + PH_W + 10, PH_Y + PH_H + 10), RAD + 10,
                                               outline=hexc(col['texte'], 60), width=2)
        self.ring = ring
        self.caps = cfg['captions']
        self._cap_cache = {}
        self.footer = None
        if cfg.get('footer'):
            fl = Image.new('RGBA', (W, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(fl)
            f = self.fb(25)
            lines = wrap(d, cfg['footer'], f, W - 120)[:2]
            for i, l in enumerate(lines):
                d.text((W / 2, 18 + i * 31), l, font=f, fill=hexc(col['gris'], 230), anchor='mt')
            self.footer = fl

    # -- textes au-dessus du téléphone
    def caption_img(self, i):
        if i in self._cap_cache:
            return self._cap_cache[i]
        col = self.c['colors']; cap = self.caps[i]
        im = Image.new('RGBA', (W, PH_Y), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        size = 84
        while True:
            f = self.ft(size); lines = wrap(d, cap['title'], f, W - 140)
            if len(lines) <= 2 or size <= 60:
                break
            size -= 4
        fs = self.fb(40)
        sub = wrap(d, cap.get('sub', ''), fs, W - 160)[:2] if cap.get('sub') else []
        lh, sh = int(size * 1.08), 50
        total = len(lines) * lh + (18 + len(sub) * sh if sub else 0)
        y = 210 + (PH_Y - 210 - 40 - total) / 2
        for l in lines:
            d.text((W / 2, y), l, font=f, fill=hexc(col['texte']), anchor='mt'); y += lh
        if sub:
            y += 18
            for l in sub:
                d.text((W / 2, y), l, font=fs, fill=hexc(col['accent']), anchor='mt'); y += sh
        self._cap_cache[i] = im
        return im

    def cap_index(self, t):
        idx = -1
        for i, cp in enumerate(self.caps):
            if t >= cp['t']:
                idx = i
        return idx

    # -- images
    def frame_live(self, phone, t_rec, t_seg):
        fr = self.bg.copy()
        k = ease(t_seg / 0.6)                                  # entrée du téléphone
        dy = int((1 - k) * 160)
        fr.alpha_composite(self.shadow, (0, dy))
        fr.alpha_composite(self.ring, (0, dy))
        fr.paste(phone, (PH_X, PH_Y + dy), self.mask)
        i = self.cap_index(t_rec)
        if i >= 0:
            t_in = t_rec - self.caps[i]['t']
            a = ease(t_in / 0.35)
            img = self.caption_img(i)
            if a < 1:
                img = img.copy(); img.putalpha(img.getchannel('A').point(lambda v: int(v * a)))
            fr.alpha_composite(img, (0, int((1 - a) * 30)))
        if self.footer:
            fr.alpha_composite(self.footer, (0, H - 180))
        return fr

    def frame_intro(self, t):
        col = self.c['colors']; fr = self.bg.copy(); d = ImageDraw.Draw(fr)
        k = ease(t / 0.7); s = int(300 + 60 * k)
        ic = self.icon.resize((s, s), Image.LANCZOS)
        m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, s - 1, s - 1), int(s * 0.22), fill=255)
        ic.putalpha(Image.composite(ic.getchannel('A'), Image.new('L', (s, s), 0), m))
        a = int(255 * k)
        layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); layer.alpha_composite(ic, ((W - s) // 2, 560 - s // 2))
        dl = ImageDraw.Draw(layer)
        dl.text((W / 2, 800), self.c['name'], font=self.ft(130), fill=hexc(col['texte']), anchor='mt')
        k2 = ease((t - 0.5) / 0.5)
        y = 990
        for l in wrap(dl, self.c['hook'], self.fb(56), W - 160):
            dl.text((W / 2, y + (1 - k2) * 30), l, font=self.fb(56), fill=hexc(col['accent'], int(255 * k2)), anchor='mt'); y += 70
        if self.c.get('hook_sub'):
            y += 16
            for l in wrap(dl, self.c['hook_sub'], self.fb(40), W - 200):
                dl.text((W / 2, y), l, font=self.fb(40), fill=hexc(col['gris'], int(230 * k2)), anchor='mt'); y += 52
        layer.putalpha(layer.getchannel('A').point(lambda v: v * a // 255))
        fr.alpha_composite(layer)
        return fr

    def frame_outro(self, t, last_phone):
        col = self.c['colors']; o = self.c['outro']
        fr = self.bg.copy()
        k = ease(t / 0.6)
        layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(layer)
        s = 260
        ic = self.icon.resize((s, s), Image.LANCZOS)
        m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, s - 1, s - 1), int(s * 0.22), fill=255)
        ic.putalpha(Image.composite(ic.getchannel('A'), Image.new('L', (s, s), 0), m))
        layer.alpha_composite(ic, ((W - s) // 2, 420))
        dl.text((W / 2, 730), self.c['name'], font=self.ft(120), fill=hexc(col['texte']), anchor='mt')
        y = 900
        for l in wrap(dl, o['title'], self.fb(52), W - 160):
            dl.text((W / 2, y), l, font=self.fb(52), fill=hexc(col['accent']), anchor='mt'); y += 66
        y += 50
        # pastille store / badges officiels des deux stores
        f = self.fb(44); txt = o['line']
        if o.get('badge') == 'stores':
            dl.text((W / 2, y), txt, font=self.fb(42), fill=hexc(col['texte']), anchor='mt'); y += 80
            bh = 120
            ap = Image.open(os.path.join(HERE, 'badges', 'app-store.png')).convert('RGBA')
            ap = ap.resize((round(ap.width * bh / ap.height), bh), Image.LANCZOS)
            gp = Image.open(os.path.join(HERE, 'badges', f"google-play-{o.get('lang', 'en')}.png")).convert('RGBA')
            gp = gp.resize((round(gp.width * bh / gp.height), bh), Image.LANCZOS)
            gap = 36; x = (W - ap.width - gap - gp.width) // 2
            layer.alpha_composite(ap, (x, int(y))); layer.alpha_composite(gp, (x + ap.width + gap, int(y)))
            ph = bh
        else:
            tw = dl.textlength(txt, font=f); pw, ph = tw + 90, 100
            x0 = (W - pw) / 2
            if o.get('badge') == 'disponible':
                dl.rounded_rectangle((x0, y, x0 + pw, y + ph), 50, fill=hexc(col['accent']))
                dl.text((W / 2, y + ph / 2), txt, font=f, fill=hexc(col['sur_accent']), anchor='mm')
            else:
                dl.rounded_rectangle((x0, y, x0 + pw, y + ph), 50, outline=hexc(col['accent']), width=4)
                dl.text((W / 2, y + ph / 2), txt, font=f, fill=hexc(col['texte']), anchor='mm')
        y += ph + 70
        dl.text((W / 2, y), o.get('site', 'brainboiled.com'), font=self.fb(42), fill=hexc(col['gris']), anchor='mt')
        dl.text((W / 2, H - 250), 'BrainBoiled', font=self.fb(36), fill=hexc(col['gris'], 200), anchor='mt')
        layer.putalpha(layer.getchannel('A').point(lambda v: int(v * k)))
        if last_phone is not None and k < 1:   # le téléphone s'efface
            fr.alpha_composite(self.shadow)
            ph = last_phone.copy().convert('RGBA'); ph.putalpha(self.mask.point(lambda v: int(v * (1 - k))))
            fr.alpha_composite(ph, (PH_X, PH_Y))
        fr.alpha_composite(layer)
        if self.footer:
            fr.alpha_composite(self.footer, (0, H - 180))
        return fr

    # -- rendu
    def render(self, out):
        cfg = self.c
        t0, t1 = cfg['rec_start'], cfg['rec_end']
        dec = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', cfg['rec'],
                                '-vf', f'scale={PH_W}:{PH_H}:flags=lanczos,fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                               stdout=subprocess.PIPE)
        tmp = out[:-4] + '.part.mp4'
        enc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                                '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast',
                                '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        put = lambda im: enc.stdin.write(im.convert('RGB').tobytes())
        for i in range(int(INTRO * FPS)):
            put(self.frame_intro(i / FPS))
        n = 0; last = None; size = PH_W * PH_H * 3
        while True:
            buf = dec.stdout.read(size)
            if len(buf) < size:
                break
            last = Image.frombytes('RGB', (PH_W, PH_H), buf)
            put(self.frame_live(last, t0 + n / FPS, n / FPS)); n += 1
        for i in range(int(OUTRO * FPS)):
            put(self.frame_outro(i / FPS, last))
        enc.stdin.close(); enc.wait(); dec.wait()
        if enc.returncode == 0:
            import os; os.replace(tmp, out)
        return INTRO + n / FPS + OUTRO

    def still(self, kind, t, phone_path=None, out='/tmp/still.png'):
        """image de contrôle : intro / live / outro"""
        if kind == 'intro':
            im = self.frame_intro(t)
        else:
            ph = Image.open(phone_path).convert('RGB').resize((PH_W, PH_H), Image.LANCZOS) if phone_path else None
            im = self.frame_live(ph, t, 5) if kind == 'live' else self.frame_outro(t, ph)
        im.convert('RGB').save(out)


if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    print(Composer(cfg).render(sys.argv[2]))
