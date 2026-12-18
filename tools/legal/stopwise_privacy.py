"""Politique de confidentialité de StopWise, dans les 9 langues du site.

D'après le code (dépôt brainboiled/StopWise) : la position part vers le serveur StopWise
(stopwise.brainboiled.com) dans la requête « bornes autour de moi » et n'est pas conservée (journal du serveur
sans chaîne de requête, bin/server.dart) ; l'alerte « M'alerter » garde le jeton Firebase Cloud Messaging,
la station et les filtres 2 heures au plus (serveur/lib/src/alerts.dart, api.dart) ; Android Auto lit le niveau
d'énergie du véhicule sur l'appareil (car/Ecrans.kt) ; fond de carte OpenFreeMap ; recherche d'adresse dans la
voiture par le service de géocodage de l'IGN (data.geopf.fr).

Usage : python3 tools/legal/stopwise_privacy.py
"""
import html, os

HERE = os.path.dirname(os.path.abspath(__file__))
MAIL = 'stopwise@brainboiled.com'

# Chaque langue : titre, date, puis (titre de section ou None, [paragraphes]) ; « • » en tête = liste.
P = {}

P['fr'] = ("Politique de confidentialité de StopWise", "Dernière mise à jour : 18 décembre 2026", [
 (None, ["StopWise est une appli pour Android, Android Auto et iOS qui montre en direct les bornes de recharge libres pour véhicules électriques, éditée par BrainBoiled (brainboiled.com). Cette page explique ce que l'appli fait de vos données. En résumé : votre position sert à trouver les bornes proches et n'est pas conservée ; il n'y a ni compte, ni publicité, ni pistage."]),
 ("Votre position", ["Pour afficher les bornes autour de vous, l'appli demande l'accès à votre position, seulement quand elle est ouverte. Les coordonnées sont envoyées, chiffrées (HTTPS), au serveur StopWise (stopwise.brainboiled.com), qui renvoie les bornes proches. Le serveur ne les enregistre pas : son journal ne garde que la page demandée, sans la position. Quand vous déplacez la carte, ce sont les coordonnées de la zone affichée qui sont envoyées, de la même façon."]),
 ("Alertes « borne libérée » (Android)", ["Si vous touchez « M'alerter » sur une station, l'appli demande l'autorisation d'afficher des notifications et envoie au serveur un jeton de notification Firebase Cloud Messaging (un identifiant technique de l'appli sur votre téléphone, sans lien avec votre identité), la station choisie et vos filtres (puissance, prise). Le serveur garde ces informations 2 heures au plus, le temps de vous prévenir quand un point se libère, puis les efface. La notification est acheminée par Firebase Cloud Messaging, un service de Google."]),
 ("Android Auto", ["Dans la voiture, l'appli lit le niveau de batterie et l'autonomie que la voiture communique, pour trier les bornes selon ce qu'il vous reste. Ces valeurs restent sur le téléphone. La recherche d'une ville ou d'une adresse envoie le texte tapé au service de géocodage de l'IGN (Géoplateforme, data.geopf.fr)."]),
 ("Ce qui reste sur votre téléphone", ["Vos réglages (apparence, langue, filtres, centres d'intérêt) sont enregistrés sur votre téléphone. Ils sont effacés quand vous désinstallez l'appli ou effacez ses données."]),
 ("Services utilisés", ["• Serveur StopWise : hébergé par BrainBoiled en France, derrière le réseau Cloudflare, qui voit passer les connexions (adresse IP) comme tout hébergeur.",
                        "• Fond de carte OpenFreeMap : l'appli télécharge les images de la carte de la zone affichée.",
                        "• Firebase Cloud Messaging (Google) : pour les alertes, seulement si vous les activez.",
                        "• Géoplateforme de l'IGN : pour la recherche d'adresse dans la voiture et les photos aériennes de la vue satellite."]),
 ("Ce que l'appli ne fait pas", ["• Pas de compte à créer.", "• Pas de publicité.", "• Pas de mesure d'audience ni de pistage.", "• Pas de position en arrière-plan.", "• Aucune vente ni partage de données."]),
 ("Enfants", ["L'appli s'adresse aux conducteurs et ne collecte sciemment aucune donnée d'enfants."]),
 ("Vos droits", ["Comme le serveur ne garde ni votre position ni, au-delà de 2 heures, votre jeton d'alerte, nous ne détenons rien qui permette de vous identifier. Pour toute question, y compris au titre du RGPD, écrivez-nous."]),
 ("Modifications", ["Si cette politique change, la nouvelle version sera publiée sur cette page avec sa date."]),
 ("Contact", ["BrainBoiled — {mail}"]),
])

