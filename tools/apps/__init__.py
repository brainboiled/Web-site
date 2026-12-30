# -*- coding: utf-8 -*-
"""Contenu des pages d'applis (/<appli>/, /<appli>/<langue>/), lu par tools/build.py.

Un module par appli (diafra.py, origins.py…) définit PAGE :
  langs    : langues de l'appli (codes du site), dans l'ordre de l'appli
  extra    : langues de l'appli hors des 9 du site, qui ont aussi leur page
  play     : lien Google Play si l'appli est publiée, sinon None (« Bientôt »)
  appstore : lien App Store si publiée, sinon None
  paid     : None (gratuite, sans section « Formules »), 'once' (achat unique, sans abonnement), 'sub' (abonnement) ou 'packs' (achats à l'unité :
             la ligne de prix vient alors de L[langue]['paid_line'])
  trial    : True si un essai gratuit de 7 jours existe
  emoji    : un emoji par fonctionnalité
  L        : par langue — tagline, intro (liste de paragraphes), features (même ordre que emoji),
             free (ce qui est gratuit), product (nom exact du produit payant), paid (ce qu'il débloque)

Le prix n'apparaît jamais : il vient du store.
Contenu repris du code de chaque appli et de son store/kit.json.
"""

# Libellés communs des pages d'applis, dans toutes les langues où une page existe
LABELS = {
 'en': dict(features="Features", plans="Plans", free="Free", free_line="No ads, no account", once="One-time purchase, no subscription",
            sub="Monthly or yearly subscription", trial="7-day free trial", trial14="Free trial: 7 days monthly, 14 days yearly", langs="App languages", avail="Availability",
            now="Available now", soon="Coming soon", contact="Contact"),
 'fr': dict(features="Fonctionnalités", plans="Offres", free="Gratuit", free_line="Sans publicité, sans compte", once="Achat unique, sans abonnement",
            sub="Abonnement mensuel ou annuel", trial="Essai gratuit de 7 jours", trial14="Essai gratuit : 7 jours en mensuel, 14 jours en annuel", langs="Langues de l'appli", avail="Disponibilité",
            now="Disponible maintenant", soon="Bientôt disponible", contact="Contact"),
 'de': dict(features="Funktionen", plans="Angebote", free="Kostenlos", free_line="Ohne Werbung, ohne Konto", once="Einmalkauf, kein Abo",
            sub="Monats- oder Jahresabo", trial="7 Tage kostenlos testen", trial14="Kostenlos testen: 7 Tage im Monatsabo, 14 Tage im Jahresabo", langs="Sprachen der App", avail="Verfügbarkeit",
            now="Jetzt verfügbar", soon="Demnächst verfügbar", contact="Kontakt"),
 'pt': dict(features="Funcionalidades", plans="Ofertas", free="Grátis", free_line="Sem anúncios, sem conta", once="Compra única, sem assinatura",
            sub="Assinatura mensal ou anual", trial="Teste grátis de 7 dias", trial14="Teste grátis: 7 dias no mensal, 14 dias no anual", langs="Idiomas da app", avail="Disponibilidade",
            now="Disponível agora", soon="Em breve", contact="Contacto"),
 'es': dict(features="Funciones", plans="Ofertas", free="Gratis", free_line="Sin anuncios, sin cuenta", once="Compra única, sin suscripción",
            sub="Suscripción mensual o anual", trial="Prueba gratuita de 7 días", trial14="Prueba gratuita: 7 días en el mensual, 14 días en el anual", langs="Idiomas de la app", avail="Disponibilidad",
            now="Disponible ya", soon="Próximamente", contact="Contacto"),
 'ja': dict(features="主な機能", plans="プラン", free="無料", free_line="広告なし・アカウント不要", once="買い切り（サブスクリプションなし）",
            sub="月額または年額のサブスクリプション", trial="7日間の無料体験", trial14="無料体験：月額は7日間、年額は14日間", langs="アプリの対応言語", avail="配信状況",
            now="配信中", soon="近日公開", contact="お問い合わせ"),
 'it': dict(features="Funzioni", plans="Offerte", free="Gratis", free_line="Senza pubblicità, senza account", once="Acquisto unico, senza abbonamento",
            sub="Abbonamento mensile o annuale", trial="Prova gratuita di 7 giorni", trial14="Prova gratuita: 7 giorni con il mensile, 14 giorni con l'annuale", langs="Lingue dell'app", avail="Disponibilità",
            now="Disponibile ora", soon="In arrivo", contact="Contatti"),
 'nl': dict(features="Functies", plans="Aanbod", free="Gratis", free_line="Zonder reclame, zonder account", once="Eenmalige aankoop, geen abonnement",
            sub="Maand- of jaarabonnement", trial="7 dagen gratis proberen", trial14="Gratis proberen: 7 dagen bij maand, 14 dagen bij jaar", langs="Talen van de app", avail="Beschikbaarheid",
            now="Nu beschikbaar", soon="Binnenkort beschikbaar", contact="Contact"),
 'pl': dict(features="Funkcje", plans="Oferta", free="Za darmo", free_line="Bez reklam, bez konta", once="Jednorazowy zakup, bez subskrypcji",
            sub="Subskrypcja miesięczna lub roczna", trial="7 dni za darmo", trial14="Za darmo: 7 dni w miesięcznej, 14 dni w rocznej", langs="Języki aplikacji", avail="Dostępność",
            now="Dostępna teraz", soon="Wkrótce", contact="Kontakt"),
 'ru': dict(features="Возможности", plans="Варианты", free="Бесплатно", free_line="Без рекламы и без учётной записи", once="Разовая покупка, без подписки",
            sub="Подписка на месяц или год", trial="7 дней бесплатно", trial14="Бесплатно: 7 дней в месячной, 14 дней в годовой", langs="Языки приложения", avail="Где скачать",
            now="Уже доступно", soon="Скоро", contact="Контакты"),
 'el': dict(features="Λειτουργίες", plans="Επιλογές", free="Δωρεάν", free_line="Χωρίς διαφημίσεις, χωρίς λογαριασμό", once="Εφάπαξ αγορά, χωρίς συνδρομή",
            sub="Μηνιαία ή ετήσια συνδρομή", trial="Δωρεάν δοκιμή 7 ημερών", trial14="Δωρεάν δοκιμή: 7 ημέρες στη μηνιαία, 14 ημέρες στην ετήσια", langs="Γλώσσες της εφαρμογής", avail="Διαθεσιμότητα",
            now="Διαθέσιμο τώρα", soon="Σύντομα", contact="Επικοινωνία"),
 'bg': dict(features="Възможности", plans="Варианти", free="Безплатно", free_line="Без реклами, без профил", once="Еднократна покупка, без абонамент",
            sub="Месечен или годишен абонамент", trial="7 дни безплатен пробен период", trial14="Безплатен пробен период: 7 дни при месечния, 14 дни при годишния", langs="Езици на приложението", avail="Наличност",
            now="Налично сега", soon="Очаквайте скоро", contact="Контакт"),
 'id': dict(features="Fitur", plans="Pilihan", free="Gratis", free_line="Tanpa iklan, tanpa akun", once="Sekali beli, tanpa langganan",
            sub="Langganan bulanan atau tahunan", trial="Uji coba gratis 7 hari", trial14="Uji coba gratis: 7 hari untuk bulanan, 14 hari untuk tahunan", langs="Bahasa aplikasi", avail="Ketersediaan",
            now="Tersedia sekarang", soon="Segera hadir", contact="Kontak"),
 'fi': dict(features="Ominaisuudet", plans="Vaihtoehdot", free="Ilmainen", free_line="Ei mainoksia, ei tiliä", once="Kertaosto, ei tilausta",
            sub="Kuukausi- tai vuositilaus", trial="7 päivän ilmainen kokeilu", trial14="Ilmainen kokeilu: 7 päivää kuukausitilauksessa, 14 päivää vuositilauksessa", langs="Sovelluksen kielet", avail="Saatavuus",
            now="Saatavilla nyt", soon="Tulossa pian", contact="Yhteystiedot"),
 'ca': dict(features="Funcions", plans="Ofertes", free="Gratuït", free_line="Sense publicitat, sense compte", once="Compra única, sense subscripció",
            sub="Subscripció mensual o anual", trial="Prova gratuïta de 7 dies", trial14="Prova gratuïta: 7 dies en la mensual, 14 dies en l'anual", langs="Idiomes de l'app", avail="Disponibilitat",
            now="Disponible ara", soon="Aviat", contact="Contacte"),
 'sv': dict(features="Funktioner", plans="Alternativ", free="Gratis", free_line="Ingen reklam, inget konto", once="Engångsköp, ingen prenumeration",
            sub="Månads- eller årsprenumeration", trial="7 dagars gratis provperiod", trial14="Gratis provperiod: 7 dagar för månad, 14 dagar för år", langs="Appens språk", avail="Tillgänglighet",
            now="Tillgänglig nu", soon="Kommer snart", contact="Kontakt"),
 'da': dict(features="Funktioner", plans="Muligheder", free="Gratis", free_line="Ingen reklamer, ingen konto", once="Engangskøb, intet abonnement",
            sub="Måneds- eller årsabonnement", trial="7 dages gratis prøveperiode", trial14="Gratis prøveperiode: 7 dage på måned, 14 dage på år", langs="Appens sprog", avail="Tilgængelighed",
            now="Tilgængelig nu", soon="Kommer snart", contact="Kontakt"),
 'nb': dict(features="Funksjoner", plans="Alternativer", free="Gratis", free_line="Ingen reklame, ingen konto", once="Engangskjøp, ingen abonnement",
            sub="Måneds- eller årsabonnement", trial="7 dagers gratis prøveperiode", trial14="Gratis prøveperiode: 7 dager på måned, 14 dager på år", langs="Appens språk", avail="Tilgjengelighet",
            now="Tilgjengelig nå", soon="Kommer snart", contact="Kontakt"),
 'sk': dict(features="Funkcie", plans="Ponuka", free="Zadarmo", free_line="Bez reklamy, bez účtu", once="Jednorazový nákup, bez predplatného",
            sub="Mesačné alebo ročné predplatné", trial="7 dní zadarmo na vyskúšanie", trial14="Zadarmo na vyskúšanie: 7 dní pri mesačnom, 14 dní pri ročnom", langs="Jazyky aplikácie", avail="Dostupnosť",
            now="Dostupné teraz", soon="Už čoskoro", contact="Kontakt"),
}

