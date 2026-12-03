"""Textes propres à chaque appli pour les conditions d'utilisation et la suppression des données.

Par appli : email, langues, et par langue :
  desc  : paragraphe « L'appli »
  what  : ce que débloque l'achat (None si l'appli n'a pas d'achat)
  ip    : phrase ajoutée à « Propriété intellectuelle » (facultatif)
  note  : paragraphes « À savoir »
  data  : ce que l'appli garde sur le téléphone (entre parenthèses dans la page de suppression)
  keep  : conseil avant suppression (facultatif)
  del_extra : sections (titre, texte) ajoutées à la page de suppression (facultatif)
"""

A = {}

# ------------------------------------------------------------------ Diafra
A['diafra'] = {'email': 'diafra@brainboiled.com', 'iap': True, 'L': {
 'en': dict(desc="Diafra teaches photography with a camera simulator, short lessons, exercises and a viewfinder with composition guides.",
            what="The full version (every camera, lesson, exercise and scene)",
            ip="Camera brand and model names are used only to describe their controls; they belong to their owners, and Diafra is not affiliated with any manufacturer.",
            note=["The simulator reproduces the layout and behaviour of real cameras as faithfully as possible, but it remains a learning aid: always refer to your camera's manual."],
            data="settings, progress, the photos you chose to keep in your gallery"),
 'fr': dict(desc="Diafra apprend la photo avec un simulateur d'appareil, des leçons courtes, des exercices et un viseur avec des guides de cadrage.",
            what="La version complète (tous les boîtiers, leçons, exercices et scènes)",
            ip="Les noms de marques et de modèles d'appareils servent uniquement à décrire leurs commandes ; ils appartiennent à leurs propriétaires, et Diafra n'est affiliée à aucun fabricant.",
            note=["Le simulateur reproduit aussi fidèlement que possible la disposition et le comportement de vrais appareils, mais il reste un outil d'apprentissage : référez-vous toujours au mode d'emploi de votre appareil."],
            data="réglages, progression, photos que vous avez choisi de garder dans votre galerie"),
 'de': dict(desc="Diafra bringt dir das Fotografieren bei, mit einem Kamerasimulator, kurzen Lektionen, Übungen und einem Sucher mit Gestaltungshilfen.",
            what="Die Vollversion (alle Kameras, Lektionen, Übungen und Szenen)",
            ip="Marken- und Modellnamen von Kameras dienen nur zur Beschreibung ihrer Bedienelemente; sie gehören ihren Inhabern, und Diafra ist mit keinem Hersteller verbunden.",
            note=["Der Simulator bildet Anordnung und Verhalten echter Kameras so genau wie möglich nach, bleibt aber eine Lernhilfe: Maßgeblich ist immer die Bedienungsanleitung deiner Kamera."],
            data="Einstellungen, Fortschritt, die Fotos, die du in deiner Galerie behalten hast"),
 'es': dict(desc="Diafra enseña fotografía con un simulador de cámara, lecciones breves, ejercicios y un visor con guías de encuadre.",
            what="La versión completa (todas las cámaras, lecciones, ejercicios y escenas)",
            ip="Los nombres de marcas y modelos de cámaras se usan solo para describir sus controles; pertenecen a sus propietarios y Diafra no está afiliada a ningún fabricante.",
            note=["El simulador reproduce con la mayor fidelidad posible la disposición y el comportamiento de cámaras reales, pero sigue siendo una ayuda para aprender: consulta siempre el manual de tu cámara."],
            data="ajustes, progreso, las fotos que decidiste guardar en tu galería"),
 'pt': dict(desc="O Diafra ensina fotografia com um simulador de câmera, lições curtas, exercícios e um visor com guias de enquadramento.",
            what="A versão completa (todas as câmeras, lições, exercícios e cenas)",
            ip="Os nomes de marcas e modelos de câmeras servem apenas para descrever seus controles; pertencem aos seus donos, e o Diafra não é afiliado a nenhum fabricante.",
            note=["O simulador reproduz o mais fielmente possível a disposição e o comportamento de câmeras reais, mas continua sendo uma ajuda para aprender: consulte sempre o manual da sua câmera."],
            data="configurações, progresso, as fotos que você escolheu manter na galeria"),
 'it': dict(desc="Diafra insegna la fotografia con un simulatore di fotocamera, lezioni brevi, esercizi e un mirino con guide di composizione.",
            what="La versione completa (tutte le fotocamere, lezioni, esercizi e scene)",
            ip="I nomi di marche e modelli di fotocamere servono solo a descriverne i comandi; appartengono ai rispettivi titolari e Diafra non è affiliata ad alcun produttore.",
            note=["Il simulatore riproduce il più fedelmente possibile la disposizione e il comportamento di fotocamere reali, ma resta un aiuto all'apprendimento: fai sempre riferimento al manuale della tua fotocamera."],
            data="impostazioni, progressi, le foto che hai scelto di tenere nella galleria"),
 'ja': dict(desc="Diafraは、カメラのシミュレーター、短いレッスン、練習、構図ガイドつきのファインダーで写真を学べるアプリです。",
            what="完全版（すべてのカメラ、レッスン、練習、シーン）",
            ip="カメラのブランド名・機種名は操作部を説明するためだけに使用しており、各権利者に帰属します。Diafraはどのメーカーとも提携していません。",
            note=["シミュレーターは実際のカメラの配置と動作をできるだけ忠実に再現していますが、あくまで学習用です。必ずお使いのカメラの取扱説明書もご確認ください。"],
            data="設定、進捗、ギャラリーに残すことを選んだ写真"),
 'pl': dict(desc="Diafra uczy fotografii za pomocą symulatora aparatu, krótkich lekcji, ćwiczeń i wizjera z siatkami kompozycji.",
            what="Pełną wersję (wszystkie aparaty, lekcje, ćwiczenia i sceny)",
            ip="Nazwy marek i modeli aparatów służą wyłącznie do opisu ich elementów sterujących; należą do ich właścicieli, a Diafra nie jest powiązana z żadnym producentem.",
            note=["Symulator odtwarza układ i działanie prawdziwych aparatów tak wiernie, jak to możliwe, ale pozostaje pomocą w nauce: zawsze sprawdzaj instrukcję swojego aparatu."],
            data="ustawienia, postępy, zdjęcia, które zdecydowałeś się zachować w galerii"),
 'nl': dict(desc="Diafra leert je fotograferen met een camerasimulator, korte lessen, oefeningen en een zoeker met compositiehulpen.",
            what="De volledige versie (alle camera's, lessen, oefeningen en scènes)",
            ip="Merk- en modelnamen van camera's worden alleen gebruikt om hun bediening te beschrijven; ze zijn van hun eigenaars en Diafra is niet verbonden aan een fabrikant.",
            note=["De simulator geeft de indeling en het gedrag van echte camera's zo getrouw mogelijk weer, maar blijft een leerhulp: raadpleeg altijd de handleiding van je camera."],
            data="instellingen, voortgang, de foto's die je in je galerij hebt bewaard"),
}}

