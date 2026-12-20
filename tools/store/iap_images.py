"""Images promotionnelles des achats intégrés (App Store, 1024x1024, sans texte) et badges transparents."""
import math
from PIL import Image, ImageDraw, ImageFilter, ImageChops
S = 2048  # dessin en 2x puis réduction
OUT = '/tmp/iap/'
A = '/home/claude/web-site/assets/apps/'
OI = '/home/claude/origins/assets/icons/'

def hexc(h, a=255): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (a,)

def radial(c_in, c_out, center=(0.5, 0.45), r=0.75):
    small = Image.new('RGBA', (256, 256))
    px = small.load(); ci, co = hexc(c_in), hexc(c_out)
    for y in range(256):
        for x in range(256):
            t = min(1, math.hypot(x/255-center[0], y/255-center[1]) / r)
            px[x, y] = tuple(int(ci[k]*(1-t)+co[k]*t) for k in range(4))
    return small.resize((S, S), Image.BICUBIC)

def ring(im, r, w, col, cx=S//2, cy=S//2):
    d = ImageDraw.Draw(im); d.ellipse((cx-r, cy-r, cx+r, cy+r), outline=col, width=w)

def ticks(im, r, n, l, w, col, cx=S//2, cy=S//2, every=0, l2=0):
    d = ImageDraw.Draw(im)
    for i in range(n):
        a = 2*math.pi*i/n - math.pi/2; L = l2 if every and i % every == 0 else l
        d.line((cx+r*math.cos(a), cy+r*math.sin(a), cx+(r-L)*math.cos(a), cy+(r-L)*math.sin(a)), fill=col, width=w)

def glow(im, r, col, blur, cx=S//2, cy=S//2):
    g = Image.new('RGBA', (S, S), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((cx-r, cy-r, cx+r, cy+r), fill=col)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))

def star(cx, cy, R, rr=0.42, n=5, rot=-math.pi/2):
    return [(cx+(R if i % 2 == 0 else R*rr)*math.cos(rot+i*math.pi/n), cy+(R if i % 2 == 0 else R*rr)*math.sin(rot+i*math.pi/n)) for i in range(2*n)]

def badge(gold, dark, size=S):
    """Médaille BrainBoiled « version payante » : disque or, liseré, étoile sombre."""
    b = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(b); c = size/2
    d.ellipse((0, 0, size-1, size-1), fill=hexc(dark))
    d.ellipse((size*0.06, size*0.06, size*0.94, size*0.94), fill=hexc(gold))
    d.ellipse((size*0.13, size*0.13, size*0.87, size*0.87), outline=hexc(dark, 120), width=int(size*0.02))
    d.polygon(star(c, c*1.04, size*0.3), fill=hexc(dark))
    return b

def put_badge(im, gold, dark, size=520, pos=(1420, 1420)):
    sh = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((pos[0]+20, pos[1]+30, pos[0]+size+20, pos[1]+size+30), fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30)))
    im.alpha_composite(badge(gold, dark, size), pos)

