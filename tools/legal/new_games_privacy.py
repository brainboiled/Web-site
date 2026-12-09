"""Politiques de confidentialité d'Origins Tech et d'Origins Kitchen, tirées de celle d'Origins (même moteur,
même sauvegarde Google Play Jeux sur Android ; pas de Game Center sur iPhone dans ces deux jeux :
lib/services/cloud_save.dart, « non prévu »).

Usage : python3 tools/legal/new_games_privacy.py
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
NAME = {'originstech': 'Origins Tech', 'originskitchen': 'Origins Kitchen'}
# (phrase d'Origins, Origins Tech, Origins Kitchen)
R = {
 'fr': [("un jeu d'alchimie éducatif", "un jeu éducatif de reconstruction des inventions humaines", "un jeu de découverte des vraies recettes de cuisine"),
        ("le fait que les temps humains ont été achetés", "le fait que la version complète a été achetée", "les packs achetés"),
        ("Sauvegarde Google Play Jeux (Android) et Game Center (iPhone)", "Sauvegarde Google Play Jeux (Android)", "Sauvegarde Google Play Jeux (Android)"),
        ("Achat des temps humains", "Achat de la version complète", "Achat des packs")],
 'en': [("an educational alchemy game", "an educational game where you rebuild human inventions", "a game where you discover real cooking recipes"),
        ("whether human times have been purchased", "whether the full version has been purchased", "which packs have been purchased"),
        ("Google Play Games (Android) and Game Center (iPhone) backup", "Google Play Games backup (Android)", "Google Play Games backup (Android)"),
        ("Purchasing human times", "Purchasing the full version", "Purchasing packs")],
 'es': [("un juego educativo de alquimia", "un juego educativo para reconstruir los inventos humanos", "un juego para descubrir verdaderas recetas de cocina"),
        ("si se han comprado los tiempos humanos", "si se ha comprado la versión completa", "los packs comprados"),
        ("Copia en Google Play Juegos (Android) y Game Center (iPhone)", "Copia en Google Play Juegos (Android)", "Copia en Google Play Juegos (Android)"),
        ("Compra de los tiempos humanos", "Compra de la versión completa", "Compra de los packs")],
 'pt': [("um jogo educativo de alquimia", "um jogo educativo para reconstruir as invenções humanas", "um jogo para descobrir receitas de cozinha de verdade"),
        ("se os tempos humanos foram comprados", "se a versão completa foi comprada", "os pacotes comprados"),
        ("Backup no Google Play Games (Android) e no Game Center (iPhone)", "Backup no Google Play Games (Android)", "Backup no Google Play Games (Android)"),
        ("Compra dos tempos humanos", "Compra da versão completa", "Compra dos pacotes")],
 'de': [("ein lehrreiches Alchemie-Spiel", "ein lehrreiches Spiel, in dem du die Erfindungen der Menschheit nachbaust", "ein Spiel, in dem du echte Kochrezepte entdeckst"),
        ("ob die Zeit der Menschen gekauft wurde", "ob die Vollversion gekauft wurde", "welche Pakete gekauft wurden"),
        ("Sicherung über Google Play Spiele (Android) und Game Center (iPhone)", "Sicherung über Google Play Spiele (Android)", "Sicherung über Google Play Spiele (Android)"),
        ("Kauf der Zeit der Menschen", "Kauf der Vollversion", "Kauf der Pakete")],
 'it': [("un gioco educativo di alchimia", "un gioco educativo per ricostruire le invenzioni umane", "un gioco per scoprire vere ricette di cucina"),
        ("se i tempi umani sono stati acquistati", "se la versione completa è stata acquistata", "i pacchetti acquistati"),
        ("Salvataggio su Google Play Giochi (Android) e Game Center (iPhone)", "Salvataggio su Google Play Giochi (Android)", "Salvataggio su Google Play Giochi (Android)"),
        ("Acquisto dei tempi umani", "Acquisto della versione completa", "Acquisto dei pacchetti")],
 'nl': [("een leerzaam alchemiespel", "een leerzaam spel waarin je de uitvindingen van de mens nabouwt", "een spel waarin je echte recepten ontdekt"),
        ("of de tijd van de mens is gekocht", "of de volledige versie is gekocht", "welke pakketten zijn gekocht"),
        ("Back-up via Google Play Games (Android) en Game Center (iPhone)", "Back-up via Google Play Games (Android)", "Back-up via Google Play Games (Android)"),
        ("Aankoop van de tijd van de mens", "Aankoop van de volledige versie", "Aankoop van pakketten")],
 'pl': [("edukacyjna gra alchemiczna", "edukacyjna gra, w której odtwarzasz wynalazki ludzkości", "gra, w której odkrywasz prawdziwe przepisy kulinarne"),
        ("informację, czy kupiono czasy ludzi", "informację, czy kupiono pełną wersję", "informację o kupionych pakietach"),
        ("Kopia w Grach Google Play (Android) i w Game Center (iPhone)", "Kopia w Grach Google Play (Android)", "Kopia w Grach Google Play (Android)"),
        ("Zakup czasów ludzi", "Zakup pełnej wersji", "Zakup pakietów")],
 'ja': [("教育的な錬金術ゲーム", "人類の発明を組み立て直す教育ゲーム", "本物の料理レシピを見つけるゲーム"),
        ("「人類の時代」を購入したかどうか", "完全版を購入したかどうか", "購入したパック"),
        ("Google Play ゲーム（Android）と Game Center（iPhone）のバックアップ", "Google Play ゲーム（Android）のバックアップ", "Google Play ゲーム（Android）のバックアップ"),
        ("「人類の時代」の購入", "完全版の購入", "パックの購入")],
}
for lang, reps in R.items():
    src = open(os.path.join(HERE, 'origins', f'privacy.{lang}.html'), encoding='utf-8').read()
    blocks = src.split('\n\n')
    blocks = [b for b in blocks if 'Game Center' not in b or b.startswith('<h2>')]   # paragraphe iPhone retiré
    base = '\n\n'.join(blocks)
    for k, slug in ((1, 'originstech'), (2, 'originskitchen')):
        s = base
        for r in reps:
            assert r[0] in s, (lang, r[0])
            s = s.replace(r[0], r[k])
        s = s.replace('origins@brainboiled.com', f'{slug}@brainboiled.com').replace('Origins', NAME[slug])
        s = s.replace('December 2,', 'December 9,').replace('2026年12月2日', '2026年12月9日')
        s = re.sub(r'(?<![\d.])2(?=\.? (?:décembre|Dezember|de diciembre|dicembre|grudnia|december|de dezembro))', '9', s)
        assert 'Game Center' not in s, (lang, slug)
        open(os.path.join(HERE, slug, f'privacy.{lang}.html'), 'w', encoding='utf-8').write(s)
print('ok')