# ------------------------------------------------------------------ Origins
A['origins'] = {'email': 'origins@brainboiled.com', 'iap': True, 'day': '27', 'L': {
 'en': dict(desc="Origins is an educational alchemy game: starting from Energy alone, you combine elements to retrace the history of the world, from the Big Bang to today.",
            what="Human times (from the first civilisations to today)",
            note=["The explanations are short and simplified for a game. Each recipe says whether it reflects a consensus, the majority view or a debated hypothesis, and cites a source when there is one; Origins is not a reference work."],
            data="your game, your settings and whether human times were purchased"),
 'fr': dict(desc="Origins est un jeu éducatif d'alchimie : en partant de l'Énergie seule, vous combinez des éléments pour refaire l'histoire du monde, du Big Bang à aujourd'hui.",
            what="Les temps humains (des premières civilisations à aujourd'hui)",
            note=["Les explications sont courtes et simplifiées pour un jeu. Chaque recette indique si elle fait consensus, si elle est majoritaire ou débattue, et cite une source quand il y en a une ; Origins n'est pas un ouvrage de référence."],
            data="votre partie, vos réglages et l'achat des temps humains"),
 'de': dict(desc="Origins ist ein lehrreiches Alchemie-Spiel: Ausgehend von reiner Energie kombinierst du Elemente und erlebst die Geschichte der Welt vom Urknall bis heute.",
            what="Die Zeit der Menschen (von den ersten Hochkulturen bis heute)",
            note=["Die Erklärungen sind kurz und für ein Spiel vereinfacht. Jedes Rezept gibt an, ob es Konsens, Mehrheitsmeinung oder umstritten ist, und nennt eine Quelle, wenn es eine gibt; Origins ist kein Nachschlagewerk."],
            data="dein Spielstand, deine Einstellungen und der Kauf der Zeit der Menschen"),
 'es': dict(desc="Origins es un juego educativo de alquimia: partiendo solo de la Energía, combinas elementos para rehacer la historia del mundo, del Big Bang a hoy.",
            what="Los tiempos humanos (de las primeras civilizaciones a hoy)",
            note=["Las explicaciones son breves y simplificadas para un juego. Cada receta indica si hay consenso, si es la opinión mayoritaria o si se debate, y cita una fuente cuando la hay; Origins no es una obra de referencia."],
            data="tu partida, tus ajustes y la compra de los tiempos humanos"),
 'pt': dict(desc="Origins é um jogo educativo de alquimia: partindo só da Energia, você combina elementos para refazer a história do mundo, do Big Bang até hoje.",
            what="Os tempos humanos (das primeiras civilizações até hoje)",
            note=["As explicações são curtas e simplificadas para um jogo. Cada receita indica se há consenso, se é a visão majoritária ou se é debatida, e cita uma fonte quando existe; o Origins não é uma obra de referência."],
            data="sua partida, suas configurações e a compra dos tempos humanos"),
 'it': dict(desc="Origins è un gioco educativo di alchimia: partendo dalla sola Energia, combini gli elementi per rifare la storia del mondo, dal Big Bang a oggi.",
            what="I tempi umani (dalle prime civiltà a oggi)",
            note=["Le spiegazioni sono brevi e semplificate per un gioco. Ogni ricetta indica se c'è consenso, se è l'opinione prevalente o se è dibattuta, e cita una fonte quando c'è; Origins non è un'opera di riferimento."],
            data="la tua partita, le impostazioni e l'acquisto dei tempi umani"),
 'ja': dict(desc="Originsは教育的な錬金術ゲームです。エネルギーひとつから要素を組み合わせ、ビッグバンから現代までの世界の歴史をたどります。",
            what="「人類の時代」（最初の文明から現代まで）",
            note=["解説はゲーム向けに短く簡略化しています。各レシピには定説か、多数派の見解か、議論中かを明記し、出典があれば示していますが、Originsは参考文献ではありません。"],
            data="プレイ状況、設定、「人類の時代」の購入"),
 'pl': dict(desc="Origins to edukacyjna gra alchemiczna: zaczynając od samej Energii, łączysz elementy, aby odtworzyć historię świata od Wielkiego Wybuchu do dziś.",
            what="Czasy ludzi (od pierwszych cywilizacji do dziś)",
            note=["Objaśnienia są krótkie i uproszczone na potrzeby gry. Każdy przepis mówi, czy panuje co do niego zgoda, czy to pogląd większości, czy kwestia sporna, i podaje źródło, jeśli istnieje; Origins nie jest dziełem referencyjnym."],
            data="stan gry, ustawienia i zakup czasów ludzi"),
 'nl': dict(desc="Origins is een leerzaam alchemiespel: vanuit alleen Energie combineer je elementen om de geschiedenis van de wereld na te bouwen, van de oerknal tot nu.",
            what="De tijd van de mens (van de eerste beschavingen tot nu)",
            note=["De uitleg is kort en voor een spel vereenvoudigd. Elk recept zegt of er consensus is, of het de meerderheidsopvatting is of ter discussie staat, en noemt een bron als die er is; Origins is geen naslagwerk."],
            data="je spel, je instellingen en de aankoop van de tijd van de mens"),
}}

