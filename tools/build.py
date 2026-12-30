# -*- coding: utf-8 -*-
"""Génère le site brainboiled.com.

    python3 tools/build.py [chemin/vers/flowday-legal]

- Accueil BrainBoiled en 9 langues (/, /fr/, /de/ …)
- Page de chaque appli (/<appli>/, /<appli>/fr/ …) d'après tools/apps/<appli>.py : dans les 9 langues du site,
  plus les langues propres à l'appli (PAGE['extra'], ex. MorseTree en russe, DrawWise en catalan)
- Migration du site FlowDay (dépôt flowday-legal) vers /flowday/, si son chemin est donné
  (seules ses conditions et sa page de suppression en restent : la page de l'appli est générée)
- Pages légales des applis : tools/legal/<appli>/<privacy|terms|delete-account>.<langue>.html
  -> /<appli>/<page>/ (anglais) et /<appli>/<langue>/<page>/
  (conditions et suppression générées par tools/legal/make_terms.py)
- Traducteur morse (tools/morse.py) et page de liens /links/ (« lien en bio » des réseaux)
- sitemap.xml

Tout est statique (GitHub Pages). La mise en forme vient de /assets/css/brainboiled.css.
Une appli sans module dans tools/apps/ garde une page d'attente « Bientôt » (build_placeholders).
"""
import os, re, sys, html
from i18n import LANGS, LANG_NAMES, SITE, CONTACT, HOME, APPS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import morse

# ---------- mesure d'audience et liens de suivi (valeurs publiques, visibles dans les pages) ----------
CF_TOKEN = "f5705f7626ce49cbb95db63f5011f520"   # Cloudflare > Web Analytics > Gérer le site : le « token » de l'extrait JavaScript. Vide = pas de mesure.
APPLE_PT = ""   # App Store Connect > Analyses > Acquisition > Campagnes : le nombre après « pt= ». Vide = liens sans suivi.

SOCIAL = [("Instagram", "https://www.instagram.com/brainboiled/"), ("TikTok", "https://www.tiktok.com/@brainboiled"),
          ("YouTube", "https://www.youtube.com/channel/UCSB6QfvhD0NEWnHP2lILn0w"),
          ("Facebook", "https://www.facebook.com/1387328144473857"), ("Threads", "https://www.threads.com/@brainboiled")]
# Tracés des logos : Simple Icons (CC0)
SOCIAL_ICON = {
    "Instagram": "M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077",
    "TikTok": "M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z",
    "YouTube": "M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z",
    "Facebook": "M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z",
    "Threads": "M18.263 11.097c-.03-3.486-1.92-5.586-5.111-5.586-2.13 0-3.922.963-4.863 2.499l2.062 1.438c.535-.843 1.272-1.543 2.628-1.543 1.528 0 2.318.85 2.544 2.431a15 15 0 0 0-2.236-.173c-4.125 0-6.068 1.867-6.068 4.336s1.943 3.99 4.804 3.99c3.139 0 5.013-2.115 5.781-4.735.798.361 1.348 1.204 1.348 2.47 0 3.387-3.907 5.232-7.22 5.232-4.885 0-8.077-3.207-8.077-8.424 0-6.392 4.223-10.487 9.9-10.487 3.808 0 5.69 1.671 6.97 3.914l2.108-1.475C21.44 2.078 18.331 0 13.663 0 6.227 0 1.168 5.277 1.168 12.934c0 7 4.953 11.066 10.856 11.066 4.878 0 9.809-2.846 9.809-7.716 0-2.545-1.46-4.231-3.569-5.187m-6.33 4.855c-1.077 0-2.026-.512-2.026-1.453 0-1.483 1.822-1.934 3.606-1.934.678 0 1.34.045 1.927.173-.422 1.927-1.671 3.215-3.508 3.214Z",
}
# Vidéos des pages d'applis : assets/video/<appli>-<fr|en>.mp4 et .jpg (jamais media/promo, purgé après 90 jours)
VIDEO = {"morsetree": ["en", "fr"], "origins": ["en", "fr"]}
CF_NOTE = {"en": "Visits are counted without cookies, by Cloudflare Web Analytics.", "fr": "Les visites sont comptées sans cookies, par Cloudflare Web Analytics.",
           "de": "Besuche werden ohne Cookies mit Cloudflare Web Analytics gezählt.", "pt": "As visitas são contadas sem cookies, pelo Cloudflare Web Analytics.",
           "es": "Las visitas se cuentan sin cookies, con Cloudflare Web Analytics.", "ja": "訪問数は Cookie を使わず、Cloudflare Web Analytics で計測しています。",
           "it": "Le visite sono contate senza cookie, con Cloudflare Web Analytics.", "nl": "Bezoeken worden zonder cookies geteld met Cloudflare Web Analytics.",
           "pl": "Wizyty są liczone bez plików cookie przez Cloudflare Web Analytics."}
LINKS_T = {"en": ("Links", "All our apps and accounts in one place.", "Follow us", "Tools"), "fr": ("Liens", "Toutes nos applis et tous nos comptes au même endroit.", "Nous suivre", "Outils"),
           "de": ("Links", "Alle unsere Apps und Konten an einem Ort.", "Folgen Sie uns", "Werkzeuge"), "pt": ("Ligações", "Todas as nossas apps e contas num só lugar.", "Siga-nos", "Ferramentas"),
           "es": ("Enlaces", "Todas nuestras apps y cuentas en un solo sitio.", "Síguenos", "Herramientas"), "ja": ("リンク", "アプリと公式アカウントの一覧です。", "フォローする", "ツール"),
           "it": ("Link", "Tutte le nostre app e i nostri profili in un solo posto.", "Seguici", "Strumenti"), "nl": ("Links", "Al onze apps en accounts op één plek.", "Volg ons", "Tools"),
           "pl": ("Linki", "Wszystkie nasze aplikacje i profile w jednym miejscu.", "Obserwuj nas", "Narzędzia")}


