# -*- coding: utf-8 -*-
Q = "\u201e"; Z = "\u201c"

CASE = {
 "nr": "02",
 "slug": "02_schlafwagen",
 "titel": "Schlafwagen 9",
 "untertitel": "Nachtzug NJ 40490, Wien–Hamburg · Nacht zum 10. Februar 2023 · Wagen 21",
 "aktenzeichen": "34 Js 71/23",
 "dienststelle": "Bundespolizeiinspektion Hamburg-Altona",
 "kicker2": "Todesfall Roman Decker · Nachtzug NJ 40490",
 "stand": "10.02.2023, 09.20 Uhr",
 "stempel": "Vertraulich",
 "accent": "#1f4d7a",
 "paper": "#f2f1ec",
 "paper2": "#e8e7e1",
 "jahr": "2023",
 "ort": "Nachtzug Wien–Hamburg",
 "teaser": "Ein Journalist stirbt in Kabine 9, die Tür von innen verkettet, das Fenster versiegelt. Fünf Fahrgäste, ein Schaffner — und ein Zug, der um 02.12 Uhr irgendwo zwischen Nürnberg und Hannover fuhr.",
 "tags": ["Nachtzug", "Gift", "Schließprotokoll", "6 Codes"],

 "auftrag": {
  "html": """<p style="margin-bottom:10px">Der Zug steht seit 06.40 Uhr in Altona, die Fahrgäste sitzen im Wartesaal, Wagen 21 ist gesperrt. Die Bundespolizei hat den Tatort gesichert, die Kollegen in Wien den Einstieg. Sie haben: ein Zugbegleiterprotokoll, ein elektronisches Schließsystem, ein Smartphone, einen Fitnesstracker und eine Obduktion, die noch läuft.</p>
    <p style="margin-bottom:10px">Sechs Spuren liegen hinter Codes. <strong>Zwei davon sind Pflichtspuren</strong> — ohne sie ist der Fall nicht zu halten: Deckers eigene Sprachnotiz von 23.31 Uhr (Code 03) und die Apotheken- und Laborauskunft zu Digoxin (Code 05). Dazu Schließprotokoll, Bordkassenjournal, Zeitungsartikel und eine Mailboxnachricht.</p>""",
  "fragen": [
   "Wann starb Roman Decker — und welches Gerät liefert den Anker, unabhängig von jeder Aussage?",
   "Die Tür war von innen verkettet. Wie kam der Täter hinein — und wie wieder hinaus?",
   "Warum steht im Schließprotokoll eine Öffnung, die der Verdächtige bestreitet?",
   "Wer hatte ein Motiv, das am Montag publik geworden wäre?"],
  "warn": "Alles, was zum Täter führt, steht in dieser Akte oder hinter einem ihrer Codes. Die Wahrheit liegt hier in Gerätezeiten, nicht in Aussagen."
 },

 "hergang": [
  "Der Nachtzug NJ 40490 verlässt Wien Hauptbahnhof am 9. Februar 2023 um 22.14 Uhr. Im Schlafwagen 21 sind fünf Kabinen belegt: 7, 8, 9, 10 und 11. Um 06.12 Uhr klopft die Schlafwagenschaffnerin an Kabine 9, weil der Fahrgast nicht zum Frühstück erscheint. Es bleibt still. Sie öffnet mit ihrer Karte — die Sicherheitskette ist von innen eingehängt, das Fenster versiegelt.",
  "Roman Decker, 39, freier Investigativjournalist, liegt angezogen auf dem Boden zwischen Bett und Tisch. Auf dem Tisch: zwei Gläser, eine angebrochene Flasche Whisky, ein Laptop, eine Schachtel Reisetabletten. Kein Kampf, keine Abwehrverletzungen, kein Blut.",
  "Die Obduktion am Nachmittag ergibt: Digoxin, das Vierfache der tödlichen Dosis, Tod zwischen 01.50 und 02.40 Uhr. Die Uhr am Handgelenk sagt nichts mehr — sie liegt im Rucksack, das Armband ist gerissen. Aber ein anderes Gerät an seinem Arm hat weiter aufgezeichnet, und was Decker zwei Stunden vor seinem Tod selbst ins Telefon gesprochen hat, liegt hinter Code 03. {{c:03}}"
 ],

 "plan": {
  "titel": "Wagen 21",
  "lede": "Schlafwagen der Bauart WLABmz. Kabinen 7 bis 11, ein durchgehender Gang, Dienstabteil am Wagenende. Die Kabinentüren öffnen von außen ausschließlich per Karte oder Generalschlüssel — jede Öffnung wird protokolliert.",
  "paper": "#f2f1ec",
  "w": 660, "h": 300,
  "rooms": [
   {"l": "Kabine 7", "x": 40, "y": 40, "w": 100, "h": 88},
   {"l": "Kabine 8", "x": 145, "y": 40, "w": 100, "h": 88},
   {"l": "Kabine 9", "x": 250, "y": 40, "w": 100, "h": 88},
   {"l": "Kabine 10", "x": 355, "y": 40, "w": 100, "h": 88},
   {"l": "Kabine 11", "x": 460, "y": 40, "w": 100, "h": 88},
   {"l": "Gang", "x": 40, "y": 128, "w": 520, "h": 44, "fill": "#ebe8df"},
   {"l": "Dienst", "x": 40, "y": 172, "w": 120, "h": 56},
   {"l": "WC", "x": 160, "y": 172, "w": 70, "h": 56},
   {"l": "Einstieg", "x": 230, "y": 172, "w": 120, "h": 56},
   {"l": "Wagenende", "x": 350, "y": 172, "w": 210, "h": 56, "fill": "#e9e6dd"}],
  "gaps": [[90, 128, 110, 128], [195, 128, 215, 128], [300, 128, 320, 128],
           [405, 128, 425, 128], [510, 128, 530, 128]],
  "texts": [
   [90, 84, "7"], [195, 84, "8"], [300, 84, "9"], [405, 84, "10"], [510, 84, "11"],
   [300, 156, "Gang · ab 01.00 Uhr Nachtruhe", 12, "#4a5560"],
   [100, 204, "Dienst", 13], [195, 204, "WC", 13], [290, 204, "Einstieg", 12],
   [455, 204, "Wagenende / Übergang", 11, "#5a6570"]],
  "extras": """<g font-family="Consolas,monospace" font-size="9" fill="#1f4d7a">
      <text x="566" y="70">→ Fahrtrichtung</text>
      <text x="300" y="30" text-anchor="middle">Wagen 21 · Schlafwagen</text>
    </g>
    <text x="300" y="248" text-anchor="middle" font-family="Consolas,monospace" font-size="9" fill="#5a6570">Zum Bistro Wagen 22 · dort stehen die Bordkasse und der Getränkeverkauf</text>
    <text x="300" y="272" text-anchor="middle" font-family="Consolas,monospace" font-size="9" fill="#5a6570">Kabine 9: Sicherheitskette innen · Fenster versiegelt · zwei Gläser auf dem Tisch</text>""",
  "caption": "Schematische Skizze. Jede Kabinentüröffnung von außen wird im Schließsystem protokolliert (K-2, Code 02)."
 },

 "befund": {
  "lede": "Kabine 9, gesichert 06.45–08.10 durch die Bundespolizei, Tatortaufnahme durch die Kriminalpolizei Hamburg.",
  "items": [
   ["B-1", "Der Tote lag zwischen Bett und Tisch, Kopf zur Tür, angezogen (Hemd, Hose, Socken, keine Schuhe). <strong>Keine Abwehrverletzungen</strong>, keine Hämatome, keine Hautverletzungen."],
   ["B-2", "Die Sicherheitskette der Kabinentür war <strong>von innen eingehängt</strong>. Die Tür wurde mit der Karte der Schaffnerin geöffnet. Das Fenster: versiegelt, unbeschädigt, Verriegelung intakt."],
   ["B-3", "Auf dem Tisch zwei benutzte Gläser. Glas A: ein Fingerbreit bernsteinfarbene Flüssigkeit, am Boden <strong>weißer, feinkörniger Rückstand</strong>. Glas B: leer, nur ein getrockneter Whiskyrand."],
   ["B-4", "Eine Flasche Single Malt, 0,2 l, zu zwei Dritteln leer. Auf der Flasche zwei Fingerabdrücke — keiner von Decker. Ein Karton Reisetabletten, ungeöffnet, Etikett Apotheke Wien."],
   ["B-5", "Laptop (zu), Notizbuch, zwei Kugelschreiber, halbe Wasserflasche. Letzte Eintragung im Notizbuch: <em>„02.00 — L. kommt. Ich lasse die Tür offen.“</em>"],
   ["B-6", "Rucksack: Kleidung, ein Ordner mit Vertragskopien, USB-Stick in der Innentasche, Powerbank, Armbanduhr. Bargeld 240 Euro, Karten, Reisepass — <strong>nichts fehlt</strong>."],
   ["B-7", "Kein Blut, keine Kampfspuren, keine fremden Haare, keine Schuhabdrücke. Der Kabinenboden war frisch gereinigt (Wien, 21.40 Uhr)."],
   ["B-8", "Im Abfall: leere Wasserflasche, Kugelschreibermine, benutztes Taschentuch (Decker). <strong>Kein zweites Glas, keine Verpackung, keine Tablettenröhre.</strong>"],
   ["B-9", "Kleidung des Toten: Hemd, Hose, Socken, keine Schuhe. Am linken Handgelenk ein <strong>Fitnesstracker</strong>, Armband gerissen, Display dunkel, Speicher auslesbar (K-1)."],
   ["B-10", "Am Türrahmen innen auf 1,05 m Höhe ein <strong>frischer Kratzer</strong> im Lack, daneben ein Faserrest, der zur Kette passt. <span class='q'>(nachrichtlich)</span>"],
   ["B-11", "Die Kabine war nicht abgeschlossen — nur die Kette war eingehängt. Ein Schlüssel steckte nicht."]
  ]
 },

 "obduktion": {
  "lede": "Dr. med. Svenja Rieger, Rechtsmedizin Hamburg, 10.02.2023, 15.40 Uhr.",
  "items": [
   ["O-1", "<strong>Todeszeit: 01.50 bis 02.40 Uhr.</strong> Körpertemperatur, Totenflecke, Mageninhalt (Abendessen 22.40, kaum entleert). „Mit dem Tracker-Datenbild ist eine Eingrenzung auf 02.00 bis 02.25 vertretbar.“"],
   ["O-2", "Todesursache: <strong>Herzstillstand durch Digoxinvergiftung</strong>. Blutspiegel 8,4 ng/ml (therapeutisch 0,5–2,0). Keine Grunderkrankung, kein Herzbefund, keine eigene Verordnung."],
   ["O-3", "Keine Gewalt, kein Ersticken, keine Injektion. Die Substanz wurde <strong>geschluckt</strong> — im Mageninhalt Reste einer zerfallenen Tablette mit Füllstoff (Lactose, Maisstärke)."],
   ["O-4", "Kein Alkohol über 0,3 Promille, keine anderen Mittel. Gesund, sportlich, 1,84 m, 79 kg."],
   ["O-5", "An Handfläche und Handgelenk feine Kratzspuren vom Armband, das beim Absinken gegen die Bettkante gerissen ist. <span class='q'>(nachrichtlich)</span>"],
   ["O-6", "Die Eintrittsstelle lässt sich nicht mehr bestimmen; nach Trinkverhalten und Rückstand in Glas A ist von einer Lösung im Whisky auszugehen."]
  ]
 },

 "technik": {
  "lede": "Gerätejournale, Auskünfte, Asservate. Zwei Spuren sind Pflichtspuren und nur über Codes zugänglich.",
  "items": [
   ["K-1", "<strong>Fitnesstracker (Garmin Vivosmart), ausgelesen:</strong> Pulsaufzeichnung endet am 10.02. um <strong>02.12.40 Uhr</strong>. Danach nur ein Beschleunigungsereignis um 02.14 (Arm fällt vom Bett). Letzte Synchronisation mit dem Telefon: 02.09."],
   ["K-2", "<strong>Schließsystem Wagen 21</strong> — Auszug Kabine 9:<br><span class='q' style='color:#241f19'>23.52 · Karte 21-01 · Wenzel (Betttuch)<br>02.0? · Karte ? · <strong>Öffnung ohne Zuordnung im Auszug</strong><br>06.12 · Karte 21-01 · Wenzel (Weckdienst)</span><br>Die vollständige Seite mit Sekunden, Kartennummer und Namen liegt hinter Code 02. Klar ist: In der Nacht wurde Kabine 9 <strong>dreimal</strong> von außen geöffnet — und die mittlere Öffnung liegt im Todesfenster. {{c:02}}"],
   ["K-3", "<strong>WLAN des Zuges:</strong> Deckers Handy meldet sich um 21.51 letztmalig an, danach nie wieder. Um 02.09 verbindet sich ein Gerät <em>„iPhone von H. Lass“</em> mit dem Zug-WLAN, Sitzung bis 02.22."],
   ["K-4", "<strong>Bordkasse Wagen 22:</strong> 22.10 Uhr, 1 × Single Malt 0,2 l, Karte ...4471. 22.19 Uhr, 2 × Whisky an der Theke, bar. 02.19 und 02.24 Uhr zwei Inventurbuchungen unter dem Login „Wenzel“. {{c:06}}"],
   ["K-5", "<strong>Zugbegleiterprotokoll:</strong> 01.00 Nachtruhe, 01.40 Kontrollgang ohne Befund, 02.14 Kontrollgang (zwei Raucher am Wagenende), 03.05 Kontrollgang, 06.12 Weckdienst Kabine 9."],
   ["K-6", "<strong>Bundespolizei Wien:</strong> Decker bestieg 21.58 Uhr Wagen 21, Kabine 9. Bahnsteigvideo 21.56: Rucksack und eine Papiertüte der Apotheke."],
   ["K-7", "<strong>Apotheke Wien (Etikett):</strong> Reisetabletten, gekauft 9.2. um 19.30. <em>Kein Digoxin.</em> Die Auskunft der Apotheke und das Laborprotokoll liegen hinter Code 05. {{c:05}}"],
   ["K-8", "<strong>Verlag:</strong> Decker recherchierte seit November zum Verkauf des Städtischen Klinikums; die Serie sollte am Montag erscheinen. Am Donnerstag sagte er: „Ich habe die Belege, ich habe den Mann schriftlich.“ {{c:04}}"],
   ["K-9", "<strong>Mailbox der Redaktion:</strong> Nachricht von Decker, eingegangen 10.02. um 02.04 Uhr, Laufzeit 0:24. Im Hintergrund das Rollgeräusch des Zuges und ein Klopfen, das nach zwölf Sekunden abbricht. Der Wortlaut liegt hinter Code 01. {{c:01}}"]
  ]
 },

 "verdacht": {
  "lede": "Fünf Fahrgäste in einem Wagen, sechs Stunden Nacht. Zwischen 23.52 und 06.12 wurde Kabine 9 dreimal von außen geöffnet — die mittlere Öffnung liegt im Todesfenster.",
  "keys": ["lass", "simic", "wenzel", "renn", "pell"],
  "taeter_key": "lass",
  "nudges": {
   "simic": "Frau Simic saß von 01.40 bis 02.40 Uhr mit dem Ehepaar Brandner im Bistro — zwei Zeugen ohne jeden Bezug zum Verfahren. Prüfen Sie die Zeit, nicht das Motiv.",
   "wenzel": "Frau Wenzel hat um 02.19 und 02.24 Uhr an der Bordkasse gebucht. Maschinenzeiten lügen nicht. Und überlegen Sie: Wer brauchte die Generalkarte gar nicht?",
   "renn": "Herr Renn hat gelogen, ja: Er hat im Gang geraucht, gegen die Hausordnung. Der Zugchef hat ihn dabei gesehen. Eine Lüge über eine Zigarette ist keine über einen Mord.",
   "pell": "Herr Pell stand um 02.14 mit Renn am Wagenende, beide vom Zugchef gesehen. Er hat kein Motiv, keine Karte — und keine Erklärung, wie er in eine von innen verkettete Kabine käme."
  },
  "cards": [
   {"name": "Dr. Henning Lass", "role": "Berater", "age": "52",
    "intro": "Unternehmensberater, Kabine 8. Begleitete den Verkauf des Städtischen Klinikums; Honorar 1,4 Millionen Euro über zwei Jahre. Verheiratet, zwei Kinder, herzkrank — Digoxin seit 2019.",
    "motive": "Decker hatte nach Aktenlage des Verlags Belege, dass über eine Unterberatungsfirma 250.000 Euro an die Schwester des Aufsichtsratsvorsitzenden flossen. Die Serie sollte am Montag erscheinen. {{c:04}}",
    "quote": "„Ich war gegen halb elf im Bistro, habe eine Flasche gekauft und bin in meine Kabine gegangen. Danach habe ich geschlafen. Ich habe Decker heute Nacht nicht gesehen. Meine Karte? Die habe ich um halb zwölf benutzt, um zur Toilette zu gehen. Warum sie um 02.09 an seiner Tür gewesen sein soll, kann ich Ihnen nicht sagen. Vielleicht hat sie jemand genommen.“ ",
    "quote_src": "Vernehmung 10.02., 08.40 Uhr",
    "notes": "Reisetasche: zwei Hemden, Medikamentenröhre <em>Digoxin 0,25 mg</em>, 30 Stück verordnet am 3.2., 21 Stück vorhanden. Für die fehlenden neun hat er keine Erklärung. Am Hemd kein Whisky, keine Flecken. 1,92 m, Größe 46."},

   {"name": "Dr. Vera Simic", "role": "Chefärztin", "age": "48",
    "intro": "Chefärztin Chirurgie am Städtischen Klinikum, Kabine 10. Fährt zu einer Fachtagung nach Hamburg. Gab Decker im Dezember ein zweistündiges Interview.",
    "motive": "Decker recherchierte auch zu einem Behandlungsfehler in ihrer Abteilung; sie wusste aus dem Interview, dass er sie zitieren würde. Und sie ist Ärztin — sie kennt Digoxin.",
    "quote": "„Ich war ab Viertel vor zwei im Bistro und habe mit einem Ehepaar Karten gespielt, bis kurz vor drei. Vorher war ich in meiner Kabine und habe geschlafen. Decker habe ich nur beim Einsteigen gesehen.“ ",
    "quote_src": "Vernehmung 10.02., 09.10 Uhr",
    "notes": "Ehepaar Brandner (Hamburg) bestätigt das Kartenspiel 01.40–02.40 ohne Unterbrechung über zwei Minuten. Kein Digoxin-Rezept, kein Zugang zu Lass' Reisetasche — die Kabinen sind getrennt und verschlossen."},

   {"name": "Karla Wenzel", "role": "Schaffnerin", "age": "44",
    "intro": "Schlafwagenschaffnerin, Dienstabteil. Sechzehn Jahre im Dienst, seit vier Jahren auf dieser Linie. Hat die Generalkarte für alle Kabinen.",
    "motive": "Decker hatte am Abend fotografiert, wie sie zwei Flaschen aus dem Bordverkauf in ihre Tasche packte. Sie hat es gemerkt. Ein Hinweis an die Bahn hätte die Kündigung bedeutet — und sie hat zwei Kinder.",
    "quote": "„Ich war die ganze Nacht im Dienstabteil oder auf dem Gang. Um kurz nach zwei habe ich den Getränkebestand gebucht, das dauert zwanzig Minuten. Um sechs habe ich an Kabine 9 geklopft, weil er nicht zum Frühstück kam.“ ",
    "quote_src": "Vernehmung 10.02., 07.50 Uhr",
    "notes": "Bordkasse 02.19 und 02.24 unter ihrem Login; ein Kollege aus dem Bistro bestätigt sie um 02.18 am Terminal. Im Spind zwei Flaschen Whisky — der Diebstahl ist damit zugegeben, mehr nicht. Ihre Generalkarte öffnet jede Tür: Sie hätte es können, sie war nur nicht dort."},

   {"name": "Tobias Renn", "role": "IT-Sicherheit", "age": "35",
    "intro": "IT-Sicherheitsberater, Kabine 11. War bis November 2022 bei der Beratungsfirma beschäftigt, die das Klinikum begleitete. Reist zu einem Kundentermin.",
    "motive": "Er könnte der Mann sein, der Decker die internen Mails gegeben hat. Er bestreitet es. Decker hatte ihn am Abend im Gang angesprochen — freundlich, aber mit Namen.",
    "quote": "„Ich habe geschlafen. Ich weiß von nichts. Nein, ich war nicht im Gang.“ ",
    "quote_src": "Erste Vernehmung 10.02., 08.05 Uhr",
    "notes": "Zweite Vernehmung: „Gut. Ich habe um kurz nach zwei am Wagenende geraucht, mit dem Cellisten. Ich wollte nicht, dass das in meinen Akten steht — ich bin gerade erst angefangen.“ Der Zugchef hat beide um 02.14 angetroffen; im Aschenbecher drei Kippen, zwei davon seine Marke. Seine Karte öffnet nur Kabine 11."},

   {"name": "Jonas Pell", "role": "Cellist", "age": "26",
    "intro": "Cellist, Kabine 7, unterwegs zu einem Probenwochenende in Lübeck. Ein Bier zu viel, ein Cello in der Gepäckablage.",
    "motive": "Keines erkennbar. Er kannte Decker nicht. Er ist der Einzige, der offen zugibt, dass er die Nacht nicht gut überblickt.",
    "quote": "„Ich war um Viertel nach zwei am Wagenende und habe geraucht. Der andere war auch da. Um halb zwölf habe ich den Mann aus Kabine 9 im Gang getroffen, wir haben kurz geredet, er war nervös. Dann habe ich geschlafen — ich hatte ein Bier und eine Tablette.“ ",
    "quote_src": "Vernehmung 10.02., 09.45 Uhr",
    "notes": "Deckt sich mit der Aussage des Zugchefs und mit Renns zweiter Version. Keine Karte, kein Zugang zu Kabine 9, kein Kratzer an den Händen, am Hemd Bier und Rauch."}
  ]
 },

 "zeuge": {
  "name": "Bruno Egger", "rolle": "Bruno Egger, 57, Zugchef des NJ 40490. Kein Verdächtiger: durchgehend im Dienst, drei Kontrollgänge protokolliert. Sein Generalschlüssel wurde um 23.10 Uhr im Dienstabteil versiegelt und erst um 06.20 Uhr wieder benutzt.",
  "quote": """„Ich habe um 01.40 den ersten Gang gemacht, alles ruhig. Um 02.14 den zweiten — da standen die zwei Herren am Wagenende und rauchten, ich habe sie weggeschickt. Von Kabine 9 war nichts zu hören. Um 03.05 der dritte Gang, alles ruhig.<br><br>
    Um 06.12 hat die Kollegin Wenzel geklopft, dann die Tür geöffnet, dann habe ich ihren Schrei gehört. Ich habe die Tür gesichert und die Bundespolizei in Altona angemeldet.<br><br>
    Nein, ich habe niemanden aus Kabine 9 kommen sehen. Und eines sage ich Ihnen: In der Nacht hört man in diesem Wagen alles. Wer da um zwei an einer Tür steht und sie aufschließt, den hört man.“ """,
  "src": "Vernehmung 10.02., 10.20 Uhr"
 },

 "zeit": {
  "lede": "Gerätezeiten in Klammern. Wo eine Zeit nur aus einer Aussage stammt, ist das vermerkt.",
  "rows": [
   ["21.40", "Reinigung Kabine 9 in Wien, letzte Kontrolle vor Abfahrt.", "Reinigungsprotokoll"],
   ["21.51", "Deckers Handy meldet sich letztmalig im Zug-WLAN.", "WLAN-Log (K-3)"],
   ["21.56", "Decker auf dem Bahnsteig, Rucksack und Apothekentüte.", "Bahnsteigvideo"],
   ["22.14", "Abfahrt Wien Hauptbahnhof.", "Fahrplan"],
   ["22.40", "Abendessen im Bistro. Decker sitzt allein, Lass zwei Tische weiter.", "Bordpersonal"],
   ["23.31", "Decker diktiert eine Sprachnotiz zum Klinikum-Deal.", "Diktier-App (Code 03)"],
   ["23.44", "Lass kauft eine Flasche Whisky (0,2 l) auf seine Kabine.", "Bordkasse (K-4)"],
   ["23.52", "Wenzel bringt Kabine 9 ein frisches Betttuch; Öffnung protokolliert.", "Schließsystem (K-2)"],
   ["23.58", "Decker und Lass im Gang, kurzes ruhiges Gespräch.", "Pell"],
   ["01.00", "Nachtruhe, Ganglicht auf Nachtstufe.", "Zugbegleiterprotokoll"],
   ["01.40", "Kontrollgang Egger, ohne Befund.", "Zugbegleiterprotokoll"],
   ["02.04", "Decker spricht eine Nachricht auf die Mailbox seiner Redaktion.", "Mailbox (Code 01)"],
   ["02.09", "<strong>Kabine 9 wird von außen geöffnet — Karte 8-11.</strong> Gleichzeitig verbindet sich Lass' iPhone mit dem Zug-WLAN.", "Schließsystem, WLAN (Code 02 / K-3)"],
   ["02.12.40", "<strong>Deckers Puls endet.</strong>", "Tracker (K-1)"],
   ["02.14", "Kontrollgang Egger: Renn und Pell rauchend am Wagenende. In Kabine 9 kein Geräusch.", "Zugchef Egger"],
   ["02.19", "Inventurbuchung unter Login „Wenzel“ an der Bordkasse.", "Bordkasse (K-4)"],
   ["02.22", "Lass' WLAN-Sitzung endet.", "WLAN-Log (K-3)"],
   ["02.24", "Zweite Inventurbuchung unter Login „Wenzel“.", "Bordkasse (K-4)"],
   ["02.40", "Späteste Todeszeit laut Obduktion.", "Obduktion (O-1)"],
   ["03.05", "Kontrollgang Egger, ohne Befund.", "Zugbegleiterprotokoll"],
   ["06.12", "Wenzel klopft an Kabine 9, öffnet, schreit.", "Wenzel, Egger"],
   ["06.20", "Egger öffnet den versiegelten Generalschlüssel, sichert den Wagen.", "Zugbegleiterprotokoll"],
   ["06.40", "Zug steht in Altona, Bundespolizei übernimmt.", "Einsatzprotokoll"],
   ["08.40", "Lass gibt an, von 23.00 bis 06.00 durchgehend geschlafen zu haben.", "Vernehmung"],
   ["09.20", "Erste Auswertung des Schließsystems liegt vor.", "Bundespolizei"]
  ],
  "claims": [
   ["nach 23.00", "Lass will Decker nicht mehr gesehen haben und um 02.09 nicht an dessen Tür gewesen sein."],
   ["02.09–02.22", "Lass will in dieser Zeit in Kabine 8 geschlafen haben."]
  ]
 },

 "hinweise": [
  ["Hinweis 1 — Zeit", "Die Obduktion gibt ein Fenster von fünfzig Minuten. Der Tracker gibt eine Sekunde. Denken Sie beides zusammen, und es bleibt ein Zeitraum, in dem ein Mann nur wenige Minuten brauchte."],
  ["Hinweis 2 — Tür", "Kette innen, Fenster versiegelt. Prüfen Sie, was das Schließsystem über die Nacht sagt: Es gibt genau eine Öffnung, die niemand erklärt — und sie liegt im Todesfenster. Die vollständige Seite liegt hinter Code 02."],
  ["Hinweis 3 — Gläser", "Zwei Gläser in einer Kabine, in der ein Mann allein wohnt. Ein Gast, der nicht da war, hatte trotzdem beide in der Hand. Und im einen Glas liegt ein weißer Rückstand, den Whisky nicht hinterlässt."],
  ["Hinweis 4 — Rezept", "Der Tote hatte kein Herzleiden und keine Digoxin-Verordnung. Einer der fünf hat ein Rezept, eine Röhre mit fehlenden Tabletten und einen Grund, den Montag nicht zu erleben. Die Auskunft liegt hinter Code 05."],
  ["Hinweis 5 — Lüge", "Einer sagt, er habe um 02.09 nicht an der Tür gestanden. Die Nachricht, die Decker um 02.04 auf die Mailbox seiner Redaktion gesprochen hat, sagt etwas anderes. Hören Sie sie zweimal: einmal auf den Inhalt, einmal auf das Klopfen im Hintergrund."]
 ],

 "loesung": {
  "taeter": "Dr. Henning Lass",
  "bestaetigung": "Richtig. Aber prüfen Sie, ob Sie es begründen können, ohne die Sprachnachricht zu zitieren: drei Geräte, zwei Gläser, ein Rezept.",
  "steps": [
   "<strong>Die Tatzeit.</strong> Die Obduktion grenzt den Tod auf 01.50 bis 02.40 ein. Der Tracker präzisiert: Puls bis 02.12.40, danach ein Bewegungsereignis um 02.14, nichts mehr. Deckers letzte WLAN-Anmeldung: 02.09. Damit liegt die Tat in einem Fenster von wenigen Minuten um 02.12.",
   "<strong>Die Kammer war zu.</strong> Kette von innen eingehängt, Fenster versiegelt, Tür nur von außen per Karte zu öffnen. Das Schließprotokoll verzeichnet für Kabine 9 genau drei Öffnungen: 23.52 (Wenzel, Betttuch), <strong>02.09 mit Karte 8-11 — der Karte von Kabine 8</strong> — und 06.12 (Wenzel, Weckdienst). Es gibt keinen Einbrecher, keinen zweiten Schlüssel, keinen Fluchtweg. Es gibt eine Karte.",
   "<strong>Die zwei Gläser.</strong> In Kabine 9 standen zwei benutzte Gläser. Decker war allein. Auf beiden Gläsern lagen Fingerabdrücke von Henning Lass — auf dem Glas, aus dem Decker trank, und auf dem zweiten, das nur der eingeschenkt haben kann, der die Flasche mitbrachte. Die Flasche war um 22.10 auf seine Kabine gebucht.",
   "<strong>Das Gift.</strong> Im Glas A blieb ein weißer, feinkörniger Rückstand; die Obduktion findet Digoxin in vierfach tödlicher Dosis und Tablettenfüllstoff im Magen. Decker hatte kein Herzleiden und keine Verordnung — Lass hat beides. Sein Rezept vom 3.2. lautet über 30 Tabletten, in der Röhre lagen 21. Die fehlenden neun reichen für eine Lösung, die in Whisky nicht auffällt, weil Digoxin kaum bitter ist.",
   "<strong>Die Lüge.</strong> Lass sagt, er sei um 02.09 nicht an Deckers Tür gewesen und habe die Karte um 23.50 nur für den Gang zur Toilette benutzt. Das Schließsystem zeigt die Öffnung um 02.09, das WLAN seines eigenen Telefons verbindet sich in derselben Minute im Wagen. Und Deckers Mailboxnachricht von 02.04 enthält den Satz: <em>„Er war gerade an meiner Tür.“</em> Damit stand Lass vor 02.04 dort — und noch einmal um 02.09, diesmal mit Karte und mit Gift.",
   "<strong>Warum er es tat.</strong> Die Serie über das Klinikum sollte am Montag erscheinen; Decker hatte die Belege, dass 250.000 Euro über eine Unterberatungsfirma an die Schwester des Aufsichtsratsvorsitzenden flossen. Für Lass bedeutete der Montag nicht Rufschaden, sondern ein Strafverfahren. Er hatte den Abend über Zeit, den Zug, die Flasche — und am Morgen die Ruhe, sich schlafend zu stellen.",
   "<strong>Der Rest ist Schweigen.</strong> Kette innen, Fenster zu, 300 Kilometer Fahrt — und niemand hat etwas gehört. Weil niemand etwas hören musste: Es gab keinen Kampf. Decker hat den Mann hereingelassen, den er zum Gespräch bestellt hatte, und ihm ein Glas eingeschenkt."
  ],
  "hergang": "Um 22.10 kauft Lass im Bistro eine kleine Flasche Whisky und nimmt sie mit in Kabine 8. Kurz nach Mitternacht schreibt Decker ihm, er solle kommen; Lass antwortet, er komme später, er wolle nicht, dass man sie zusammen sieht. Gegen 02.00 steht er zum ersten Mal an der Tür und klopft — Decker, der ihn durch den Spalt hört, spricht um 02.04 die Nachricht auf die Mailbox seiner Redaktion. Um 02.09 kommt Lass zurück, öffnet mit seiner Karte, hat die Flasche und zwei Gläser dabei. Sie trinken. Decker merkt nichts, weil Digoxin kaum bitter ist und weil er keinen Grund hatte, dem Mann zu misstrauen, der ihm eine Stellungnahme versprochen hatte. Um 02.12.40 endet der Puls. Lass nimmt sein Glas nicht mit und wäscht es auch nicht ab — er weiß nicht, dass Fingerabdrücke auf beiden Gläsern bleiben. Er geht in Kabine 8, schaltet das Licht aus und ist um kurz nach sechs ein schlafender Mann mit Krawatte.",
  "warum_nicht": [
   ["Dr. Vera Simic", "Kartenspiel mit dem Ehepaar Brandner von 01.40 bis 02.40, zwei unabhängige Zeugen ohne Bezug zum Verfahren. Sie hat ein Motiv und sie kennt das Gift — sie hatte nur keine Gelegenheit."],
   ["Karla Wenzel", "Bordkasse 02.19 und 02.24 unter ihrem Login, dazu ein Kollege, der sie um 02.18 am Terminal gesehen hat. Ihre Generalkarte hätte jede Tür geöffnet — sie hat es nicht getan. Der Diebstahl im Spind ist eine andere Sache."],
   ["Tobias Renn", "Um 02.14 rauchend am Wagenende, gesehen vom Zugchef, gemeinsam mit Pell. Er hat über die Zigarette gelogen, nicht über den Mord. Seine Karte öffnet nur Kabine 11."],
   ["Jonas Pell", "Zur selben Minute am selben Ort, dazu die Aussage des Zugchefs. Kein Motiv, keine Karte, keine Erklärung für eine von innen verkettete Tür."]
  ],
  "fehler": "Lass hat zwei Dinge getan, die ein vorsichtiger Mann nicht tut: Er hat seine Karte an einer Tür benutzt, die jede Öffnung protokolliert, und er hat zwei Gläser stehen lassen, auf denen seine Fingerabdrücke liegen. Er hatte die ganze Nacht Zeit, beides zu korrigieren. Er tat es nicht, weil er glaubte, ein Toter ohne Wunde und ohne Feinde würde als Herzstillstand durchgehen.",
  "schluss": "Die Akte ist vollständig: Schließprotokoll, WLAN, Tracker, zwei Gläser, ein Rezept mit neun fehlenden Tabletten und eine Mailboxnachricht, die zwei Minuten vor dem Mord entstanden ist. Kein Indiz ist Zierrat."
 },

 "codes": [
  {"nr": "01", "typ": "memo", "pflicht": False,
   "titel": "Mailbox der Redaktion",
   "meta": "10.02.2023 · 02.04 Uhr · Nachricht von Roman Decker",
   "geraet": "KONTEXT · Redaktionstelefon · Mailbox",
   "audio": {"voice": "de-DE-ChristophNeural", "rate": "+4%", "filter": "memo",
     "text": "Ich bin's. Ich sitze in Kabine neun und ich sage dir eines: Er war gerade an meiner Tür. Lass. Er hat geklopft wie ein Irrer, ich habe nicht aufgemacht. Ich habe die Unterlagen, ich habe alles, was wir brauchen. Wenn ich mich bis acht nicht melde, schick die Seite raus, ohne mich. Und ruf nicht an, hörst du. Nicht anrufen."},
   "transkript": """<p>„Ich bin's. Ich sitze in Kabine neun und ich sage dir eines: Er war gerade an meiner Tür. Lass. Er hat geklopft wie ein Irrer, ich habe nicht aufgemacht. Ich habe die Unterlagen, ich habe alles, was wir brauchen. Wenn ich mich bis acht nicht melde, schick die Seite raus, ohne mich. Und ruf nicht an, hörst du. Nicht anrufen.“</p>
    <p class='q' style='color:#8b93aa'>Mailbox-Zeitstempel 02.04.17, Dauer 0:24. Im Hintergrund das Rollgeräusch des Zuges und ein Klopfen, das nach zwölf Sekunden abbricht.</p>"""},

  {"nr": "02", "typ": "dokument", "pflicht": False,
   "titel": "Schließsystem Wagen 21",
   "meta": "10.02.2023 · Auszug 20.00–06.30 Uhr",
   "behoerde": "ÖBB · Fahrzeugtechnik · WLABmz 61 85 71-90 021-4",
   "datum": "10.02.2023, 08.55 Uhr",
   "headline": "Protokoll Kabinenöffnungen von außen (Karte / Generalschlüssel)",
   "body": """<table>
      <tr><th>Zeit</th><th>Kabine</th><th>Medium</th><th>Zuordnung</th></tr>
      <tr><td>21.52</td><td>11</td><td>Karte 11-07</td><td>Renn (Einsteigen)</td></tr>
      <tr><td>21.58</td><td>9</td><td>Karte 21-01</td><td>Wenzel (Einsteigen Decker)</td></tr>
      <tr><td>22.06</td><td>8</td><td>Karte 8-11</td><td>Lass (Einsteigen)</td></tr>
      <tr><td>22.11</td><td>10</td><td>Karte 10-04</td><td>Simic (Einsteigen)</td></tr>
      <tr><td>23.52</td><td>9</td><td>Karte 21-01</td><td>Wenzel (Betttuch)</td></tr>
      <tr><td><strong>02.09.31</strong></td><td><strong>9</strong></td><td><strong>Karte 8-11</strong></td><td><strong>Lass</strong></td></tr>
      <tr><td>06.12</td><td>9</td><td>Karte 21-01</td><td>Wenzel (Weckdienst)</td></tr>
      <tr><td>06.20</td><td>9</td><td>Generalschlüssel</td><td>Egger (Sicherung)</td></tr>
    </table>
    <p class="dnote">Die Sicherheitskette wird vom System nicht erfasst; sie lässt sich nur von innen einhängen. Zwischen 23.52 und 02.09 wurde keine Kabine von außen geöffnet.</p>
    <span class="dokstamp">Auszug</span>"""},

  {"nr": "03", "typ": "memo", "pflicht": True,
   "titel": "Diktat für den Montag",
   "meta": "9.2.2023 · 23.31 Uhr · Diktier-App, Kabine 9",
   "geraet": "iPhone · Sprachnotiz „Klinikum 4“",
   "audio": {"voice": "de-DE-ChristophNeural", "rate": "+2%", "filter": "memo",
     "text": "Notiz für den Text. Punkt eins: Beratervertrag Lass, Honorar eine Komma vier Millionen über zwei Jahre. Punkt zwei: Die Unterberatung heißt Taunus Projektberatung, Gesellschafterin ist die Schwester des Aufsichtsratsvorsitzenden. Punkt drei: Von jeder Rate gingen achtzehn Prozent weiter an eine Stiftung in Zug. Ich habe die Kontoauszüge. Ich habe die Mails. Ich habe Lass schriftlich, dass er die Zahlen kennt. Das reicht für Montag. Und es reicht für ihn."},
   "transkript": """<p>„Notiz für den Text. Punkt eins: Beratervertrag Lass, Honorar eine Komma vier Millionen über zwei Jahre. Punkt zwei: Die Unterberatung heißt Taunus Projektberatung, Gesellschafterin ist die Schwester des Aufsichtsratsvorsitzenden. Punkt drei: Von jeder Rate gingen achtzehn Prozent weiter an eine Stiftung in Zug. Ich habe die Kontoauszüge. Ich habe die Mails. Ich habe Lass schriftlich, dass er die Zahlen kennt. Das reicht für Montag. Und es reicht für ihn.“</p>
    <p class='q' style='color:#8b93aa'>Aufnahme 23.31.04, Dauer 1:04. Datei im Ordner „Klinikum“, nicht gesichert. Die Vertragskopien und der USB-Stick im Rucksack decken sich mit dem Diktat.</p>"""},

  {"nr": "04", "typ": "zeitung", "pflicht": False,
   "titel": "KONTEXT — Der Klinikdeal",
   "meta": "18. Januar 2023 · Wochenzeitung, Seite 9",
   "blatt": "KONTEXT",
   "datum": "18. Januar 2023",
   "headline": "Ein Klinikum, ein Berater, 1,4 Millionen",
   "sub": "Wie ein Gutachten den Verkauf vorbereitete — und wer daran verdiente",
   "body": """<p>Wien. Der Verkauf des Städtischen Klinikums an einen privaten Träger ist beschlossen; der Preis liegt nach unseren Informationen deutlich unter dem Verkehrswert. Vorbereitet wurde der Deal von der Beratungsgesellschaft Lass &amp; Partner.</p>
    <p>Der Berater Dr. Henning Lass sagte unserer Redaktion im Dezember: „Der Preis spiegelt den Sanierungsbedarf. Wer das anders sieht, kennt die Zahlen nicht.“</p>
    <p>Diese Zahlen liegen uns vor. Aus dem Honorar von 1,4 Millionen Euro flossen nach unseren Informationen rund 250.000 Euro an eine Unterberatungsfirma, deren Gesellschafterin die Schwester des Aufsichtsratsvorsitzenden ist. Weitere Zahlungen gingen an eine Stiftung mit Sitz in Zug.</p>
    <p>Lass wollte sich zu den Vorgängen nicht äußern. Die Stadt verweist auf das laufende Vergabeverfahren.</p>""",
   "transkript": """<p class='q' style='color:#6b5c45'>Der Artikel ist der erste Teil der Serie. Der zweite Teil — mit Kontoauszügen und Mailverkehr — sollte am Montag erscheinen. Verfasser: Roman Decker.</p>"""},

  {"nr": "05", "typ": "dokument", "pflicht": True,
   "titel": "Apotheke und Labor",
   "meta": "10.02.2023 · Auskünfte Apotheke Wien-Mitte und Rechtsmedizin",
   "behoerde": "Apotheke Wien-Mitte · Rechtsmedizin Hamburg",
   "datum": "10.02.2023, 16.20 Uhr",
   "headline": "Auskunft zu Digoxin-Verordnungen der Fahrgäste",
   "body": """<table>
      <tr><th>Person</th><th>Verordnung</th><th>Charge</th><th>Abgabe</th><th>Bestand</th></tr>
      <tr><td>Decker, Roman</td><td>keine</td><td>—</td><td>—</td><td>—</td></tr>
      <tr><td>Simic, Vera</td><td>keine Digoxin-Verordnung</td><td>—</td><td>—</td><td>—</td></tr>
      <tr><td>Wenzel, Karla</td><td>keine</td><td>—</td><td>—</td><td>—</td></tr>
      <tr><td>Renn, Tobias</td><td>keine</td><td>—</td><td>—</td><td>—</td></tr>
      <tr><td><strong>Lass, Henning</strong></td><td><strong>Digoxin 0,25 mg, 30 Stück</strong></td><td>DX-2271</td><td>3.2.2023</td><td><strong>21 Stück in der Röhre</strong></td></tr>
    </table>
    <p class="dnote">Im Glas A (Kabine 9) fanden sich Rückstände einer zerfallenen Tablette mit Lactose-Maisstärke-Füllstoff, wie er in Digoxin-Tabletten üblich ist. Blutspiegel 8,4 ng/ml entsprechen etwa neun bis zehn Tabletten; tödlich sind bereits sechs.</p>
    <span class="dokstamp">Auszug · Labor</span>"""},

  {"nr": "06", "typ": "dokument", "pflicht": False,
   "titel": "Bordkassen-Journal",
   "meta": "9./10.2.2023 · Wagen 22, Bistro",
   "behoerde": "ÖBB · Bordverkauf · Kasse 22-1",
   "datum": "10.02.2023",
   "headline": "Tagesjournal Kasse 22-1 (Auszug)",
   "body": """<table>
      <tr><th>Zeit</th><th>Artikel</th><th>Zahlung</th><th>Zuordnung</th></tr>
      <tr><td>22.10</td><td>1 × Single Malt 0,2 l</td><td>Karte ...4471</td><td>Kabine 8</td></tr>
      <tr><td>22.19</td><td>2 × Whisky, Theke</td><td>bar</td><td>—</td></tr>
      <tr><td>23.12</td><td>1 × Wasser</td><td>bar</td><td>—</td></tr>
      <tr><td>02.19</td><td>Inventurbuchung Getränke</td><td>—</td><td>Login Wenzel</td></tr>
      <tr><td>02.24</td><td>Inventurbuchung Getränke</td><td>—</td><td>Login Wenzel</td></tr>
    </table>
    <p class="dnote">Die Flasche aus dem 22.10-Umsatz wurde nicht in Kabine 8 gefunden, sondern in Kabine 9. Der Kellner erinnert sich an einen Herrn mit Aktenkoffer, der sie „für später“ mitnahm.</p>
    <span class="dokstamp">Auszug</span>"""}
 ]
}
