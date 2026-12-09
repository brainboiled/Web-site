"""Tournage d'une appli Flutter compilée pour le web, dans un navigateur à taille de téléphone.

Le navigateur (Chromium headless) affiche l'appli à 390x844 points (dpr 3, comme un iPhone récent).
Les images viennent du screencast de Chrome (Page.startScreencast) : une image JPEG à chaque
changement d'écran, avec son horodatage. `frames_to_mp4` rebâtit ensuite une vidéo à 30 i/s
en tenant chaque image jusqu'à la suivante.

Utilisation :
    with Session(web_dir, locale='fr-FR') as s:
        s.wait(3)            # laisser l'appli démarrer
        s.mark('accueil')     # repère (pour caler les textes du montage)
        s.tap(146, 813)       # appui en points CSS
        s.scroll(400, 300, 600, 1.2)
    s.to_mp4('out.mp4')       # vidéo 1170x2532 à 30 i/s
"""
import base64, http.server, json, os, shutil, socketserver, subprocess, tempfile, threading, time
from functools import partial
from playwright.sync_api import sync_playwright

W, H, DPR = 390, 844, 2


class _Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class Session:
    def __init__(self, web_dir, locale='fr-FR', port=0, storage=None, slow=1, args=(), slow_timers=False):
        self.web_dir, self.locale, self.storage = web_dir, locale, storage
        self.slow = slow          # horloge de l'appli ralentie d'autant (ralenti filmé puis accéléré au montage)
        self.frames = []          # (t, chemin)
        self.marks = []           # (t, nom)
        self.tmp = tempfile.mkdtemp(prefix='rec_')
        self.port = port
        self.slow_timers = slow_timers  # ralentit aussi setTimeout/setInterval (Timer de Dart)
        self.args = list(args)   # options Chromium en plus (ex. faux micro : --use-file-for-fake-audio-capture)

    # -- démarrage / arrêt
    def __enter__(self):
        handler = partial(_Quiet, directory=self.web_dir)
        self.httpd = socketserver.TCPServer(('127.0.0.1', self.port), handler)
        self.port = self.httpd.server_address[1]
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()
        self.pw = sync_playwright().start()
        self.browser = self.pw.chromium.launch(args=['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] + self.args)
        self.ctx = self.browser.new_context(viewport={'width': W, 'height': H}, device_scale_factor=DPR,
                                            locale=self.locale, has_touch=True,
                                            permissions=['microphone'] if self.args else [])
        self.page = self.ctx.new_page()
        if self.storage:  # préférences à poser avant le démarrage (shared_preferences web : localStorage « flutter.<clé> »)
            js = ';'.join(f'localStorage.setItem({json.dumps(k)}, {json.dumps(v)})' for k, v in self.storage.items())
            self.page.add_init_script(js)
        if self.slow != 1:  # ralenti : requestAnimationFrame, performance.now et Date.now avancent « slow » fois moins vite
            self.page.add_init_script(f'''(() => {{
              const K = {self.slow}, p0 = performance.now(), d0 = Date.now();
              const pn = performance.now.bind(performance), dn = Date.now;
              performance.now = () => p0 + (pn() - p0) / K;
              Date.now = () => d0 + (dn() - d0) / K;
              const raf = window.requestAnimationFrame.bind(window);
              window.requestAnimationFrame = cb => raf(ts => cb(p0 + (ts - p0) / K));
              if ({'true' if self.slow_timers else 'false'}) {{
                const st = window.setTimeout.bind(window), si = window.setInterval.bind(window);
                window.setTimeout = (f, d, ...a) => st(f, (d || 0) * K, ...a);
                window.setInterval = (f, d, ...a) => si(f, (d || 0) * K, ...a);
              }}
            }})();''')
        self.cdp = self.ctx.new_cdp_session(self.page)
        self.cdp.on('Page.screencastFrame', self._frame)
        self.page.goto(f'http://127.0.0.1:{self.port}/')
        self.t0 = time.time()
        self.cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 92, 'maxWidth': int(W * DPR),
                                               'maxHeight': int(H * DPR), 'everyNthFrame': 1})
        return self

    def __exit__(self, *exc):
        try:
            self.cdp.send('Page.stopScreencast')
        except Exception:
            pass
        self.t_end = (time.time() - self.t0) / self.slow
        self.browser.close(); self.pw.stop(); self.httpd.shutdown()

    def _frame(self, ev):
        t = (time.time() - self.t0) / self.slow
        p = os.path.join(self.tmp, f'{len(self.frames):06d}.jpg')
        with open(p, 'wb') as fh:
            fh.write(base64.b64decode(ev['data']))
        self.frames.append((t, p))
        try:
            self.cdp.send('Page.screencastFrameAck', {'sessionId': ev['sessionId']})
        except Exception:
            pass

    # -- actions (coordonnées en points CSS)
    def now(self):
        """temps de la vidéo finale (temps réel divisé par le ralenti)"""
        return (time.time() - self.t0) / self.slow

    def wait(self, s):
        """attente en secondes de vidéo finale"""
        self.page.wait_for_timeout(int(s * 1000 * self.slow))

    def mark(self, name):
        self.marks.append((self.now(), name))

    def tap(self, x, y, pause=0.9):
        self.page.mouse.move(x, y)
        self.page.mouse.down(); self.page.wait_for_timeout(int(70 * self.slow)); self.page.mouse.up()
        self.wait(pause)

    def drag(self, x0, y0, x1, y1, dur=0.8, pause=0.6):
        """glissé au doigt (souris enfoncée), pour les listes et les éléments déplaçables"""
        steps = max(8, int(dur * 40))
        self.page.mouse.move(x0, y0); self.page.mouse.down()
        import math
        d = math.hypot(x1 - x0, y1 - y0) or 1
        k0 = min(0.25, 30 / d)          # premier pas franc : un appui long ne se déclenche pas
        self.page.mouse.move(x0 + (x1 - x0) * k0, y0 + (y1 - y0) * k0)
        for i in range(1, steps + 1):
            k = k0 + (1 - k0) * i / steps
            self.page.mouse.move(x0 + (x1 - x0) * k, y0 + (y1 - y0) * k)
            self.page.wait_for_timeout(int(dur * 1000 * self.slow / steps))
        self.page.mouse.up(); self.wait(pause)

    def touch_drag(self, x0, y0, x1, y1, dur=0.8, pause=0.6, hold=0.0):
        """glissé au doigt (événements tactiles), pour les éléments qui réagissent au toucher"""
        cdp = self.cdp
        pt = lambda x, y: [{'x': x, 'y': y, 'id': 1}]
        cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': pt(x0, y0)})
        if hold:
            self.wait(hold)
        steps = max(8, int(dur * 40))
        for i in range(1, steps + 1):
            k = i / steps; k = k * k * (3 - 2 * k)
            cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': pt(x0 + (x1 - x0) * k, y0 + (y1 - y0) * k)})
            self.page.wait_for_timeout(int(dur * 1000 * self.slow / steps))
        cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []})
        self.wait(pause)

    def scroll(self, x, y, dy, dur=1.0, pause=0.6):
        """défilement doux à la molette (dy > 0 : vers le bas)"""
        self.page.mouse.move(x, y)
        steps = max(6, int(dur * 30))
        import math
        for i in range(steps):   # vitesse en cloche : départ et arrêt doux
            k = (1 - math.cos(2 * math.pi * (i + 0.5) / steps)) / steps
            self.page.mouse.wheel(0, dy * k)
            self.page.wait_for_timeout(int(dur * 1000 * self.slow / steps))
        self.wait(pause)

    def type(self, text, delay=0.06):
        self.page.keyboard.type(text, delay=int(delay * 1000 * self.slow))

    def shot(self, path):
        self.page.screenshot(path=path)

    # -- vidéo
    def to_mp4(self, out, fps=30, start=0.0, end=None):
        """vidéo à fps constant entre start et end (secondes depuis le début du tournage)"""
        end = self.t_end if end is None else end
        fr = [(t, p) for t, p in self.frames]
        if not fr:
            raise RuntimeError('aucune image filmée')
        lst = os.path.join(self.tmp, 'list.txt')
        n = int((end - start) * fps)
        j = 0
        seq = []
        for i in range(n):
            t = start + i / fps
            while j + 1 < len(fr) and fr[j + 1][0] <= t:
                j += 1
            seq.append(fr[j][1])
        # regroupe les images identiques consécutives en une durée
        with open(lst, 'w') as fh:
            k = 0
            while k < len(seq):
                m = k
                while m + 1 < len(seq) and seq[m + 1] == seq[k]:
                    m += 1
                fh.write(f"file '{seq[k]}'\nduration {(m - k + 1) / fps:.6f}\n")
                k = m + 1
            fh.write(f"file '{seq[-1]}'\n")
        tmp = out[:-4] + '.part.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst,
                        '-vf', f'scale={int(W * DPR)//2*2}:{int(H * DPR)//2*2}:flags=lanczos,fps={fps},format=yuv420p',
                        '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', tmp], check=True)
        os.replace(tmp, out)
        return out

    def marks_json(self):
        return [{'t': round(t, 3), 'name': n} for t, n in self.marks]