# Origins : sauvegarde Google Play Jeux (Android)
_or_pg = {
 "en": [
  "{app} has no account: there is nothing to close on our side. Your data (your game, your settings and whether human times were purchased) is stored on your phone, and BrainBoiled has no copy of it. On Android, a copy of your game may also be kept by Google in your Google Play Games account (see below).",
  "Google Play Games backup (Android)",
  "If you signed in to Google Play Games, a copy of your game is kept in your account. To delete it: Google Play Games app > your profile > Settings > Delete Play Games account & data, then choose Origins. You can also use “Start again from the beginning” in the game's Journal: the online copy is replaced by an empty game on your next move."
 ],
 "fr": [
  "{app} n'a pas de compte : il n'y a rien à fermer de notre côté. Vos données (votre partie, vos réglages et l'achat des temps humains) sont enregistrées sur votre téléphone, et BrainBoiled n'en a aucune copie. Sur Android, une copie de votre partie peut aussi être gardée par Google sur votre compte Google Play Jeux (voir ci-dessous).",
  "Sauvegarde Google Play Jeux (Android)",
  "Si vous vous êtes connecté à Google Play Jeux, une copie de votre partie est gardée sur votre compte. Pour la supprimer : appli Google Play Jeux > votre profil > Paramètres > Supprimer le compte et les données Play Jeux, puis choisissez Origins. Vous pouvez aussi utiliser « Recommencer depuis le début » dans le Journal du jeu : la copie en ligne est remplacée par une partie vide au coup suivant."
 ],
 "de": [
  "{app} hat kein Konto: Bei uns gibt es nichts zu schließen. Deine Daten (dein Spielstand, deine Einstellungen und der Kauf der Zeit der Menschen) werden auf deinem Telefon gespeichert, und BrainBoiled hat keine Kopie davon. Unter Android kann Google außerdem eine Kopie deines Spielstands in deinem Google Play Spiele-Konto aufbewahren (siehe unten).",
  "Sicherung über Google Play Spiele (Android)",
  "Wenn du dich bei Google Play Spiele angemeldet hast, wird eine Kopie deines Spielstands in deinem Konto aufbewahrt. Zum Löschen: App Google Play Spiele > dein Profil > Einstellungen > Play Spiele-Konto und -Daten löschen, dann Origins wählen. Du kannst auch „Von vorne beginnen“ im Tagebuch des Spiels nutzen: Die Online-Kopie wird beim nächsten Zug durch einen leeren Spielstand ersetzt."
 ],
 "es": [
  "{app} no tiene cuenta: no hay nada que cerrar por nuestra parte. Tus datos (tu partida, tus ajustes y la compra de los tiempos humanos) se guardan en tu teléfono y BrainBoiled no tiene ninguna copia. En Android, Google también puede conservar una copia de tu partida en tu cuenta de Google Play Juegos (ver más abajo).",
  "Copia en Google Play Juegos (Android)",
  "Si iniciaste sesión en Google Play Juegos, se conserva una copia de tu partida en tu cuenta. Para borrarla: app Google Play Juegos > tu perfil > Ajustes > Eliminar cuenta y datos de Play Juegos, y elige Origins. También puedes usar «Empezar de nuevo» en el Diario del juego: la copia en línea se sustituye por una partida vacía en la siguiente jugada."
 ],
 "pt": [
  "O {app} não tem conta: não há nada a encerrar do nosso lado. Seus dados (sua partida, suas configurações e a compra dos tempos humanos) ficam salvos no seu celular, e a BrainBoiled não tem nenhuma cópia. No Android, o Google também pode guardar uma cópia da sua partida na sua conta do Google Play Games (veja abaixo).",
  "Backup no Google Play Games (Android)",
  "Se você se conectou ao Google Play Games, uma cópia da sua partida fica guardada na sua conta. Para excluí-la: app Google Play Games > seu perfil > Configurações > Excluir conta e dados do Play Games, e escolha Origins. Você também pode usar “Recomeçar do início” no Diário do jogo: a cópia on-line é substituída por uma partida vazia na jogada seguinte."
 ],
 "it": [
  "{app} non ha account: da parte nostra non c'è nulla da chiudere. I tuoi dati (la tua partita, le impostazioni e l'acquisto dei tempi umani) sono salvati sul tuo telefono e BrainBoiled non ne ha alcuna copia. Su Android, Google può anche conservare una copia della tua partita sul tuo account Google Play Giochi (vedi sotto).",
  "Salvataggio su Google Play Giochi (Android)",
  "Se hai effettuato l'accesso a Google Play Giochi, una copia della tua partita è conservata sul tuo account. Per eliminarla: app Google Play Giochi > il tuo profilo > Impostazioni > Elimina account e dati di Play Giochi, poi scegli Origins. Puoi anche usare «Ricomincia dall'inizio» nel Diario del gioco: la copia online viene sostituita da una partita vuota alla mossa successiva."
 ],
 "ja": [
  "{app}にはアカウントがないため、当社側で閉鎖するものはありません。お客様のデータ（プレイ状況、設定、「人類の時代」の購入）はスマートフォン内に保存され、BrainBoiledはその写しを一切持っていません。Androidでは、プレイ状況のコピーがGoogleによってGoogle Play ゲームのアカウントにも保管されることがあります（下記参照）。",
  "Google Play ゲームのバックアップ（Android）",
  "Google Play ゲームにログインした場合、プレイ状況のコピーがお客様のアカウントに保管されます。削除するには、Google Play ゲームアプリ > プロフィール > 設定 > Play ゲームのアカウントとデータを削除 から Origins を選んでください。ゲームの記録帳にある「最初からやり直す」を使うこともできます。次の操作のときに、オンラインのコピーが空のプレイ状況に置き換わります。"
 ],
 "pl": [
  "{app} nie ma konta: po naszej stronie nie ma nic do zamknięcia. Twoje dane (stan gry, ustawienia i zakup czasów ludzi) są zapisane w twoim telefonie, a BrainBoiled nie ma ich kopii. Na Androidzie Google może też przechowywać kopię twojej gry na koncie Gier Google Play (zob. niżej).",
  "Kopia w Grach Google Play (Android)",
  "Jeśli zalogowałeś się w Grach Google Play, kopia twojej gry jest przechowywana na twoim koncie. Aby ją usunąć: aplikacja Gry Google Play > twój profil > Ustawienia > Usuń konto i dane Gier Play, a następnie wybierz Origins. Możesz też użyć „Zacznij od początku” w Dzienniku gry: kopia online zostanie zastąpiona pustą grą przy następnym ruchu."
 ],
 "nl": [
  "{app} heeft geen account: aan onze kant valt er niets te sluiten. Je gegevens (je spel, je instellingen en de aankoop van de tijd van de mens) staan op je telefoon en BrainBoiled heeft er geen kopie van. Op Android kan Google ook een kopie van je spel bewaren in je Google Play Games-account (zie hieronder).",
  "Back-up via Google Play Games (Android)",
  "Als je bent ingelogd bij Google Play Games, wordt een kopie van je spel in je account bewaard. Verwijderen: app Google Play Games > je profiel > Instellingen > Play Games-account en -gegevens verwijderen, kies dan Origins. Je kunt ook „Opnieuw beginnen” in het Dagboek van het spel gebruiken: de online kopie wordt bij je volgende zet vervangen door een leeg spel."
 ]
}
for _l, (_i, _h, _t) in _or_pg.items():
    A['origins']['L'][_l].update(d_intro=_i, del_extra=[(_h, _t)])

