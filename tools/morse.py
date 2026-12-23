# -*- coding: utf-8 -*-
"""Traducteur morse en ligne : /morse-code-translator/ et une adresse traduite par langue.

Les codes viennent de lib/morse/alphabet.dart et morse_code.dart de MorseTree (assets/js/morse.js les contient
aussi) : le site et l'appli traduisent de la même façon. Tout se passe dans le navigateur, rien n'est envoyé.
"""
SLUG = {"en": "morse-code-translator", "fr": "traducteur-morse", "de": "morsecode-uebersetzer", "pt": "tradutor-codigo-morse",
        "es": "traductor-codigo-morse", "ja": "morse-code-translator", "it": "traduttore-codice-morse",
        "nl": "morsecode-vertaler", "pl": "tlumacz-kodu-morsea"}

LETTERS = "A .- B -... C -.-. D -.. E . F ..-. G --. H .... I .. J .--- K -.- L .-.. M -- N -. O --- P .--. Q --.- R .-. S ... T - U ..- V ...- W .-- X -..- Y -.-- Z --..".split()
DIGITS = "1 .---- 2 ..--- 3 ...-- 4 ....- 5 ..... 6 -.... 7 --... 8 ---.. 9 ----. 0 -----".split()
PUNCT = """. .-.-.- , --..-- ? ..--.. ' .----. ! -.-.-- / -..-. ( -.--. ) -.--.- & .-... : ---... ; -.-.-. = -...- + .-.-. - -....- _ ..--.- " .-..-. $ ...-..- @ .--.-.""".split()
KANA = "イ .- ロ .-.- ハ -... ニ -.-. ホ -.. ヘ . ト ..-.. チ ..-. リ --. ヌ .... ル -.--. ヲ .--- ワ -.- カ .-.. ヨ -- タ -. レ --- ソ ---. ツ .--. ネ --.- ナ .-. ラ ... ム - ウ ..- ヰ .-..- ノ ..-- オ .-... ク ...- ヤ .-- マ -..- ケ -.-- フ --.. コ ---- エ -.--- テ .-.-- ア --.-- サ -.-.- キ -.-.. ユ -..-- メ -...- ミ ..-.- シ --.-. ヱ .--.. ヒ --..- モ -..-. セ .---. ス ---.- ン .-.-. ゛ .. ゜ ..--. ー .--.-".split()