FOLLOW_P = {"en": "New videos every week: riddles, Morse code, and our apps in action.", "fr": "De nouvelles vidéos chaque semaine : devinettes, morse et nos applis en action.",
            "de": "Jede Woche neue Videos: Rätsel, Morsecode und unsere Apps in Aktion.", "pt": "Novos vídeos todas as semanas: adivinhas, código Morse e as nossas apps em ação.",
            "es": "Vídeos nuevos cada semana: adivinanzas, morse y nuestras apps en acción.", "ja": "毎週、新しい動画を公開：なぞなぞ、モールス信号、アプリの紹介。",
            "it": "Nuovi video ogni settimana: indovinelli, codice Morse e le nostre app in azione.", "nl": "Elke week nieuwe video's: raadsels, morse en onze apps in actie.",
            "pl": "Nowe filmy co tydzień: zagadki, kod Morse'a i nasze aplikacje w akcji."}


def social_buttons():
    return ('<div class="social">' + "".join(
        f'<a href="{u}" rel="noopener me"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="{SOCIAL_ICON[n]}"/></svg>{n}</a>'
        for n, u in SOCIAL) + '</div>')


def auto_lang(suffix=""):
    """Adresse sans langue (/ et /links/) : ouvre la page dans la langue du navigateur.
    Pas quand on vient déjà du site, et le choix fait dans le menu des langues est retenu (localStorage).
    « no-referrer » : sinon Cloudflare prendrait l'arrivée sur /fr/ pour une page de plus et non pour une visite."""
    others = [x for x in LANGS if x != "en"]
    return ("\n<script>(function(){var d=document,L=" + repr(others) + ",c;"
            "try{c=localStorage.getItem('lang')}catch(e){}"
            "if(d.referrer.indexOf(location.origin+'/')===0)return;"
            "var l=c||(navigator.language||'en').slice(0,2).toLowerCase();if(L.indexOf(l)<0)return;"
            "var m=d.createElement('meta');m.name='referrer';m.content='no-referrer';d.head.appendChild(m);"
            f"location.replace('/'+l+'/{suffix}'+location.search+location.hash)}})()</script>")


# le menu des langues retient le choix du visiteur pour ses prochains passages sur /
KEEP_LANG = ("<script>document.querySelectorAll('.langs a').forEach(function(a){a.addEventListener('click',function(){"
             "try{localStorage.setItem('lang',a.lang)}catch(e){}})})</script>")


def beacon():
    return ("" if not CF_TOKEN else '\n<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" '
            f"data-cf-beacon='{{\"token\": \"{CF_TOKEN}\"}}'></script>")


def play_url(url, camp):
    """lien Google Play suivi : la Play Console le range dans Acquisition d'utilisateurs"""
    return f"{url}&amp;referrer=utm_source%3Dbrainboiled.com%26utm_medium%3Dweb%26utm_campaign%3D{camp}"


from apps import PAGES, LABELS as APP_LABELS, ENDONYMS
OWN_PAGES = set(PAGES)  # applis qui ont leur vraie page (tools/apps/<appli>.py) : pas de page d'attente
# Langues des applis au-delà des 9 langues du site (MorseTree, DrawWise) : page de l'appli et pages légales.
# Le bandeau et le pied de page communs restent en anglais.
EXTRA_LANGS = ["ru", "el", "bg", "id", "fi", "ca", "sv", "da", "nb", "sk", "lt"]
# Pages légales reprises de l'ancien site (FlowDay) : /<appli>/<langue>/<page>/ dans les 9 langues
MIGRATED_LEGAL = {"flowday": ["terms", "delete-account"]}
LANG_NAMES = dict(LANG_NAMES, ru="Русский", el="Ελληνικά", bg="Български", id="Bahasa Indonesia",
                  fi="Suomi", ca="Català", sv="Svenska", da="Dansk", nb="Norsk bokmål", sk="Slovenčina", lt="Lietuvių")
ALL_LANGS = LANGS + EXTRA_LANGS


def H(key, lang):
    """texte commun du site, en anglais pour une langue hors des 9 du site"""
    return HOME[key].get(lang, HOME[key]["en"])
URLS = []


def lp(lang):
    """préfixe de langue : '' pour l'anglais, 'fr/' sinon"""
    return "" if lang == "en" else f"{lang}/"


def write(rel, content):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def head(lang, title, desc, canonical_path, alternates, app=None, icon=None, og_image="/assets/brand/og-brainboiled.jpg", banner=None, script=""):
    """alternates : {lang: chemin} pour les balises hreflang"""
    alt = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in alternates.items())
    if "en" in alternates:
        alt += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{alternates["en"]}">'
    if app:
        icons = (f'<link rel="icon" type="image/png" sizes="32x32" href="/assets/apps/{app}-favicon-32.png">\n'
                 f'<link rel="apple-touch-icon" href="/assets/apps/{app}-apple-touch.png">')
        theme = {"flowday": "#123F4E", "diafra": "#16110A", "origins": "#0B0E1C", "morsetree": "#11151E", "ringwise": "#161A20",
                 "drawwise": "#0B1630", "pingwise": "#06125E", "stopwise": "#151B20", "collecwise": "#172442", "originstech": "#0A2345", "originskitchen": "#110B07"}[app]
    else:
        icons = ('<link rel="icon" type="image/png" sizes="32x32" href="/assets/icons/favicon-32.png">\n'
                 '<link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png">')
        theme = "#041431"
    URLS.append(canonical_path)
    smart = ""
    if banner:  # bannière « Ouvrir dans l'App Store » de Safari sur iPhone
        aff = f", affiliate-data=pt={APPLE_PT}&amp;ct=banner" if APPLE_PT else ""
        smart = f'\n<meta name="apple-itunes-app" content="app-id={re.search(r"id([0-9]+)", banner).group(1)}{aff}">'
    t = html.escape(title, quote=True)
    d = html.escape(desc, quote=True)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">{script}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="theme-color" content="{theme}">{smart}
