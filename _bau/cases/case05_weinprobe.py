# -*- coding: utf-8 -*-
CASE = {
 "nr": "05",
 "slug": "05_weinprobe",
 "titel": "Die Weinprobe",
 "untertitel": "Weingut Kranz, Ürzig an der Mosel · Samstag, 4. November 1978",
 "aktenzeichen": "3 Js 88/78",
 "dienststelle": "Kriminalpolizei Trier · Gendarmerie Bernkastel",
 "kicker2": "Todesfall Alois Kranz · Weingut Kranz",
 "stand": "05.11.1978, 09.00 Uhr",
 "stempel": "Vertraulich",
 "accent": "#6b1f33",
 "paper": "#f6efdc",
 "paper2": "#efe2c4",
 "jahr": "1978",
 "ort": "Ürzig an der Mosel",
 "teaser": "Ein Winzer liegt tot am Fuß seiner Kellertreppe. Alles sieht nach einem Sturz aus — bis der Gerichtsmediziner feststellt, dass die Rippen gebrochen sind, ohne dass es dabei geblutet hat.",
 "tags": ["Mosel", "Weinfälschung", "Thermograph", "6 Codes"],

 "auftrag": {
  "html": """<p style="margin-bottom:10px">Weingut Kranz, Ürzig an der Mosel, Samstagabend. Nach der Verkostung liegt Alois Kranz, 61, am Fuß der Kellertreppe, der Kopf auf dem Stein, neben ihm ein Eichenspund. Die Gendarmerie schreibt „Sturz“ ins Protokoll. Der Arzt, der am Sonntag aus Trier kommt, schreibt etwas anderes.</p>
    <p style="margin-bottom:10px">Sie haben: ein Kontrollbuch, ein Thermometer, das die Kellertür auf Rußpapier aufzeichnet, ein Fass, eine Handvoll Zeugen und eine Leiche, die zu spät gestürzt ist.</p>
    <p style="margin-bottom:0"><strong>Zwei Pflichtspuren:</strong> die Seite des Kontrollbuchs mit dem letzten Eintrag (Code 03) und der Durchschlag des Briefes, den Kranz am 3. November geschrieben hat (Code 05).</p>""",
  "fragen": [
   "Wann starb Alois Kranz — und welches Papier beweist es, unabhängig von jeder Aussage?",
   "Warum sehen die Rippenbrüche aus wie ein Sturz und sind doch keiner?",
   "Der Thermograph zeichnet eine Kellertür. Wann stand sie offen — und wer fehlte in dieser Zeit?",
   "Scherf sagt, er habe den Winzer um 22.40 Uhr noch gesehen. Prüfen Sie das an der Uhr."],
  "warn": "Alles, was zum Täter führt, steht in dieser Akte oder hinter einem ihrer Codes. Auf einem Weingut lügen viele — über Erträge, über Lagen, über Preise. Der Täter lügt über eine Uhrzeit."
 },

 "hergang": [
  "Samstag, 4. November 1978. Das Weingut Kranz in Ürzig, vierzehn Hektar, Steillage, seit 1898 in Familienbesitz. Um 19.30 Uhr beginnt die Verkostung des Jahrgangs 1977: acht Gäste aus Trier und Bernkastel, ein Weinhändler, ein Prüfer, die Familie. Es wird viel gesprochen und wenig gegessen.",
  "Gegen 21.40 Uhr gehen Alois Kranz und Hubert Scherf, Weinhändler aus Trier und seit zwanzig Jahren sein bester Abnehmer, in die Probierstube, „wegen der Papiere“. Um 22.40 Uhr kommt Scherf allein zurück und sagt: „Der Alois hat mir gerade zugeprostet, er kommt gleich.“ Um 23.25 Uhr findet der Küfermeister ihn im Gärkeller, am Fuß der Treppe, einen Eichenspund neben dem Kopf.",
  "Die Gendarmerie nimmt den Sturz auf, weil ein Winzer in seinem Keller stürzt, und weil niemand einen Grund hat, daran zu zweifeln. Der Gerichtsmediziner aus Trier zweifelt am Sonntagmorgen. Und in der Probierstube steht ein Kontrollbuch, dessen letzter Eintrag von 22.01 Uhr stammt — in der Handschrift des Toten. {{c:03}}"
 ],

 "plan": {
  "titel": "Das Weingut",
  "lede": "Erdgeschoss: Kaminzimmer, Probierstube, Küche, Flur, Kelterhalle, Hof. Darunter, über eine Steintreppe erreichbar, der Gärkeller mit den Fässern 1 bis 18. Die Kellertür ist die einzige Verbindung nach draußen.",
  "paper": "#f6efdc",
  "w": 680, "h": 350,
  "rooms": [
   {"l": "Kaminzimmer", "x": 40, "y": 30, "w": 110, "h": 80},
   {"l": "Probierstube", "x": 150, "y": 30, "w": 110, "h": 80, "fill": "#f1e2bd"},
   {"l": "Küche", "x": 40, "y": 110, "w": 110, "h": 60},
   {"l": "Flur", "x": 150, "y": 110, "w": 110, "h": 60},
   {"l": "Kelterhalle", "x": 280, "y": 30, "w": 210, "h": 140},
   {"l": "Hof", "x": 40, "y": 180, "w": 450, "h": 60, "fill": "#eee6d0"},
   {"l": "Gärkeller", "x": 40, "y": 260, "w": 310, "h": 70, "fill": "#e4dcc4"},
   {"l": "Treppe", "x": 350, "y": 260, "w": 60, "h": 70, "fill": "#dcd3b8"}],
  "gaps": [[150, 30, 150, 110], [260, 70, 280, 70], [150, 160, 190, 160]],
  "texts": [
   [95, 74, "Kaminzimmer", 12, "#4a3d2a"],
   [205, 74, "Probierstube", 12, "#4a3d2a"],
   [95, 146, "Küche", 12, "#4a3d2a"],
   [205, 146, "Flur", 12, "#4a3d2a"],
   [385, 104, "Kelterhalle", 15, "#4a3d2a"],
   [265, 214, "Hof · Fassprobe, Gäste ab 22.50", 12, "#4a3d2a"],
   [195, 300, "Gärkeller · Fässer 1–18", 13, "#4a3d2a"],
   [380, 300, "Treppe", 10, "#4a3d2a"]],
  "extras": """<g stroke="#6b1f33" stroke-width="1.2" fill="none">
      <path d="M150 110 L150 30" stroke-dasharray="4 3"/>
      <circle cx="120" cy="300" r="5"/><circle cx="160" cy="300" r="5"/><circle cx="200" cy="300" r="5"/>
    </g>
    <g font-family="Consolas,monospace" font-size="9" fill="#6b1f33">
      <text x="40" y="254">unter dem Wohnhaus · einzige Tür zum Hof</text>
      <text x="360" y="254">↓ 11 Stufen</text>
      <text x="505" y="60">Kelter presse</text>
    </g>
    <g stroke="#8a7a5a" stroke-width="1" fill="none" stroke-dasharray="2 4">
      <rect x="40" y="260" width="310" height="70"/>
    </g>
    <text x="560" y="300" font-family="Consolas,monospace" font-size="9" fill="#5c4f38">Gärkeller liegt 2,40 m tiefer</text>""",
  "caption": "Schematische Skizze. Die Kellertür zum Hof ist die einzige Verbindung; der Thermograph zeichnet ihre Öffnung auf."
 },

 "befund": {
  "lede": "Gärkeller und Probierstube, aufgenommen 23.40–02.15 durch die Gendarmerie Bernkastel, Amtshilfe Kriminalpolizei Trier.",
  "items": [
   ["B-1", "Alois Kranz lag am Fuß der Kellertreppe auf dem Rücken, Kopf auf der obersten Steinplatte des Bodens, Beine auf der untersten Stufe. Bekleidung: Wollweste, Hemd, Hausschuhe. Eine Kopfwunde hinter dem rechten Scheitelbein, stark blutend."],
   ["B-2", "Neben dem Kopf, 1,20 m entfernt: ein <strong>Eichenspund</strong>, 16 cm, konisch, mit eingebranntem Zeichen „K“. Am breiten Ende Blut und zwei Haare."],
   ["B-3", "Die Kellertreppe: elf Stufen, Sandstein, feucht. Auf der vierten und fünften Stufe eine <strong>breite Wischspur</strong>, wie von einem feuchten Sack. Am Treppenpfosten ein <strong>roter Wollfaden</strong>."],
   ["B-4", "Probierstube (Tür von innen nicht verschlossen): ein Tisch mit acht Gläsern, zwei geleerten Flaschen 1976er, ein umgestoßenes Glas, ein Federhalter, ein Kontrollbuch. Unter dem Tisch, auf der Diele, am Teppichrand: <strong>eingetrocknete Blutspritzer</strong>, fein, in einer Reihe."],
   ["B-5", "Der Teppich in der Probierstube hat an einer Ecke eine frische <strong>Ausfransung</strong>; ein Faden fehlt. Der Teppich ist rot."],
   ["B-6", "Auf dem Fensterbrett der Probierstube: drei Ersatzspunde aus Eichenholz, gleiche Machart, ohne Blut. Einer fehlt in der Reihe."],
   ["B-7", "Kontrollbuch, aufgeschlagen auf dem Tisch, letzter Eintrag: <strong>„4.11. — 22.01 — Fass 12 angeschlagen, 68 Grad Oechsle“</strong>, Handschrift Kranz, Federhalter daneben."],
   ["B-8", "Kellertür zum Hof: geschlossen, nicht verschlossen, Riegel unversehrt. Die Tür steht seit Jahren offen, weil der Hund im Hof liegt."],
   ["B-9", "An der Kleidung des Toten: Weinstein an den Knien, feuchte Erde am Rücken, kein Erdreich an den Händen. Die Hausschuhe: trocken, Sohlen sauber."],
   ["B-10", "Im Hof: ein Benz 200 D mit Trierer Kennzeichen, Wagenschlüssel steckt, Kofferraum leer, kein Blut."],
   ["B-11", "Scherfs Zimmer im Gästehaus: Reisetasche gepackt, Rechnungskopien, ein Notizbuch mit Fassnummern, die nicht zum Kontrollbuch passen. <span class='q'>(nachrichtlich)</span>"]
  ]
 },

 "obduktion": {
  "lede": "Dr. med. Hermann Kleist, Gerichtsmedizinisches Institut Trier, Sektion 5.11.1978, 11.00 Uhr.",
  "items": [
   ["O-1", "<strong>Todeszeit: 21.55 bis 22.20 Uhr.</strong> Mageninhalt (Abendessen 18.40, kaum entleert), Körpertemperatur, Totenstarre. „Mit dem Kontrollbuch und der Zeugenlage ist 22.05 bis 22.15 sehr wahrscheinlich.“"],
   ["O-2", "Todesursache: <strong>Schädelbruch mit epiduraler Blutung</strong> nach einem Schlag gegen den hinteren rechten Schädel. Die Wunde hat eine kantige, keilförmige Form — passend zu einem konischen Holzgegenstand."],
   ["O-3", "Der Schlag erfolgte von hinten oben, mit einer Hand geführt. Der Verstorbene stand, als er getroffen wurde; er ist nicht die Treppe hinuntergestürzt."],
   ["O-4", "<strong>Vier Rippenbrüche rechts (4. bis 7. Rippe), ohne jede Blutunterlaufung</strong> und ohne Reaktion des Gewebes. Diese Brüche sind <strong>nach dem Tod</strong> entstanden — beim Tragen oder Absetzen des Körpers."],
   ["O-5", "Abschürfungen an beiden Schulterblättern und am Beckenkamm, gleichmäßig, wie von einem Ziehen über eine raue Fläche. Keine Abwehrverletzungen an Händen und Armen."],
   ["O-6", "Blutgruppe A, kein Alkohol über 0,8 Promille, keine Krankheit, die einen Sturz erklärt. Alter 61, 1,78 m, 86 kg."]
  ]
 },

 "technik": {
  "lede": "Kontrollbuch, Thermograph, Labor, Zeugenausschnitte.",
  "items": [
   ["K-1", "<strong>Kontrollbuch des Weinguts</strong> (Führung seit 1962, Handschrift Kranz): letzter Eintrag 4.11., 22.01 Uhr, Fass 12 angeschlagen. Alle Einträge davor in derselben Handschrift, alle mit Uhrzeit. Die Seite liegt hinter Code 03. {{c:03}}"],
   ["K-2", "<strong>Thermograph im Gärkeller</strong> (Rußpapier, Wochenblatt, Antrieb Uhrwerk): Die Kurve zeigt um <strong>23.12 Uhr einen Sprung um 4,5 Grad</strong>, für etwa vier Minuten, dann Rückkehr. Der Kellermeister bestätigt: In dieser Zeit stand die Kellertür zum Hof offen. Das Blatt liegt hinter Code 06. {{c:06}}"],
   ["K-3", "<strong>Labor Trier:</strong> Am rechten Hemdärmel von Hubert Scherf, in der Manschettenfalte, fünf feine Blutspritzer — menschliches Blut der <strong>Gruppe A</strong>. Kranz hatte Gruppe A, Scherf Gruppe 0."],
   ["K-4", "<strong>Weinproben:</strong> Die Weinprüfstelle Trier hat am 24.10. Proben erhalten, die als „Ürziger Würzgarten“ deklariert waren. Das Gutachten vom 30.10. ergibt: einfache Lage, nicht Würzgarten. Absender der Proben: Weingut Kranz. {{c:02}}"],
   ["K-5", "<strong>Handschriftenvergleich:</strong> Der Brief vom 3.11. an die Weinprüfstelle ist von Kranz geschrieben und unterschrieben (Durchschlag im Kontrollbuch gefunden). {{c:05}}"],
   ["K-6", "<strong>Spurensicherung:</strong> Faden am Treppenpfosten: rotes Schurwollgarn, identisch mit dem Teppich der Probierstube (Ausfransung B-5). Blutspritzer unter dem Teppich der Probierstube: Gruppe A."],
   ["K-7", "<strong>Fass 12:</strong> Der Spund in der Leichenumgebung trägt das Zeichen „K“ wie alle Hausspunde, nicht die Nummer eines Fasses. Fass 12 steht unversehrt, angeschlagen, der Spund steckt."],
   ["K-8", "<strong>Zeugen:</strong> Alle acht Gäste bestätigen, dass Scherf um 22.40 in die Probierstube zurückkehrte und sagte, Kranz habe ihm zugeprostet. Alle bestätigen, dass Scherf von 23.05 bis 23.20 nicht in der Kelterhalle war."],
   ["K-9", "<strong>Funkmitschnitt der Gendarmerie</strong>, Kanal 4, 23.38 Uhr: „Ürzig, Weingut Kranz, Toter im Gärkeller. Winzer, 61. Sieht nach Sturz aus.“ Der Mitschnitt liegt hinter Code 01. {{c:01}}"],
   ["K-10", "<strong>Presse:</strong> Der „Trierische Volksfreund“ meldet am 6.11. den Tod „eines der letzten Steillagen-Winzer“ und schreibt „Sturz“. {{c:04}}"]
  ]
 },

 "verdacht": {
  "lede": "Fünf Menschen mit einem Grund. Vier davon standen zur Tatzeit an Orten, die sich belegen lassen. Einer stand an einem Ort, den es zu dieser Uhrzeit nicht gab.",
  "keys": ["scherf", "anna", "josef", "vera", "roth"],
  "taeter_key": "scherf",
  "nudges": {
   "anna": "Frau Kranz war von 22.00 bis 22.30 mit den Gästen im Kaminzimmer und ab 22.50 in der Kelterhalle, sichtbar für acht Personen. Sie erbt das Gut — sie hat es nicht gebraucht, ihren Vater dafür zu töten.",
   "josef": "Der Neffe saß von 22.05 bis 23.40 im „Moselblick“ im Ort, sechs Zeugen, eine Zeche. Der Wirt erinnert sich, weil Josef seinen Verlust beim Kartenspiel beklagte.",
   "vera": "Frau Kranz war die ganze Nacht bei den Gästen: sie hat eingeschenkt, sie hat den Kuchen gebracht, sie hat um 23.00 nach ihrem Bruder gerufen, als er nicht kam. Acht Zeugen, keine Lücke.",
   "roth": "Der Prüfer hat um 22.30 Uhr das Haus verlassen, wie der Chauffeur und der Pförtner bestätigen. Er hatte ein Motiv, aber er hatte keinen Zugang: Die Probierstube liegt im ersten Stock, der Keller darunter, und er war 40 Kilometer entfernt."
  },
  "cards": [
   {"name": "Hubert Scherf", "role": "Weinhändler", "age": "55",
    "intro": "Weinhändler aus Trier, seit zwanzig Jahren Abnehmer des Weinguts, etwa 40.000 Liter im Jahr. Verheiratet, zwei Töchter, wohnt in Trier-Nord. Übernachtet als Gast im Gästehaus.",
    "motive": "Die Weinprüfstelle hatte Proben untersucht, die als „Ürziger Würzgarten“ deklariert waren und aus einer einfachen Lage stammten — verkauft über Scherf. Kranz wollte am Montag aussagen. Für Scherf bedeutete das: Zulassung weg, Verträge weg, Verfahren. {{c:05}}",
    "quote": "„Um Viertel vor zehn bin ich in die Probierstube gegangen, wir haben die Papiere angesehen. Um zwanzig nach zehn bin ich zurück zu den Gästen, der Alois hat mir zugeprostet und gesagt, er kommt gleich. Danach war ich bei den Gästen, bis wir in die Kelterhalle gegangen sind. Ich habe ihn nicht tot gesehen. Ich habe ihn nicht angerührt.“ ",
    "quote_src": "Vernehmung 5.11., 02.40 Uhr",
    "notes": "Blutspritzer der Gruppe A in der Manschettenfalte seines rechten Hemdärmels (K-3). Um 23.05 bis 23.20 war er nicht in der Kelterhalle — er sagt, am Wagen. Der Thermograph zeigt um 23.12 eine offene Kellertür."},

   {"name": "Anna Kranz", "role": "Tochter", "age": "32",
    "intro": "Älteste Tochter, Kellermeisterin, führt seit dem Tod der Mutter 1975 den Betrieb. Hat die Abfüllung modernisiert, gegen den Willen des Vaters. Sie wird das Gut erben.",
    "motive": "Der Streit um die Modernisierung: Anna wollte Edelstahl und Kühlung, der Vater blieb bei Holz und alten Fässern. Sie hätte das Gut ohnehin geerbt — und sie wusste, dass er ihr im Weg stand.",
    "quote": "„Ich war ab zehn Uhr mit den Gästen im Kaminzimmer, dann in der Kelterhalle. Um Viertel vor elf habe ich nach ihm gerufen, weil er nicht kam, ich habe gedacht, er ist im Keller und schläft wieder über den Büchern. Ich habe ihn nicht gesucht. Ich hätte suchen sollen.“ ",
    "quote_src": "Vernehmung 5.11., 00.20 Uhr",
    "notes": "Von 22.00 bis 22.30 im Kaminzimmer, von 22.50 bis 23.30 in der Kelterhalle, acht Zeugen. Kein Blut an Kleidung oder Händen. Sie hat das Kontrollbuch nicht angefasst (Handschriftvergleich)."},

   {"name": "Josef Kranz", "role": "Neffe", "age": "26",
    "intro": "Neffe des Toten, Winzerlehrling im dritten Jahr, arbeitet im Betrieb. Spielt Karten, hat Schulden beim Wirt und bei einem Geldverleiher in Wittlich.",
    "motive": "Er hoffte auf den Hof, wenn Anna das Gut nicht übernimmt; der Onkel hatte ihm im September gesagt, er solle „sich einen anderen Beruf suchen“. 3.200 Mark Schulden.",
    "quote": "„Ich war im Moselblick, ich war die ganze Nacht im Moselblick. Ich hatte Karten, ich hatte Bier, ich hatte keinen Grund, nach Hause zu gehen. Fragen Sie den Wirt, fragen Sie die anderen.“ ",
    "quote_src": "Vernehmung 5.11., 01.30 Uhr",
    "notes": "Wirt und fünf Gäste bestätigen: Josef war von 22.05 bis 23.40 im Lokal, ohne Unterbrechung. Er hatte kein Auto (Fahrrad), der Weg zum Gut dauert 25 Minuten. Keine Blutspuren."},

   {"name": "Vera Kranz", "role": "Schwester", "age": "58",
    "intro": "Schwester des Toten, führt den Haushalt, wohnt im Seitenflügel. Nie verheiratet. Sie hat den Haushalt seit dem Tod der Schwägerin geführt.",
    "motive": "Ihr Wohnrecht im Seitenflügel war an ihren Bruder gebunden. Anna hatte angedeutet, sie wolle das Haus umbauen. Vera hätte ihr Zuhause verloren.",
    "quote": "„Ich habe die ganze Nacht eingeschenkt. Ich war im Kaminzimmer, ich war in der Kelterhalle, ich habe um elf nach ihm gerufen. Ich habe die Treppe nicht gesehen, ich gehe da nicht runter, ich habe Angst vor dem Keller.“ ",
    "quote_src": "Vernehmung 5.11., 01.10 Uhr",
    "notes": "Acht Zeugen bestätigen ihre Anwesenheit ohne Lücke. Sie trägt Hausschuhe, die Treppe zum Keller ist feucht; ihre Sohlen sind trocken. Kein Blut."},

   {"name": "Dr. Emil Roth", "role": "Weinprüfer", "age": "52",
    "intro": "Prüfer der Weinprüfstelle Trier, seit 1972 im Amt. Hat die Proben vom 24.10. untersucht und das Gutachten vom 30.10. unterschrieben.",
    "motive": "Er hatte die falsch deklarierten Proben durchgewinkt — aus Zeitmangel, wie er sagt. Kranz wollte ihn am Montag im Ausschuss dazu befragen. Ein Bericht hätte seine Stelle gekostet.",
    "quote": "„Ich war bis halb elf bei der Verkostung, dann hat mich der Fahrer nach Trier gebracht. Ich war die ganze Nacht zu Hause, meine Frau kann es bestätigen. Ich habe mit dem Toten gesprochen, ja — ich habe ihm gesagt, dass sein Gutachten nicht stimmen kann. Das ist mein Beruf.“ ",
    "quote_src": "Vernehmung 5.11., 03.20 Uhr",
    "notes": "Der Chauffeur der Prüfstelle bestätigt die Abfahrt um 22.30 und die Ankunft in Trier um 23.15. Die Ehefrau bestätigt die Nacht. Am Fahrzeug kein Blut, an der Kleidung nichts. Er hat ein Motiv und ein Alibi."}
  ]
 },

 "zeuge": {
  "name": "Klaus Behnke", "rolle": "Klaus Behnke, 44, Küfermeister des Weinguts seit 1968. Kein Verdächtiger: er war zur Tatzeit bei den Gästen in der Kelterhalle und hat um 23.25 Uhr die Leiche gefunden, als er die Gärung kontrollieren wollte.",
  "quote": """„Ich habe um halb sieben Uhr abends die Fässer aufgelegt, der 77er stand gut, der 76er war ruhig. Um Viertel vor elf haben wir in der Halle gestanden und geredet, der Herr Scherf war nicht da, er hat gesagt, er holt den Mantel aus dem Wagen.<br><br>
    Um fünf nach elf bin ich in den Keller, weil Fass 12 ein bisschen zu warm stand. Da liegt er unten an der Treppe, der Kopf auf dem Stein, und ich habe erst gedacht, er ist gefallen. Dann habe ich das Blut gesehen und den Spund, und ich habe geschrien wie ein Kind.<br><br>
    Und eines sage ich Ihnen als Küfer: Ein Spund von uns hat ein Zeichen, keine Nummer. Wer von einem Fass spricht, kennt keine Spunde.“ """,
  "src": "Vernehmung 5.11., 01.50 Uhr"
 },

 "zeit": {
  "lede": "Uhrzeiten aus dem Kontrollbuch, dem Thermographen und den Zeugenaussagen. Was nur jemand behauptet, steht ganz unten.",
  "rows": [
   ["18.40", "Abendessen im Kaminzimmer, Familie und Gäste.", "Vera Kranz, Gäste"],
   ["19.30", "Beginn der Verkostung des Jahrgangs 1977.", "Gästeliste"],
   ["21.40", "Kranz und Scherf gehen in die Probierstube, \"wegen der Papiere\".", "Anna Kranz, Gäste"],
   ["22.00", "Anna geht zu den Gästen ins Kaminzimmer zurück.", "Gäste"],
   ["22.01", "<strong>Letzter Eintrag im Kontrollbuch</strong>: Fass 12, 68 Grad Oechsle, Handschrift Kranz.", "Kontrollbuch (Code 03)"],
   ["22.05", "Frühester Todeszeitpunkt laut Obduktion.", "Obduktion (O-1)"],
   ["22.15", "Spätester wahrscheinlicher Todeszeitpunkt.", "Obduktion (O-1)"],
   ["22.20", "Spätester Todeszeitpunkt laut Obduktion.", "Obduktion (O-1)"],
   ["22.25", "Anna ruft nach dem Vater, keine Antwort, sie denkt, er schläft über den Büchern.", "Anna Kranz"],
   ["22.40", "Scherf kommt allein zu den Gästen zurück: \"Der Alois hat mir gerade zugeprostet.\"", "acht Gäste (K-8)"],
   ["22.50", "Die Gäste gehen in die Kelterhalle, um die Presse zu sehen.", "Gäste"],
   ["23.05", "Scherf verlässt die Kelterhalle, angeblich um den Mantel aus dem Wagen zu holen.", "Gäste (K-8)"],
   ["23.12", "<strong>Kellertür steht offen — der Thermograph springt um 4,5 Grad.</strong>", "Thermograph (Code 06)"],
   ["23.16", "Tür wieder geschlossen, Kurve fällt zurück.", "Thermograph (Code 06)"],
   ["23.20", "Scherf ist zurück in der Kelterhalle, Mantel über dem Arm.", "Gäste"],
   ["23.25", "Behnke findet die Leiche am Fuß der Treppe.", "Behnke"],
   ["23.35", "Gendarmerie Bernkastel trifft ein, nimmt den Sturz auf.", "Gendarmerieprotokoll"],
   ["23.40", "Der Gendarm notiert: \"Kein Fremdverschulden ersichtlich.\"", "Gendarmerieprotokoll"],
   ["06.10", "Dr. Kleist aus Trier wird verständigt.", "Telefonnotiz"],
   ["11.00", "Sektion in Trier: postmortale Rippenbrüche.", "Obduktion (O-4)"],
   ["02.40", "Scherf wird vernommen, gibt an, Kranz um 22.40 zugeprostet bekommen zu haben.", "Vernehmung"],
   ["09.00", "Aktenlage liegt vor.", "Kriminalpolizei Trier"]
  ],
  "claims": [
   ["22.40", "Scherf will Kranz in der Probierstube lebend gesehen haben — nach der Obduktion war er zu diesem Zeitpunkt mindestens zwanzig Minuten tot."],
   ["23.05–23.20", "Scherf will am Wagen gewesen sein, um den Mantel zu holen. Der Kofferraum war leer, der Mantel lag im Flur."]
  ]
 },

 "hinweise": [
  ["Hinweis 1 — Papier", "Das Kontrollbuch ist die einzige Uhr, die in dieser Nacht geschrieben wurde, von der Hand des Toten. Sie sagt 22.01. Die Obduktion sagt 21.55 bis 22.20. Damit haben Sie einen Zeitraum von Minuten — und eine Lüge, die zwanzig Minuten zu spät kommt."],
  ["Hinweis 2 — Rippen", "Ein Sturz bricht Rippen, und ein gebrochenes Rippenfell blutet. Wenn die Rippen gebrochen sind, ohne dass es blutet, ist der Mann nicht gestürzt — er wurde getragen. Fragen Sie sich: Wer trägt einen Toten eine Treppe hinunter, und warum?"],
  ["Hinweis 3 — Faden", "Am Treppenpfosten hängt ein roter Wollfaden, und der Teppich in der Probierstube hat an einer Ecke eine frische Ausfransung. Der Tote hatte Hausschuhe an, keine Stiefel. Wer hat den Teppich berührt?"],
  ["Hinweis 4 — Thermograph", "Der Thermograph zeichnet keine Personen, nur Temperatur. Aber er zeichnet die Kellertür: um 23.12 steht sie vier Minuten offen. Prüfen Sie, wer in diesen vier Minuten nicht dort war, wo er hingehörte. Die Kurve liegt hinter Code 06."],
  ["Hinweis 5 — Blut", "Der Täter hat an Blut gedacht — an der Kleidung des Toten. Er hat nicht an seine eigene Manschette gedacht. Die fünf Spritzer sind Gruppe A. Kranz hatte A, der Träger der Manschette hat 0."]
 ],

 "loesung": {
  "taeter": "Hubert Scherf",
  "bestaetigung": "Richtig. Aber begründen Sie es mit dem Papier, nicht mit dem Gefühl: Kontrollbuch, Rippen, Thermograph, Manschette.",
  "steps": [
   "<strong>Die Tatzeit.</strong> Die Obduktion nennt 21.55 bis 22.20, wahrscheinlich 22.05 bis 22.15. Das Kontrollbuch endet um 22.01 mit einem Eintrag in Kranz' Handschrift. Der Schlag fiel also zwischen 22.01 und 22.20 — in der Zeit, in der Kranz und Scherf allein in der Probierstube waren.",
   "<strong>Kein Sturz.</strong> Der Schädelbruch ist keilförmig, von hinten oben, im Stehen. Vier Rippen sind gebrochen, ohne Blutunterlaufung, ohne Gewebereaktion: postmortal. Dazu Abschürfungen an beiden Schulterblättern und am Beckenkamm, wie von einem Ziehen. Der Mann ist nicht die Treppe gefallen. Er wurde getragen oder gezogen und am Fuß der Treppe abgelegt.",
   "<strong>Die Waffe.</strong> Der Eichenspund neben dem Kopf ist ein Hausspund mit dem Zeichen „K“, wie alle Spunde des Weinguts — kein Fassspund, kein Nummernzeichen. Er stammt aus der Reihe der Ersatzspunde, die auf dem Fensterbrett der Probierstube lag: drei lagen dort, einer fehlt (B-6).",
   "<strong>Die Spur des Transports.</strong> Am Treppenpfosten hing ein roter Wollfaden, identisch mit dem Teppich der Probierstube, der an einer Ecke frisch ausgefranst ist. Die Wischspur auf der vierten und fünften Stufe ist breit und feucht. Der Tote hatte Hausschuhe an, und die waren trocken.",
   "<strong>Das Alibi und die Uhr.</strong> Scherf sagt, er habe Kranz um 22.40 in der Probierstube lebend gesehen und ihm sei zugeprostet worden. Zu diesem Zeitpunkt war Kranz seit mindestens zwanzig Minuten tot. Und der Thermograph zeigt um 23.12 einen Sprung: Die Kellertür stand vier Minuten offen — genau in der Zeit, in der Scherf angeblich am Wagen war und die Kellertür doch geschlossen bleiben sollte.",
   "<strong>Das Motiv.</strong> Die Weinprüfstelle hatte Proben untersucht, die als „Ürziger Würzgarten“ deklariert waren und aus einer einfachen Lage stammten; geliefert über Scherf. Kranz hatte den Durchschlag am 3. November geschrieben und wollte am Montag aussagen. Für Scherf bedeutete dieser Montag nicht Strafe, sondern das Ende seiner Zulassung.",
   "<strong>Der Beweis am Ärmel.</strong> In der Manschettenfalte von Scherfs rechtem Hemdärmel sitzen fünf feine Blutspritzer — menschliches Blut der Gruppe A. Kranz hatte A, Scherf 0. Wer einen Schlag führt, der eine Kopfwunde reißt, trägt Spritzer an der Manschette. Er hat den Mantel wechseln lassen, das Hemd nicht."
  ],
  "hergang": "Um 21.40 gehen Kranz und Scherf in die Probierstube, weil Kranz die Zahlen sehen will: die Proben, das Gutachten, die Deklaration. Er schreibt um 22.01 noch den Eintrag ins Kontrollbuch, dann legt er den Federhalter hin und sagt, was er am Montag sagen wird. Scherf nimmt den Ersatzspund vom Fensterbrett und schlägt einmal zu. Kranz fällt, schlägt mit dem Kopf auf die Diele, und Scherf steht in einem Raum mit einer Leiche und einem offenen Fenster zur Nacht. Er macht das, was ein Kaufmann macht: Er denkt an die Erklärung. Er zieht den Körper über den Teppich zur Kellertreppe, die elf Stufen hinunter, und legt ihn so hin, dass es aussieht, als sei er gefallen. Dann geht er zu den Gästen, um 22.40, und sagt den Satz, der ihn später überführt: Der Alois hat mir gerade zugeprostet. Um 23.05 geht er noch einmal, angeblich zum Wagen, und öffnet die Kellertür, um die Spuren zu prüfen — vier Minuten, die ein Thermograph auf Rußpapier zeichnet. Um 23.20 steht er wieder in der Kelterhalle, den Mantel über dem Arm, den er aus dem Flur geholt hat.",
  "warum_nicht": [
   ["Anna Kranz", "Von 22.00 bis 22.30 im Kaminzimmer, von 22.50 bis 23.30 in der Kelterhalle, acht Zeugen. Kein Blut, keine Handschrift im Kontrollbuch. Sie erbt das Gut — sie hätte nur abwarten müssen."],
   ["Josef Kranz", "Von 22.05 bis 23.40 im Lokal im Ort, sechs Zeugen, Wirt mit Zeche. Ohne Auto, 25 Minuten Fußweg. Für die Tatzeit hat er ein volles Alibi."],
   ["Vera Kranz", "Die ganze Nacht bei den Gästen, beim Einschenken, beim Kuchen, beim Rufen nach dem Bruder. Acht Zeugen, keine Lücke. Sie hat den Keller nicht betreten, ihre Hausschuhe sind trocken."],
   ["Dr. Emil Roth", "Um 22.30 abgefahren, 23.15 in Trier, bestätigt vom Chauffeur und von der Ehefrau. Er hatte ein Motiv und ein Alibi — und 40 Kilometer zwischen sich und der Treppe."]
  ],
  "fehler": "Scherf hat an die Uhrzeit gedacht — er hat sich ein Alibi gebaut, das zwanzig Minuten zu spät kam. Er hat an den Körper gedacht — er hat ihn die Treppe hinuntergebracht. Er hat an die Waffe gedacht — er hat den Spund liegen lassen, weil ein Spund am Fuß einer Kellertreppe nicht auffällt. Er hat nicht an seine Manschette gedacht. Und er hat nicht gewusst, dass ein Thermograph in seinem Keller seit Jahren jede Öffnung der Tür auf Rußpapier schreibt.",
  "schluss": "Diese Akte ist vollständig: ein Kontrollbuch mit 22.01, vier Rippen ohne Blut, ein Faden am Pfosten, ein Sprung in einer Kurve um 23.12 und fünf Spritzer der Gruppe A in einer Manschette. Kein Indiz ist Zierrat."
 },

 "codes": [
  {"nr": "01", "typ": "funk", "pflicht": False,
   "titel": "Gendarmeriefunk",
   "meta": "4.11.1978 · 23.38 Uhr · Kanal 4",
   "geraet": "Gendarmerie Bernkastel · FuG 7",
   "kanal": "4",
   "log": """<div class="frow"><b>23.38</b> <span>„Bernkastel an Streife 2, kommen.“</span></div>
    <div class="frow"><b>23.38</b> <span>„Streife 2, höre.“</span></div>
    <div class="frow"><b>23.39</b> <span>„Ürzig, Weingut Kranz, Toter im Gärkeller. Winzer, 61. Sieht nach Sturz aus. Arzt aus Trier anfordern.“</span></div>
    <div class="frow"><b>23.40</b> <span>„Verstanden. Arzt wird verständigt. Sichert die Örtlichkeit.“</span></div>
    <div class="frow"><b>23.41</b> <span>„Streife 2, verstanden.“</span></div>""",
   "audio": {"voice": "de-DE-JanNeural", "rate": "+1%", "filter": "funk",
     "text": "Bernkastel an Streife zwei, kommen. ... Streife zwei, höre. ... Ürzig, Weingut Kranz, Toter im Gärkeller. Winzer, einundsechzig. Sieht nach Sturz aus. Arzt aus Trier anfordern. ... Verstanden. Arzt wird verständigt. Sichert die Örtlichkeit."},
   "transkript": """<p class='q' style='color:#8fb08a'>Funkmitschnitt der Gendarmerie Bernkastel, Kanal 4, 23.38 bis 23.41 Uhr. Streife 2 war um 23.35 am Weingut eingetroffen.</p>
    <p>Der Beamte notiert im Protokoll: „Kein Fremdverschulden ersichtlich. Verstorbener ist offenbar die Kellertreppe hinabgestürzt.“ Diese Einschätzung wird am Sonntagmorgen durch die Sektion widerlegt.</p>"""},

  {"nr": "02", "typ": "dokument", "pflicht": False,
   "titel": "Weinprüfstelle · Gutachten",
   "meta": "30. Oktober 1978 · Trier",
   "behoerde": "Weinprüfstelle Trier · Abteilung Analyse",
   "datum": "30.10.1978",
   "headline": "Untersuchungsbefund zu drei Proben „Ürziger Würzgarten“",
   "body": """<p><strong>Probenahme:</strong> 24. Oktober 1978, eingeliefert durch das Weingut Kranz, Ürzig. Drei Flaschen, deklariert als „Ürziger Würzgarten Riesling Auslese“.</p>
    <p><strong>Befund:</strong> Die Proben entsprechen in Säure, Mostgewicht und Sensorik einer einfachen Lagenqualität, nicht der deklarierten Steillage. Die Abweichung ist deutlich und nicht durch Jahrgangseinflüsse zu erklären.</p>
    <p><strong>Herkunft:</strong> Nach Rückfrage bei den abgebenden Betrieben stammen die Flaschen aus einer Sammelpartie der Weinhändler <strong>Scherf &amp; Co., Trier</strong>, die unter der Deklaration „Ürziger Würzgarten“ im Handel war.</p>
    <p><strong>Empfehlung:</strong> Prüfungsverfahren einleiten; Anhörung des Händlers. <em>Termin: Montag, 6. November 1978, 10.00 Uhr, Prüfungsausschuss.</em></p>
    <span class="dokstamp">Befund</span>"""},

  {"nr": "03", "typ": "dokument", "pflicht": True,
   "titel": "Kontrollbuch · letzte Seite",
   "meta": "4. November 1978 · Weingut Kranz",
   "behoerde": "Weingut Kranz, Ürzig · Kellerbuch",
   "datum": "4.11.1978",
   "headline": "Kellerkontrolle · Jahrgang 1977/78",
   "body": """<table>
      <tr><th>Datum</th><th>Zeit</th><th>Fass</th><th>Bemerkung</th></tr>
      <tr><td>4.11.</td><td>18.55</td><td>9</td><td>umgezogen, trüb, Schwefel gegeben</td></tr>
      <tr><td>4.11.</td><td>19.20</td><td>14</td><td>ruhig, Säure 7,8</td></tr>
      <tr><td>4.11.</td><td>20.35</td><td>3</td><td>nachgegärt, 12 Grad</td></tr>
      <tr><td><strong>4.11.</strong></td><td><strong>22.01</strong></td><td><strong>12</strong></td><td><strong>angeschlagen, 68 Grad Oechsle — H. Scherf anwesend</strong></td></tr>
    </table>
    <p class="dnote">Einträge von Alois Kranz, Federhalter, keine Korrekturen. Der Eintrag von 22.01 ist der letzte im Buch. Die nächste Seite ist leer; ein Eintrag vom 5.11. fehlt, weil der Keller an diesem Tag nicht mehr kontrolliert wurde.</p>
    <span class="dokstamp">Seite 211</span>"""},

  {"nr": "04", "typ": "zeitung", "pflicht": False,
   "titel": "Trierischer Volksfreund",
   "meta": "6. November 1978 · Lokalteil",
   "blatt": "Trierischer Volksfreund",
   "datum": "6. November 1978",
   "headline": "Winzer starb im Keller",
   "sub": "Ürzig — Trauer um Alois Kranz, einen der letzten Steillagen-Winzer",
   "body": """<p>Ürzig. Die Trauergemeinde füllte am Sonntag die Kirche St. Maternus. Alois Kranz, 61, Winzer aus Ürzig, ist in der Nacht zum Sonntag im Gärkeller seines Weinguts gestorben. Die Gendarmerie geht von einem Sturz aus.</p>
    <p>Kranz führte den Betrieb in vierter Generation, vierzehn Hektar, fast ausschließlich Steillage. Er galt als eigenwillig und als einer der wenigen, die dem Jahrgang 1971 noch nachtrauern.</p>
    <p>Seine Tochter Anna führt den Betrieb seit dem Tod der Mutter 1975. „Er hat jeden Tag im Keller gestanden“, sagte sie. „Er wäre nirgends anders gestorben.“</p>
    <p>Die Beisetzung findet am Dienstag statt. Der Betrieb wird vorerst weitergeführt.</p>""",
   "transkript": """<p class='q' style='color:#6b5c45'>Der Bericht erscheint zwei Tage nach dem Tod. Die Sektion vom 5.11. ist zu diesem Zeitpunkt noch nicht abgeschlossen; die Zeitung schreibt „Sturz“.</p>"""},

  {"nr": "05", "typ": "brief", "pflicht": True,
   "titel": "Durchschlag · Brief an die Prüfstelle",
   "meta": "3. November 1978 · Durchschlag im Kontrollbuch",
   "absender": "Weingut Kranz, Ürzig · A. Kranz",
   "datum": "3.11.1978",
   "body": """<p style="text-align:right;margin-bottom:22px">Ürzig, den 3. November 1978</p>
    <p>An die<br>Weinprüfstelle Trier<br>Abteilung Analyse</p>
    <p style="margin-top:22px">Sehr geehrte Herren,</p>
    <p>auf Ihre Nachricht vom 30. Oktober komme ich zurück. Ich habe die drei Flaschen, die Sie untersucht haben, nicht selbst abgefüllt. Sie stammen aus der Partie, die ich im Mai an die Weinhändler Scherf &amp; Co., Trier, geliefert habe — und zwar aus der einfachen Lage, nicht aus dem Würzgarten. Die Etiketten, die auf diesen Flaschen kleben, sind nicht die meinen.</p>
    <p>Ich habe das in den letzten Wochen geprüft und kann es belegen: Lieferschein vom 14. Mai, Fassnummern 3 bis 7, Mostgewicht 68. Die Nummern stehen in meinem Kellerbuch und in den Papieren, die Herr Scherf bei der Verkostung vergessen hat.</p>
    <p>Ich bitte um einen Termin im Ausschuss und um die Anhörung des Händlers. Am Montag, dem 6. November, stehe ich zur Verfügung.</p>
    <p style="margin-top:26px">Mit freundlichem Gruß</p>
    <p><em>A. Kranz</em></p>
    <p class="q" style="color:#8b7a62;font-family:Consolas,monospace;font-size:10px;margin-top:18px">Durchschlag, gefunden im Kontrollbuch, Seite 210. Original bei der Weinprüfstelle Trier, Eingang 4.11.1978.</p>"""},

  {"nr": "06", "typ": "foto", "pflicht": False,
   "titel": "Thermograph-Blatt",
   "meta": "4./5. November 1978 · Gärkeller",
   "asservat": "Asservat 6 · Rußpapier, Wochenblatt",
   "datum": "Foto: 5.11.1978",
   "body": """<svg viewBox="0 0 340 170" role="img" aria-label="Skizze Thermograph">
      <rect x="0" y="0" width="340" height="170" fill="#efe6d4"/>
      <g stroke="#b8a98a" stroke-width="1">
        <path d="M30 30 L310 30 M30 66 L310 66 M30 102 L310 102 M30 138 L310 138"/>
      </g>
      <g stroke="#4b3f2f" stroke-width="1">
        <path d="M30 138 L30 30 M30 138 L310 138"/>
      </g>
      <path d="M30 96 L96 96 L118 92 L150 93 L168 91 L200 90 L214 60 L222 58 L230 88 L262 88 L300 87"
            fill="none" stroke="#6b1f33" stroke-width="2"/>
      <g stroke="#6b1f33" stroke-width="1" stroke-dasharray="3 3">
        <path d="M210 30 L210 150"/><path d="M232 30 L232 150"/>
      </g>
      <text x="221" y="24" text-anchor="middle" font-family="Consolas,monospace" font-size="10" fill="#6b1f33">23.12 – 23.16</text>
      <text x="40" y="24" font-family="Consolas,monospace" font-size="9" fill="#5c4f38">11 °C</text>
      <text x="40" y="62" font-family="Consolas,monospace" font-size="9" fill="#5c4f38">10 °C</text>
      <text x="40" y="98" font-family="Consolas,monospace" font-size="9" fill="#5c4f38">9 °C</text>
      <text x="40" y="134" font-family="Consolas,monospace" font-size="9" fill="#5c4f38">8 °C</text>
      <text x="170" y="162" text-anchor="middle" font-family="Consolas,monospace" font-size="9" fill="#5c4f38">Rußpapier · Wochenblatt · Antrieb Uhrwerk</text>
    </svg>
    <p class="dnote">Der Sprung um 4,5 Grad zwischen 23.12 und 23.16 Uhr entspricht einer geöffneten Kellertür bei 6 Grad Außentemperatur. Der Küfermeister bestätigt, dass die Tür in dieser Zeit offen stand.</p>"""}
 ]
}