P['en'] = ("StopWise Privacy Policy", "Last updated: December 18, 2026", [
 (None, ["StopWise is an app for Android, Android Auto and iOS that shows free electric vehicle charging points live, published by BrainBoiled (brainboiled.com). This page explains what the app does with your data. In short: your location is used to find nearby chargers and is not stored; there is no account, no advertising and no tracking."]),
 ("Your location", ["To show the chargers around you, the app asks for access to your location, only while it is open. The coordinates are sent, encrypted (HTTPS), to the StopWise server (stopwise.brainboiled.com), which returns the nearby chargers. The server does not record them: its log keeps only the page requested, without the location. When you move the map, the coordinates of the area shown are sent in the same way."]),
 ("\"Charger free\" alerts (Android)", ["If you tap \"Alert me\" on a station, the app asks for permission to show notifications and sends the server a Firebase Cloud Messaging notification token (a technical identifier of the app on your phone, not linked to your identity), the chosen station and your filters (power, plug). The server keeps this information for 2 hours at most, long enough to tell you when a point becomes free, then deletes it. The notification is delivered by Firebase Cloud Messaging, a Google service."]),
 ("Android Auto", ["In the car, the app reads the battery level and range reported by the car, to sort chargers by what you have left. These values stay on the phone. Searching for a town or address sends the text you type to the geocoding service of IGN, the French mapping agency (Géoplateforme, data.geopf.fr)."]),
 ("What stays on your phone", ["Your settings (appearance, language, filters, points of interest) are saved on your phone. They are deleted when you uninstall the app or clear its data."]),
 ("Services used", ["• StopWise server: hosted by BrainBoiled in France, behind the Cloudflare network, which sees connections (IP address) like any host.",
                    "• OpenFreeMap base map: the app downloads the map images of the area shown.",
                    "• Firebase Cloud Messaging (Google): for alerts, only if you turn them on.",
                    "• IGN Géoplateforme: for address search in the car and the aerial photos of the satellite view."]),
 ("What the app does not do", ["• No account to create.", "• No advertising.", "• No analytics or tracking.", "• No background location.", "• No sale or sharing of data."]),
 ("Children", ["The app is meant for drivers and does not knowingly collect any data from children."]),
 ("Your rights", ["Since the server keeps neither your location nor, beyond 2 hours, your alert token, we hold nothing that could identify you. For any question, including under the GDPR, write to us."]),
 ("Changes", ["If this policy changes, the new version will be published on this page with its date."]),
 ("Contact", ["BrainBoiled — {mail}"]),
])