<link rel="canonical" href="{SITE}{canonical_path}">
{alt}
{icons}
<meta property="og:type" content="website">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{SITE}{canonical_path}">
<meta property="og:image" content="{SITE}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/urbanist-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/brainboiled.css">{beacon()}
</head>"""


def lang_switch(lang, paths):
    items = []
    for l in ALL_LANGS:
        if l not in paths:
            continue
        name = LANG_NAMES[l]
        if l == lang:
            items.append(f'<li><span aria-current="true">{name}</span></li>')
        else:
            items.append(f'<li><a href="{paths[l]}" hreflang="{l}" lang="{l}">{name}</a></li>')
    return (f'<details class="langs"><summary aria-label="{H("language", lang)}">{LANG_NAMES[lang]}</summary>'
            f'<ul>{"".join(items)}</ul></details>')


def topbar(lang, paths, app=None):
    home = f"/{lp(lang)}" if lang in LANGS else "/"
    if app:
        mark = (f'<a class="brandmark" href="{home}"><img src="/assets/brand/brainboiled-symbole.png" alt="" width="32" height="28">'
                f'<span><span class="by">{H("an_app_by", lang)} </span><strong>BrainBoiled</strong></span></a>')
    else:
        mark = (f'<a class="brandmark" href="{home}"><img src="/assets/brand/brainboiled-logo-horizontal.png" '
                f'alt="BrainBoiled" width="126" height="32"></a>')
    return f'<div class="topbar"><div class="wrap">{mark}{lang_switch(lang, paths)}</div></div>'


def site_foot(lang, app=None):
    home = f"/{lp(lang)}" if lang in LANGS else "/"
    l2 = lang if lang in LANGS else "en"
    links = [f'<a href="{morse.path(l2)}">{html.escape(morse.T[l2]["nav"], quote=False)}</a>'] + [f'<a href="{u}" rel="noopener me">{n}</a>' for n, u in SOCIAL]
    links.append(f'<a href="mailto:{CONTACT}">{H("contact", lang)}</a>')
    note = f'<p class="cf-note">{CF_NOTE[l2]}</p>' if CF_TOKEN else ""
    return (f'<footer class="site-foot"><div class="wrap">'
            f'<a href="{home}"><img src="/assets/brand/brainboiled-logo-horizontal.png" alt="BrainBoiled" width="110" height="28"></a>'
            f'<nav>{"".join(links)}</nav><span>© 2026 BrainBoiled</span>{note}</div></footer>{KEEP_LANG}')


# ---------------------------------------------------------------- badge Google Play officiel
# Badges téléchargés depuis https://play.google.com/intl/en_us/badges/ (marges transparentes rognées, rien d'autre
# n'est modifié) ; la mention de marque est demandée par les règles d'usage du badge.
GP_ALT = {"en": "Get it on Google Play", "fr": "Disponible sur Google Play", "de": "Jetzt bei Google Play",
          "pt": "Obter no Google Play", "es": "Disponible en Google Play", "ja": "Google Play で手に入れよう",
          "it": "Disponibile su Google Play", "nl": "Ontdek het op Google Play", "pl": "Pobierz z Google Play"}
GP_TM = {"en": "Google Play and the Google Play logo are trademarks of Google LLC.",
         "fr": "Google Play et le logo Google Play sont des marques de Google LLC.",
         "de": "Google Play und das Google Play-Logo sind Marken von Google LLC.",
         "pt": "Google Play e o logótipo Google Play são marcas comerciais da Google LLC.",
         "es": "Google Play y el logotipo de Google Play son marcas de Google LLC.",
         "ja": "Google Play および Google Play ロゴは Google LLC の商標です。",
         "it": "Google Play e il logo Google Play sono marchi di Google LLC.",
         "nl": "Google Play en het Google Play-logo zijn handelsmerken van Google LLC.",
         "pl": "Google Play i logo Google Play są znakami towarowymi Google LLC.",
         "ru": "Google Play и логотип Google Play являются товарными знаками Google LLC.",
         "el": "Το Google Play και το λογότυπο Google Play είναι εμπορικά σήματα της Google LLC.",
         "bg": "Google Play и логото на Google Play са търговски марки на Google LLC.",
         "id": "Google Play dan logo Google Play adalah merek dagang Google LLC.",
         "fi": "Google Play ja Google Play -logo ovat Google LLC:n tavaramerkkejä.",
         "ca": "Google Play i el logotip de Google Play són marques comercials de Google LLC.",
         "sv": "Google Play och Google Play-logotypen är varumärken som tillhör Google LLC.",
         "da": "Google Play og Google Play-logoet er varemærker tilhørende Google LLC.",
         "nb": "Google Play og Google Play-logoen er varemerker for Google LLC.",
         "sk": "Google Play a logo Google Play sú ochranné známky spoločnosti Google LLC."}


def play_badge(lang, url, cls="play-badge", h=52, camp="page"):
    url = play_url(url, camp)
    alt = GP_ALT.get(lang, "Google Play")
    return (f'<a class="{cls}" href="{url}" rel="noopener"><img src="/assets/badges/google-play-{lang}.png" '
            f'alt="{alt}" height="{h}" width="{round(h * 404 / 120)}" loading="lazy"></a>')


def tm_note(lang, play=True, apple=False):
    parts = ([GP_TM.get(lang, GP_TM["en"])] if play else []) + ([AS_TM.get(lang, AS_TM["en"])] if apple else [])
    return f'<p class="tm-note">{" ".join(parts)}</p>' if parts else ""


AS_ALT = "Download on the App Store"
AS_TM = {"en": "Apple and the Apple logo are trademarks of Apple Inc. App Store is a service mark of Apple Inc.",
         "fr": "Apple et le logo Apple sont des marques d'Apple Inc. App Store est une marque de service d'Apple Inc.",
         "de": "Apple und das Apple Logo sind Marken der Apple Inc. App Store ist eine Dienstleistungsmarke der Apple Inc.",
         "pt": "Apple e o logótipo Apple são marcas comerciais da Apple Inc. App Store é uma marca de serviço da Apple Inc.",
         "es": "Apple y el logotipo de Apple son marcas comerciales de Apple Inc. App Store es una marca de servicio de Apple Inc.",
         "ja": "Apple および Apple ロゴは Apple Inc. の商標です。App Store は Apple Inc. のサービスマークです。",
         "it": "Apple e il logo Apple sono marchi di Apple Inc. App Store è un marchio di servizio di Apple Inc.",
         "nl": "Apple en het Apple-logo zijn handelsmerken van Apple Inc. App Store is een dienstmerk van Apple Inc.",
         "pl": "Apple i logo Apple są znakami towarowymi Apple Inc. App Store jest znakiem usługowym Apple Inc.",
         "ru": "Apple и логотип Apple являются товарными знаками Apple Inc. App Store является знаком обслуживания Apple Inc.",
         "el": "Η Apple και το λογότυπο Apple είναι εμπορικά σήματα της Apple Inc. Το App Store είναι σήμα υπηρεσιών της Apple Inc.",
         "bg": "Apple и логото на Apple са търговски марки на Apple Inc. App Store е марка за услуги на Apple Inc.",
         "id": "Apple dan logo Apple adalah merek dagang Apple Inc. App Store adalah merek layanan Apple Inc.",
         "fi": "Apple ja Apple-logo ovat Apple Inc:n tavaramerkkejä. App Store on Apple Inc:n palvelumerkki.",
         "ca": "Apple i el logotip d'Apple són marques comercials d'Apple Inc. App Store és una marca de servei d'Apple Inc.",
         "sv": "Apple och Apple-logotypen är varumärken som tillhör Apple Inc. App Store är ett servicemärke som tillhör Apple Inc.",
         "da": "Apple og Apple-logoet er varemærker tilhørende Apple Inc. App Store er et servicemærke tilhørende Apple Inc.",
         "nb": "Apple og Apple-logoen er varemerker for Apple Inc. App Store er et tjenestemerke for Apple Inc.",
         "sk": "Apple a logo Apple sú ochranné známky spoločnosti Apple Inc. App Store je servisná značka spoločnosti Apple Inc."}


# Lien App Store vers la boutique du pays de la page : sans pays, Apple ouvre la boutique des États-Unis,
# où une appli non distribuée (DrawWise) répond « introuvable ».
AS_COUNTRY = {"fr": "fr", "en": "gb", "de": "de", "es": "es", "it": "it", "nl": "nl", "pl": "pl", "pt": "pt",
              "ja": "jp", "da": "dk", "sv": "se", "nb": "no", "fi": "fi", "ru": "ru", "el": "gr", "bg": "bg",
              "id": "id", "sk": "sk", "ca": "es"}
# boutiques où l'appli n'est pas distribuée (vérifié le 09/12/2026 avec itunes.apple.com/lookup)
AS_MISSING = {"6842394568": {"us", "jp", "id"}}


def apple_url(url, lang, camp="page"):
    import re as _re
    m = _re.search(r"id(\d+)", url or "")
    if not m:
        return url
    cc = AS_COUNTRY.get(lang, "fr")
    if cc in AS_MISSING.get(m.group(1), set()):
        cc = "fr"
    return f"https://apps.apple.com/{cc}/app/id{m.group(1)}" + (f"?pt={APPLE_PT}&amp;ct={camp}&amp;mt=8" if APPLE_PT else "")


def as_badge(lang, url, cls="as-badge", h=52, camp="page"):
    # badge officiel d'Apple (developer.apple.com), en anglais : la version traduite n'est pas téléchargeable d'ici
    url = apple_url(url, lang, camp)
    return (f'<a class="{cls}" href="{url}" rel="noopener"><img src="/assets/badges/app-store.svg" '
            f'alt="{AS_ALT}" height="{h}" width="{round(h * 119.66 / 40)}" loading="lazy"></a>')


# ---------------------------------------------------------------- accueil
def build_home():
    paths = {l: f"/{lp(l)}" for l in LANGS}
    for lang in LANGS:
        cards = []
        for a in APPS:
            href = f"/{a['slug']}/{lp(lang)}"
            play = a.get("play") if a["live"] else None
            apple = a.get("appstore") if a["live"] else None
            badges = (play_badge(lang, play, h=36, camp="home") if play else "") + (as_badge(lang, apple, h=36, camp="home") if apple else "")
            chip = (f'<span class="badges">{badges}</span>' if badges else
                    f'<span class="chip live">{HOME["available"][lang]}</span>' if a["live"]
                    else f'<span class="chip">{HOME["soon"][lang]}</span>')
            icon = f'<img class="icon" src="/assets/apps/{a["slug"]}-icon-192.png" alt="" width="64" height="64" loading="lazy">'
            store_url = play_url(play, "home") if play else apple_url(apple, lang, "home")
            if store_url:  # l'icône mène au store, le reste de la carte à la page de l'appli
                label = "Google Play" if play else "App Store"
                icon = f'<a class="icon-link" href="{store_url}" rel="noopener" aria-label="{a["name"]} — {label}">{icon}</a>'
            cards.append(f"""
      <article class="app-card" data-app="{a['slug']}">
        <div class="head">
          {icon}
          <div><h3><a class="card-link" href="{href}">{a['name']}</a></h3><p class="kind">{a['kind'][lang]}</p></div>
        </div>
        <p class="pitch">{a['pitch'][lang]}</p>
        <div class="foot">{chip}<span class="go">{HOME['discover'][lang]}</span></div>
      </article>""")
        mt = morse.T[lang]
        values = "".join(f'<div class="value"><h3>{h}</h3><p>{p}</p></div>' for h, p in HOME["values"][lang])
        page = head(lang, HOME["title"][lang], HOME["description"][lang], f"/{lp(lang)}", paths, script=auto_lang() if lang == "en" else "") + f"""