# ------------------------------------------------------------------ MorseTree
_mt_note = {
 'en': "MorseTree is a learning and leisure app. It is not a communication or safety device: do not rely on it in an emergency, at sea or for any situation where a decoding error could have consequences. Listening mode may misread a signal, especially with noise.",
 'fr': "MorseTree est une appli d'apprentissage et de loisir. Ce n'est pas un moyen de communication ni de sécurité : ne comptez pas sur elle en cas d'urgence, en mer ou dans toute situation où une erreur de décodage pourrait avoir des conséquences. Le mode écoute peut mal lire un signal, surtout avec du bruit.",
 'de': "MorseTree ist eine App zum Lernen und zur Freizeit. Sie ist kein Kommunikations- oder Sicherheitsmittel: Verlass dich nicht im Notfall, auf See oder in Situationen darauf, in denen ein Dekodierfehler Folgen haben könnte. Der Hörmodus kann ein Signal falsch lesen, vor allem bei Störgeräuschen.",
 'es': "MorseTree es una app de aprendizaje y ocio. No es un medio de comunicación ni de seguridad: no confíes en ella en una emergencia, en el mar ni en ninguna situación en la que un error de decodificación pueda tener consecuencias. El modo escucha puede leer mal una señal, sobre todo con ruido.",
 'pt': "O MorseTree é um app de aprendizado e lazer. Não é um meio de comunicação nem de segurança: não conte com ele em emergências, no mar ou em qualquer situação em que um erro de decodificação possa ter consequências. O modo de escuta pode ler mal um sinal, sobretudo com ruído.",
 'it': "MorseTree è un'app di apprendimento e svago. Non è un mezzo di comunicazione né di sicurezza: non affidarti ad essa in caso di emergenza, in mare o in qualsiasi situazione in cui un errore di decodifica possa avere conseguenze. La modalità ascolto può leggere male un segnale, soprattutto con rumore.",
 'ja': "MorseTreeは学習と趣味のためのアプリです。通信手段や安全装置ではありません。緊急時や海上など、解読の誤りが影響を及ぼしうる場面では使用しないでください。リスニングモードは、特に雑音があると信号を誤って読み取ることがあります。",
 'nl': "MorseTree is een app om te leren en voor ontspanning. Het is geen communicatie- of veiligheidsmiddel: vertrouw er niet op in een noodgeval, op zee of in situaties waarin een decodeerfout gevolgen kan hebben. De luistermodus kan een signaal verkeerd lezen, vooral bij ruis.",
 'ru': "MorseTree — приложение для обучения и досуга. Это не средство связи и не средство безопасности: не полагайтесь на него в чрезвычайной ситуации, в море или там, где ошибка декодирования может иметь последствия. Режим прослушивания может неверно распознать сигнал, особенно при шуме.",
 'el': "Το MorseTree είναι εφαρμογή εκμάθησης και ψυχαγωγίας. Δεν είναι μέσο επικοινωνίας ούτε ασφάλειας: μη βασίζεστε σε αυτό σε έκτακτη ανάγκη, στη θάλασσα ή σε οποιαδήποτε περίσταση όπου ένα λάθος αποκωδικοποίησης θα μπορούσε να έχει συνέπειες. Η λειτουργία ακρόασης μπορεί να διαβάσει λάθος ένα σήμα, ιδίως με θόρυβο.",
 'bg': "MorseTree е приложение за учене и развлечение. То не е средство за комуникация или безопасност: не разчитайте на него при спешност, в морето или в ситуации, в които грешка при декодиране може да има последици. Режимът за слушане може да разчете сигнал погрешно, особено при шум.",
 'ca': "MorseTree és una app d'aprenentatge i lleure. No és un mitjà de comunicació ni de seguretat: no hi confiïs en una emergència, al mar ni en cap situació en què un error de descodificació pugui tenir conseqüències. El mode d'escolta pot llegir malament un senyal, sobretot amb soroll.",
 'da': "MorseTree er en app til læring og fritid. Den er hverken et kommunikations- eller sikkerhedsmiddel: stol ikke på den i en nødsituation, til søs eller i situationer, hvor en afkodningsfejl kan få følger. Lyttetilstanden kan læse et signal forkert, især med støj.",
 'fi': "MorseTree on oppimis- ja ajanvietesovellus. Se ei ole viestintä- eikä turvallisuusväline: älä luota siihen hätätilanteessa, merellä tai tilanteissa, joissa purkuvirheellä voi olla seurauksia. Kuuntelutila voi tulkita signaalin väärin, etenkin melussa.",
 'id': "MorseTree adalah aplikasi untuk belajar dan hiburan. Aplikasi ini bukan alat komunikasi atau keselamatan: jangan mengandalkannya dalam keadaan darurat, di laut, atau dalam situasi apa pun di mana kesalahan penguraian dapat berakibat. Mode mendengarkan dapat salah membaca sinyal, terutama saat bising.",
 'nb': "MorseTree er en app for læring og fritid. Den er verken et kommunikasjons- eller sikkerhetsmiddel: ikke stol på den i en nødssituasjon, på sjøen eller i situasjoner der en dekodingsfeil kan få følger. Lyttemodusen kan lese et signal feil, særlig med støy.",
 'sv': "MorseTree är en app för lärande och fritid. Den är inget kommunikations- eller säkerhetsmedel: lita inte på den i en nödsituation, till sjöss eller i situationer där ett avkodningsfel kan få följder. Lyssningsläget kan läsa en signal fel, särskilt vid brus.",
}
_mt = {
 'en': ("MorseTree translates text into Morse code and back, plays it as sound and light, listens to Morse through the microphone and teaches it with lessons.", "The full version", "your settings, your progress through the lessons and whether the full version was purchased"),
 'fr': ("MorseTree traduit un texte en morse et inversement, le joue en son et en lumière, écoute le morse au micro et l'enseigne avec des leçons.", "La version complète", "vos réglages, votre progression dans les leçons et l'achat de la version complète"),
 'de': ("MorseTree übersetzt Text in Morsecode und zurück, spielt ihn als Ton und Licht ab, hört Morsecode über das Mikrofon und bringt ihn dir mit Lektionen bei.", "Die Vollversion", "deine Einstellungen, dein Lernfortschritt und der Kauf der Vollversion"),
 'es': ("MorseTree traduce texto a código morse y al revés, lo reproduce con sonido y luz, escucha morse por el micrófono y lo enseña con lecciones.", "La versión completa", "tus ajustes, tu progreso en las lecciones y la compra de la versión completa"),
 'pt': ("O MorseTree traduz texto para código Morse e vice-versa, toca-o em som e luz, escuta Morse pelo microfone e ensina com lições.", "A versão completa", "suas configurações, seu progresso nas lições e a compra da versão completa"),
 'it': ("MorseTree traduce un testo in codice Morse e viceversa, lo riproduce con suono e luce, ascolta il Morse dal microfono e lo insegna con lezioni.", "La versione completa", "le tue impostazioni, i progressi nelle lezioni e l'acquisto della versione completa"),
 'ja': ("MorseTreeは、文章をモールス信号に変換・逆変換し、音と光で再生し、マイクでモールス信号を聞き取り、レッスンで教えるアプリです。", "完全版", "設定、レッスンの進捗、完全版の購入"),
 'nl': ("MorseTree zet tekst om in morsecode en terug, speelt die af als geluid en licht, luistert via de microfoon naar morse en leert het je met lessen.", "De volledige versie", "je instellingen, je voortgang in de lessen en de aankoop van de volledige versie"),
 'ru': ("MorseTree переводит текст в азбуку Морзе и обратно, воспроизводит её звуком и светом, распознаёт морзянку через микрофон и обучает ей с помощью уроков.", "Полная версия", "ваши настройки, прогресс в уроках и покупка полной версии"),
 'el': ("Το MorseTree μετατρέπει κείμενο σε κώδικα Μορς και αντίστροφα, τον αναπαράγει με ήχο και φως, ακούει Μορς από το μικρόφωνο και τον διδάσκει με μαθήματα.", "Η πλήρης έκδοση", "οι ρυθμίσεις σας, η πρόοδός σας στα μαθήματα και η αγορά της πλήρους έκδοσης"),
 'bg': ("MorseTree превежда текст в морзова азбука и обратно, възпроизвежда я със звук и светлина, слуша морзов код през микрофона и я преподава с уроци.", "Пълната версия", "настройките ви, напредъкът ви в уроците и покупката на пълната версия"),
 'ca': ("MorseTree tradueix un text a codi Morse i a l'inrevés, el reprodueix amb so i llum, escolta Morse pel micròfon i l'ensenya amb lliçons.", "La versió completa", "els teus ajustos, el teu progrés a les lliçons i la compra de la versió completa"),
 'da': ("MorseTree oversætter tekst til morse og tilbage, afspiller den som lyd og lys, lytter efter morse via mikrofonen og lærer dig det med lektioner.", "Den fulde version", "dine indstillinger, dine fremskridt i lektionerne og købet af den fulde version"),
 'fi': ("MorseTree kääntää tekstiä morseksi ja takaisin, toistaa sen äänenä ja valona, kuuntelee morsea mikrofonilla ja opettaa sitä oppitunneilla.", "Täysi versio", "asetuksesi, edistymisesi oppitunneilla ja täyden version osto"),
 'id': ("MorseTree menerjemahkan teks ke kode Morse dan sebaliknya, memutarnya sebagai suara dan cahaya, mendengarkan Morse melalui mikrofon, dan mengajarkannya dengan pelajaran.", "Versi lengkap", "setelan Anda, kemajuan Anda dalam pelajaran, dan pembelian versi lengkap"),
 'nb': ("MorseTree oversetter tekst til morse og tilbake, spiller den av som lyd og lys, lytter etter morse gjennom mikrofonen og lærer deg det med leksjoner.", "Fullversjonen", "innstillingene dine, framgangen din i leksjonene og kjøpet av fullversjonen"),
 'sv': ("MorseTree översätter text till morse och tillbaka, spelar upp den som ljud och ljus, lyssnar efter morse via mikrofonen och lär dig det med lektioner.", "Den fullständiga versionen", "dina inställningar, dina framsteg i lektionerna och köpet av den fullständiga versionen"),
}
A['morsetree'] = {'email': 'morsetree@brainboiled.com', 'iap': True,
                  'L': {l: dict(desc=d, what=w, note=[_mt_note[l]], data=da) for l, (d, w, da) in _mt.items()}}