P['de'] = ("Datenschutzerklärung von StopWise", "Zuletzt aktualisiert: 18. Dezember 2026", [
 (None, ["StopWise ist eine App für Android, Android Auto und iOS, die freie Ladepunkte für Elektrofahrzeuge live anzeigt, herausgegeben von BrainBoiled (brainboiled.com). Diese Seite erklärt, was die App mit deinen Daten macht. Kurz gesagt: Dein Standort dient zur Suche nach Ladesäulen in der Nähe und wird nicht gespeichert; es gibt kein Konto, keine Werbung und kein Tracking."]),
 ("Dein Standort", ["Um die Ladesäulen in deiner Nähe anzuzeigen, fragt die App nach Zugriff auf deinen Standort, nur solange sie geöffnet ist. Die Koordinaten werden verschlüsselt (HTTPS) an den StopWise-Server (stopwise.brainboiled.com) gesendet, der die Ladesäulen in der Nähe zurückgibt. Der Server speichert sie nicht: Sein Protokoll enthält nur die aufgerufene Seite, ohne Standort. Wenn du die Karte verschiebst, werden auf dieselbe Weise die Koordinaten des angezeigten Bereichs gesendet."]),
 ("Benachrichtigung „Ladepunkt frei“ (Android)", ["Wenn du bei einer Station auf „Benachrichtigen“ tippst, fragt die App nach der Erlaubnis für Benachrichtigungen und sendet dem Server ein Firebase-Cloud-Messaging-Token (eine technische Kennung der App auf deinem Telefon, ohne Bezug zu deiner Identität), die gewählte Station und deine Filter (Leistung, Stecker). Der Server bewahrt diese Angaben höchstens 2 Stunden auf, um dich zu benachrichtigen, wenn ein Punkt frei wird, und löscht sie dann. Die Benachrichtigung wird über Firebase Cloud Messaging zugestellt, einen Dienst von Google."]),
 ("Android Auto", ["Im Auto liest die App den Akkustand und die Reichweite, die das Fahrzeug meldet, um die Ladesäulen nach deiner Restreichweite zu sortieren. Diese Werte bleiben auf dem Telefon. Die Suche nach einem Ort oder einer Adresse sendet den eingegebenen Text an den Geocodierungsdienst des IGN, der französischen Landesvermessung (Géoplateforme, data.geopf.fr)."]),
 ("Was auf deinem Telefon bleibt", ["Deine Einstellungen (Erscheinungsbild, Sprache, Filter, Orte in der Nähe) werden auf deinem Telefon gespeichert. Sie werden gelöscht, wenn du die App deinstallierst oder ihre Daten löschst."]),
 ("Genutzte Dienste", ["• StopWise-Server: von BrainBoiled in Frankreich betrieben, hinter dem Cloudflare-Netz, das wie jeder Hoster die Verbindungen (IP-Adresse) sieht.",
                       "• Kartengrundlage OpenFreeMap: Die App lädt die Kartenbilder des angezeigten Bereichs.",
                       "• Firebase Cloud Messaging (Google): für Benachrichtigungen, nur wenn du sie einschaltest.",
                       "• IGN Géoplateforme: für die Adresssuche im Auto und die Luftbilder der Satellitenansicht."]),
 ("Was die App nicht tut", ["• Kein Konto.", "• Keine Werbung.", "• Keine Analyse und kein Tracking.", "• Kein Standort im Hintergrund.", "• Kein Verkauf und keine Weitergabe von Daten."]),
 ("Kinder", ["Die App richtet sich an Autofahrer und erhebt wissentlich keine Daten von Kindern."]),
 ("Deine Rechte", ["Da der Server weder deinen Standort noch, über 2 Stunden hinaus, dein Benachrichtigungs-Token speichert, haben wir nichts, was dich identifizieren könnte. Bei Fragen, auch nach der DSGVO, schreib uns."]),
 ("Änderungen", ["Wenn sich diese Erklärung ändert, wird die neue Fassung mit Datum auf dieser Seite veröffentlicht."]),
 ("Kontakt", ["BrainBoiled — {mail}"]),
])