# Nom de chaque langue dans sa propre langue (liste « Langues de l'appli »)
ENDONYMS = {'en': "English", 'fr': "Français", 'de': "Deutsch", 'pt': "Português", 'es': "Español", 'ja': "日本語",
            'it': "Italiano", 'nl': "Nederlands", 'pl': "Polski", 'ru': "Русский", 'el': "Ελληνικά", 'bg': "Български",
            'id': "Bahasa Indonesia", 'fi': "Suomi", 'ca': "Català", 'sv': "Svenska", 'da': "Dansk", 'nb': "Norsk bokmål", 'sk': "Slovenčina"}

from .stopwise_extra import LABELS_LT  # noqa: E402
LABELS['lt'] = LABELS_LT
ENDONYMS['lt'] = "Lietuvių"
from . import flowday, diafra, origins, morsetree, ringwise, drawwise, pingwise, originstech, originskitchen, collecwise, stopwise  # noqa: E402

PAGES = {'flowday': flowday.PAGE, 'diafra': diafra.PAGE, 'origins': origins.PAGE, 'morsetree': morsetree.PAGE,
         'ringwise': ringwise.PAGE, 'drawwise': drawwise.PAGE, 'pingwise': pingwise.PAGE, 'collecwise': collecwise.PAGE, 'stopwise': stopwise.PAGE,
         'originstech': originstech.PAGE, 'originskitchen': originskitchen.PAGE}
