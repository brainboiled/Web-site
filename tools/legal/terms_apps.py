"""Textes propres à chaque appli pour les conditions d'utilisation et la suppression des données.

Par appli : email, langues, et par langue :
  desc  : paragraphe « L'appli »
  what  : ce que débloque l'achat (None si l'appli n'a pas d'achat)
  ip    : phrase ajoutée à « Propriété intellectuelle » (facultatif)
  note  : paragraphes « À savoir »
  data  : ce que l'appli garde sur le téléphone (entre parenthèses dans la page de suppression)
  keep  : conseil avant suppression (facultatif)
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
A['origins'] = {'email': 'origins@brainboiled.com', 'iap': True, 'L': {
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
A['ringwise'] = {'email': 'ringwise@brainboiled.com', 'iap': False, 'L': {
 'en': dict(desc="RingWise scores sport shooting targets from a photo, analyses your groups and suggests probable causes and sight corrections, and keeps a log of your sessions and equipment.",
            note=["Scores read from a photo are estimates: in competition, only the official scoring counts. The advice given (probable causes, sight clicks) is a set of hypotheses to check with your coach.",
                  "RingWise does not replace the safety rules of your range and your federation, which always apply."],
            data="sessions, equipment, target photos, settings",
            keep="To keep your sessions, export a backup file from the app first."),
 'fr': dict(desc="RingWise compte les points des cartons de tir sportif à partir d'une photo, analyse vos groupements, propose des causes probables et des corrections de dioptre, et tient le carnet de vos séances et de votre matériel.",
            note=["Les points lus sur une photo sont des estimations : en compétition, seul le comptage officiel fait foi. Les conseils (causes probables, clics de dioptre) sont des hypothèses à vérifier avec votre entraîneur.",
                  "RingWise ne remplace pas les règles de sécurité de votre stand et de votre fédération, qui s'appliquent toujours."],
            data="séances, matériel, photos de cartons, réglages",
            keep="Pour garder vos séances, exportez d'abord un fichier de sauvegarde depuis l'appli."),
 'de': dict(desc="RingWise wertet Schießscheiben im Sportschießen anhand eines Fotos aus, analysiert deine Trefferbilder, schlägt wahrscheinliche Ursachen und Visierkorrekturen vor und führt ein Buch über deine Trainings und deine Ausrüstung.",
            note=["Auf einem Foto gelesene Ringe sind Schätzungen: Im Wettkampf zählt nur die offizielle Auswertung. Die Hinweise (wahrscheinliche Ursachen, Visierklicks) sind Hypothesen, die du mit deinem Trainer prüfen solltest.",
                  "RingWise ersetzt nicht die Sicherheitsregeln deines Schießstands und deines Verbands; sie gelten immer."],
            data="Trainings, Ausrüstung, Fotos der Scheiben, Einstellungen",
            keep="Wenn du deine Trainings behalten willst, exportiere vorher in der App eine Sicherungsdatei."),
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
}}

# ------------------------------------------------------------------ PingWise
A['pingwise'] = {'email': 'pingwise@brainboiled.com', 'iap': False, 'L': {
 'en': dict(desc="PingWise helps FFTT-licensed table tennis players follow their points and statistics, prepare their matches and organise their schedule, training and equipment.",
            ip="PingWise is an unofficial app: it is not published or endorsed by the Fédération Française de Tennis de Table (FFTT).",
            note=["Points, results and rankings come from FFTT data. They may be delayed or contain errors; only the official FFTT data are authoritative."],
            data="settings, followed players and clubs, schedule, training log, equipment"),
 'fr': dict(desc="PingWise aide les pongistes licenciés FFTT à suivre leurs points et leurs statistiques, à préparer leurs matchs et à organiser leur planning, leur entraînement et leur matériel.",
            ip="PingWise est une application non officielle : elle n'est ni éditée ni approuvée par la Fédération Française de Tennis de Table (FFTT).",
            note=["Les points, résultats et classements proviennent des données de la FFTT. Ils peuvent comporter des retards ou des erreurs ; seules les données officielles de la FFTT font foi."],
            data="réglages, joueurs et clubs suivis, planning, carnet d'entraînement, matériel"),
}}