P['pt'] = ("Política de privacidade do StopWise", "Última atualização: 18 de dezembro de 2026", [
 (None, ["O StopWise é uma app para Android, Android Auto e iOS que mostra em direto os pontos de carregamento livres para veículos elétricos, publicada pela BrainBoiled (brainboiled.com). Esta página explica o que a app faz com os seus dados. Em resumo: a sua localização serve para encontrar os postos próximos e não é guardada; não há conta, nem publicidade, nem rastreamento."]),
 ("A sua localização", ["Para mostrar os postos à sua volta, a app pede acesso à sua localização, apenas enquanto está aberta. As coordenadas são enviadas, cifradas (HTTPS), para o servidor StopWise (stopwise.brainboiled.com), que devolve os postos próximos. O servidor não as regista: o seu registo guarda apenas a página pedida, sem a localização. Quando move o mapa, as coordenadas da zona apresentada são enviadas da mesma forma."]),
 ("Alertas «posto livre» (Android)", ["Se tocar em «Avisar-me» numa estação, a app pede autorização para mostrar notificações e envia ao servidor um token de notificação Firebase Cloud Messaging (um identificador técnico da app no seu telemóvel, sem ligação à sua identidade), a estação escolhida e os seus filtros (potência, ficha). O servidor guarda estas informações durante 2 horas no máximo, o tempo de o avisar quando um ponto fica livre, e depois apaga-as. A notificação é entregue pelo Firebase Cloud Messaging, um serviço da Google."]),
 ("Android Auto", ["No carro, a app lê o nível da bateria e a autonomia comunicados pelo veículo, para ordenar os postos segundo o que lhe resta. Estes valores ficam no telemóvel. A pesquisa de uma localidade ou morada envia o texto escrito ao serviço de geocodificação do IGN, o instituto geográfico francês (Géoplateforme, data.geopf.fr)."]),
 ("O que fica no seu telemóvel", ["As suas definições (aspeto, língua, filtros, pontos de interesse) ficam guardadas no telemóvel. São apagadas quando desinstala a app ou limpa os seus dados."]),
 ("Serviços utilizados", ["• Servidor StopWise: alojado pela BrainBoiled em França, atrás da rede Cloudflare, que vê as ligações (endereço IP) como qualquer alojamento.",
                          "• Mapa de base OpenFreeMap: a app descarrega as imagens do mapa da zona apresentada.",
                          "• Firebase Cloud Messaging (Google): para os alertas, apenas se os ativar.",
                          "• Géoplateforme do IGN: para a pesquisa de moradas no carro e as fotografias aéreas da vista de satélite."]),
 ("O que a app não faz", ["• Sem conta.", "• Sem publicidade.", "• Sem medição de audiência nem rastreamento.", "• Sem localização em segundo plano.", "• Sem venda nem partilha de dados."]),
 ("Crianças", ["A app destina-se a condutores e não recolhe conscientemente dados de crianças."]),
 ("Os seus direitos", ["Como o servidor não guarda a sua localização nem, para além de 2 horas, o seu token de alerta, não detemos nada que o identifique. Para qualquer questão, incluindo ao abrigo do RGPD, escreva-nos."]),
 ("Alterações", ["Se esta política mudar, a nova versão será publicada nesta página com a respetiva data."]),
 ("Contacto", ["BrainBoiled — {mail}"]),
])

P['es'] = ("Política de privacidad de StopWise", "Última actualización: 18 de diciembre de 2026", [
 (None, ["StopWise es una app para Android, Android Auto e iOS que muestra en directo los puntos de recarga libres para vehículos eléctricos, publicada por BrainBoiled (brainboiled.com). Esta página explica qué hace la app con tus datos. En resumen: tu ubicación sirve para encontrar los cargadores cercanos y no se guarda; no hay cuenta, ni publicidad, ni seguimiento."]),
 ("Tu ubicación", ["Para mostrar los cargadores a tu alrededor, la app pide acceso a tu ubicación, solo mientras está abierta. Las coordenadas se envían, cifradas (HTTPS), al servidor de StopWise (stopwise.brainboiled.com), que devuelve los cargadores cercanos. El servidor no las registra: su registro solo guarda la página pedida, sin la ubicación. Cuando mueves el mapa, se envían del mismo modo las coordenadas de la zona mostrada."]),
 ("Avisos «cargador libre» (Android)", ["Si tocas «Avisarme» en una estación, la app pide permiso para mostrar notificaciones y envía al servidor un token de notificación de Firebase Cloud Messaging (un identificador técnico de la app en tu teléfono, sin relación con tu identidad), la estación elegida y tus filtros (potencia, conector). El servidor guarda esta información 2 horas como máximo, el tiempo de avisarte cuando se libera un punto, y después la borra. La notificación la entrega Firebase Cloud Messaging, un servicio de Google."]),
 ("Android Auto", ["En el coche, la app lee el nivel de batería y la autonomía que comunica el vehículo, para ordenar los cargadores según lo que te queda. Estos valores se quedan en el teléfono. La búsqueda de una ciudad o dirección envía el texto escrito al servicio de geocodificación del IGN, el instituto geográfico francés (Géoplateforme, data.geopf.fr)."]),
 ("Lo que se queda en tu teléfono", ["Tus ajustes (apariencia, idioma, filtros, puntos de interés) se guardan en tu teléfono. Se borran al desinstalar la app o borrar sus datos."]),
 ("Servicios utilizados", ["• Servidor de StopWise: alojado por BrainBoiled en Francia, detrás de la red de Cloudflare, que ve las conexiones (dirección IP) como cualquier alojamiento.",
                           "• Mapa base OpenFreeMap: la app descarga las imágenes del mapa de la zona mostrada.",
                           "• Firebase Cloud Messaging (Google): para los avisos, solo si los activas.",
                           "• Géoplateforme del IGN: para buscar direcciones en el coche y las fotos aéreas de la vista de satélite."]),
 ("Lo que la app no hace", ["• Sin cuenta.", "• Sin publicidad.", "• Sin medición de audiencia ni seguimiento.", "• Sin ubicación en segundo plano.", "• Sin venta ni cesión de datos."]),
 ("Menores", ["La app está pensada para conductores y no recoge conscientemente datos de menores."]),
 ("Tus derechos", ["Como el servidor no guarda tu ubicación ni, más allá de 2 horas, tu token de aviso, no tenemos nada que permita identificarte. Para cualquier pregunta, también en virtud del RGPD, escríbenos."]),
 ("Cambios", ["Si esta política cambia, la nueva versión se publicará en esta página con su fecha."]),
 ("Contacto", ["BrainBoiled — {mail}"]),
])