# ------------------------------------------------------------------ RingWise
A['ringwise'] = {'email': 'ringwise@brainboiled.com', 'iap': True, 'L': {
 'en': dict(desc="RingWise scores sport shooting targets from a photo, analyses your groups and suggests probable causes and sight corrections, and keeps a log of your sessions and equipment.",
            what="The full version (sight advice, statistics, gun and ammunition tracking, aiming simulator, PDF, batch photos, full backup and automatic backup to Google Drive or iCloud)",
            note=["Scoring, photos, detection and history stay free, without limits. The full version can be tried free for 7 days, once per Google account; the trial turns on the automatic backup (Google Drive on Android, iCloud on iPhone). When it ends, your data stays viewable and the full-version features lock again until you buy.",
                  "Scores read from a photo are estimates: in competition, only the official scoring counts. The advice given (probable causes, sight clicks) is a set of hypotheses to check with your coach.",
                  "RingWise does not replace the safety rules of your range and your federation, which always apply."],
            data="sessions, equipment, target photos, settings",
            keep="To keep your sessions, make a backup from the app first (Equipment tab, My data).",
            del_extra=[("Google Drive backup", "If you turned on the Google Drive backup, a copy of your data and photos sits in a private RingWise folder of your Drive, with the start date of the free trial. To delete it: in Google Drive on a computer, Settings > Manage apps > RingWise > Options > Delete hidden app data. You can also turn the backup off in the app."),
                       ("iCloud backup (iPhone)", "If you turned on the iCloud backup, a copy of your data and photos sits in the RingWise iCloud folder of your iCloud account. To delete it: in the iPhone Settings, your name > iCloud > Manage Storage > RingWise. You can also turn the backup off in the app.")]),
 'fr': dict(desc="RingWise compte les points des cartons de tir sportif à partir d'une photo, analyse vos groupements, propose des causes probables et des corrections de dioptre, et tient le carnet de vos séances et de votre matériel.",
            what="La version complète (conseil de réglage, statistiques, suivi par arme et munition, simulateur de visée, PDF, photos en lot, sauvegarde complète et automatique sur Google Drive ou iCloud)",
            note=["Le comptage, la photo, la détection et l'historique restent gratuits, sans limite. La version complète peut être essayée gratuitement 7 jours, une fois par compte Google ; l'essai active la sauvegarde automatique (Google Drive sur Android, iCloud sur iPhone). À la fin de l'essai, vos données restent consultables et les fonctions de la version complète se referment jusqu'à l'achat.",
                  "Les points lus sur une photo sont des estimations : en compétition, seul le comptage officiel fait foi. Les conseils (causes probables, clics de dioptre) sont des hypothèses à vérifier avec votre entraîneur.",
                  "RingWise ne remplace pas les règles de sécurité de votre stand et de votre fédération, qui s'appliquent toujours."],
            data="séances, matériel, photos de cartons, réglages",
            keep="Pour garder vos séances, faites d'abord une sauvegarde depuis l'appli (onglet Matériel, Mes données).",
            del_extra=[("Sauvegarde Google Drive", "Si vous avez activé la sauvegarde sur Google Drive, une copie de vos données et de vos photos se trouve dans un dossier privé de RingWise sur votre Drive, avec la date de début de l'essai gratuit. Pour l'effacer : dans Google Drive sur ordinateur, Paramètres > Gérer les applications > RingWise > Options > Supprimer les données d'application masquées. Vous pouvez aussi désactiver la sauvegarde dans l'appli."),
                       ("Sauvegarde iCloud (iPhone)", "Si vous avez activé la sauvegarde iCloud, une copie de vos données et de vos photos se trouve dans le dossier iCloud de RingWise, sur votre compte iCloud. Pour l'effacer : dans les Réglages de l'iPhone, votre nom > iCloud > Gérer le stockage > RingWise. Vous pouvez aussi désactiver la sauvegarde dans l'appli.")]),
 'de': dict(desc="RingWise wertet Schießscheiben im Sportschießen anhand eines Fotos aus, analysiert deine Trefferbilder, schlägt wahrscheinliche Ursachen und Visierkorrekturen vor und führt ein Buch über deine Trainings und deine Ausrüstung.",
            what="Die Vollversion (Visierberatung, Statistiken, Auswertung nach Waffe und Munition, Zielsimulator, PDF, Fotos im Stapel, vollständige und automatische Sicherung in Google Drive oder iCloud)",
            note=["Auswertung, Foto, Erkennung und Verlauf bleiben kostenlos und unbegrenzt. Die Vollversion kann 7 Tage kostenlos getestet werden, einmal pro Google-Konto; die Testphase aktiviert die automatische Sicherung (Google Drive unter Android, iCloud auf dem iPhone). Danach bleiben deine Daten einsehbar, und die Funktionen der Vollversion sind bis zum Kauf wieder gesperrt.",
                  "Auf einem Foto gelesene Ringe sind Schätzungen: Im Wettkampf zählt nur die offizielle Auswertung. Die Hinweise (wahrscheinliche Ursachen, Visierklicks) sind Hypothesen, die du mit deinem Trainer prüfen solltest.",
                  "RingWise ersetzt nicht die Sicherheitsregeln deines Schießstands und deines Verbands; sie gelten immer."],
            data="Trainings, Ausrüstung, Fotos der Scheiben, Einstellungen",
            keep="Wenn du deine Trainings behalten willst, erstelle vorher in der App eine Sicherung (Reiter Ausrüstung, Meine Daten).",
            del_extra=[("Sicherung in Google Drive", "Wenn du die Sicherung in Google Drive aktiviert hast, liegt eine Kopie deiner Daten und Fotos in einem privaten RingWise-Ordner in deinem Drive, zusammen mit dem Startdatum der kostenlosen Testphase. Zum Löschen: in Google Drive am Computer Einstellungen > Apps verwalten > RingWise > Optionen > Ausgeblendete App-Daten löschen. Du kannst die Sicherung auch in der App ausschalten."),
                       ("Sicherung in iCloud (iPhone)", "Wenn du die iCloud-Sicherung aktiviert hast, liegt eine Kopie deiner Daten und Fotos im RingWise-Ordner deines iCloud-Kontos. Zum Löschen: in den Einstellungen des iPhones dein Name > iCloud > Speicher verwalten > RingWise. Du kannst die Sicherung auch in der App ausschalten.")]),
}}