T = {
"en": dict(nav="Morse code translator", title="Morse code translator — text to Morse and back, with sound",
  desc="Type text to get Morse code, or paste Morse to read it. Listen to it, watch the light, change the speed, download the sound.",
  lead="Type on either side: the other one follows. Then listen to it.", text="Text", text_ph="Type your message", morse="Morse code", morse_ph="... --- ...",
  play="Play", stop="Stop", copy="Copy", copied="Copied", share="Share", clear="Clear", wav="Download the sound",
  alphabet="Alphabet", alph=["Latin (A–Z)", "Latin with accents", "Cyrillic", "Greek", "Japanese (kana)"], speed="Speed", wpm="wpm", tone="Tone",
  key="Tap here in Morse", key_help="Short press for a dot, long press for a dash. Pause to move on to the next letter.",
  table="Morse code alphabet", table_help="Tap a character to hear it.", letters="Letters", digits="Numbers", punct="Punctuation",
  how="How Morse code works",
  hows=["Each character is a series of dots and dashes. A dash lasts as long as three dots.",
        "The silence between two signs lasts one dot, between two letters three dots, and between two words seven dots. In writing, a space separates letters and a slash separates words.",
        "SOS, · · · − − − · · ·, is sent in one go, with no gap between the letters. It was chosen because it is easy to recognise, not as an abbreviation."],
  app="Morse code on your phone", app_p="MorseTree shows the code taking shape on an animated circuit board. It also decodes the Morse picked up by the microphone and teaches it one sign at a time.", more="Discover MorseTree"),
"fr": dict(nav="Traducteur morse", title="Traducteur morse — du texte au morse et inversement, avec le son",
  desc="Écrivez un texte pour l'obtenir en morse, ou collez du morse pour le lire. Écoutez-le, voyez-le clignoter, réglez la vitesse, téléchargez le son.",
  lead="Écrivez d'un côté ou de l'autre : l'autre suit. Puis écoutez.", text="Texte", text_ph="Écrivez votre message", morse="Code morse", morse_ph="... --- ...",
  play="Écouter", stop="Arrêter", copy="Copier", copied="Copié", share="Partager", clear="Effacer", wav="Télécharger le son",
  alphabet="Alphabet", alph=["Latin (A à Z)", "Latin avec accents", "Cyrillique", "Grec", "Japonais (kana)"], speed="Vitesse", wpm="mots/min", tone="Tonalité",
  key="Tapez ici en morse", key_help="Appui court pour un point, appui long pour un trait. Faites une pause pour passer à la lettre suivante.",
  table="L'alphabet morse", table_help="Touchez un signe pour l'entendre.", letters="Lettres", digits="Chiffres", punct="Ponctuation",
  how="Comment marche le morse",
  hows=["Chaque caractère est une suite de points et de traits. Un trait dure trois fois plus longtemps qu'un point.",
        "Le silence dure un point entre deux signes, trois points entre deux lettres et sept points entre deux mots. À l'écrit, une espace sépare les lettres et une barre oblique sépare les mots.",
        "SOS, · · · − − − · · ·, s'émet d'un seul tenant, sans silence entre les lettres. Il a été choisi parce qu'il est facile à reconnaître, et non comme une abréviation."],
  app="Le morse sur votre téléphone", app_p="MorseTree montre le code qui se construit sur une carte électronique animée. L'appli décode aussi le morse capté par le micro et l'apprend signe après signe.", more="Découvrir MorseTree"),
"de": dict(nav="Morsecode-Übersetzer", title="Morsecode-Übersetzer — Text in Morsecode und zurück, mit Ton",
  desc="Text eingeben und als Morsecode erhalten, oder Morsecode einfügen und lesen. Anhören, blinken sehen, Tempo einstellen, Ton herunterladen.",
  lead="Schreiben Sie auf einer der beiden Seiten: Die andere folgt. Dann anhören.", text="Text", text_ph="Nachricht eingeben", morse="Morsecode", morse_ph="... --- ...",
  play="Anhören", stop="Stopp", copy="Kopieren", copied="Kopiert", share="Teilen", clear="Löschen", wav="Ton herunterladen",
  alphabet="Alphabet", alph=["Lateinisch (A–Z)", "Lateinisch mit Umlauten und Akzenten", "Kyrillisch", "Griechisch", "Japanisch (Kana)"], speed="Tempo", wpm="WpM", tone="Tonhöhe",
  key="Hier morsen", key_help="Kurz drücken für einen Punkt, lang für einen Strich. Eine Pause führt zum nächsten Buchstaben.",
  table="Das Morsealphabet", table_help="Zeichen antippen, um es zu hören.", letters="Buchstaben", digits="Ziffern", punct="Satzzeichen",
  how="So funktioniert Morsecode",
  hows=["Jedes Zeichen ist eine Folge von Punkten und Strichen. Ein Strich dauert so lange wie drei Punkte.",
        "Die Pause zwischen zwei Zeichenteilen dauert einen Punkt, zwischen zwei Buchstaben drei Punkte und zwischen zwei Wörtern sieben Punkte. Geschrieben trennt ein Leerzeichen die Buchstaben und ein Schrägstrich die Wörter.",
        "SOS, · · · − − − · · ·, wird in einem Zug gesendet, ohne Pause zwischen den Buchstaben. Es wurde gewählt, weil es leicht zu erkennen ist, nicht als Abkürzung."],
  app="Morsecode auf dem Telefon", app_p="MorseTree zeigt auf einer animierten Leiterplatte, wie der Code entsteht. Die App entschlüsselt auch Morsezeichen, die das Mikrofon hört, und bringt sie Zeichen für Zeichen bei.", more="MorseTree entdecken"),
"pt": dict(nav="Tradutor de código Morse", title="Tradutor de código Morse — de texto para Morse e vice-versa, com som",
  desc="Escreva um texto para o obter em Morse, ou cole Morse para o ler. Ouça, veja a luz piscar, ajuste a velocidade, descarregue o som.",
  lead="Escreva de um lado ou do outro: o outro acompanha. Depois, ouça.", text="Texto", text_ph="Escreva a sua mensagem", morse="Código Morse", morse_ph="... --- ...",
  play="Ouvir", stop="Parar", copy="Copiar", copied="Copiado", share="Partilhar", clear="Limpar", wav="Descarregar o som",
  alphabet="Alfabeto", alph=["Latino (A a Z)", "Latino com acentos", "Cirílico", "Grego", "Japonês (kana)"], speed="Velocidade", wpm="ppm", tone="Tom",
  key="Toque aqui em Morse", key_help="Toque curto para um ponto, toque longo para um traço. Faça uma pausa para passar à letra seguinte.",
  table="O alfabeto Morse", table_help="Toque num sinal para o ouvir.", letters="Letras", digits="Algarismos", punct="Pontuação",
  how="Como funciona o código Morse",
  hows=["Cada carácter é uma sequência de pontos e traços. Um traço dura tanto como três pontos.",
        "O silêncio dura um ponto entre dois sinais, três pontos entre duas letras e sete pontos entre duas palavras. Por escrito, um espaço separa as letras e uma barra separa as palavras.",
        "SOS, · · · − − − · · ·, é emitido de uma só vez, sem silêncio entre as letras. Foi escolhido por ser fácil de reconhecer, e não como abreviatura."],
  app="Código Morse no telemóvel", app_p="O MorseTree mostra o código a formar-se numa placa eletrónica animada. A app também descodifica o Morse captado pelo microfone e ensina-o sinal a sinal.", more="Descobrir o MorseTree"),
"es": dict(nav="Traductor de código morse", title="Traductor de código morse — de texto a morse y al revés, con sonido",
  desc="Escribe un texto para obtenerlo en morse, o pega morse para leerlo. Escúchalo, mira cómo parpadea, ajusta la velocidad y descarga el sonido.",
  lead="Escribe en un lado o en el otro: el otro lo sigue. Después, escúchalo.", text="Texto", text_ph="Escribe tu mensaje", morse="Código morse", morse_ph="... --- ...",
  play="Escuchar", stop="Parar", copy="Copiar", copied="Copiado", share="Compartir", clear="Borrar", wav="Descargar el sonido",
  alphabet="Alfabeto", alph=["Latino (A a Z)", "Latino con acentos", "Cirílico", "Griego", "Japonés (kana)"], speed="Velocidad", wpm="ppm", tone="Tono",
  key="Pulsa aquí en morse", key_help="Pulsación corta para un punto, larga para una raya. Haz una pausa para pasar a la letra siguiente.",
  table="El alfabeto morse", table_help="Toca un signo para oírlo.", letters="Letras", digits="Números", punct="Puntuación",
  how="Cómo funciona el código morse",
  hows=["Cada carácter es una serie de puntos y rayas. Una raya dura lo mismo que tres puntos.",
        "El silencio dura un punto entre dos signos, tres puntos entre dos letras y siete puntos entre dos palabras. Por escrito, un espacio separa las letras y una barra separa las palabras.",
        "SOS, · · · − − − · · ·, se emite de una sola vez, sin silencio entre las letras. Se eligió porque es fácil de reconocer, no como abreviatura."],
  app="El morse en tu teléfono", app_p="MorseTree muestra cómo se construye el código en una placa electrónica animada. La app también descifra el morse que capta el micrófono y lo enseña signo a signo.", more="Descubrir MorseTree"),
"ja": dict(nav="モールス信号変換", title="モールス信号変換 — 文字からモールス、モールスから文字へ（音声つき）",
  desc="文字を入力するとモールス信号に、モールス信号を貼り付けると文字に変換します。音と光で再生、速度の調整、音声の保存もできます。",
  lead="どちらの欄に入力しても、もう一方に反映されます。そのまま音で聞けます。", text="文字", text_ph="メッセージを入力", morse="モールス信号", morse_ph="... --- ...",
  play="再生", stop="停止", copy="コピー", copied="コピーしました", share="共有", clear="消去", wav="音声を保存",
  alphabet="文字の種類", alph=["ラテン文字（A–Z）", "アクセント付きラテン文字", "キリル文字", "ギリシャ文字", "和文（かな）"], speed="速度", wpm="語/分", tone="音の高さ",
  key="ここをモールスで打つ", key_help="短く押すと短点、長く押すと長点。少し間をあけると次の文字に進みます。",
  table="モールス信号一覧", table_help="文字をタップすると音が鳴ります。", kana="かな（和文モールス）", letters="アルファベット", digits="数字", punct="記号",
  how="モールス信号のしくみ",
  hows=["1つの文字は短点と長点の組み合わせです。長点の長さは短点3つ分です。",
        "符号の間は短点1つ分、文字の間は3つ分、単語の間は7つ分あけます。書くときは、文字の間に空白、単語の間に斜線を入れます。",
        "SOS（· · · − − − · · ·）は、文字の間をあけずに続けて送ります。略語ではなく、聞き分けやすいために選ばれた信号です。"],
  app="スマートフォンでモールス信号", app_p="MorseTree では、動く電子基板の上で符号ができあがる様子を見られます。マイクで拾ったモールス信号の解読や、1文字ずつの学習もできます。", more="MorseTree を見る"),
"it": dict(nav="Traduttore codice Morse", title="Traduttore codice Morse — da testo a Morse e viceversa, con il suono",
  desc="Scrivi un testo per averlo in Morse, o incolla del Morse per leggerlo. Ascoltalo, guardalo lampeggiare, regola la velocità, scarica il suono.",
  lead="Scrivi da una parte o dall'altra: l'altra segue. Poi ascolta.", text="Testo", text_ph="Scrivi il tuo messaggio", morse="Codice Morse", morse_ph="... --- ...",
  play="Ascolta", stop="Ferma", copy="Copia", copied="Copiato", share="Condividi", clear="Cancella", wav="Scarica il suono",
  alphabet="Alfabeto", alph=["Latino (A–Z)", "Latino con accenti", "Cirillico", "Greco", "Giapponese (kana)"], speed="Velocità", wpm="parole/min", tone="Tono",
  key="Batti qui in Morse", key_help="Pressione breve per un punto, lunga per una linea. Fai una pausa per passare alla lettera successiva.",
  table="L'alfabeto Morse", table_help="Tocca un segno per sentirlo.", letters="Lettere", digits="Numeri", punct="Punteggiatura",
  how="Come funziona il codice Morse",
  hows=["Ogni carattere è una serie di punti e linee. Una linea dura quanto tre punti.",
        "Il silenzio dura un punto tra due segni, tre punti tra due lettere e sette punti tra due parole. Per iscritto, uno spazio separa le lettere e una barra separa le parole.",
        "SOS, · · · − − − · · ·, si trasmette tutto di seguito, senza pause tra le lettere. È stato scelto perché è facile da riconoscere, non come abbreviazione."],
  app="Il Morse sul tuo telefono", app_p="MorseTree mostra il codice che prende forma su una scheda elettronica animata. L'app decodifica anche il Morse captato dal microfono e lo insegna un segno alla volta.", more="Scopri MorseTree"),
"nl": dict(nav="Morsecode-vertaler", title="Morsecode-vertaler — van tekst naar morse en terug, met geluid",
  desc="Typ een tekst en krijg morsecode, of plak morse om het te lezen. Beluister het, zie het knipperen, stel de snelheid in en download het geluid.",
  lead="Typ aan de ene of de andere kant: de andere volgt. Luister daarna.", text="Tekst", text_ph="Typ je bericht", morse="Morsecode", morse_ph="... --- ...",
  play="Luisteren", stop="Stoppen", copy="Kopiëren", copied="Gekopieerd", share="Delen", clear="Wissen", wav="Geluid downloaden",
  alphabet="Alfabet", alph=["Latijn (A–Z)", "Latijn met accenten", "Cyrillisch", "Grieks", "Japans (kana)"], speed="Snelheid", wpm="wpm", tone="Toon",
  key="Sein hier in morse", key_help="Kort drukken voor een punt, lang drukken voor een streep. Wacht even om naar de volgende letter te gaan.",
  table="Het morsealfabet", table_help="Tik op een teken om het te horen.", letters="Letters", digits="Cijfers", punct="Leestekens",
  how="Zo werkt morsecode",
  hows=["Elk teken is een reeks punten en strepen. Een streep duurt even lang als drie punten.",
        "De stilte duurt één punt tussen twee seinen, drie punten tussen twee letters en zeven punten tussen twee woorden. Op papier scheidt een spatie de letters en een schuine streep de woorden.",
        "SOS, · · · − − − · · ·, wordt in één keer geseind, zonder stilte tussen de letters. Het is gekozen omdat het makkelijk te herkennen is, niet als afkorting."],
  app="Morsecode op je telefoon", app_p="MorseTree laat zien hoe de code ontstaat op een geanimeerde printplaat. De app ontcijfert ook morse via de microfoon en leert het je teken voor teken.", more="Ontdek MorseTree"),
"pl": dict(nav="Tłumacz kodu Morse'a", title="Tłumacz kodu Morse'a — z tekstu na kod i odwrotnie, z dźwiękiem",
  desc="Wpisz tekst, aby zamienić go na kod Morse'a, albo wklej kod, aby go odczytać. Posłuchaj, zobacz sygnał świetlny, zmień prędkość, pobierz dźwięk.",
  lead="Pisz po jednej lub po drugiej stronie: druga się dopasuje. Potem posłuchaj.", text="Tekst", text_ph="Wpisz wiadomość", morse="Kod Morse'a", morse_ph="... --- ...",
  play="Odtwórz", stop="Zatrzymaj", copy="Kopiuj", copied="Skopiowano", share="Udostępnij", clear="Wyczyść", wav="Pobierz dźwięk",
  alphabet="Alfabet", alph=["Łaciński (A–Z)", "Łaciński z akcentami", "Cyrylica", "Grecki", "Japoński (kana)"], speed="Prędkość", wpm="słów/min", tone="Ton",
  key="Nadawaj tutaj", key_help="Krótkie naciśnięcie to kropka, długie to kreska. Zrób przerwę, aby przejść do następnej litery.",
  table="Alfabet Morse'a", table_help="Dotknij znaku, aby go usłyszeć.", letters="Litery", digits="Cyfry", punct="Znaki interpunkcyjne",
  how="Jak działa kod Morse'a",
  hows=["Każdy znak to ciąg kropek i kresek. Kreska trwa tyle co trzy kropki.",
        "Cisza trwa jedną kropkę między sygnałami, trzy kropki między literami i siedem kropek między słowami. W zapisie spacja oddziela litery, a ukośnik oddziela słowa.",
        "SOS, · · · − − − · · ·, nadaje się jednym ciągiem, bez przerw między literami. Wybrano go, bo łatwo go rozpoznać, a nie jako skrót."],
  app="Kod Morse'a w telefonie", app_p="MorseTree pokazuje, jak kod powstaje na animowanej płytce drukowanej. Aplikacja odczytuje też kod usłyszany przez mikrofon i uczy go znak po znaku.", more="Poznaj MorseTree"),
}