P['ja'] = ("StopWise プライバシーポリシー", "最終更新日：2026年12月18日", [
 (None, ["StopWise は、電気自動車の空いている充電器をリアルタイムで表示する Android、Android Auto、iOS 向けアプリで、BrainBoiled（brainboiled.com）が提供しています。このページでは、アプリがあなたのデータをどう扱うかを説明します。要約：位置情報は近くの充電器を探すためだけに使い、保存しません。アカウント、広告、トラッキングはありません。"]),
 ("位置情報", ["周辺の充電器を表示するため、アプリは起動中のみ位置情報へのアクセスを求めます。座標は暗号化（HTTPS）されて StopWise サーバー（stopwise.brainboiled.com）に送られ、サーバーは近くの充電器を返します。サーバーは座標を記録しません。ログには要求されたページのみが残り、位置情報は含まれません。地図を動かした場合は、表示中の範囲の座標が同じ方法で送られます。"]),
 ("「充電器が空きました」通知（Android）", ["ステーションで「通知する」をタップすると、アプリは通知の許可を求め、Firebase Cloud Messaging の通知トークン（あなたの身元とは結びつかない、端末上のアプリの技術的な識別子）、選んだステーション、フィルター（出力、コネクタ）をサーバーに送ります。サーバーはこれらを最長2時間保持し、充電器が空いたときに通知した後、削除します。通知は Google のサービスである Firebase Cloud Messaging によって配信されます。"]),
 ("Android Auto", ["車内では、残りの航続距離に応じて充電器を並べるため、車が提供するバッテリー残量と航続距離を読み取ります。これらの値は端末内にとどまります。町や住所の検索では、入力した文字がフランス国立地理院（IGN）のジオコーディングサービス（Géoplateforme、data.geopf.fr）に送られます。"]),
 ("端末に保存されるもの", ["設定（外観、言語、フィルター、気になるスポット）は端末に保存されます。アプリをアンインストールするか、データを消去すると削除されます。"]),
 ("利用しているサービス", ["• StopWise サーバー：BrainBoiled がフランスで運用。Cloudflare のネットワーク経由で、一般的なホスティングと同様に接続（IPアドレス）が見えます。",
                         "• OpenFreeMap の地図：表示範囲の地図画像をダウンロードします。",
                         "• Firebase Cloud Messaging（Google）：通知用。有効にした場合のみ。",
                         "• IGN Géoplateforme：車内での住所検索と航空写真表示用。"]),
 ("アプリが行わないこと", ["• アカウント作成なし。", "• 広告なし。", "• アクセス解析・トラッキングなし。", "• バックグラウンドでの位置取得なし。", "• データの販売・共有なし。"]),
 ("お子様", ["本アプリはドライバー向けであり、お子様のデータを意図的に収集することはありません。"]),
 ("あなたの権利", ["サーバーは位置情報を保存せず、通知トークンも2時間を超えて保持しないため、あなたを特定できる情報は保有していません。GDPR に関するものを含め、ご質問はメールでお寄せください。"]),
 ("変更", ["本ポリシーを変更する場合は、新しい版を日付とともにこのページに掲載します。"]),
 ("お問い合わせ", ["BrainBoiled — {mail}"]),
])

