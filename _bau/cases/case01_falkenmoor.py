# -*- coding: utf-8 -*-
CASE = {
 "nr": "01",
 "slug": "01_falkenmoor",
 "titel": "Der Fall Falkenmoor",
 "untertitel": "Tod im Arbeitszimmer · Gut Falkenmoor, Lüneburger Heide · Freitag, 11. November 1994",
 "aktenzeichen": "4 Js 118/94",
 "dienststelle": "Kriminalpolizei Soltau",
 "kicker2": "Todesfall Konrad Voss · Gut Falkenmoor",
 "stand": "12.11.1994, 08.00 Uhr",
 "stempel": "Geheim",
 "accent": "#8e2118",
 "paper": "#f5eddc",
 "paper2": "#efe4cc",
 "jahr": "1994",
 "ort": "Lüneburger Heide",
 "teaser": "Ein Sturm, ein erschlagener Gutsherr, eine offene Schublade mit Geld darin und eine Terrassentür, die von innen verriegelt ist. Fünf Gäste, vier Alibis.",
 "tags": ["Landgut", "Sturm", "Inszenierter Raub", "6 Codes"],

 "auftrag": {
  "html": """<p style="margin-bottom:10px">Sie übernehmen die Akte am Sonnabendmorgen von der Nachtstreife. Das Haus ist versiegelt, die Gäste bleiben über das Wochenende. Ein Geständnis gibt es nicht. Sie haben: ein Zimmer, eine Uhr, einen Wetterbericht — und fünf Aussagen, von denen mindestens eine falsch ist.</p>
    <p style="margin-bottom:10px">Im Haus hängen sechs Spuren, die nicht in dieser Mappe stehen, sondern hinter einem Code liegen: <strong>ein Anrufbeantworter, ein Diktiergerät, ein Funkgespräch, ein Brief, eine Zeitung, ein Gutachten.</strong> Zwei davon sind Pflichtspuren — ohne sie bleibt die Anklage ein Gefühl.</p>""",
  "fragen": [
   "Wann starb Konrad Voss — und woran erkennt man das <em>ohne</em> jede Zeugenaussage?",
   "Kam der Täter von außen? Wenn nicht: was schließt das aus?",
   "Was fehlt wirklich aus diesem Zimmer — und was fehlt auffällig <em>nicht</em>?",
   "Wer hat für die Tatzeit kein Alibi — und woran zerbricht seine Darstellung?"],
  "warn": "Alles, was zum Täter führt, steht in dieser Akte oder hinter einem ihrer Codes. Nichts davon ist Zufall. Aber nicht alles, was jemand sagt, ist wahr."
 },

 "hergang": [
  "Konrad Voss, 58 Jahre alt, Inhaber der Spedition Voss &amp; Lindqvist in Hamburg und Herr auf Gut Falkenmoor, hatte für diesen Abend fünf Menschen ins Haus geholt: seine Frau, seinen Sohn, seinen Teilhaber, seine Sekretärin und die Frau, die seit zweiundzwanzig Jahren seine Küche führt.",
  "Es war ein Abend wie viele auf Falkenmoor — bis das Wetter um sich schlug. Ab 22.18 Uhr regnete es in Strömen, vierzehn Liter auf den Quadratmeter, Südwest mit Böen; der Regen auf dem Glas des Wintergartens klang, wie Brack später sagte, „wie Trommeln“. Um 23.02 Uhr fand die Haushälterin Hanna Kessler ihren Dienstherrn tot im Arbeitszimmer, hinter dem Schreibtisch, am Boden.",
  "Der erste Eindruck der Nachtstreife: ein Einbruch, der schiefgegangen war. Der zweite Eindruck, am Morgen, bei Licht: ein Einbruch, den es nie gegeben hat. {{c:05}}"
 ],

 "plan": {
  "titel": "Das Haus",
  "lede": "Erdgeschoss. Beide Terrassentüren — die des Wintergartens und die des Arbeitszimmers — gehen auf dieselbe Kiesterrasse an der Ostseite.",
  "paper": "#f5eddc",
  "rooms": [
   {"l": "Salon", "x": 20, "y": 20, "w": 170, "h": 110},
   {"l": "Esszimmer", "x": 20, "y": 130, "w": 170, "h": 100},
   {"l": "Küche", "x": 20, "y": 230, "w": 170, "h": 120},
   {"l": "Diele", "x": 190, "y": 20, "w": 140, "h": 330},
   {"l": "Wintergarten", "x": 330, "y": 20, "w": 170, "h": 120},
   {"l": "Anrichte", "x": 330, "y": 140, "w": 170, "h": 70},
   {"l": "Arbeitszimmer", "x": 330, "y": 210, "w": 170, "h": 140}],
  "terrace": [505, 20, 135, 330],
  "gaps": [[190, 150, 190, 190], [190, 260, 190, 300], [330, 60, 330, 100],
           [330, 300, 330, 330], [500, 70, 500, 105], [500, 250, 500, 290],
           [240, 350, 290, 350], [20, 300, 20, 330]],
  "stairs": [205, 35, 40, 60],
  "texts": [
   [105, 70, "Salon"], [105, 178, "Esszimmer"], [105, 288, "Küche"],
   [260, 185, "Diele", 13, "#3a322a", -90], [415, 80, "Wintergarten"],
   [415, 178, "Anrichte", 12], [415, 262, "Arbeitszimmer"],
   [572, 192, "Kiesterrasse", 12, "#7a6c5a"]],
  "extras": """<g font-family="Consolas,monospace" font-size="9" fill="#8e2118">
      <text x="352" y="98">verglast · Terrassentür →</text>
      <text x="452" y="284">Terrassentür →</text>
      <text x="352" y="300">Fenster</text>
    </g>
    <text x="226" y="112" font-family="Consolas,monospace" font-size="9" fill="#7a6c5a" text-anchor="middle">Treppe</text>
    <text x="265" y="368" font-family="Consolas,monospace" font-size="9" fill="#7a6c5a" text-anchor="middle">Haupteingang</text>
    <text x="26" y="292" font-family="Consolas,monospace" font-size="9" fill="#7a6c5a">Hintertür</text>
    <text x="572" y="212" font-family="Consolas,monospace" font-size="9" fill="#7a6c5a" text-anchor="middle">B-8</text>
    <text x="20" y="390" font-family="Consolas,monospace" font-size="10" fill="#8a7a60">Obergeschoss: Kontor (Büro, Faxgerät, Anrufbeantworter) · Schlafzimmer der Frau Voss · Gästezimmer</text>""",
  "caption": "Schematische Skizze, nicht maßstabsgetreu. Angegeben sind die im Befund genannten Öffnungen (B-7, B-8)."
 },

 "befund": {
  "lede": "Arbeitszimmer, aufgenommen 23.58–02.10 durch KHK Petersen und KOKin Arendt.",
  "items": [
   ["B-1", "Der Tote lag auf dem Rücken zwischen Schreibtischsessel und Kaminsims, den Kopf zum Fenster. Einzige Verletzung: eine klaffende Wunde am Hinterkopf, rechts, mit Knocheneindrückung. <strong>Keine Abwehrverletzungen</strong> an Händen und Armen."],
   ["B-2", "Am Kaminsims aus hellem Marmor eine frische Absplitterung auf 78 cm Höhe, mit einem Haar und einer Blutspur daran. Die Armbanduhr des Toten (Junghans, am Handgelenk): Glas gesprungen, das Werk steht. <strong>Die Zeiger stehen auf 22.53.</strong>"],
   ["B-3", "Tatwerkzeug: der bronzene Falke, ca. 3,2 kg, im Normalfall auf dem Sims hinter dem Schreibtisch. Gefunden auf dem Teppich, 1,2 m neben dem Toten. An der Unterseite eine Blutspur, die <strong>einseitig durchgewischt</strong> ist. Keine verwertbaren Fingerabdrücke auf der Figur. {{c:06}}"],
   ["B-4", "Feine Blutspritzer auf der vorderen Hälfte der Schreibunterlage, auf zwei Briefen und auf dem Terminkalender. Am Sessel selbst nichts."],
   ["B-5", "Der Schreibtisch: Die Rollschublade steht offen, <strong>nicht aufgebrochen</strong> — der Schlüssel steckt im Schloss. Aus einem Bündel von 1.500 DM fehlen 500 DM. In derselben Schublade, unberührt: eine goldene Taschenuhr (Wert ca. 4.000 DM) und eine Diamantnadel (ca. 9.000 DM)."],
   ["B-6", "Der Safe hinter dem Ölgemälde — zugeschlossen, unberührt, Schlüssel am Bund des Toten. Inhalt nach Nachlassverzeichnis: 26.000 DM in bar, zwei Sparbücher, der Schmuck seiner Mutter. <strong>Nichts fehlt.</strong>"],
   ["B-7", "Terrassentür des Arbeitszimmers: geschlossen, <strong>von innen verriegelt</strong>, der Schlüssel steckt innen im Schloss. Die beiden Fenster: von innen verriegelt, unbeschädigt. Der Zweitschlüssel der Terrassentür hängt unbenutzt am Haken in der Anrichte."],
   ["B-8", "Terrasse und Kies davor: <strong>keine frischen Fußspuren</strong>. Der Kies war durch den Regen weich; Brack hatte am Nachmittag Stühle gestellt, seine Abdrücke von 16 Uhr sind noch zu erkennen — alles andere ist glattgeregnet."],
   ["B-9", "Im Teppich des Arbeitszimmers: Abdrücke der Hausschuhe des Toten und <strong>eine einzelne Sohle, glattes Leder, ohne Profil</strong>. Kein Profil, kein Muster — keinem Schuh zuzuordnen. Größe nicht bestimmbar."],
   ["B-10", "Auf dem Boden hinter dem Ohrensessel, halb unter dem Kaminsims: ein <strong>Zigarrillostummel „Eckstein Nr. 3“</strong>. Trocken, nicht zerdrückt. Der Aschenbecher im Arbeitszimmer ist leer und sauber. <em>Voss rauchte nicht und duldete in diesem Zimmer keinen Rauch — das war im Haus bekannt.</em>"],
   ["B-11", "Auf dem Schreibtisch: eine leere Ledermappe (Innenlasche für zwei Blätter, leer). Daneben ein Schreibblock DIN A5, <strong>das oberste Blatt abgerissen</strong> — die Abrisskante ist frisch."],
   ["B-12", "Papierkorb: eine zerbrochene Kaffeetasse, ein leerer Briefumschlag, Poststempel 9.11.1994, Absender „Sieveking &amp; Partner, Rechtsanwälte, Bremen“."],
   ["B-13", "Kein Blut an der Türklinke, am Boden oder an der Schreibtischkante. Am Türrahmen innen eine frische Schramme auf 1,10 m Höhe, ohne Lackabtrag — vermutlich von einem Ring oder einer Uhr. <span class='q'>(nachrichtlich, ohne Beweiswert)</span>"],
   ["B-14", "Im Kontor im Obergeschoss: der Anrufbeantworter des Hauses. Die Anzeige blinkt — <strong>eine Nachricht wurde nie abgehört</strong>. {{c:01}}"]
  ]
 },

 "obduktion": {
  "lede": "Dr. med. Anke Reimers, Institut für Rechtsmedizin Hamburg, 12.11.1994, 09.30 Uhr.",
  "items": [
   ["O-1", "<strong>Todeszeit: zwischen 22.40 und 23.00 Uhr.</strong> Begründung: Mageninhalt (Crème brûlée, Dessert um 21.50, kaum Entleerung), Körpertemperatur, Totenflecke. „Die Uhr des Verstorbenen steht auf 22.53 und passt ohne Widerspruch zu den Befunden.“"],
   ["O-2", "Todesursache: Schädel-Hirn-Trauma durch <strong>einen einzigen Schlag</strong> mit einem kantigen, schweren Gegenstand, von rechts hinten oben geführt."],
   ["O-3", "Der Schlag erfolgte im Stehen, leicht abwärts; der Täter stand <strong>hinten rechts</strong> vom Opfer. Die Kraft eines einzigen Schlages aus Schulter und Handgelenk bringt jeder Erwachsene auf — die Verletzung erlaubt <strong>keinen Rückschluss auf Kraft oder Geschlecht</strong>."],
   ["O-4", "Keine Abwehrverletzungen, keine Hautpartikel unter den Nägeln, keine fremden Fasern an den Händen. Der Verstorbene hat den Schlag nicht kommen sehen und sich nicht gewehrt."],
   ["O-5", "Blutalkohol 0,4 Promille. Keine Betäubungsmittel, kein Gift."],
   ["O-6", "Nachrichtlich: Der Verstorbene hatte eine Brillenstärke von +2,5 Dioptrien und trug die Brille nur zum Lesen. Seine Brille lag unversehrt auf dem Schreibtisch. <span class='q'>(ohne Beweiswert)</span>"]
  ]
 },

 "technik": {
  "lede": "Gutachten, Journale und Auskünfte. Wo eine Spur nicht in dieser Mappe steht, ist der Code angegeben.",
  "items": [
   ["K-1", "<strong>Schreibdruckgutachten (LKA Hannover, 14.11.).</strong> Auf dem Schreibblock unter dem abgerissenen Blatt sind Schreibdruckvertiefungen. Mit Bleistiftschraffur lesbar gemacht, ergibt sich in der Handschrift des Konrad Voss:<br><span class='q' style='font-size:14px;color:#241f19'>„Lindqvist — 380.000 — Konto Zürich — Montag 9 Uhr Behn — Erklärung oder Anzeige“</span><br>Die Vertiefungen reichen bis zur Abrisskante: Die Notiz wurde unmittelbar vor dem Abriss geschrieben. Was Voss am Nachmittag dazu diktiert hat, liegt als Spur vor. {{c:03}}"],
   ["K-2", "<strong>Telekom, Geschäftsanschluss</strong> (eigene Leitung, nur Arbeitszimmer und Kontor): eingehender Anruf aus Hamburg, Anschluss der Wirtschaftsprüfungsgesellschaft Behn &amp; Partner, <strong>22.36 Uhr, Dauer 9.12 Min.</strong> — Ende 22.45."],
   ["K-3", "<strong>Telekom, Hausanschluss</strong> — Einzelverbindungsnachweis liegt vor (Voss hatte ihn im September beantragt): eingehender Anruf aus Bremen, <strong>22.44 Uhr, Dauer 17.11 Min.</strong> — Ende 23.01. Aussage der Zeugin Wiebke Ahrens (Bremen, Schwester der Frau Voss) deckt sich in Dauer und Inhalt (u.a. ein Gespräch über einen Rosenstrauch, den Voss ihr geschenkt hatte)."],
   ["K-4", "<strong>Faxjournal des Kontors</strong> (Obergeschoss, Bürofax mit Quittungsdruck): <strong>22.52 Uhr, 2 Seiten, Übertragung 3.12 Min.</strong>, Ziel Holst &amp; Söhne, Hamburg. Empfänger bestätigt: zwei Seiten, die <em>zweite schief eingezogen</em> („musste von Hand nachgeführt werden“), Absenderkennung Gut Falkenmoor."],
   ["K-5", "<strong>Deutscher Wetterdienst:</strong> Regen ab <strong>22.18</strong>, Ende <strong>23.12</strong>, 14 l/m², Wind Südwest, Böen bis Stärke 8."],
   ["K-6", "Wirtschaftsprüfer <strong>Ottmar Behn</strong> (Hamburg), telefonisch am 12.11.: „Ich habe Herrn Voss um halb elf angerufen und ihm gesagt, dass die Sonderprüfung der Kassenführung abgeschlossen ist und dass ich den Bericht am Montag der Staatsanwaltschaft übergebe, wenn bis dahin keine Erklärung vorliegt. Er hat sehr ruhig reagiert. Der Bericht war seit dem 10.11. bei ihm — ich hatte ihn mit der Post geschickt.“<br>Zum Inhalt: 380.000 DM, über Scheinrechnungen der „Nordfracht Handels GmbH“ auf ein Konto in Zürich geleitet. Kontoinhaber: <strong>B. Lindqvist</strong>."],
   ["K-7", "Die fehlenden <strong>500 DM</strong> aus der Schreibtischschublade wurden bei keinem der Anwesenden und im Haus nicht gefunden."],
   ["K-8", "<strong>Daktyloskopie:</strong> verwertbare Abdrücke an Türklinke, Schublade, Telefon und Safe — alle von Voss, Kessler oder Brack. Auf dem Falken und am Kaminsims: nichts Verwertbares."]
  ]
 },

 "verdacht": {
  "lede": "Alle fünf waren im Haus, alle fünf kannten den Grundriss, alle fünf hatten Zugang zur Diele. Niemand hat den Schlag gehört — bei diesem Sturm auf Glas, so Brack, „hört man im Haus nichts“.",
  "keys": ["marlene", "julian", "lindqvist", "rehn", "kessler"],
  "taeter_key": "lindqvist",
  "nudges": {
   "marlene": "Für diese Person enthält die Akte zwei voneinander unabhängige Belege über den Aufenthaltsort zur Tatzeit — einen technischen und einen menschlichen. Suchen Sie beide.",
   "julian": "Diese Person hat gelogen, und die Akte sagt, worüber. Eine Lüge über Geld ist noch kein Mord. Prüfen Sie, was der Regen an seinen Stiefeln hinterlassen hat — und wo er um 22.47 war.",
   "rehn": "Für den Moment des Schlages existiert ein maschinelles Alibi, das man nicht fälschen kann. Es steht in der Kriminaltechnik, und es hat eine Besonderheit: eine schief eingezogene Seite.",
   "kessler": "Diese Person hatte das stärkste Motiv im Haus — und war in der Tatzeit nicht allein. Wer stand neben ihr, und bis wann?"
  },
  "cards": [
   {"name": "Marlene Voss", "role": "Ehefrau", "age": "54",
    "intro": "Zwölf Jahre verheiratet, zweite Ehe von Konrad Voss. Keine Kinder. Zog 1982 nach Falkenmoor und hatte dort nie eine Aufgabe.",
    "motive": "Voss ließ sich scheiden. Die Papiere liegen seit dem 9.11. bei Rechtsanwalt Dr. Sieveking in Bremen; der leere Umschlag dazu fand sich im Papierkorb des Arbeitszimmers (B-12). Ein Ehevertrag von 1984 begrenzt ihre Ansprüche auf 60.000 DM und ein Wohnrecht von sechs Monaten. {{c:04}}",
    "quote": "„Ich hatte seit dem Nachmittag Migräne. Um halb elf bin ich hinaufgegangen, habe eine Tablette genommen und mich hingelegt. Das Zimmer war dunkel, ich habe nichts gehört. Kurz vor halb elf rief meine Schwester aus Bremen an — wir haben lange gesprochen, über die Scheidung. Ich habe geweint.“",
    "quote_src": "Vernehmung 12.11., 07.40 Uhr",
    "notes": "Die Schwester bestätigt das Telefonat in allen Einzelheiten, auch Dauer und Ende. Die Migränetabletten wurden am 9.11. in Soltau gekauft (Apothekenbeleg im Handschuhfach). Ihrer Aussage nach hat sie das Arbeitszimmer seit dem Kaffee um 22.10 nicht mehr betreten."},

   {"name": "Dr. med. Julian Voss", "role": "Sohn", "age": "31",
    "intro": "Einziger Sohn aus erster Ehe, Assistenzarzt für Innere Medizin in Hamburg. Lebt von 2.400 DM monatlich in einer 1-Zimmer-Wohnung in Eimsbüttel. 1,86 m, Schuhgröße 44.",
    "motive": "Spielschulden in Höhe von 40.000 DM bei Anton Kuhn (Wettbüro Soltau). Voss hatte am 3.11. eine letzte Rate von 15.000 DM verweigert: „Das ist das letzte Mal, dass ich deine Dummheit bezahle.“ Julian ist neben seiner Mutter und Lindqvist einer von drei Erben.",
    "quote": "Erste Vernehmung: „Ich war oben in meinem Zimmer und habe versucht zu schlafen. Ich hatte Kopfschmerzen.“<br><br>Nach Konfrontation mit den Stiefeln: „Ich war draußen. Ich habe in der Telefonzelle an der Dorfstraße angerufen. Bei Kuhn. Wegen der Schulden. Ich wollte nicht, dass es jemand mitbekommt. Ich habe meinen Vater nicht umgebracht — ich war um Viertel vor elf in der Zelle, fragen Sie Kuhn!“",
    "quote_src": "Vernehmungen 12.11., 08.15 und 11.20 Uhr",
    "notes": "Stiefel: durchnässt, Sohlen voller Kalksteinsplitt der Dorfstraße, keine Heidesandkörner, kein Gartenlehm. Feuchte Sohlenabdrücke am Nebeneingang (Küchenflur) bis zur Hintertreppe. Anton Kuhn bestätigt: Anruf um 22.47, Dauer vier Minuten, „er hat gefleht, ich soll ihm zwei Wochen geben“. Weg Gut–Telefonzelle: 900 m über die Landstraße. Hanna Kessler hat ihn gegen 22.58 durchnässt zur Hintertür hereinkommen sehen. {{c:02}}"},

   {"name": "Bertram Lindqvist", "role": "Teilhaber", "age": "60",
    "intro": "40 % der Voss &amp; Lindqvist Spedition GmbH, Hamburg. Seit 22 Jahren Teilhaber, seit 30 Jahren mit Voss befreundet. Seit Dienstag Gast auf Falkenmoor. 1,88 m, kräftig, in der Schweiz geboren und aufgewachsen.",
    "motive": "Der Prüfbericht, den Voss um 22.45 auf den Schreibtisch bekam (K-6, K-1), führt 380.000 DM über Scheinrechnungen auf ein Zürcher Konto, Inhaber B. Lindqvist. Behn wollte den Bericht am Montag der Staatsanwaltschaft übergeben. Lindqvist wusste seit dem 10.11., dass das Gutachten fertig ist.",
    "quote": "„Ich saß von etwa zwanzig nach zehn bis kurz nach elf im Wintergarten. Ich habe eine Zigarrillo geraucht und gelesen. Die Terrassentür stand offen — ich mag den Geruch von Regen auf trockenem Holz. Konrad wollte seine Ruhe, ich habe ihn nicht gestört. Als die Frau Kessler schrie, bin ich in die Diele gelaufen.“",
    "quote_src": "Vernehmung 12.11., 09.05 Uhr",
    "notes": "Raucher, ausschließlich „Eckstein Nr. 3“ — Blechdose mit drei von fünf Stück in der Manteltasche in der Diele. Keine Vorstrafen, keine Schulden, ein Haus in Wedel. Auf die Frage, wann er zuletzt im Arbeitszimmer gewesen sei: „Beim Aperitif, gegen sieben. Danach nicht mehr.“"},

   {"name": "Sophie Rehn", "role": "Sekretärin", "age": "27",
    "intro": "Seit vier Jahren Voss' Sekretärin, kam 1990 von einer Reederei. Wohnt in Soltau. Fuhr an diesem Abend nicht nach Hause — Voss hatte es ihr wegen des Sturms angeboten; sie nächtigte im Gästezimmer.",
    "motive": "Keine erkennbare. Am 6.11. bat sie um eine Gehaltserhöhung, Voss vertröstete sie. Das ist alles, was die Akte hergibt — und es ist wenig.",
    "quote": "„Herr Voss hat mich um halb elf gebeten, ihm die Mappe mit dem Behn-Bericht zu bringen, sobald sie da ist — sie war mit der Nachmittagspost gekommen. Ich habe sie ihm um Viertel vor elf auf den Schreibtisch gelegt. Er war wütend und sagte: ‚Legen Sie es hin und machen Sie die Tür zu.‘ Danach bin ich ins Kontor und habe das Fax an Holst &amp; Söhne geschickt. Zwei Seiten, es hat ewig gedauert, die zweite Seite ist schief eingezogen, ich musste nachführen. Ich war bis nach elf oben.“",
    "quote_src": "Vernehmung 12.11., 08.55 Uhr",
    "notes": "Sie war die letzte, die Voss lebend gesehen hat — sie sagt das selbst, ohne Umschweife. Die Mappe war mit einer roten Kordel zugebunden; die Mappe auf dem Schreibtisch war leer, die Kordel lag daneben. Sophie Rehn hat oben niemanden gesehen: „Die Kontortür war zu, ich habe nur das Fax gehört.“"},

   {"name": "Hanna Kessler", "role": "Haushälterin", "age": "48",
    "intro": "Zweiundzwanzig Jahre auf Falkenmoor. Kocht, führt den Haushalt, kennt das Silber, die Wäsche, die Vorräte und jedes Zimmer. Wohnt in Schneverdingen, blieb an diesem Abend im Haus.",
    "motive": "Voss hatte ihr am 4.11. fristlos gekündigt — ohne Zeugnis, nach 22 Jahren — wegen eines verschwundenen Silberteeservice aus dem Salon. Sie hatte am Abend zuvor mit ihm gestritten; Brack hat es durch die Küchentür gehört.",
    "quote": "„Ich war die ganze Zeit in der Küche. Der Herr Brack war bei mir, wir haben den Portwein umgefüllt und über das Sonntagsessen gesprochen. Um kurz nach elf habe ich dem Herrn die warme Milch mit Honig gebracht, wie jeden Abend — da lag er schon. Ich habe geschrien.“",
    "quote_src": "Vernehmung 12.11., 07.10 Uhr",
    "notes": "Ihre Schürze war sauber, ihre Hände rochen nach Zwiebeln. Die Milch stand noch warm auf dem Tablett in der Diele, eine Tasse, ein Löffel Honig. Sie hat als erste das Zimmer betreten; Brack hat telefoniert, sie hat auf dem Flur gestanden und geschrien."}
  ]
 },

 "zeuge": {
  "name": "Emil Brack", "rolle": "Emil Brack, 66, Diener. Dreißig Jahre auf Falkenmoor. Kein Verdächtiger: er stand von 22.45 bis kurz vor 23.00 neben Hanna Kessler in der Küche und hat bis zum Eintreffen der Polizei das Haus nicht verlassen.",
  "quote": """„Ich habe den Herrn um halb elf ins Arbeitszimmer gehen sehen, mit den Akten unter dem Arm. Um Viertel vor elf bin ich in die Küche, Frau Kessler hat den Portwein umgefüllt, ich habe ihr dabei geholfen. Wir haben über das Sonntagsessen gesprochen, Herr Lindqvist hat Fisch nicht gemocht, seit er in Norwegen war. Ich war bis kurz vor elf dort, das kann die Kessler bestätigen und ich kann sie bestätigen, wir standen nebeneinander.<br><br>
    Dann bin ich in die Anrichte, die Karaffen holen. Die Anrichte liegt neben dem Wintergarten, man sieht durch die Glastür hinein. Es war dunkel und leer. Kein Licht, niemand drin. Ich habe mir nichts dabei gedacht.<br><br>
    Dann habe ich die Kessler schreien hören. Als ich in die Diele kam, kam Herr Lindqvist von der Seite des Arbeitszimmers her. So kam es mir vor. Ich will nichts Falsches sagen über einen Herrn, der zwanzig Jahre Gast in diesem Haus ist.<br><br>
    Bei diesem Sturm hört man im Haus nichts. Der Regen auf dem Glas vom Wintergarten ist wie Trommeln.“""",
  "src": "Vernehmung 12.11., 10.15–11.40 Uhr"
 },

 "zeit": {
  "lede": "Belegt heißt: durch Uhr, Gerät, Aufzeichnung oder eine Person, die nicht beschuldigt ist. Kurze Zeitangaben sind auf die Minute gerundet.",
  "rows": [
   ["17.10", "Die Nachmittagspost kommt; darunter der Prüfbericht Behn. Sophie Rehn legt ihn ins Kontor.", "Posteingangsbuch, Aussage Rehn"],
   ["17.42", "Voss diktiert im Kontor eine Aktennotiz zu Lindqvist.", "Diktiergerät (Code 03)"],
   ["19.30", "Abendessen, sieben Personen am Tisch.", "Brack, Kessler"],
   ["19.58", "Anruf von Lindqvist auf dem Hausanschluss; Voss sitzt beim Essen, die Nachricht bleibt ungehört.", "Anrufbeantworter (Code 01)"],
   ["21.50", "Dessert (Crème brûlée).", "Kessler, Obduktion"],
   ["22.10", "Kaffee im Salon. Voss: „Ich erwarte einen Anruf, bitte nicht stören.“", "alle fünf Anwesenden übereinstimmend"],
   ["22.18", "Regen beginnt.", "Wetterdienst (K-5)"],
   ["22.30", "Marlene Voss geht mit Migräne hinauf.", "nur eigene Angabe"],
   ["22.35", "Voss geht ins Arbeitszimmer; Auftrag an Rehn wegen der Mappe.", "Brack, Rehn"],
   ["22.36–22.45", "Telefonat mit Behn &amp; Partner, Hamburg (9.12 Min.).", "Telekom (K-2)"],
   ["22.36", "Julian Voss verlässt das Haus durch den Nebeneingang.", "eigene Angabe, später bestätigt"],
   ["22.44–23.01", "Telefonat Bremen (Hausanschluss, 17.11 Min.).", "Telekom (K-3), Zeugin Ahrens"],
   ["22.45", "Rehn bringt die Mappe. <strong>Voss lebt.</strong>", "Rehn"],
   ["22.45–22.58", "Brack und Kessler in der Küche.", "beide, übereinstimmend"],
   ["22.46–22.49", "Voss schreibt die Notiz auf den Block.", "Schreibdruckgutachten (K-1)"],
   ["22.47", "Anruf aus der Telefonzelle Dorfstraße bei Anton Kuhn (4 Min.).", "Kuhn"],
   ["22.50", "<strong>?</strong> — niemand weiß, wo Lindqvist in diesem Moment ist. Das Arbeitszimmer ist besetzt, die Tür geschlossen.", "—"],
   ["22.52–22.55", "Fax an Holst &amp; Söhne: 2 Seiten, 3.12 Min.; zweite Seite von Hand nachgeführt.", "Faxjournal, Empfänger (K-4)"],
   ["22.53", "<strong>Der Schlag.</strong> Die Uhr bleibt stehen.", "Obduktion, Befund B-2"],
   ["22.58", "Julian Voss kommt durchnässt zur Hintertür herein.", "Kessler"],
   ["22.58", "Brack in der Anrichte: Wintergarten dunkel und leer.", "Brack"],
   ["23.01", "Ende des Telefonats in Bremen.", "Telekom (K-3)"],
   ["23.02", "Kessler findet den Toten, schreit.", "Kessler, Brack"],
   ["23.05", "Polizei verständigt (Notruf aus dem Haus).", "Einsatzprotokoll"],
   ["23.12", "Regen endet.", "Wetterdienst (K-5)"],
   ["23.26", "Nachtstreife meldet feuchte Sohlenabdrücke am Nebeneingang, Herrenstiefel Größe 44.", "Funkprotokoll (Code 02)"]
  ],
  "claims": [
   ["22.40–23.00", "Lindqvist will im Wintergarten gesessen haben, Zigarrillo rauchend, bei offener Terrassentür."],
   ["19.58–22.50", "Lindqvist will Voss seit dem Aperitif nicht mehr gesprochen haben."]
  ]
 },

 "hinweise": [
  ["Hinweis 1 — Zeit", "Die Uhr des Toten steht nicht zufällig auf 22.53, und die Obduktion nennt einen Zeitraum. Zusammen ist das Fenster enger, als es aussieht — und es liegt innerhalb des Zeitraums, in dem vier Menschen nachweislich woanders waren. Fragen Sie bei jedem zuerst: <em>Wo genau, und wodurch belegt?</em>"],
  ["Hinweis 2 — Gelegenheit", "Der Täter ist nicht durch die Terrassentür gekommen. Prüfen Sie, warum das sicher ist (Schloss, Schlüssel, Spuren, Wetter). Dann stellen Sie die zweite Frage: Wenn niemand von außen kam — <em>warum sieht das Zimmer dann nach einem Einbruch aus?</em>"],
  ["Hinweis 3 — Beute", "Ein Dieb nimmt, was klein und teuer ist. In der offenen Schublade lagen eine goldene Taschenuhr und eine Diamantnadel. Der Safe war zu — und der Schlüssel dazu am Bund des Toten. Wer so stiehlt, will kein Geld. Er will, dass wir an einen Dieb glauben."],
  ["Hinweis 4 — Papier und Band", "Aus der Mappe fehlt der Prüfbericht. Vom Schreibblock fehlt das oberste Blatt. Papier vergisst nichts: Es speichert Druck. Und im Kontor blinkt seit dem Abend ein Gerät, das niemand abgehört hat. Zwei Codes, zwei Ebenen desselben Motivs."],
  ["Hinweis 5 — Regen, Rauch, Riegel", "Einer der fünf beschreibt die Terrassentür des <em>Wintergartens</em> als offen. Es regnete 54 Minuten lang, aus Südwest. Prüfen Sie Riegel, Laufschiene und Läufer — und prüfen Sie dann, was dieser Mann raucht, und wo ein Stummel lag, an dem niemand rauchen durfte."]
 ],

 "loesung": {
  "taeter": "Bertram Lindqvist",
  "bestaetigung": "Richtig. Aber eine Anklage ist eine Begründung, kein Gefühl: Können Sie die vier anderen ausschließen und drei Spuren nennen, die nur auf ihn zeigen? Danach: Lösung aufdecken und vergleichen.",
  "steps": [
   "<strong>Die Tatzeit.</strong> Obduktion: 22.40 bis 23.00 Uhr. Die Uhr steht auf 22.53, das Glas ist gesprungen, und am Kaminsims sitzt auf 78 cm Höhe eine frische Absplitterung mit Haar und Blut — die Uhr ist beim Sturz dagegen geschlagen. Der Schlag kam von hinten rechts, im Stehen, ohne Abwehr: Der Täter stand hinter dem Sessel, dort, wo der Sims mit dem Falken ist. Voss hat nicht aufgesehen.",
   "<strong>Kein Einbrecher.</strong> Die Terrassentür des Arbeitszimmers war von innen verriegelt, der Schlüssel steckte innen, der Zweitschlüssel hing unbenutzt in der Anrichte, die Fenster waren verriegelt. Draußen goß es seit 22.18 Uhr; der Kies war weich und hätte jede Sohle festgehalten — es war keine Spur darin. Niemand ist gekommen oder gegangen. Der Täter war im Haus.",
   "<strong>Die Inszenierung.</strong> Die Schublade war mit dem Schlüssel geöffnet, 500 DM fehlten — aber eine goldene Taschenuhr für 4.000 DM und eine Diamantnadel für 9.000 DM lagen unberührt daneben, und der Safe mit 26.000 DM war unangetastet. Ein Dieb nimmt das Kleinste und Teuerste zuerst. Dazu passt die Waffe: Der Falke ist an der Unterseite einseitig durchgewischt, das Tuch fehlt. Wer so arbeitet, will Zeit gewinnen, bis der Montag kommt.",
   "<strong>Was wirklich fehlt.</strong> Aus der Mappe fehlt der Prüfbericht Behn. Das oberste Blatt des Schreibblocks fehlt ebenfalls — und auf dem Blatt darunter stehen die Schreibdruckvertiefungen: <em>„Lindqvist — 380.000 — Konto Zürich — Montag 9 Uhr Behn — Erklärung oder Anzeige“</em>. Derselbe Text liegt als Diktat vom Nachmittag vor (Code 03). Der Täter hat alles mitgenommen, was geschrieben war, und wusste nichts von den Vertiefungen im Papier.",
   "<strong>Das Alibi, das keines ist.</strong> Lindqvist sagt, er habe von 22.40 bis 23.00 im Wintergarten gesessen, bei <em>offener Terrassentür</em>, „weil ich den Geruch von Regen auf trockenem Holz mag“. Die Akte widerlegt jeden Teil davon: Der Riegel der Terrassentür war von innen vorgeschoben. In der Laufschiene lag eine ungestörte Schicht aus Blättern und Sand — bei Südwest 8 und 14 l/m² hätte der Sturm sie in Minuten durcheinandergebracht, und der Läufer davor wäre nass gewesen; er war trocken. Brack sah um 22.58 durch die Glastür: dunkel, leer, kein Licht. Im Aschenbecher des Wintergartens lag ein kalter, fast ungerauchter Zigarrillo — von früher, vor dem Essen. Lindqvist hat nicht erfunden, <em>was er tat</em>; er hat seine Geschichte ausgeschmückt, weil er gern erzählt. Der Regen auf trockenem Holz war ein schönes Detail. Es ist sein Fehler.",
   "<strong>Die Spur am Tatort.</strong> Hinter dem Ohrensessel, halb unter dem Kaminsims — an genau der Stelle, an der der Täter nach der Obduktion gestanden haben muss — lag ein Zigarrillostummel „Eckstein Nr. 3“. Voss rauchte nicht und duldete in diesem Zimmer keinen Rauch; das war im Haus bekannt. Lindqvist raucht ausschließlich diese Marke. Und er war, sagt er, seit dem Aperitif nicht mehr in diesem Zimmer. Der Stummel ist nicht im Aschenbecher gelandet, weil der Mann, der ihn rauchte, in diesem Moment eine 3,2-Kilo-Figur in der Hand hatte.",
   "<strong>Der Rest fügt sich.</strong> Um 19.58 hatte Lindqvist auf dem Anrufbeantworter angekündigt, nach dem Essen ins Arbeitszimmer zu kommen (Code 01) — eine Nachricht, die Voss nie hörte. Nach dem Schrei stand Lindqvist bereits in der Diele, und er kam „von der Seite des Arbeitszimmers“, nicht von der Seite des Wintergartens. Er hatte den Bericht, die Notiz und ein blutiges Tuch zu verstecken — und er hatte, anders als die anderen vier, keine einzige Sekunde, die ihn woanders hinlegte."
  ],
  "hergang": "Um halb elf rief Behn aus Hamburg an: Der Bericht ist fertig, Montag geht er an die Staatsanwaltschaft. Lindqvist, der nebenan im Salon den Kaffee getrunken hatte, musste den Anruf nicht hören, um zu wissen, was er bedeutete: Er wusste seit dem 10.11., dass das Gutachten fertig war, er wusste, dass Voss auf diesen Anruf wartete, und er wusste, dass der Bericht seit dem Nachmittag im Haus lag. Um Viertel vor elf brachte Sophie Rehn die Mappe. Voss schrieb eine Notiz, die einem Mann wie Lindqvist keine Wahl ließ: Montag neun Uhr, Erklärung oder Anzeige. Kurz nach 22.50 ging Lindqvist hinüber, trat an das Sims hinter dem Sessel, nahm den bronzenen Falken und schlug einmal zu. Dann tat er, was ein kluger Mann tun würde: Er nahm mit, was geschrieben war, wischte die Waffe ab, öffnete die Schublade, ließ die Uhr liegen und ging hinauf. Dass der Regen seine Geschichte widerlegen würde, wusste er nicht. Dass Papier sich an Druck erinnert, auch nicht.",
  "warum_nicht": [
   ["Marlene Voss", "Telefonat von 22.44 bis 23.01, belegt durch den Verbindungsnachweis und die Schwester, die Inhalt und Dauer bestätigt. Sie hatte ein Motiv, und die Papiere ihres Anwalts lagen im Papierkorb des Opfers. Zur Tatzeit war sie im Schlafzimmer."],
   ["Dr. Julian Voss", "um 22.47 in der Telefonzelle an der Dorfstraße, 900 m entfernt, bestätigt von Anton Kuhn; um 22.58 durchnässt zurück, Stiefel voller Straßenmatsch, Größe 44, feuchte Abdrücke am Nebeneingang. Er hat gelogen — über Spielschulden. Ein Lügner ist kein Mörder."],
   ["Sophie Rehn", "Fax von 22.52 bis 22.55, zwei Seiten, die zweite von Hand nachgeführt. Um 22.54 stand sie am Gerät im Kontor, im Moment des Schlages. Sie war die letzte, die ihn lebend sah, und sie hat es von sich aus gesagt."],
   ["Hanna Kessler", "von 22.45 bis 22.58 stand Brack neben ihr in der Küche; beide bestätigen es übereinstimmend, unabhängig voneinander vernommen. Sie hatte das beste Motiv von allen, das ist wahr. Sie hatte nur keine Gelegenheit."]
  ],
  "fehler": "Er hat dort gelogen, wo die Wirklichkeit nachprüfbar war: ein offenes Fenster in einem Sturm. Und er hat geraucht, wo niemand rauchen durfte. Alles andere — Waffe abwischen, Schublade öffnen, Bericht mitnehmen — war die Arbeit eines besonnenen Mannes. Die beiden Fehler waren die eines Mannes, der seine eigene Geschichte zu schön fand.",
  "schluss": "Alles, was zu diesem Ergebnis führt, steht in dieser Akte oder hinter ihren Codes: das Diktat, die Nachricht auf dem Anrufbeantworter, der Funkbericht über die Stiefel, das Wischspur-Gutachten. Kein Beweisstück ist Zierrat."
 },

 "codes": [
  {"nr": "01", "typ": "anruf", "pflicht": True,
   "titel": "Anrufbeantworter Gut Falkenmoor",
   "meta": "Freitag, 11.11.1994 · 19.58 Uhr · Nachricht nicht abgehört",
   "geraet": "GRUNDIG T 4 6 0",
   "audio": {"voice": "de-CH-JanNeural", "rate": "-6%", "filter": "telefon",
     "text": "Ja, hier Lindqvist. Konrad, ich habe vorhin mit Behn gesprochen. Er hat den Bericht fertig, und du weißt so gut wie ich, was drinsteht. Wir müssen das bereden, bevor du etwas tust, was wir beide bereuen. Ich komme nach dem Essen zu dir ins Arbeitszimmer, ja. Sag nichts am Tisch, ich will das nicht vor allen. Bis später."},
   "transkript": """<p>„Ja, hier Lindqvist. Konrad, ich habe vorhin mit Behn gesprochen. Er hat den Bericht fertig, und du weißt so gut wie ich, was drinsteht. Wir müssen das bereden, bevor du etwas tust, was wir beide bereuen. Ich komme nach dem Essen zu dir ins Arbeitszimmer, ja. Sag nichts am Tisch, ich will das nicht vor allen. Bis später.“</p>
    <p class='q' style='color:#c08b5a'>Einwahl 19.58 · Dauer 0:24 · Anruf über den Hausanschluss · Nachricht nie abgehört, LED blinkte bei Auffinden</p>"""},

  {"nr": "02", "typ": "funk", "pflicht": False,
   "titel": "Funkprotokoll Nachtstreife",
   "meta": "Freitag, 11.11.1994 · 23.26 Uhr · Kanal 4",
   "kanal": "4",
   "geraet": "FuG 8b · Streifenwagen 2/13",
   "log": """<span class="t">23.24</span> <span class="who">FLORIAN 2/13:</span> Leitstelle, wir sind im Haus.<br>
     <span class="t">23.25</span> <span class="who">LEITSTELLE:</span> Verstanden. Lage?<br>
     <span class="t">23.26</span> <span class="who">FLORIAN 2/13:</span> Männliche Person, Mitte fünfzig, liegt im Arbeitszimmer. Kopfwunde, eindeutig tot. Kein Einbruch, Terrassentür von innen verriegelt.<br>
     <span class="t">23.29</span> <span class="who">FLORIAN 2/13:</span> Nebeneingang Küchenflur: feuchte Sohlenabdrücke auf den Fliesen, Herrenstiefel, Größe vierundvierzig, Profil mit Kies. Zieht sich bis zur Hintertreppe.<br>
     <span class="t">23.31</span> <span class="who">LEITSTELLE:</span> Kies? Wetter ist Sauwetter, alles nass. Notiert.<br>
     <span class="t">23.33</span> <span class="who">FLORIAN 2/13:</span> Und einer der Herren ist vor kurzem reingekommen, völlig durchnässt. Sohn. Sagt, er war spazieren.<br>
     <span class="t">23.35</span> <span class="who">LEITSTELLE:</span> Bleibt erst mal alles, wie es ist. Kripo kommt mit dem Wagen. Ende.""",
   "audio": {"voice": "de-DE-ChristophNeural", "rate": "+2%", "filter": "funk",
     "text": "Florian zwei dreizehn an Leitstelle. Wir sind im Haus. Männliche Person, Mitte fünfzig, liegt im Arbeitszimmer. Kopfwunde, eindeutig tot. Kein Einbruch, Terrassentür von innen verriegelt. Nebeneingang Küchenflur: feuchte Sohlenabdrücke, Herrenstiefel Größe vierundvierzig, Profil mit Kies, zieht sich bis zur Hintertreppe. Und einer der Herren ist vor kurzem reingekommen, völlig durchnässt. Sohn. Sagt, er war spazieren. Ende."},
   "transkript": """<p class='q' style='color:#4f8a63'>Bandmitschnitt des Funkverkehrs, 23.24–23.35, ausgewertet am 12.11. Der Bericht ist unabhängig von den Aussagen im Haus entstanden.</p>"""},

  {"nr": "03", "typ": "memo", "pflicht": True,
   "titel": "Diktat K. Voss — Aktennotiz",
   "meta": "Freitag, 11.11.1994 · 17.42 Uhr · Diktiergerät, Kontor",
   "geraet": "PHILIPS 9 5 5 · Mikrokassette",
   "audio": {"voice": "de-DE-ChristophNeural", "rate": "-2%", "pitch": "-4Hz", "filter": "diktier",
     "text": "Notiz für mich. Lindqvist. Dreihundertachtzigtausend über die Nordfracht, Scheinrechnungen, Konto Zürich, Inhaber er selbst. Behn hat den Bericht fertig, er liegt mir seit heute Nachmittag vor. Ich gebe ihm bis Montag, neun Uhr. Entweder eine Erklärung, oder der Bericht geht an die Staatsanwaltschaft. Und ich will nicht, dass Marlene davon erfährt, bevor ich mit Sieveking gesprochen habe. Das ist alles."},
   "transkript": """<p>„Notiz für mich. Lindqvist. Dreihundertachtzigtausend über die Nordfracht, Scheinrechnungen, Konto Zürich, Inhaber er selbst. Behn hat den Bericht fertig, er liegt mir seit heute Nachmittag vor. Ich gebe ihm bis Montag, neun Uhr. Entweder eine Erklärung, oder der Bericht geht an die Staatsanwaltschaft. Und ich will nicht, dass Marlene davon erfährt, bevor ich mit Sieveking gesprochen habe. Das ist alles.“</p>
    <p class='q' style='color:#8b93aa'>Kassette im Fach „Ablage“, beschriftet „11.11. — Behn“. Laufzeit 0:30. Der Text stimmt wörtlich mit den Schreibdruckvertiefungen auf dem Block im Arbeitszimmer überein (K-1).</p>"""},

  {"nr": "04", "typ": "brief", "pflicht": False,
   "titel": "Brief Sieveking & Partner",
   "meta": "Bremen, 9.11.1994 · an Konrad Voss, persönlich",
   "absender": "Sieveking &amp; Partner · Rechtsanwälte · Bremen",
   "datum": "9. November 1994",
   "body": """<p>Sehr geehrter Herr Voss,</p>
    <p>wie besprochen übersende ich Ihnen anliegend den Entwurf der Scheidungsvereinbarung. Ich darf zusammenfassen:</p>
    <p>1. Die Ehe wird einvernehmlich geschieden.<br>
    2. Frau Voss erhält eine Abfindung von 60.000 DM sowie ein Wohnrecht an dem Gästehaus für die Dauer von sechs Monaten ab Rechtskraft.<br>
    3. Ansprüche aus dem Ehevertrag vom 14. Mai 1984 bleiben unberührt; weitergehende Zugewinnansprüche werden ausgeschlossen.<br>
    4. Das Gut Falkenmoor verbleibt in Ihrem Alleineigentum.</p>
    <p>Ich weise vorsorglich darauf hin, dass Frau Voss nach Aktenlage Anspruch auf Auskunft über Ihre Vermögensverhältnisse hat. Eine gütliche Einigung setzt voraus, dass die Vereinbarung bis zum 30. November unterzeichnet vorliegt.</p>
    <p>Mit freundlichen Grüßen</p>
    <p class="sig">Dr. Gerd Sieveking</p>
    <span class="stamp2">Kopie · Akte Voss</span>""",
   "transkript": """<p class='q' style='color:#6b5c45'>Der Umschlag zu diesem Schreiben lag zerknüllt im Papierkorb des Arbeitszimmers (B-12). Ein unterschriebenes Exemplar fand sich nicht.</p>"""},

  {"nr": "05", "typ": "zeitung", "pflicht": False,
   "titel": "Heide-Kurier",
   "meta": "Sonnabend, 12.11.1994 · Seite 3",
   "blatt": "Heide-Kurier",
   "datum": "Sonnabend, 12. November 1994",
   "headline": "Tödlicher Abend auf Gut Falkenmoor",
   "sub": "Gutsherr erschlagen aufgefunden · Polizei schließt Einbruch nicht aus",
   "body": """<p>Falkenmoor. Ein Verbrechen erschüttert die Heide: Der Speditionskaufmann Konrad Voss (58) ist in der Nacht zu Sonnabend auf seinem Gut Falkenmoor erschlagen aufgefunden worden. Die Haushälterin entdeckte den Toten gegen 23 Uhr im Arbeitszimmer.</p>
    <p>Nach Informationen dieser Zeitung fehlen aus einer Schreibtischschublade mehrere hundert Mark. Die Kriminalpolizei Soltau ermittelt in alle Richtungen und schließt einen Einbruch nicht aus. „Wir prüfen, ob die Täter über die Terrassenseite in das Haus gelangt sind“, sagte ein Beamter vor Ort.</p>
    <p>Gut Falkenmoor war am Abend mit Gästen besetzt; unter ihnen der Hamburger Teilhaber des Unternehmens. Die Befragungen dauern an. Der Landkreis bestätigte, dass das Gut seit Generationen im Familienbesitz ist und zuletzt mit hohen Krediten belastet wurde.</p>
    <p>Die Polizei bittet Zeugen, die in der Nacht zwischen 22 und 23 Uhr Fahrzeuge oder Personen auf der Zufahrt beobachtet haben, sich zu melden.</p>""",
   "transkript": """<p class='q' style='color:#6b5c45'>Pressebericht vom Morgen danach. Zwei Details sind falsch: Es fehlen nicht „mehrere hundert Mark“ aus einem Einbruch, und es war niemand auf der Terrassenseite.</p>"""},

  {"nr": "06", "typ": "dokument", "pflicht": False,
   "titel": "Gutachten Wischspur",
   "meta": "LKA Hannover, 14.11.1994 · Az. KT-4471/94",
   "behoerde": "Landeskriminalamt Niedersachsen · Kriminaltechnik",
   "datum": "14.11.1994",
   "headline": "Gutachten Nr. KT-4471/94 — Asservat B-3 (Bronzefigur)",
   "body": """<table>
      <tr><th>Asservat</th><td>B-3, bronzene Falkenfigur, 3,2 kg, Sims Arbeitszimmer</td></tr>
      <tr><th>Untersuchung</th><td>Oberfläche, Unterseite, Blutspur</td></tr>
      <tr><th>Befund 1</th><td>An der Unterseite einseitig durchgezogene Blutspur; Wischrichtung von der Standfläche zum Körper hin.</td></tr>
      <tr><th>Befund 2</th><td>Im Wischbereich Textilabrieb, Baumwolle, ungefärbt; keine Faserstruktur, die auf ein Putztuch der Hauswirtschaft schließen lässt.</td></tr>
      <tr><th>Befund 3</th><td>Auf der Standfläche Reste von Papierstaub und Graphit — nicht tatzeitrelevant (Ablage auf dem Schreibtisch).</td></tr>
      <tr><th>Befund 4</th><td>Keine verwertbaren papillaren Leistenspuren; Oberfläche zu rau.</td></tr>
      <tr><th>Bewertung</th><td>Die Figur wurde nach der Tat mit einem Baumwolltuch abgewischt. Das Tuch wurde im Objekt nicht aufgefunden.</td></tr>
    </table>
    <p class="dnote">Bemerkenswert: Wer eine Waffe abwischt, tut dies nicht in Panik. Er rechnet mit einer Untersuchung — und er hatte die Ruhe, sie vorzubereiten.</p>
    <span class="dokstamp">Kopie für die Akte</span>"""}
 ]
}