# ------------------------------------------------------------------ DrawWise
A['drawwise'] = {'email': 'drawwise@brainboiled.com', 'iap': True, 'L': {
 'en': dict(desc="DrawWise presents statistics on French Loto and EuroMillions draws and generates tickets according to rules you choose.",
            what="DrawWise Pro (every strategy, analysis and more tickets at once)",
            ip="DrawWise is not affiliated with Française des Jeux. Loto® and EuroMillions® are trademarks of their respective owners.",
            note=["Statistics describe past draws. Every draw is random: no statistic or generated ticket increases your chances of winning, and DrawWise promises no gain.",
                  "Gambling is forbidden to minors. Play responsibly; in France, Joueurs Info Service can help on 09 74 75 13 13.",
                  "Results are downloaded from public archives and may contain delays or errors: always check your tickets against the official results."],
            data="saved tickets, lucky and excluded numbers, settings, downloaded draws"),
 'fr': dict(desc="DrawWise présente les statistiques des tirages du Loto et de l'EuroMillions et génère des grilles selon les règles que vous choisissez.",
            what="DrawWise Pro (toutes les stratégies, toutes les analyses et plus de grilles à la fois)",
            ip="DrawWise n'est pas affilié à la Française des Jeux. Loto® et EuroMillions® sont des marques de leurs propriétaires respectifs.",
            note=["Les statistiques décrivent les tirages passés. Chaque tirage est aléatoire : aucune statistique ni aucune grille générée n'augmente vos chances de gagner, et DrawWise ne promet aucun gain.",
                  "Les jeux d'argent sont interdits aux mineurs. Jouez avec modération ; Joueurs Info Service peut vous aider au 09 74 75 13 13 (appel non surtaxé).",
                  "Les résultats sont téléchargés depuis des archives publiques et peuvent comporter des retards ou des erreurs : vérifiez toujours vos grilles avec les résultats officiels."],
            data="grilles enregistrées, numéros fétiches et exclus, réglages, tirages téléchargés"),
 'de': dict(desc="DrawWise zeigt Statistiken zu den Ziehungen von Loto (Frankreich) und EuroMillions und erstellt Tipps nach Regeln, die du wählst.",
            what="DrawWise Pro (alle Strategien, alle Auswertungen und mehr Tipps auf einmal)",
            ip="DrawWise ist nicht mit der Française des Jeux verbunden. Loto® und EuroMillions® sind Marken ihrer jeweiligen Inhaber.",
            note=["Statistiken beschreiben vergangene Ziehungen. Jede Ziehung ist zufällig: Keine Statistik und kein erzeugter Tipp erhöht deine Gewinnchancen, und DrawWise verspricht keinen Gewinn.",
                  "Glücksspiel ist für Minderjährige verboten. Spiele verantwortungsvoll; in Deutschland hilft das Beratungstelefon zur Glücksspielsucht unter 0800 1 37 27 00 (kostenlos und anonym).",
                  "Die Ergebnisse werden aus öffentlichen Archiven geladen und können Verzögerungen oder Fehler enthalten: Prüfe deine Tipps immer anhand der offiziellen Ergebnisse."],
            data="gespeicherte Tipps, Glückszahlen und ausgeschlossene Zahlen, Einstellungen, heruntergeladene Ziehungen"),
 'es': dict(desc="DrawWise presenta estadísticas de los sorteos del Loto francés y del EuroMillones y genera boletos según las reglas que elijas.",
            what="DrawWise Pro (todas las estrategias, todos los análisis y más boletos a la vez)",
            ip="DrawWise no está afiliada a la Française des Jeux. Loto® y EuroMillions® son marcas de sus respectivos propietarios.",
            note=["Las estadísticas describen sorteos pasados. Cada sorteo es aleatorio: ninguna estadística ni ningún boleto generado aumenta tus probabilidades de ganar, y DrawWise no promete ninguna ganancia.",
                  "Los juegos de azar están prohibidos a los menores. Juega con responsabilidad; en España encontrarás ayuda en jugarbien.es.",
                  "Los resultados se descargan de archivos públicos y pueden tener retrasos o errores: comprueba siempre tus boletos con los resultados oficiales."],
            data="boletos guardados, números de la suerte y excluidos, ajustes, sorteos descargados"),
 'pt': dict(desc="O DrawWise apresenta estatísticas dos sorteios do Loto francês e do EuroMillions e gera apostas segundo as regras que escolheres.",
            what="DrawWise Pro (todas as estratégias, todas as análises e mais apostas de uma vez)",
            ip="O DrawWise não está associado à Française des Jeux. Loto® e EuroMillions® são marcas dos respetivos proprietários.",
            note=["As estatísticas descrevem sorteios passados. Cada sorteio é aleatório: nenhuma estatística nem nenhuma aposta gerada aumenta as tuas probabilidades de ganhar, e o DrawWise não promete nenhum ganho.",
                  "O jogo a dinheiro é proibido a menores. Joga com responsabilidade e, se precisares, procura o serviço nacional de apoio aos jogadores.",
                  "Os resultados são descarregados de arquivos públicos e podem ter atrasos ou erros: confirma sempre as tuas apostas com os resultados oficiais."],
            data="apostas guardadas, números da sorte e excluídos, definições, sorteios descarregados"),
 'it': dict(desc="DrawWise presenta le statistiche delle estrazioni del Loto francese e dell'EuroMillions e genera schedine secondo le regole che scegli.",
            what="DrawWise Pro (tutte le strategie, tutte le analisi e più schedine alla volta)",
            ip="DrawWise non è affiliata alla Française des Jeux. Loto® ed EuroMillions® sono marchi dei rispettivi proprietari.",
            note=["Le statistiche descrivono le estrazioni passate. Ogni estrazione è casuale: nessuna statistica né schedina generata aumenta le tue probabilità di vincita, e DrawWise non promette alcuna vincita.",
                  "Il gioco d'azzardo è vietato ai minori. Gioca responsabilmente e, se serve, rivolgiti al servizio nazionale di aiuto ai giocatori.",
                  "I risultati sono scaricati da archivi pubblici e possono contenere ritardi o errori: controlla sempre le tue schedine con i risultati ufficiali."],
            data="schedine salvate, numeri fortunati ed esclusi, impostazioni, estrazioni scaricate"),
 'nl': dict(desc="DrawWise toont statistieken van de trekkingen van de Franse Loto en EuroMillions en maakt combinaties volgens de regels die je kiest.",
            what="DrawWise Pro (alle strategieën, alle analyses en meer combinaties tegelijk)",
            ip="DrawWise is niet verbonden aan de Française des Jeux. Loto® en EuroMillions® zijn merken van hun respectieve eigenaars.",
            note=["Statistieken beschrijven eerdere trekkingen. Elke trekking is willekeurig: geen enkele statistiek of gemaakte combinatie vergroot je winkansen, en DrawWise belooft geen winst.",
                  "Kansspelen zijn verboden voor minderjarigen. Speel verantwoord; in Nederland vind je hulp via loketkansspel.nl.",
                  "De uitslagen worden uit openbare archieven gedownload en kunnen vertraging of fouten bevatten: controleer je combinaties altijd met de officiële uitslagen."],
            data="opgeslagen combinaties, geluksnummers en uitgesloten nummers, instellingen, gedownloade trekkingen"),
 'ca': dict(desc="DrawWise presenta estadístiques dels sorteigs del Loto francès i de l'EuroMillions i genera butlletins segons les regles que triïs.",
            what="DrawWise Pro (totes les estratègies, totes les anàlisis i més butlletins alhora)",
            ip="DrawWise no està afiliada a la Française des Jeux. Loto® i EuroMillions® són marques dels seus respectius propietaris.",
            note=["Les estadístiques descriuen sorteigs passats. Cada sorteig és aleatori: cap estadística ni cap butlletí generat augmenta les teves probabilitats de guanyar, i DrawWise no promet cap guany.",
                  "Els jocs d'atzar estan prohibits als menors. Juga amb responsabilitat; a Espanya trobaràs ajuda a jugarbien.es.",
                  "Els resultats es descarreguen d'arxius públics i poden tenir retards o errors: comprova sempre els teus butlletins amb els resultats oficials."],
            data="butlletins desats, números de la sort i exclosos, configuració, sorteigs descarregats"),
}}