P['it'] = ("Informativa sulla privacy di StopWise", "Ultimo aggiornamento: 18 dicembre 2026", [
 (None, ["StopWise è un'app per Android, Android Auto e iOS che mostra in diretta i punti di ricarica liberi per veicoli elettrici, pubblicata da BrainBoiled (brainboiled.com). Questa pagina spiega cosa fa l'app con i tuoi dati. In breve: la tua posizione serve a trovare le colonnine vicine e non viene conservata; non ci sono account, pubblicità né tracciamento."]),
 ("La tua posizione", ["Per mostrare le colonnine intorno a te, l'app chiede l'accesso alla tua posizione, solo mentre è aperta. Le coordinate vengono inviate, cifrate (HTTPS), al server StopWise (stopwise.brainboiled.com), che restituisce le colonnine vicine. Il server non le registra: il suo registro conserva solo la pagina richiesta, senza la posizione. Quando sposti la mappa, vengono inviate allo stesso modo le coordinate della zona visualizzata."]),
 ("Avvisi «colonnina libera» (Android)", ["Se tocchi «Avvisami» su una stazione, l'app chiede il permesso di mostrare notifiche e invia al server un token di notifica Firebase Cloud Messaging (un identificativo tecnico dell'app sul tuo telefono, non collegato alla tua identità), la stazione scelta e i tuoi filtri (potenza, presa). Il server conserva queste informazioni per 2 ore al massimo, il tempo di avvisarti quando un punto si libera, poi le cancella. La notifica è consegnata da Firebase Cloud Messaging, un servizio di Google."]),
 ("Android Auto", ["In auto, l'app legge il livello della batteria e l'autonomia comunicati dal veicolo, per ordinare le colonnine in base a quanto ti resta. Questi valori restano sul telefono. La ricerca di una città o di un indirizzo invia il testo digitato al servizio di geocodifica dell'IGN, l'istituto geografico francese (Géoplateforme, data.geopf.fr)."]),
 ("Cosa resta sul telefono", ["Le tue impostazioni (aspetto, lingua, filtri, punti di interesse) sono salvate sul telefono. Vengono cancellate quando disinstalli l'app o ne cancelli i dati."]),
 ("Servizi utilizzati", ["• Server StopWise: ospitato da BrainBoiled in Francia, dietro la rete Cloudflare, che vede le connessioni (indirizzo IP) come qualsiasi hosting.",
                         "• Mappa di base OpenFreeMap: l'app scarica le immagini della mappa della zona visualizzata.",
                         "• Firebase Cloud Messaging (Google): per gli avvisi, solo se li attivi.",
                         "• Géoplateforme dell'IGN: per la ricerca degli indirizzi in auto e le foto aeree della vista satellite."]),
 ("Cosa l'app non fa", ["• Nessun account.", "• Nessuna pubblicità.", "• Nessuna analisi né tracciamento.", "• Nessuna posizione in background.", "• Nessuna vendita o condivisione di dati."]),
 ("Minori", ["L'app è pensata per chi guida e non raccoglie consapevolmente dati di minori."]),
 ("I tuoi diritti", ["Poiché il server non conserva la tua posizione né, oltre le 2 ore, il tuo token di avviso, non deteniamo nulla che possa identificarti. Per qualsiasi domanda, anche ai sensi del GDPR, scrivici."]),
 ("Modifiche", ["Se questa informativa cambia, la nuova versione sarà pubblicata su questa pagina con la sua data."]),
 ("Contatti", ["BrainBoiled — {mail}"]),
])