<body data-app="brainboiled">
{topbar(lang, paths)}
<main>
  <header class="hero wrap">
    <img class="logo" src="/assets/brand/brainboiled-logo-empile.png" alt="BrainBoiled" width="360" height="221">
    <h1>{HOME['tagline'][lang]}</h1>
  </header>
  <section class="section wrap" id="apps">
    <h2 class="section-title">{HOME['apps_title'][lang]}</h2>
    <div class="apps">{''.join(cards)}
    </div>
  </section>
  <section class="section wrap" id="studio">
    <h2 class="section-title">{HOME['studio_title'][lang]}</h2>
    <div class="values">{values}</div>
  </section>
  <section class="section wrap" id="follow">
    <h2 class="section-title">{LINKS_T[lang][2]}</h2>
    <p class="follow-p">{FOLLOW_P[lang]}</p>
    {social_buttons()}
  </section>
  <section class="section wrap" id="tool">
    <h2 class="section-title">{html.escape(mt["nav"], quote=False)}</h2>
    <form class="morse-card" data-app="morsetree" action="{morse.path(lang)}" onsubmit="location.href=this.action+'#t='+encodeURIComponent(this.m.value);return false">
      <p>{html.escape(mt["desc"], quote=False)}</p>
      <div><input name="m" type="text" maxlength="500" autocomplete="off" aria-label="{html.escape(mt["text_ph"])}" placeholder="{html.escape(mt["text_ph"])}"><button type="submit">{morse.GO[lang]}</button></div>
    </form>
  </section>
  <div class="wrap">{tm_note(lang, play=any(a.get("play") for a in APPS if a["live"]), apple=any(a.get("appstore") for a in APPS if a["live"]))}</div>