# bouton du champ de l'accueil
GO = {"en": "Translate", "fr": "Traduire", "de": "Übersetzen", "pt": "Traduzir", "es": "Traducir", "ja": "変換", "it": "Traduci", "nl": "Vertalen", "pl": "Przetłumacz"}


def path(lang):
    return f"/{'' if lang == 'en' else lang + '/'}{SLUG[lang]}/"


def _signs(code):
    return "".join(f'<i class="{"pt" if c == "." else "tr"}"></i>' for c in code)


def _table(title, flat, esc):
    cells = "".join(f'<button type="button" class="mc" data-code="{flat[i+1]}" aria-label="{esc(flat[i])} {flat[i+1]}"><b>{esc(flat[i])}</b><span>{_signs(flat[i+1])}</span></button>'
                    for i in range(0, len(flat), 2))
    return f"<h3>{title}</h3>\n    <div class=\"mtable\">{cells}</div>"


def body(lang, esc, badges):
    t = {k: (esc(v) if isinstance(v, str) else v) for k, v in T[lang].items()}
    ids = ["latin", "latinExtended", "cyrillic", "greek", "japanese"]
    sel = "japanese" if lang == "ja" else "latin"
    opts = "".join(f'<option value="{i}"{" selected" if i == sel else ""}>{esc(n)}</option>' for i, n in zip(ids, T[lang]["alph"]))
    kana = _table(t["kana"], KANA, esc) + "\n    " if lang == "ja" else ""
    return f"""<main class="wrap narrow" id="morse" data-copied="{t['copied']}" data-stop="{t['stop']}">
  <header class="morse-hero">
    <h1>{t['nav']}</h1>
    <p class="tagline">{t['lead']}</p>
  </header>
  <section class="mtool">
    <div class="mfield"><label for="mt">{t['text']}</label><textarea id="mt" rows="3" placeholder="{t['text_ph']}" autocomplete="off" spellcheck="false"></textarea></div>
    <div class="mfield"><label for="mm">{t['morse']}</label><textarea id="mm" rows="3" placeholder="{t['morse_ph']}" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false"></textarea></div>
    <div class="mplay"><button type="button" id="mplay" class="mbtn main">{t['play']}</button><span class="mled" id="mled" aria-hidden="true"></span><span class="mnow" id="mnow" aria-hidden="true"></span></div>
    <div class="mrow">
      <button type="button" class="mbtn" id="mcopy">{t['copy']}</button><button type="button" class="mbtn" id="mshare">{t['share']}</button>
      <button type="button" class="mbtn" id="mwav">{t['wav']}</button><button type="button" class="mbtn" id="mclear">{t['clear']}</button>
    </div>
    <div class="mset">
      <label>{t['alphabet']}<select id="malph">{opts}</select></label>
      <label><span>{t['speed']} <output id="mspo">15</output> {t['wpm']}</span><input type="range" id="msp" min="5" max="35" value="15"></label>
      <label><span>{t['tone']} <output id="mtoo">600</output> Hz</span><input type="range" id="mto" min="400" max="900" step="10" value="600"></label>
    </div>
    <button type="button" id="mkey" class="mkey">{t['key']}</button>
    <p class="mhelp">{t['key_help']}</p>
  </section>
  <section>
    <h2>{t['table']}</h2>
    <p>{t['table_help']}</p>
    {kana}{_table(t['letters'], LETTERS, esc)}
    {_table(t['digits'], DIGITS, esc)}
    {_table(t['punct'], PUNCT, esc)}
  </section>
  <section>
    <h2>{t['how']}</h2>
    {"".join(f"<p>{esc(p)}</p>" for p in T[lang]['hows'])}
  </section>
  <section class="mapp">
    <img src="/assets/apps/morsetree-icon-192.png" alt="" width="84" height="84" loading="lazy">
    <div><h2>{t['app']}</h2><p>{t['app_p']}</p><p class="badges">{badges}</p>
    <p><a href="/morsetree/{'' if lang == 'en' else lang + '/'}">{t['more']}</a></p></div>
  </section>
</main>
<script src="/assets/js/morse.js" defer></script>"""