P['nl'] = ("Privacybeleid van StopWise", "Laatst bijgewerkt: 18 december 2026", [
 (None, ["StopWise is een app voor Android, Android Auto en iOS die live de vrije laadpunten voor elektrische voertuigen toont, uitgegeven door BrainBoiled (brainboiled.com). Deze pagina legt uit wat de app met je gegevens doet. Kort gezegd: je locatie wordt gebruikt om laadpalen in de buurt te vinden en niet bewaard; er is geen account, geen reclame en geen tracking."]),
 ("Je locatie", ["Om de laadpalen in je buurt te tonen, vraagt de app toegang tot je locatie, alleen zolang ze geopend is. De coördinaten worden versleuteld (HTTPS) naar de StopWise-server (stopwise.brainboiled.com) gestuurd, die de laadpalen in de buurt terugstuurt. De server slaat ze niet op: zijn logboek bewaart alleen de opgevraagde pagina, zonder locatie. Als je de kaart verschuift, worden op dezelfde manier de coördinaten van het getoonde gebied verstuurd."]),
 ("Meldingen 'laadpunt vrij' (Android)", ["Als je bij een station op 'Waarschuw mij' tikt, vraagt de app toestemming voor meldingen en stuurt ze de server een Firebase Cloud Messaging-token (een technische code van de app op je telefoon, niet gekoppeld aan je identiteit), het gekozen station en je filters (vermogen, stekker). De server bewaart deze gegevens hooguit 2 uur, lang genoeg om je te waarschuwen als een punt vrijkomt, en wist ze daarna. De melding wordt bezorgd via Firebase Cloud Messaging, een dienst van Google."]),
 ("Android Auto", ["In de auto leest de app het batterijniveau en de actieradius die de auto doorgeeft, om de laadpalen te sorteren op wat je nog hebt. Deze waarden blijven op de telefoon. Zoeken naar een plaats of adres stuurt de getypte tekst naar de geocodeerdienst van het IGN, het Franse kadaster (Géoplateforme, data.geopf.fr)."]),
 ("Wat op je telefoon blijft", ["Je instellingen (weergave, taal, filters, plekken in de buurt) worden op je telefoon opgeslagen. Ze worden gewist als je de app verwijdert of de gegevens ervan wist."]),
 ("Gebruikte diensten", ["• StopWise-server: gehost door BrainBoiled in Frankrijk, achter het Cloudflare-netwerk, dat zoals elke host de verbindingen (IP-adres) ziet.",
                         "• Basiskaart OpenFreeMap: de app downloadt de kaartafbeeldingen van het getoonde gebied.",
                         "• Firebase Cloud Messaging (Google): voor meldingen, alleen als je ze inschakelt.",
                         "• IGN Géoplateforme: voor het zoeken naar adressen in de auto en de luchtfoto's van de satellietweergave."]),
 ("Wat de app niet doet", ["• Geen account.", "• Geen reclame.", "• Geen analytics of tracking.", "• Geen locatie op de achtergrond.", "• Geen verkoop of delen van gegevens."]),
 ("Kinderen", ["De app is bedoeld voor bestuurders en verzamelt niet bewust gegevens van kinderen."]),
 ("Je rechten", ["Omdat de server je locatie niet bewaart en je meldingstoken niet langer dan 2 uur, hebben we niets waarmee je te identificeren bent. Voor vragen, ook op grond van de AVG, kun je ons mailen."]),
 ("Wijzigingen", ["Als dit beleid verandert, wordt de nieuwe versie met datum op deze pagina gepubliceerd."]),
 ("Contact", ["BrainBoiled — {mail}"]),
])