</main>
{site_foot(lang)}
</body>
</html>
"""
        write(f"{lp(lang)}index.html", page)


# ---------------------------------------------------------------- pages d'attente
def privacy_link(slug, lang):
    links = [(legal_path(slug, lang, k), LABELS[k].get(lang, LABELS[k]["en"])) for k in LEGAL_KINDS]
    links = [f'<a href="{p}">{t}</a>' for p, t in links if p]
    return (f'<p style="text-align:center">{" · ".join(links)}</p>\n  ') if links else ""


def build_placeholders():
    for a in APPS:
        if a["slug"] in OWN_PAGES:
            continue
        s = a["slug"]
        paths = {l: f"/{s}/{lp(l)}" for l in LANGS}
        for lang in LANGS:
            title = f"{a['name']} — {a['kind'][lang]}"
            page = head(lang, title, a["pitch"][lang], f"/{s}/{lp(lang)}", paths, app=s) + f"""
<body data-app="{s}" class="app-page">
{topbar(lang, paths, app=s)}
<main class="wrap narrow">
  <header class="app-hero">
    <img class="logo" src="/assets/apps/{s}-icon-192.png" alt="" width="104" height="104">
    <h1>{a['name']}</h1>
    <p class="tagline">{a['kind'][lang]}</p>
    <p class="baseline">{a['pitch'][lang]}</p>
  </header>{chr(10) + '  <p class="app-note">' + a["note"][lang] + '</p>' if a.get("note") else ''}
  <section>
    <div class="soon-panel">
      <span class="chip">{HOME['soon'][lang]}</span>
      <p style="margin-top:14px">{HOME['soon_long'][lang]}</p>
    </div>
  </section>
  {privacy_link(s, lang)}<p style="text-align:center"><a class="back" href="/{lp(lang)}">{HOME['back_home'][lang]}</a></p>
