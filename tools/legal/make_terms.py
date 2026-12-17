"""Génère les conditions d'utilisation et les pages de suppression des données de chaque appli.

Sortie : tools/legal/<appli>/terms.<langue>.html et delete-account.<langue>.html
(publiées ensuite par tools/build.py sous /<appli>/<langue>/terms/ et /delete-account/).
Usage : python3 tools/legal/make_terms.py
"""
import html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from terms_common import C
from terms_apps import A

APP_NAMES = {'diafra': 'Diafra', 'origins': 'Origins', 'morsetree': 'MorseTree', 'ringwise': 'RingWise',
             'drawwise': 'DrawWise', 'pingwise': 'PingWise', 'collecwise': 'CollecWise',
             'originstech': 'Origins Tech', 'originskitchen': 'Origins Kitchen', 'stopwise': 'StopWise'}


def e(s):
    return html.escape(s, quote=False)


def privacy_href(slug, lang):
    d = os.path.join(HERE, slug)
    l = lang if os.path.exists(os.path.join(d, f'privacy.{lang}.html')) else 'en'
    if not os.path.exists(os.path.join(d, f'privacy.{l}.html')):
        return None
    return f'/{slug}/' + ('' if l == 'en' else f'{l}/') + 'privacy/'


def updated(slug, lang):
    """date de mise à jour : celle donnée par l'appli pour cette langue (L[lang]['updated']), sinon celle des
    pages communes, éventuellement avec le jour propre à l'appli (A[slug]['day'])"""
    if A[slug]['L'][lang].get('updated'):
        return A[slug]['L'][lang]['updated']
    u = C[lang]['updated']
    return re.sub(r'(?<!\d)26(?!\d)', A[slug]['day'], u) if A[slug].get('day') else u


def terms(slug, lang):
    c, a, p = C[lang], A[slug], A[slug]['L'][lang]
    app = APP_NAMES[slug]
    f = lambda s, **k: e(s.format(app=app, **k))
    mail = f'<a href="mailto:{a["email"]}">{a["email"]}</a>'
    href = privacy_href(slug, lang)
    priv = f'<a href="{href}">{e(c["privacy_word"])}</a>' if href else e(c['privacy_word'])
    out = [f'<h1>{f(c["t_title"])}</h1>', f'<div class="updated">{e(updated(slug, lang))}</div>',
           f'<h2>{e(c["t_accept_h"])}</h2>', f'<p>{f(c["t_accept"])}</p>',
           f'<h2>{e(c["t_app_h"])}</h2>', f'<p>{e(p["desc"])}</p>',
           f'<h2>{e(c["t_price_h"])}</h2>',
           (f'<p>{f(c["t_sub"], what=p["what"])}</p>' if a['iap'] == 'sub' else
            f'<p>{f(c["t_iap"], what=p["what"])}</p>' if a['iap'] else f'<p>{f(c["t_free"])}</p>'),
           f'<h2>{e(c["t_use_h"])}</h2>', f'<p>{e(c["t_use"])}</p>',
           f'<h2>{e(c["t_ip_h"])}</h2>', f'<p>{e(c["t_ip"])}' + (f' {e(p["ip"])}' if p.get('ip') else '') + '</p>']
    if p.get('note'):
        out.append(f'<h2>{e(c["t_note_h"])}</h2>')
        out += [f'<p>{e(n)}</p>' for n in p['note']]
    out += [f'<h2>{e(c["t_data_h"])}</h2>', '<p>' + e(c['t_data']).replace('{privacy}', priv) + '</p>',
            f'<h2>{e(c["t_liab_h"])}</h2>', f'<p>{e(c["t_liab"])}</p>',
            f'<h2>{e(c["t_change_h"])}</h2>', f'<p>{e(c["t_change"])}</p>',
            f'<h2>{e(c["t_law_h"])}</h2>', f'<p>{e(c["t_law"])}</p>',
            f'<h2>{e(c["contact_h"])}</h2>', f'<p>BrainBoiled — {mail}</p>']
    return '\n\n'.join(out) + '\n'


def delete(slug, lang):
    c, a, p = C[lang], A[slug], A[slug]['L'][lang]
    app = APP_NAMES[slug]
    f = lambda s, **k: e(s.format(app=app, **k))
    mail = f'<a href="mailto:{a["email"]}">{a["email"]}</a>'
    out = [f'<h1>{f(c["d_title"])}</h1>', f'<div class="updated">{e(updated(slug, lang))}</div>',
           f'<p>{f(p.get("d_intro") or c["d_intro"], data=p["data"])}</p>',
           f'<h2>{e(c["d_how_h"])}</h2>']
    if p.get('keep'):
        out.append(f'<p>{e(p["keep"])}</p>')
    out.append(f'<ul>\n  <li>{f(c["d_android"])}</li>\n  <li>{f(c["d_ios"])}</li>\n</ul>')
    if a['iap'] == 'sub':
        out += [f'<h2>{e(c["d_sub_h"])}</h2>', f'<p>{e(c["d_sub"])}</p>']
    elif a['iap']:
        out += [f'<h2>{e(c["d_buy_h"])}</h2>', f'<p>{e(c["d_buy"])}</p>']
    for h, t in p.get('del_extra', []):
        out += [f'<h2>{e(h)}</h2>', f'<p>{e(t)}</p>']
    out += [f'<h2>{e(c["d_backup_h"])}</h2>', f'<p>{e(c["d_backup"])}</p>',
            f'<h2>{e(c["d_q_h"])}</h2>', '<p>' + e(c['d_q']).replace('{email}', mail) + '</p>']
    return '\n\n'.join(out) + '\n'


if __name__ == '__main__':
    n = 0
    for slug, a in A.items():
        os.makedirs(os.path.join(HERE, slug), exist_ok=True)
        for lang in a['L']:
            for kind, fn in (('terms', terms), ('delete-account', delete)):
                with open(os.path.join(HERE, slug, f'{kind}.{lang}.html'), 'w', encoding='utf-8') as fh:
                    fh.write(fn(slug, lang))
                n += 1
    print(n, 'pages')