# ------------------------------------------------------------------ PingWise
A['pingwise'] = {'email': 'pingwise@brainboiled.com', 'iap': True, 'day': '28', 'L': {
 'en': dict(desc="PingWise helps FFTT-licensed table tennis players follow their points and statistics, prepare their matches and organise their schedule, training and equipment.",
            what="PingWise Pro (point-by-point tracking of your matches, technical advice, training programmes, goals, game plan against each opponent, equipment history, parent and coach profiles, Google Drive backup)",
            ip="PingWise is an unofficial app: it is not published or endorsed by the Fédération Française de Tennis de Table (FFTT).",
            note=["Your FFTT points, results, teams and statistics stay free for everyone. PingWise Pro can be tried free for 7 days, once: the trial asks for access to your Google Drive to remember its start date (and back up your data). When it ends, your data is kept and stays viewable; you can edit it again after buying.",
                  "Points, results and rankings come from FFTT data. They may be delayed or contain errors; only the official FFTT data are authoritative."],
            data="settings, licence and club numbers, followed players and clubs, match notes, training log, equipment, reminders",
            d_intro="{app} has no account: there is nothing to close on our side. Your data ({data}) is stored on your phone, and BrainBoiled has no copy of it. If you use the Google Drive backup of PingWise Pro, a copy is also in your Drive (see below).",
            del_extra=[("Google Drive backup", "If you started the Google Drive backup or the free trial, a copy of your personal data (notes, log, followed matches, goals, equipment, profiles) and the start date of the trial sit in a hidden PingWise folder of your Drive. To delete it: in Google Drive on a computer, Settings > Manage apps > PingWise > Options > Delete hidden app data. You can also remove the access from the app or from your Google account."),
                       ("Free trial and Block Store", "So that the trial is used only once, its start date is also kept in Block Store, a Google Play services space that keeps a small piece of app data after a reinstall. Only this date is stored there, and nothing is sent to BrainBoiled.")]),
 'fr': dict(desc="PingWise aide les pongistes licenciés FFTT à suivre leurs points et leurs statistiques, à préparer leurs matchs et à organiser leur planning, leur entraînement et leur matériel.",
            what="PingWise Pro (suivi de vos matchs point par point, conseil technique, programmes d'entraînement, objectifs, plan de jeu contre chaque adversaire, historique du matériel, profils parents et coachs, sauvegarde Google Drive)",
            ip="PingWise est une application non officielle : elle n'est ni éditée ni approuvée par la Fédération Française de Tennis de Table (FFTT).",
            note=["Vos points, résultats, équipes et statistiques FFTT restent gratuits pour tous. PingWise Pro peut être essayé gratuitement 7 jours, une seule fois : l'essai demande l'accès à votre Google Drive pour mémoriser sa date de début (et sauvegarder vos données). À la fin de l'essai, vos données sont gardées et restent consultables ; elles redeviennent modifiables après l'achat.",
                  "Les points, résultats et classements proviennent des données de la FFTT. Ils peuvent comporter des retards ou des erreurs ; seules les données officielles de la FFTT font foi."],
            data="réglages, numéros de licence et de club, joueurs et clubs suivis, notes de match, carnet d'entraînement, matériel, rappels",
            d_intro="{app} n'a pas de compte : il n'y a rien à fermer de notre côté. Vos données ({data}) sont enregistrées sur votre téléphone, et BrainBoiled n'en a aucune copie. Si vous utilisez la sauvegarde Google Drive de PingWise Pro, une copie se trouve aussi dans votre Drive (voir ci-dessous).",
            del_extra=[("Sauvegarde Google Drive", "Si vous avez lancé la sauvegarde sur Google Drive ou l'essai gratuit, une copie de vos données personnelles (notes, carnet, matchs suivis, objectifs, matériel, profils) et la date de début de l'essai se trouvent dans un dossier caché de PingWise sur votre Drive. Pour l'effacer : dans Google Drive sur ordinateur, Paramètres > Gérer les applications > PingWise > Options > Supprimer les données d'application masquées. Vous pouvez aussi retirer l'accès depuis l'appli ou depuis votre compte Google."),
                       ("Essai gratuit et Block Store", "Pour que l'essai ne serve qu'une fois, sa date de début est aussi gardée dans Block Store, un espace des services Google Play qui conserve une petite donnée d'application après une réinstallation. Seule cette date y est enregistrée, et rien n'est transmis à BrainBoiled.")]),
}}