</main>
{site_foot(lang, app=s)}
</body>
</html>
"""
            write(f"{s}/{lp(lang)}index.html", page)


# ---------------------------------------------------------------- pages des applis
def build_app_pages():
    for a in APPS:
        s = a["slug"]
        if s not in PAGES:
            continue
        P = PAGES[s]
        page_langs = LANGS + [l for l in P["extra"] if l not in LANGS]
        missing = [l for l in page_langs if l not in P["L"] or l not in APP_LABELS]
        assert not missing, f"{s} : textes manquants pour {missing}"
        paths = {l: f"/{s}/{lp(l)}" for l in page_langs}
        langs_line = " · ".join(ENDONYMS[l] for l in P["langs"])
        for lang in page_langs:
            T, C = P["L"][lang], APP_LABELS[lang]
            assert len(T["features"]) == len(P["emoji"]), (s, lang)
            e = lambda t: html.escape(t, quote=False).replace("« ", "«\u00a0").replace(" »", "\u00a0»")
            kind = a["kind"].get(lang)
            title = f"{a['name']} — {kind or T['tagline']}"
            note = a.get("note", {}).get(lang) or (a.get("note", {}).get("en") if a.get("note") else None)
            feats = "\n".join(f'      <div class="card"><span class="emoji">{em}</span>{e(t)}</div>'
                              for em, t in zip(P["emoji"], T["features"]))
            li = lambda items: "\n".join(f"          <li>{e(x)}</li>" for x in items)
            paid_line = T.get("paid_line") or (C["once"] if P["paid"] == "once" else C["sub"])
            if P["trial"] and P["paid"]:
                paid_line += " · " + (C["trial14"] if P["trial"] == "7_14" else C["trial"])

            def store(name, url):
                if url and name == 'Google Play':
                    inner = play_badge(lang, url)
                elif url and name == 'App Store':
                    inner = as_badge(lang, url)
                else:
                    inner = (f'<a class="store-note" href="{url}">{C["now"]}</a>' if url
                             else f'<span class="store-note soon">{C["soon"]}</span>')
                return f'      <div class="store-col">\n        <h3>{name}</h3>\n        {inner}\n      </div>'
            links = [(legal_path(s, lang, k), LABELS[k].get(lang, LABELS[k]["en"])) for k in LEGAL_KINDS]
            links = "\n      ".join(f'<a href="{p}">{t}</a>' for p, t in links if p)
            intro = "\n    ".join(f"<p>{e(x)}</p>" for x in T["intro"])
            base = f'\n    <p class="baseline">{e(T["baseline"])}</p>' if T.get("baseline") else ""
            note_html = f'\n  <p class="app-note">{e(note)}</p>' if note else ""
            home = f"/{lp(lang)}" if lang in LANGS else "/"
            # Appli gratuite sans offre payante (paid=None) : pas de section « Formules ».
            plans_html = "" if not P["paid"] else f"""  <section>
    <h2>{C['plans']}</h2>
    <div class="plans">
      <div class="plan">
        <h3>{C['free']}</h3>
        <div class="price">{e(T.get('free_line') or C['free_line'])}</div>
        <ul>
{li(T['free'])}
        </ul>
      </div>
      <div class="plan pro">
        <h3>{e(T['product'])}</h3>
        <div class="price">{paid_line}</div>
        <ul>
{li(T['paid'])}
        </ul>
      </div>
    </div>
  </section>"""
            video = ""
            if s in VIDEO:
                v = f"/assets/video/{s}-{'fr' if lang == 'fr' and 'fr' in VIDEO[s] else 'en'}"
                video = f'\n  <video class="app-video" controls playsinline preload="none" poster="{v}.jpg" width="720" height="1280" aria-label="{a["name"]}"><source src="{v}.mp4" type="video/mp4"></video>'
            tool = f'\n    <p><a href="{morse.path(lang if lang in LANGS else "en")}">{e(morse.T[lang if lang in LANGS else "en"]["nav"])}</a></p>' if s == "morsetree" else ""
            page = head(lang, title, T["tagline"], f"/{s}/{lp(lang)}", paths, app=s, banner=P["appstore"]) + f"""
<body data-app="{s}" class="app-page">
{topbar(lang, paths, app=s)}
<main class="wrap narrow">
  <header class="app-hero">
    <img class="logo" src="/assets/apps/{s}-icon-192.png" alt="" width="104" height="104">
    <h1>{a['name']}</h1>
    <p class="tagline">{e(T['tagline'])}</p>{base}
  </header>{note_html}{video}

  <section>
    {intro}{tool}
  </section>

  <section>
    <h2>{C['features']}</h2>
    <div class="features">
{feats}
    </div>
  </section>

{plans_html}

  <section>
    <h2>{C['langs']}</h2>
    <p class="app-langs">{langs_line}</p>
  </section>

  <section>
    <h2>{C['avail']}</h2>
    <div class="stores">
{store('Google Play', P['play'])}
{store('App Store', P['appstore'])}
    </div>
  </section>

  <footer class="app-foot">
    <div>{C['contact']}{' : ' if lang == 'fr' else ('：' if lang == 'ja' else ': ')}<a href="mailto:{s}@brainboiled.com">{s}@brainboiled.com</a></div>
    <div class="links">
      {links}
    </div>
  </footer>
  <p style="text-align:center"><a class="back" href="{home}">{H('back_home', lang)}</a></p>{tm_note(lang, play=bool(P['play']), apple=bool(P['appstore']))}