def paste_center(im, sym, size, cx=S//2, cy=S//2):
    k = size / max(sym.size); s = sym.resize((round(sym.width*k), round(sym.height*k)), Image.LANCZOS)
    im.alpha_composite(s, (int(cx-s.width/2), int(cy-s.height/2)))

def save(im, name):
    im.convert('RGB').resize((1024, 1024), Image.LANCZOS).save(OUT+name+'.png')

def key_out(img, bg_test):
    """Rend transparents les pixels de fond d'une icône (bg_test(r,g,b) -> True si fond)."""
    img = img.convert('RGBA'); px = img.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = px[x, y]
            if bg_test(r, g, b): px[x, y] = (r, g, b, 0)
    return img

# ---------------- DrawWise Pro
def drawwise():
    gold, dark = '#FFCA2E', '#0B1630'
    im = radial('#0E3E86', '#060E22')
    glow(im, 640, hexc(gold, 90), 160)
    for k in range(24):  # rayons
        a = 2*math.pi*k/24; g = Image.new('RGBA', (S, S), (0, 0, 0, 0))
        ImageDraw.Draw(g).polygon([(S/2, S/2), (S/2+1500*math.cos(a-0.05), S/2+1500*math.sin(a-0.05)), (S/2+1500*math.cos(a+0.05), S/2+1500*math.sin(a+0.05))], fill=hexc(gold, 26))
        im.alpha_composite(g)
    ring(im, 860, 18, hexc(gold)); ring(im, 820, 6, hexc(gold, 140))
    ticks(im, 800, 60, 22, 6, hexc(gold, 160))
    fg = Image.open('/home/claude/drawwise/assets/icon/foreground.png').convert('RGBA')
    bb = fg.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
    paste_center(im, fg.crop(bb), 1060, cx=S//2-30, cy=S//2-30)
    put_badge(im, gold, dark)
    save(im, 'drawwise_pro-promo-1024')
    return gold, dark

# ---------------- Diafra Premium
def diafra():
    gold, dark = '#F0C454', '#16110A'
    ic = Image.open(A+'diafra-icon-1024.png').convert('RGB')
    sym = key_out(ic, lambda r, g, b: not (r > 150 and g > 110 and b < 140))
    sym = sym.crop(sym.getbbox()).resize((1300, 1300), Image.LANCZOS)
    im = radial('#3A2C12', '#080604', r=0.7)
    glow(im, 720, hexc('#FFC400', 70), 170)
    # bague d'objectif : double cercle et graduations
    ring(im, 900, 14, hexc(gold)); ring(im, 840, 40, hexc('#6E5A32'))
    ticks(im, 818, 72, 26, 7, hexc(gold, 200), every=6, l2=60)
    paste_center(im, sym, 1180)
    for (x, y, R) in [(560, 470, 70), (1500, 560, 46), (520, 1500, 40)]:  # éclats
        ImageDraw.Draw(im).polygon(star(x, y, R, rr=0.18, n=4, rot=0), fill=hexc('#FFE7A0'))
    put_badge(im, gold, dark)
    save(im, 'diafra_premium-promo-1024')
    return gold, dark

# ---------------- Origins : Les temps humains
def origins():
    gold, dark = '#D9B25F', '#0B0E1C'
    im = radial('#1E2547', '#06070F', r=0.72)
    glow(im, 560, hexc('#F4CD52', 60), 160)
    ring(im, 930, 20, hexc('#B98A3E')); ring(im, 900, 6, hexc(gold, 160)); ring(im, 580, 6, hexc(gold, 120))
    around = ['agriculture', 'ecriture', 'roue', 'pyramide', 'imprimerie', 'machine_vapeur', 'ampoule', 'avion', 'ordinateur', 'fusee']
    for i, n in enumerate(around):
        a = 2*math.pi*i/len(around) - math.pi/2
        cx, cy = S/2+745*math.cos(a), S/2+745*math.sin(a)
        ImageDraw.Draw(im).ellipse((cx-128, cy-128, cx+128, cy+128), fill=hexc('#151A33'), outline=hexc(gold, 200), width=6)
        paste_center(im, Image.open(OI+n+'.webp').convert('RGBA').resize((448, 448), Image.LANCZOS), 210, cx, cy)
    ImageDraw.Draw(im).ellipse((S/2-520, S/2-520, S/2+520, S/2+520), fill=hexc('#151A33', 200))
    paste_center(im, Image.open(OI+'homo_sapiens.webp').convert('RGBA').resize((896, 896), Image.LANCZOS), 900)
    put_badge(im, '#F4CD52', dark, size=430, pos=(1560, 1560))
    save(im, 'origines_temps_humains-promo-1024')
    return '#F4CD52', dark

# ---------------- RingWise Premium
def ringwise():
    gold, dark = '#F0C454', '#161A20'
    im = radial('#222830', '#0E1115', r=0.7)
    glow(im, 760, hexc('#FF6A2B', 70), 180)
    ic = Image.open(A+'ringwise-icon-1024.png').convert('RGBA').resize((1560, 1560), Image.LANCZOS)
    m = Image.new('L', ic.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 1559, 1559), fill=255); ic.putalpha(m)
    ring(im, 930, 24, hexc(gold)); ring(im, 790, 14, hexc(gold)); ticks(im, 905, 40, 34, 8, hexc(gold, 200), every=4, l2=70)
    paste_center(im, ic, 1560)
    put_badge(im, gold, dark)
    save(im, 'ringwise_premium-promo-1024')
    return gold, dark


# ---------------- FlowDay (abonnement)
def flowday():
    gold, dark = '#FFC438', '#0B2A35'
    t = Image.open('/tmp/iap/src/flowday-tile.png').convert('RGBA')
    t = t.crop((80, 80, t.width-80, t.height-80))
    sym = key_out(t, lambda r, g, b: not ((r > 200 and g > 200 and b > 200) or (r > 200 and g > 140 and b < 120)))
    sym = sym.crop(sym.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox())
    im = radial('#296477', '#0B2A35', r=0.72)
    glow(im, 560, hexc('#7FD3E3', 50), 170)
    for k in range(3):  # vagues du soleil
        ring(im, 700 + 90*k, 10 - 2*k, hexc(gold, 170 - 50*k))
    ring(im, 930, 20, hexc(gold))
    paste_center(im, sym, 880, cx=S//2-40, cy=S//2-30)
    put_badge(im, gold, dark)
    save(im, 'flowday_abonnement-promo-1024')
    return gold, dark

# ---------------- MorseTree (version complète)
def morsetree():
    gold, dark = '#E6C56F', '#11151E'
    im = radial('#1B2130', '#0A0D13', r=0.72)
    glow(im, 640, hexc('#3DDC84', 55), 170)
    ring(im, 930, 20, hexc(gold)); ring(im, 870, 6, hexc(gold, 150))
    # points et traits morse autour (graduations)
    d = ImageDraw.Draw(im); n = 36
    for i in range(n):
        a = 2*math.pi*i/n - math.pi/2; cx, cy = S/2+800*math.cos(a), S/2+800*math.sin(a)
        if i % 3 == 0: d.ellipse((cx-16, cy-16, cx+16, cy+16), fill=hexc('#3DDC84', 220))
        else:
            dx, dy = -math.sin(a)*34, math.cos(a)*34
            d.line((cx-dx, cy-dy, cx+dx, cy+dy), fill=hexc('#E5484D', 220), width=26)
    paste_center(im, Image.open('/tmp/iap/src/morsetree-tile.png').convert('RGBA'), 1180, cx=S//2-20, cy=S//2-20)
    put_badge(im, gold, dark)
    save(im, 'morsetree_version_complete-promo-1024')
    return gold, dark

# ---------------- PingWise (premium prévu)
def pingwise():
    gold, dark = '#FFC93C', '#06125E'
    im = radial('#0069FF', '#06125E', r=0.75)
    glow(im, 700, hexc(gold, 60), 170)
    ring(im, 930, 20, hexc(gold)); ticks(im, 905, 48, 30, 7, hexc(gold, 190), every=4, l2=64)
    ImageDraw.Draw(im).ellipse((S/2-780, S/2-780, S/2+780, S/2+780), fill=hexc('#FFFFFF'))
    ring(im, 780, 14, hexc(gold))
    paste_center(im, Image.open('/home/claude/charte/pingwise/picto.png').convert('RGBA'), 1100, cy=S//2+20)
    put_badge(im, gold, dark)
    save(im, 'pingwise_premium-promo-1024')
    return gold, dark

# ---------------- StopWise+ (abonnement)
def stopwise():
    gold, dark = '#F0C454', '#151B20'
    im = radial('#1C3A44', '#0B1114', r=0.72)
    glow(im, 760, hexc('#22D3EE', 60), 180)
    ic = Image.open(A+'stopwise-icon-1024.png').convert('RGBA').resize((1500, 1500), Image.LANCZOS)
    m = Image.new('L', ic.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 1499, 1499), fill=255); ic.putalpha(m)
    ring(im, 930, 24, hexc(gold)); ring(im, 800, 12, hexc('#22D3EE', 200))
    paste_center(im, ic, 1500)
    put_badge(im, gold, dark)
    save(im, 'stopwise_plus-promo-1024')
    return gold, dark


for f, n in [(drawwise, 'drawwise'), (diafra, 'diafra'), (origins, 'origins'), (ringwise, 'ringwise'), (flowday, 'flowday'), (morsetree, 'morsetree'), (pingwise, 'pingwise'), (stopwise, 'stopwise')]:
    g, d = f()
    for sz in (512, 128):
        badge(g, d, sz*2).resize((sz, sz), Image.LANCZOS).save(OUT+f'{n}-badge-premium-{sz}.png')
print('ok')