P['pl'] = ("Polityka prywatności StopWise", "Ostatnia aktualizacja: 18 grudnia 2026", [
 (None, ["StopWise to aplikacja na Androida, Android Auto i iOS, która pokazuje na żywo wolne punkty ładowania pojazdów elektrycznych, wydawana przez BrainBoiled (brainboiled.com). Ta strona wyjaśnia, co aplikacja robi z Twoimi danymi. W skrócie: Twoja lokalizacja służy do znalezienia pobliskich ładowarek i nie jest przechowywana; nie ma konta, reklam ani śledzenia."]),
 ("Twoja lokalizacja", ["Aby pokazać ładowarki w pobliżu, aplikacja prosi o dostęp do lokalizacji, tylko gdy jest otwarta. Współrzędne są wysyłane w postaci zaszyfrowanej (HTTPS) do serwera StopWise (stopwise.brainboiled.com), który zwraca pobliskie ładowarki. Serwer ich nie zapisuje: jego dziennik zawiera tylko żądaną stronę, bez lokalizacji. Gdy przesuwasz mapę, w ten sam sposób wysyłane są współrzędne wyświetlanego obszaru."]),
 ("Powiadomienia „ładowarka wolna” (Android)", ["Jeśli dotkniesz „Powiadom mnie” przy stacji, aplikacja poprosi o zgodę na powiadomienia i wyśle do serwera token powiadomień Firebase Cloud Messaging (techniczny identyfikator aplikacji w Twoim telefonie, niezwiązany z Twoją tożsamością), wybraną stację i Twoje filtry (moc, wtyczka). Serwer przechowuje te informacje najwyżej 2 godziny, aby powiadomić Cię o zwolnieniu punktu, a następnie je usuwa. Powiadomienie dostarcza Firebase Cloud Messaging, usługa Google."]),
 ("Android Auto", ["W samochodzie aplikacja odczytuje poziom baterii i zasięg podawane przez pojazd, aby uporządkować ładowarki według pozostałego zasięgu. Te wartości zostają w telefonie. Wyszukiwanie miejscowości lub adresu wysyła wpisany tekst do usługi geokodowania IGN, francuskiego instytutu geograficznego (Géoplateforme, data.geopf.fr)."]),
 ("Co zostaje w telefonie", ["Twoje ustawienia (wygląd, język, filtry, miejsca w pobliżu) są zapisywane w telefonie. Zostają usunięte po odinstalowaniu aplikacji lub wyczyszczeniu jej danych."]),
 ("Używane usługi", ["• Serwer StopWise: utrzymywany przez BrainBoiled we Francji, za siecią Cloudflare, która jak każdy dostawca hostingu widzi połączenia (adres IP).",
                     "• Mapa bazowa OpenFreeMap: aplikacja pobiera obrazy mapy wyświetlanego obszaru.",
                     "• Firebase Cloud Messaging (Google): do powiadomień, tylko jeśli je włączysz.",
                     "• IGN Géoplateforme: do wyszukiwania adresów w samochodzie i zdjęć lotniczych w widoku satelitarnym."]),
 ("Czego aplikacja nie robi", ["• Brak konta.", "• Brak reklam.", "• Brak analityki i śledzenia.", "• Brak lokalizacji w tle.", "• Brak sprzedaży i udostępniania danych."]),
 ("Dzieci", ["Aplikacja jest przeznaczona dla kierowców i świadomie nie zbiera danych dzieci."]),
 ("Twoje prawa", ["Ponieważ serwer nie przechowuje Twojej lokalizacji ani, dłużej niż 2 godziny, tokenu powiadomień, nie mamy niczego, co pozwalałoby Cię zidentyfikować. W razie pytań, także w ramach RODO, napisz do nas."]),
 ("Zmiany", ["Jeśli ta polityka się zmieni, nowa wersja zostanie opublikowana na tej stronie wraz z datą."]),
 ("Kontakt", ["BrainBoiled — {mail}"]),
])


def render(title, date, sections):
    out = [f'<h1>{html.escape(title)}</h1>\n', f'<div class="updated">{html.escape(date)}</div>\n']
    for head, paras in sections:
        if head:
            out.append(f'<h2>{html.escape(head)}</h2>\n')
        items = [p for p in paras if p.startswith('• ')]
        for p in paras:
            if not p.startswith('• '):
                t = html.escape(p).replace('{mail}', f'<a href="mailto:{MAIL}">{MAIL}</a>')
                out.append(f'<p>{t}</p>\n')
        if items:
            out.append('<ul>\n' + ''.join(f'  <li>{html.escape(p[2:])}</li>\n' for p in items) + '</ul>\n')
    return '\n'.join(out)


if __name__ == '__main__':
    d = os.path.join(HERE, 'stopwise')
    os.makedirs(d, exist_ok=True)
    for lang, (title, date, sections) in P.items():
        with open(os.path.join(d, f'privacy.{lang}.html'), 'w', encoding='utf-8') as f:
            f.write(render(title, date, sections))
    print('ok', sorted(P))