</main>
{site_foot(lang, app=s)}
</body>
</html>
"""
            write(f"{s}/{lp(lang)}index.html", page)


# ---------------------------------------------------------------- politiques de confidentialité
LEGAL_DIR = os.path.join(ROOT, "tools", "legal")
PRIVACY_LABEL = {
    "en": "Privacy policy", "fr": "Politique de confidentialité", "de": "Datenschutzerklärung",
    "pt": "Política de privacidade", "es": "Política de privacidad", "ja": "プライバシーポリシー",
    "it": "Informativa sulla privacy", "nl": "Privacybeleid", "pl": "Polityka prywatności",
    "ru": "Политика конфиденциальности", "el": "Πολιτική απορρήτου", "bg": "Политика за поверителност",
    "id": "Kebijakan privasi", "fi": "Tietosuojakäytäntö", "ca": "Política de privadesa",
    "sv": "Integritetspolicy", "da": "Privatlivspolitik", "nb": "Personvernerklæring",
    "sk": "Zásady ochrany osobných údajov",
}


sys.path.insert(0, LEGAL_DIR)
from terms_common import C as _LEGAL_C  # noqa: E402

LEGAL_KINDS = ["privacy", "terms", "delete-account"]
LABELS = {"privacy": PRIVACY_LABEL,
          "terms": {l: v["terms_label"] for l, v in _LEGAL_C.items()},
          "delete-account": {l: v["delete_label"] for l, v in _LEGAL_C.items()}}


def legal_langs(slug, kind="privacy"):
    """langues dans lesquelles la page existe (fichiers tools/legal/<slug>/<kind>.<l>.html)"""
    d = os.path.join(LEGAL_DIR, slug)
    if not os.path.isdir(d):
        return []
    return [l for l in ALL_LANGS if os.path.exists(os.path.join(d, f"{kind}.{l}.html"))]


def legal_path(slug, lang, kind="privacy"):
    """chemin de la page dans la langue demandée, sinon en anglais"""
    if kind in MIGRATED_LEGAL.get(slug, []):
        return f"/{slug}/{lp(lang) if lang in LANGS else ''}{kind}/"
    langs = legal_langs(slug, kind)
    if not langs:
        return None
    l = lang if lang in langs else ("en" if "en" in langs else langs[0])
    return f"/{slug}/{lp(l)}{kind}/"


def privacy_path(slug, lang):
    return legal_path(slug, lang, "privacy")


def app_page_langs(slug):
    """langues dans lesquelles la page de l'appli existe"""
    return LANGS + (PAGES[slug]["extra"] if slug in PAGES else [])


def build_legal():
    for a in APPS:
        s = a["slug"]
        for kind in LEGAL_KINDS:
            # Une appli à pages propres (FlowDay) garde ses pages, sauf celles tenues dans tools/legal/<appli>/.
            langs = legal_langs(s, kind)
            paths = {l: f"/{s}/{lp(l)}{kind}/" for l in langs}
            for lang in langs:
                body = open(os.path.join(LEGAL_DIR, s, f"{kind}.{lang}.html"), encoding="utf-8").read()
                label = LABELS[kind].get(lang, LABELS[kind]["en"])
                title = f"{label} — {a['name']}"
                page = head(lang, title, title, paths[lang], paths, app=s) + f"""
<body data-app="{s}" class="app-page legal">
{topbar(lang, paths, app=s)}
<main class="wrap">
  <a class="back" href="/{s}/{lp(lang) if lang in app_page_langs(s) else ''}">← {a['name']}</a>
{body}</main>
{site_foot(lang, app=s)}
</body>
</html>
"""
                write(f"{s}/{lp(lang)}{kind}/index.html", page)


# ---------------------------------------------------------------- migration FlowDay
FD_PAGES = ["", "privacy/", "terms/", "delete-account/"]


def migrate_flowday(src):
    for sub in FD_PAGES[1:]:  # la page de l'appli est générée par build_app_pages
        paths = {l: f"/flowday/{lp(l)}{sub}" for l in LANGS}
        for lang in LANGS:
            f = os.path.join(src, lp(lang), sub, "index.html")
            raw = open(f, encoding="utf-8").read()
            title = html.unescape(re.search(r"<title>(.*?)</title>", raw, re.S).group(1).strip())
            desc = html.unescape(re.search(r'<meta name="description" content="(.*?)">', raw, re.S).group(1))
            body = re.search(r'<div class="wrap">(.*)</div>\s*</body>', raw, re.S).group(1)
            body = body.replace("https://flowdayapp.com/", "/flowday/")
            body = body.replace('<div class="logo">F</div>',
                                '<img class="logo" src="/assets/apps/flowday-icon-192.png" alt="" width="104" height="104">')
            body = body.replace("<header>", '<header class="app-hero">', 1)
            body = body.replace("<footer>", '<footer class="app-foot">', 1)
            legal = sub != ""
            page = head(lang, title, desc, f"/flowday/{lp(lang)}{sub}", paths, app="flowday") + f"""
<body data-app="flowday" class="app-page{' legal' if legal else ''}">
{topbar(lang, paths, app='flowday')}
<main class="wrap{' narrow' if not legal else ''}">{body}</main>
{site_foot(lang, app='flowday')}
</body>
</html>
"""
            write(f"flowday/{lp(lang)}{sub}index.html", page)


# ---------------------------------------------------------------- traducteur morse et page de liens
def build_morse():
    paths = {l: morse.path(l) for l in LANGS}
    P = PAGES["morsetree"]
    for lang in LANGS:
        t = morse.T[lang]
        badges = play_badge(lang, P["play"], h=44, camp="morse") + as_badge(lang, P["appstore"], h=44, camp="morse")
        page = head(lang, t["title"], t["desc"], paths[lang], paths, app="morsetree", og_image="/assets/brand/og-morse.jpg") + f"""
<body data-app="morsetree" class="app-page">
{topbar(lang, paths)}
{morse.body(lang, lambda x: html.escape(x), badges)}
<div class="wrap">{tm_note(lang, apple=True)}</div>
{site_foot(lang)}
</body>
</html>
"""
        write(paths[lang].strip("/") + "/index.html", page)


def build_links():
    paths = {l: f"/{lp(l)}links/" for l in LANGS}
    for lang in LANGS:
        name, desc, follow, tools = LINKS_T[lang]
        rows = ""
        for a in APPS:
            play, apple = a.get("play") if a["live"] else None, a.get("appstore") if a["live"] else None
            if not (play or apple):
                continue
            b = (play_badge(lang, play, h=38, camp="bio") if play else "") + (as_badge(lang, apple, h=38, camp="bio") if apple else "")
            rows += f"""
    <div class="link-app" data-app="{a['slug']}"><a class="who" href="/{a['slug']}/{lp(lang)}"><img src="/assets/apps/{a['slug']}-icon-192.png" alt="" width="52" height="52"><span><strong>{a['name']}</strong><small>{a['kind'][lang]}</small></span></a><span class="badges">{b}</span></div>"""
        page = head(lang, f"BrainBoiled — {name}", desc, paths[lang], paths, script=auto_lang("links/") if lang == "en" else "") + f"""
<body data-app="brainboiled">
{topbar(lang, paths)}
<main class="wrap links-page">
  <h1>{desc}</h1>
  <div>{rows}
  </div>
  <h2 class="section-title">{tools}</h2>
  <p class="pills"><a href="{morse.path(lang)}">{html.escape(morse.T[lang]['nav'], quote=False)}</a></p>
  <h2 class="section-title">{follow}</h2>
  {social_buttons()}
  {tm_note(lang, apple=True)}
  <p class="tm-note"><a href="/credits/">Credits</a></p>
</main>
{site_foot(lang)}
</body>
</html>
"""
        write(f"{lp(lang)}links/index.html", page)


def build_credits():
    """Mentions demandées par les licences des voix de nos vidéos (CC BY, CC BY-SA)."""
    a = lambda u, t: f'<a href="{u}" rel="noopener">{t}</a>'
    by, bysa = a("https://creativecommons.org/licenses/by/4.0/", "CC BY 4.0"), a("https://creativecommons.org/licenses/by-sa/4.0/", "CC BY-SA 4.0")
    page = head("en", "Credits — BrainBoiled", "Synthetic voices and icons used in our videos and on this site.", "/credits/", {"en": "/credits/"}) + f"""
<body data-app="brainboiled" class="app-page legal">
{topbar("en", {"en": "/credits/"})}
<main class="wrap">
  <h1>Credits / Crédits</h1>
  <p>The voices in our videos are synthetic. / Les voix de nos vidéos sont des voix de synthèse.</p>
  <ul>
    <li>{a("https://huggingface.co/hexgrad/Kokoro-82M", "Kokoro-82M")}, hexgrad, Apache 2.0</li>
    <li>French / français: {a("https://datashare.ed.ac.uk/handle/10283/2353", "SIWIS French Speech Synthesis Database")}, {by}</li>
    <li>French / français: {a("https://github.com/marytts/upmc-jessica-data", "UPMC Jessica")}, {a("https://github.com/marytts/upmc-pierre-data", "UPMC Pierre")}, {bysa}; {a("https://huggingface.co/rhasspy/piper-voices", "Piper")} voice models, trained from the {a("https://www.openslr.org/109/", "Hi-Fi TTS")} dataset, {by}</li>
    <li>Social network icons / icônes des réseaux: {a("https://simpleicons.org", "Simple Icons")}, CC0</li>
  </ul>
</main>
{site_foot("en")}
</body>
</html>
"""
    write("credits/index.html", page)


def sitemap():
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f"  <url><loc>{SITE}{u}</loc></url>" for u in sorted(set(URLS))]
    xml.append("</urlset>\n")
    write("sitemap.xml", "\n".join(xml))


def build_jp_aliases():
    """Adresses en /jp/ (code pays) au lieu de /ja/ (code langue) : page de redirection vers la page japonaise."""
    for dirpath, dirs, files in os.walk(ROOT):
        rel = os.path.relpath(dirpath, ROOT)
        parts = rel.split(os.sep)
        if parts[0] in ("tools", "assets", "media", "charte", ".git") or "ja" not in parts or "index.html" not in files:
            continue
        target = "/" + "/".join(parts) + "/"
        alias = os.path.join(*["jp" if x == "ja" else x for x in parts], "index.html")
        write(alias, f'<!doctype html>\n<html lang="ja"><head><meta charset="utf-8"><title>BrainBoiled</title>\n'
                     f'<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{target}">\n'
                     f'<meta http-equiv="refresh" content="0; url={target}"></head>\n'
                     f'<body><p><a href="{target}">{SITE}{target}</a></p></body></html>\n')


if __name__ == "__main__":
    build_home()
    build_placeholders()
    build_app_pages()
    build_legal()
    build_morse()
    build_links()
    build_credits()
    if len(sys.argv) > 1:
        migrate_flowday(sys.argv[1])
    else:
        # garder les pages FlowDay déjà migrées dans le sitemap
        for sub in FD_PAGES[1:]:
            for lang in LANGS:
                URLS.append(f"/flowday/{lp(lang)}{sub}")
                f = os.path.join(ROOT, "flowday", lp(lang), sub, "index.html")  # pages reprises, non régénérées : y poser la mesure
                t = open(f, encoding="utf-8").read()
                if CF_TOKEN and "cloudflareinsights" not in t:
                    write(os.path.relpath(f, ROOT), t.replace("\n</head>", beacon() + "\n</head>", 1))
    build_jp_aliases()
    sitemap()
    print(len(set(URLS)), "pages")
