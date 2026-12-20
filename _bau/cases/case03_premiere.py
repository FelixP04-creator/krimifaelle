# -*- coding: utf-8 -*-
CASE = {
 "nr": "03",
 "slug": "03_premiere",
 "titel": "Die Premiere",
 "untertitel": "Stadttheater Kaltenbrunn · Premiere „Die Maskerade“ · Samstag, 21. November 1987",
 "aktenzeichen": "5 Js 402/87",
 "dienststelle": "Polizeidirektion Kaltenbrunn",
 "kicker2": "Todesfall Severin Kolb · Stadttheater",
 "stand": "22.11.1987, 07.30 Uhr",
 "stempel": "Vertraulich",
 "accent": "#7a1f2b",
 "paper": "#f6efdf",
 "paper2": "#efe3c9",
 "jahr": "1987",
 "ort": "Stadttheater Kaltenbrunn",
 "teaser": "Ein Schauspieler stirbt auf offener Bühne, das Publikum klatscht. Der Vorhang fällt, der Beifall will nicht enden, und niemand merkt, dass der Graf nicht aufsteht, weil er tot ist.",
 "tags": ["Theater", "Premiere", "Fundus", "6 Codes"],

 "auftrag": {
  "html": """<p style="margin-bottom:10px">Premiere, ausverkauftes Haus, 900 Menschen. Severin Kolb stirbt in der dritten Szene des dritten Akts, auf offener Bühne, vor dem Publikum. Der Beifall des ersten Akts war ehrlich; der des dritten ist ein Missverständnis. Erst als der Vorhang fällt und Kolb liegen bleibt, wird es still.</p>
    <p style="margin-bottom:10px">Sie haben: einen Saal voller Zeugen, die nichts gesehen haben, ein Tonband der Inspizientenleitung, ein Schlüsselbuch, ein Fundusinventar und einen Dolch, der nicht dorthin gehört, wo er lag.</p>
    <p style="margin-bottom:0"><strong>Zwei Pflichtspuren:</strong> das Tonband der Inspizientenleitung (Code 01) und die Seite des Schlüsselbuchs (Code 02). Ohne diese beiden ist der Fall nicht zu halten.</p>""",
  "fragen": [
   "Wann genau starb Kolb — und welches Stück Technik aus dem Jahr 1987 beweist es?",
   "Warum lag ein echter Dolch in der Requisitenkiste — und wo ist der Theaterdolch geblieben?",
   "Wem gehörte der Zweitschlüssel zum Requisitenkasten in der Tatnacht?",
   "Bahlmann sagt, er habe um 21.10 mit dem Ministerium telefoniert. Prüfen Sie das."],
  "warn": "Alles, was zum Täter führt, steht in dieser Akte oder hinter einem ihrer Codes. Ein Theater lügt jeden Abend — aber Requisiten, Schlüssel und Tonbänder lügen nicht."
 },

 "hergang": [
  "Am Samstag, 21. November 1987, um 19.30 Uhr hebt sich in Kaltenbrunn der Vorhang zur Erstaufführung von „Die Maskerade“. Es spielt Severin Kolb, 54, seit neunzehn Jahren Ensemblemitglied, Träger des Kulturpreises des Bezirks, der beste Schauspieler, den dieses Haus je hatte — und ein Mann, der es wusste.",
  "In der dritten Szene des dritten Akts tritt Graf Ferrand hinter dem Vorhang hervor, den Dolch in der Hand, und spricht den Satz, der seit acht Wochen im Programmheft steht: <em>„Nimm das, und nimm es endgültig.“</em> Er führt die Klinge gegen seine Brust. Das Publikum hält den Atem an. Kolb spielt weiter — zwanzig Sekunden, vierzig Sekunden, den ganzen Rest der Szene — und fällt erst, als der Vorhang fällt.",
  "Um 21.47 Uhr hat sich ein Mann auf einer Bühne vor 900 Zuschauern mit einem echten Dolch in die Brust gestochen. Er lebte noch siebzehn Minuten. Er spielte sie, weil niemand im Saal glauben konnte, dass ein Theaterabend tödlich sein könnte. Der Notarzt kommt um 21.58. Um 22.05 ist Severin Kolb tot.",
  "Der Dolch, der in seiner Brust steckte, stammt aus dem Fundus des Hauses, Inventarnummer 4471, Stahl, italienisch, 17. Jahrhundert. Er hätte in der Requisitenkiste liegen sollen — oder in der Waffenkammer, verschlossen. Stattdessen lag er in der Kiste, zwischen einem Gummimesser und einer Perücke. Der Theaterdolch, mit dem seit acht Wochen geprobt wurde, fehlt. {{c:06}}"
 ],

 "plan": {
  "titel": "Das Haus",
  "lede": "Erdgeschoss und Bühnenebene. Zuschauerraum mit 900 Plätzen, Bühne 14 × 11 Meter, Hinterbühne mit Requisitenkiste, Inspizientenloge mit Tonbandanlage, Garderoben im Westflügel, Intendanz im Ostflügel.",
  "paper": "#f6efdf",
  "w": 680, "h": 340,
  "rooms": [
   {"l": "Zuschauerraum", "x": 40, "y": 30, "w": 320, "h": 160},
   {"l": "Bühne", "x": 380, "y": 30, "w": 260, "h": 160, "fill": "#f3e6c8"},
   {"l": "Hinterbühne", "x": 380, "y": 190, "w": 260, "h": 60, "fill": "#f3e6c8"},
   {"l": "Inspizient", "x": 380, "y": 250, "w": 125, "h": 70},
   {"l": "Garderobe 1", "x": 40, "y": 190, "w": 155, "h": 60},
   {"l": "Garderobe 2", "x": 40, "y": 250, "w": 155, "h": 70},
   {"l": "Foyer", "x": 195, "y": 190, "w": 165, "h": 60},
   {"l": "Intendanz", "x": 195, "y": 250, "w": 165, "h": 70},
   {"l": "Technik", "x": 505, "y": 250, "w": 135, "h": 70}],
  "gaps": [[200, 190, 230, 190], [355, 30, 380, 30], [355, 100, 380, 100]],
  "texts": [
   [200, 110, "Zuschauerraum · 900 Plätze", 14, "#4b3f2f"],
   [510, 110, "Bühne", 20, "#4b3f2f"],
   [640, 52, "Vorhang", 9, "#7a1f2b"],
   [510, 220, "Hinterbühne · Requisitenkiste", 11, "#4b3f2f"],
   [442, 285, "Inspizient", 11, "#4b3f2f"],
   [117, 220, "Garderobe 1", 11, "#4b3f2f"],
   [117, 285, "Garderobe 2", 11, "#4b3f2f"],
   [277, 220, "Foyer", 12, "#4b3f2f"],
   [277, 285, "Intendanz", 12, "#4b3f2f"],
   [572, 285, "Technik", 11, "#4b3f2f"]],
  "extras": """<g font-family="Consolas,monospace" font-size="9" fill="#7a1f2b">
      <text x="352" y="96" text-anchor="end">Blick nach Osten →</text>
    </g>
    <g stroke="#7a1f2b" stroke-width="1.4" fill="none">
      <path d="M470 30 L470 14 L492 14"/><path d="M492 10 L492 18 M488 14 L492 18"/>
    </g>
    <text x="500" y="18" font-family="Consolas,monospace" font-size="9" fill="#7a1f2b">zur Requisitenkammer (OG)</text>
    <text x="360" y="322" text-anchor="middle" font-family="Consolas,monospace" font-size="9" fill="#6b5c45">Der Vorhang fällt um 21.52 — fünf Minuten nach dem Stich.</text>""",
  "caption": "Schematische Skizze des Hauses. Die Requisitenkiste steht hinter der Bühne, der Zweitschlüssel hängt im Schlüsselbuch des Hausmeisters."
 },

 "befund": {
  "lede": "Bühne, gesichert 22.10–01.40 durch die Polizeidirektion Kaltenbrunn. Anwesend: Kriminaloberkommissar Rolf Petersen, Wachtmeisterin Anke Sturm.",
  "items": [
   ["B-1", "Kolb lag auf dem Rücken, Bühnenmitte, rechter Bühnengang, den Kopf zum Souffleurkasten. Hemd und Weste des Kostüms aufgeschnitten, darunter eine Einstichwunde links unterhalb der Brustwarze."],
   ["B-2", "Der Dolch lag 60 cm neben ihm, Klinge nach Osten, Blut am Blatt. Griff: Fischhaut, Messingknauf, auf dem Knauf die eingravierte Nummer <strong>4471</strong>."],
   ["B-3", "Am Griff Fingerabdrücke: <strong>Kolb</strong> (Daumen, Zeigefinger, Mittelhand) und eine verwischte Spur, nicht verwertbar. Auf dem Blatt kein Abdruck."],
   ["B-4", "Blutspur auf dem Bühnenboden: ein Tropfenmuster, das von der Stelle des Stichs nach Südwesten verläuft — der Stelle, an der Kolb stehen blieb, um zu spielen. Rund 40 Sekunden Standzeit."],
   ["B-5", "Requisitenkiste in der Hinterbühne: Vorhangschloss unversehrt, <strong>nicht aufgebrochen</strong>. Inhalt: ein Gummimesser, ein Klappdolch ohne Klinge (defekt), zwei Perücken, ein Fächer, eine leere Dolchscheide — <strong>kein Theaterdolch</strong>."],
   ["B-6", "Auf dem Kistendeckel: ein frischer, heller Kratzer im Lack und ein Fingerabdruck auf dem Schlossbügel, der zu <strong>Dr. Bahlmann</strong> passt."],
   ["B-7", "Garderobe 1 (Kolb): Kostümständer, Spiegel mit Fotografien, ein Notizbuch, eine Flasche Magenbitter, ein Diktiergerät mit eingelegter Kassette."],
   ["B-8", "Intendanz, Schreibtisch: ein Notizblock, ein Terminkalender, eine Ledermappe. In der <strong>zweiten Schublade von oben</strong>, unter dem Notizblock, in ein Taschentuch gewickelt: ein Theaterdolch mit Klappklinge, Griff aus Holz, unblutig. Das Asservat liegt hinter Code 05. {{c:05}}"],
   ["B-9", "Bühnenboden: Absperrband, Kreidekreise. Kein Blut auf den Bühnengängen außerhalb der Markierung."],
   ["B-10", "Im Souffleurkasten: das Textbuch der Inspizientin, Bleistift, eine Taschenlampe. Keine Notizen zum Dolch."],
   ["B-11", "Kasse und Foyer: unversehrt. Die Abendkasse lag um 22.15 noch offen, weil niemand daran dachte, sie zu schließen. <span class='q'>(nachrichtlich)</span>"]
  ]
 },

 "obduktion": {
  "lede": "Dr. med. Konrad Wiemer, Gerichtsmedizinisches Institut der Universität, Sektion am 22.11.1987, 04.00 Uhr.",
  "items": [
   ["O-1", "<strong>Todeszeit: 21.45 bis 22.00 Uhr.</strong> Mageninhalt (Abendessen 18.10 im Theaterklub: Kartoffelsuppe, Brot), Körpertemperatur, Totenflecke. „Der Stich erfolgte mit hoher Wahrscheinlichkeit zwischen 21.45 und 21.50 Uhr.“"],
   ["O-2", "Todesursache: <strong>Stichverletzung des Herzens</strong>, Einstich links parasternal im vierten Zwischenrippenraum, Stichkanal nach oben innen, Tiefe 9 cm. Die Klinge hat den rechten Ventrikel eröffnet."],
   ["O-3", "Die Wunde passt zu einer zweischneidigen Klinge von 4,2 cm Breite — <strong>zu keinem Klappdolch</strong>, dessen Klinge 2,1 cm breit und stumpf ist. Der Dolch aus dem Fundus passt."],
   ["O-4", "Keine Abwehrverletzungen an Händen und Unterarmen. Kein Alkohol über 0,4 Promille. Keine Betäubungsmittel."],
   ["O-5", "Der Verstorbene hat nach dem Stich noch gehandelt: Blut an der rechten Hand, Blutspur an der Weste, Papiertaschentuch in der Hosentasche, blutig. Er hat versucht, die Blutung zu stillen — und weitergespielt."],
   ["O-6", "Herzmuskel und Perikard: 900 Milliliter Blut im Herzbeutel. Nach ärztlicher Einschätzung waren Bewusstsein und Handlungsfähigkeit für 30 bis 60 Sekunden erhalten, danach Zusammenbruch."]
  ]
 },

 "technik": {
  "lede": "Fundusinventar, Tonband, Schlüsselbuch, Fernmeldeauskunft, Asservate.",
  "items": [
   ["K-1", "<strong>Fundusinventar:</strong> Nr. 4471 — „Dolch, italienisch, 17. Jh., Stahl, Griff Fischhaut, Messingknauf“. Entliehen am 21.11. um 14.00 Uhr für Premierenfotos, Entleiher: <strong>Kai Uhlenbrock</strong> (Bühnenbild). Rückgabe <strong>nicht eingetragen</strong>."],
   ["K-2", "<strong>Tonband der Inspizientenleitung</strong>, 19.00–22.00 Uhr, Spule 3. Aufgezeichnet: alle Cues, alle Durchsagen. Um <strong>21.19 Uhr</strong> die Durchsage: <em>„Requisite, der Dolch liegt noch im Kasten.“</em> Um 21.47 Uhr der Cue „Dolch-Einsatz“. Das Band liegt hinter Code 01. {{c:01}}"],
   ["K-3", "<strong>Schlüsselbuch des Hausmeisters</strong> (Alois Grimm, 63). Zweitschlüssel Requisitenkasten: Entnahme <strong>21.14 Uhr</strong>, Rückgabe <strong>21.27 Uhr</strong>, Eintrag mit der Initiale „B.“. Die Seite mit dem Namensverzeichnis und der Unterschrift liegt hinter Code 02. {{c:02}}"],
   ["K-4", "<strong>Fernmeldeauskunft:</strong> Die Kladde der Theatervermittlung weist zwischen 20.55 und 22.30 Uhr <strong>kein Gespräch nach außen</strong> aus. Das Ministerium in der Landeshauptstadt bestätigt auf Anfrage: Am 21.11. kein Anruf aus Kaltenbrunn; Referatsleiter Dr. Homburg war bis 22.00 Uhr im Dienst."],
   ["K-5", "<strong>Requisitenkammer (OG):</strong> Regal 3 leer, Etikett „Dolch, Theater, Klappklinge“ ohne Inhalt. Entnahme nicht im Fundusbuch vermerkt."],
   ["K-6", "<strong>Asservat:</strong> Der Theaterdolch aus der Intendanzschublade (B-8) — Klinge klappbar, 2,1 cm breit, stumpf, Griff Holz. Kein Blut. Fingerabdrücke: <strong>Bahlmann</strong> (Daumen, Zeigefinger), keine von Kolb, keine von Uhlenbrock."],
   ["K-7", "<strong>Kolbs Notizbuch</strong> (Garderobe): Eintrag vom 19.11.: <em>„Bahlmann — Sonderfonds 40.000 — Beleg über Neueinrichtung fehlt. Prüfungsausschuss 25.11. Ich frage ihn Montag.“</em> {{c:03}}"],
   ["K-8", "<strong>Programmheft:</strong> Der Satz „Nimm das, und nimm es endgültig“ steht seit dem 3.11. im Text. Die Inszenierung sieht keinen Stich vor — nur eine Drohgebärde. Regieanweisung: „Er führt die Klinge an die Brust und hält inne.“"],
   ["K-9", "<strong>Presse:</strong> Der „Kaltenbrunner Bote“ vom 22.11. titelt „Ein Abend, der nicht enden wollte“ und zitiert Bahlmann mit dem Satz vom „Unfall in der Requisite, der nicht zu erklären ist“. {{c:04}}"]
  ]
 },

 "verdacht": {
  "lede": "Fünf Menschen, die ein Motiv hatten. Vier davon standen zur Tatzeit an Orten, die sich belegen lassen. Einer stand nirgends.",
  "keys": ["bahlmann", "hedda", "rehor", "baeumler", "uhlenbrock"],
  "taeter_key": "bahlmann",
  "nudges": {
   "hedda": "Frau Kolb war ab 21.38 Uhr auf der Bühne, sichtbar für 900 Menschen, und in der Pause bei der Garderobenfrau. Prüfen Sie Ihre Rolle im dritten Akt — sie stand neben ihrem Mann, als er fiel.",
   "rehor": "Der Regisseur hat das Stück inszeniert, also hasste er es nicht. Und seine Durchsagen liegen auf dem Band — lückenlos, bis zum Schlussapplaus.",
   "baeumler": "Die Inspizientin war die Einzige, die um 21.19 Uhr wusste, dass der Dolch im Kasten liegt. Sie hat es über Sprechanlage gesagt — auf Band. Wer es danach wusste, hatte den Schlüssel.",
   "uhlenbrock": "Der Bühnenbildner hat den echten Dolch am Nachmittag in der Hand gehabt. Er hat ihn zurückgelegt — aber nicht in die Waffenkammer. Prüfen Sie, wen das schuldig macht und wen nicht: Wer wusste, wo er lag?"
  },
  "cards": [
   {"name": "Dr. Erik Bahlmann", "role": "Intendant", "age": "51",
    "intro": "Intendant des Stadttheaters seit 1982. Hat das Haus aus einem Provinzbetrieb zu einem überregional beachteten Theater gemacht. Verheiratet, zwei Kinder, wohnt im Diensthaus neben dem Theater.",
    "motive": "Der Sonderfonds für die Neueinrichtung: 40.000 Mark Fördermittel, für die ein Beleg fehlt. Kolb hatte die Quittung und einen Termin am Montag beim Prüfungsausschuss. Ein Bericht dort hätte Bahlmann nicht den Ruf gekostet, sondern die Stelle. {{c:03}}",
    "quote": "„Ich war während des dritten Akts in meinem Büro. Ich habe um Viertel nach neun mit dem Ministerium telefoniert, mit Dr. Homburg, wegen der Förderung für nächste Spielzeit. Danach bin ich in die Loge gegangen, um mir den Schluss anzusehen. Den Schlüssel zum Requisitenkasten? Ich weiß nicht, wovon der Hausmeister redet. Ich habe in dieser Nacht keinen Schlüssel geholt.“ ",
    "quote_src": "Vernehmung 22.11., 01.10 Uhr",
    "notes": "Auf dem Schlossbügel der Requisitenkiste ein Fingerabdruck, der zu ihm passt (B-6). In seiner Schreibtischschublade der fehlende Theaterdolch (B-8, K-6). Am rechten Ärmel seiner Anzugjacke: ein feiner, frischer Kratzer im Stoff, kein Blut."},

   {"name": "Hedda Kolb", "role": "Schauspielerin", "age": "49",
    "intro": "Schauspielerin, spielt die Gräfin Ferrand, seit 1979 mit Severin Kolb verheiratet. Erste Besetzung des Hauses, in der Presse „die Kolbs“ genannt.",
    "motive": "Die Ehe war zerrüttet; Kolb hatte im Oktober die Scheidung angekündigt und eine Wohnung in Hamburg gemietet. Sie hätte das Haus, den Namen und die Rollen behalten — und er hätte sie verlassen.",
    "quote": "„Ich war in der Pause in der Garderobe, die Pohl hat mir beim Umkleiden geholfen. Ab Viertel nach neun war ich auf der Bühne — im dritten Akt in der Szene mit ihm. Ich habe neben ihm gestanden, als er fiel. Glauben Sie, ich hätte das getan und dann weitergespielt?“ ",
    "quote_src": "Vernehmung 22.11., 01.40 Uhr",
    "notes": "Garderobenfrau Traudel Pohl bestätigt Pause 20.55–21.20. Ab 21.38 im dritten Akt auf der Bühne, in Sicht von 900 Zuschauern. Kein Blut an Kleidung oder Händen. Am Kostüm: Bühnenstaub, Kunstblut vom Ende des dritten Akts."},

   {"name": "Milan Rehor", "role": "Regisseur", "age": "38",
    "intro": "Regisseur der „Maskerade“, kam 1985 aus Prag. Gilt als schwierig, arbeitet seit Wochen mit dem Ensemble gegen Kolbs Eitelkeiten.",
    "motive": "Kolb hatte in der Generalprobe am Donnerstag vor dem Ensemble gesagt, die Inszenierung sei „Theater für Leute, die kein Theater mögen“. Rehor war danach zwei Stunden nicht ansprechbar.",
    "quote": "„Ich saß ab 18.45 Uhr an der Regieanlage im Zuschauerraum, hinter der zwölften Reihe, mit Kopfhörer. Ich habe jede Szene mitgesprochen. In der Pause habe ich geraucht, draußen, allein — fragen Sie den Pförtner, ich stand unter der Laterne.“ ",
    "quote_src": "Vernehmung 22.11., 02.05 Uhr",
    "notes": "Pförtner Franz Sattler bestätigt: Rehor 20.52–21.18 unter der Laterne am Bühneneingang, sichtbar von der Pförtnerloge. Ab 21.30 wieder auf seinem Platz, gesehen von Platzanweiserin Elke Reimers. Seine Durchsagen liegen lückenlos auf dem Tonband (K-2)."},

   {"name": "Traute Bäumler", "role": "Inspizientin", "age": "56",
    "intro": "Inspizientin, seit 1962 am Haus, kennt jede Requisite. Sie gibt die Cues, sie führt das Buch, sie spricht über die Sprechanlage zu Requisite und Bühne.",
    "motive": "Kolb hatte sie am 14.11. vor dem Ensemble „die alte Stoppuhr“ genannt und ihr eine Kündigung zum Saisonende nahegelegt. Sie hat es nicht vergessen.",
    "quote": "„Ich saß in der Loge, das ganze Stück. Ich habe um 21.19 gesagt, der Dolch liegt im Kasten, weil ich vorher nachgesehen hatte. Ich habe den Kasten nicht aufgemacht — ich hatte den Schlüssel vom Hausmeister nicht, ich habe den Kasten nur durch die Scheibe gesehen. Dann habe ich den Cue gegeben, um 21.47.“ ",
    "quote_src": "Vernehmung 22.11., 02.40 Uhr",
    "notes": "Ihre Durchsagen sind auf Band, lückenlos bis zum Schlussapplaus. Das Tonband zeigt um 21.19 die Durchsage, also war sie in der Loge. Ein Blick durch die Glasscheibe der Kiste erklärt die Aussage — und erklärt, warum sie den fehlenden Theaterdolch nicht bemerkte."},

   {"name": "Kai Uhlenbrock", "role": "Bühnenbild", "age": "24",
    "intro": "Bühnenbildner und Requisiteur in einem. Hat das Bühnenbild der „Maskerade“ gebaut, ein drehbares Gerüst aus Holz und Spiegelfolie. Macht die Premierenfotos für die Presse.",
    "motive": "Er hat den echten Dolch aus dem Fundus geholt und nicht zurückgegeben — ein Vorwurf, der bei einem Requisiteur zur Kündigung führt. Er hat ein Motiv, einen Fehler zu verbergen.",
    "quote": "„Ich hatte den Dolch für die Fotos am Nachmittag. Ich habe ihn in die Requisitenkiste gelegt, weil ich dachte, er gehört dahin — ich hatte die Hände voll, als die Durchsage kam. Ich habe nicht bemerkt, dass ich den falschen erwischt habe. Ich habe den Kasten nicht aufgeschlossen, ich wusste nicht mal, dass er abgeschlossen war.“ ",
    "quote_src": "Vernehmung 22.11., 03.15 Uhr",
    "notes": "Zwei Techniker bestätigen: Uhlenbrock war ab 20.50 Uhr beim Umbau auf der Hinterbühne und blieb dort, sichtbar, bis 21.55. Der Kasten war zu diesem Zeitpunkt verschlossen — er wurde um 21.05 von der Inspizientin auf- und um 21.08 wieder abgeschlossen. Sein Fehler erklärt, warum der echte Dolch im Kasten lag. Er erklärt nicht, wer den Theaterdolch entfernte."}
  ]
 },

 "zeuge": {
  "name": "Alois Grimm", "rolle": "Alois Grimm, 63, Hausmeister des Stadttheaters seit 1961. Führt das Schlüsselbuch, verwahrt die Zweitschlüssel in einem verschlossenen Schrank neben der Pförtnerloge. Kein Verdächtiger: er war zur Tatzeit im Zuschauerraum, auf einem Klappstuhl hinter der letzten Reihe, und geht seit sechs Jahren am Stock.",
  "quote": """„Ich führe das Buch seit sechsundzwanzig Jahren, und es stimmt immer. Jeder Eintrag, jede Uhrzeit, immer mit Kürzel.<br><br>
    Am Abend war ich um Viertel nach sieben unten, dann bin ich hoch in den Saal gegangen, in der Pause habe ich den Ofen im Foyer nachgelegt. Den Schrank habe ich nicht mehr aufgeschlossen — das macht der Herr Intendant selbst, der hat einen eigenen Zweitschlüssel für den Schrank. Ich habe das Buch nur abends geführt und das Kürzel eingetragen, wenn jemand kam.<br><br>
    Ich sage Ihnen eines: Wer den Schlüssel zum Requisitenkasten nimmt, schreibt sich ein. Wer sich einträgt, will sich nicht verstecken. Wer sich nicht verstecken will, denkt nicht an Mord.“ """,
  "src": "Vernehmung 22.11., 03.45 Uhr"
 },

 "zeit": {
  "lede": "Zeiten aus Tonband, Kladde und Protokoll. Aussagen sind als solche gekennzeichnet.",
  "rows": [
   ["14.00", "Kai Uhlenbrock entnimmt den Fundusdolch 4471 für Premierenfotos.", "Fundusinventar (K-1)"],
   ["17.40", "Uhlenbrock legt den Dolch in die Requisitenkiste zurück, ohne Rückgabe einzutragen.", "Aussage Uhlenbrock, Techniker"],
   ["18.10", "Abendessen der Schauspieler im Theaterklub.", "Kellner, Bewirtungsbeleg"],
   ["18.45", "Rehor geht an die Regieanlage im Zuschauerraum.", "Platzanweiserin"],
   ["19.00", "Tonband der Inspizientenleitung startet.", "Tonband (K-2)"],
   ["19.30", "Beginn der Premiere. Ausverkauft, 900 Plätze.", "Kassenzettel, Programmheft"],
   ["20.55", "Pause. Rehor geht nach draußen, Hedda Kolb in die Garderobe.", "Pförtner, Garderobenfrau"],
   ["21.05", "Inspizientin schließt die Requisitenkiste auf, prüft die Requisiten, schließt ab.", "Aussage Bäumler, Band"],
   ["21.08", "Kasten wieder verschlossen.", "Aussage Bäumler"],
   ["21.14", "<strong>Zweitschlüssel Requisitenkasten wird entnommen und im Schlüsselbuch eingetragen.</strong>", "Schlüsselbuch (Code 02)"],
   ["21.19", "Durchsage der Inspizientin: „Requisite, der Dolch liegt noch im Kasten.“", "Tonband (Code 01)"],
   ["21.27", "Zweitschlüssel zurückgebracht, Eintrag abgeschlossen.", "Schlüsselbuch (Code 02)"],
   ["21.30", "Dritter Akt beginnt.", "Tonband"],
   ["21.38", "Hedda Kolb und Severin Kolb in der Szene „Der Abschied“.", "Tonband, Regiebuch"],
   ["21.45", "Früheste Todeszeit laut Obduktion.", "Obduktion (O-1)"],
   ["21.47", "<strong>Cue „Dolch-Einsatz“.</strong> Kolb sticht sich vor dem Publikum.", "Tonband (Code 01)"],
   ["21.47–21.52", "Kolb spielt weiter, 40 Sekunden, dann Zusammenbruch.", "Bühnenprotokoll, Obduktion"],
   ["21.52", "Vorhang fällt. Erste Irritation im Saal.", "Bühnenprotokoll"],
   ["21.58", "Notarzt trifft ein.", "Rettungsdienst Kaltenbrunn"],
   ["22.05", "Severin Kolb ist tot.", "Notarzt"],
   ["22.10", "Polizei sichert die Bühne.", "Einsatzprotokoll"],
   ["22.15", "Die Abendkasse steht noch offen, niemand hat sie geschlossen.", "Kasse"],
   ["01.10", "Bahlmann wird im Intendanturbüro vernommen. Er gibt an, um 21.10 mit dem Ministerium telefoniert zu haben.", "Vernehmung"],
   ["07.30", "Aktenlage liegt vor.", "Polizeidirektion"]
  ],
  "claims": [
   ["21.10", "Bahlmann will mit Dr. Homburg vom Ministerium telefoniert haben. Die Kladde der Vermittlung kennt kein Gespräch."],
   ["21.10–21.30", "Bahlmann will in seinem Büro gewesen sein. Kein Zeuge bestätigt das."]
  ]
 },

 "hinweise": [
  ["Hinweis 1 — Zeit", "Nicht die Uhr des Saals ist wichtig, sondern der Moment, in dem der Stich fiel. Die Inszenierung sieht keinen Stich vor — nur eine Drohgebärde. Suchen Sie den Cue auf dem Tonband."],
  ["Hinweis 2 — Requisite", "Warum lag ein echter Dolch in der Kiste, obwohl niemand ihn dort vermisst hat? Weil einer ihn dort hingelegt hat, der es gut meinte. Der Theaterdolch fehlt — und niemand hat ihn gesucht, weil alle nach dem Schwert gefragt haben."],
  ["Hinweis 3 — Schlüssel", "Wer um 21.19 wusste, dass der Dolch im Kasten liegt, wusste auch, dass der Kasten verschlossen ist. Prüfen Sie das Schlüsselbuch: zwischen 21.14 und 21.27 fehlt ein Mensch am Ort seiner Pflicht."],
  ["Hinweis 4 — Alibi", "Bahlmann ruft um 21.10 das Ministerium an. Das Ministerium führt Kladde. Die Kladde sagt: kein Gespräch. Wer lügt, lügt nur, wenn er glaubt, man könne ihn nicht prüfen."],
  ["Hinweis 5 — Schublade", "Der fehlende Theaterdolch liegt zehn Meter von der Bühne entfernt, in einem Schreibtisch, unter einem Notizblock, in ein Taschentuch gewickelt. Wer ihn dort versteckt, hat nicht mit einem Fund gerechnet — er hat nur mit einem Requisitenproblem gerechnet."]
 ],

 "loesung": {
  "taeter": "Dr. Erik Bahlmann",
  "bestaetigung": "Richtig. Aber eine Anklage ist kein Gefühl: Nennen Sie den Cue, den fehlenden Dolch und den Eintrag im Schlüsselbuch.",
  "steps": [
   "<strong>Der Tathergang.</strong> Die Obduktion nennt einen Stich ins Herz, 4,2 cm Klingenbreite, keine Abwehrverletzungen, Tod 21.45–22.00. Das Tonband setzt den Cue „Dolch-Einsatz“ auf 21.47. Der Stich war also geplant, nicht im Kampf: Er traf einen Mann, der sich vor 900 Zuschauern in seine Rolle stürzte und dessen Hände beschäftigt waren.",
   "<strong>Die Waffe.</strong> Der Dolch, der in der Brust steckte, ist Inventarnummer 4471 — ein echter Stahl aus dem Fundus, den Uhlenbrock am Nachmittag für Fotos entliehen und in die Requisitenkiste zurückgelegt hatte. Die Klinge passt zur Wunde; ein Klappdolch hätte eine 2,1 cm breite, stumpfe Klinge. Der echte Dolch lag in der Kiste, in der er nichts verloren hatte — und der Theaterdolch fehlte an seinem Platz.",
   "<strong>Warum fehlte der Theaterdolch?</strong> Weil Kolb in der Szene blind in die Kiste greift. Wer den ungefährlichen Dolch entfernt, sorgt dafür, dass die Hand des Schauspielers den tödlichen findet. Der Theaterdolch lag in Bahlmanns zweiter Schreibtischschublade, unter einem Notizblock, in ein Taschentuch gewickelt — unblutig, versteckt, mit seinen Fingerabdrücken.",
   "<strong>Der Zugang.</strong> Die Requisitenkiste war verschlossen und nicht aufgebrochen; der Fingerabdruck auf dem Schlossbügel passt zu Bahlmann. Das Schlüsselbuch des Hausmeisters verzeichnet um 21.14 die Entnahme des Zweitschlüssels und um 21.27 die Rückgabe — Eintrag mit Kürzel „B.“, das im Namensverzeichnis mit Bahlmanns Unterschrift aufgelöst ist. Und er hatte den Schlüssel nicht nötig: Als Intendant besitzt er einen eigenen Zweitschlüssel zum Schrank.",
   "<strong>Das Alibi.</strong> Bahlmann sagt, er habe um 21.10 mit Dr. Homburg vom Ministerium telefoniert. Die Kladde der Theatervermittlung kennt zwischen 20.55 und 22.30 kein Gespräch nach außen; das Ministerium bestätigt, dass Homburg im Dienst war und nicht angerufen wurde. Bahlmann war also nicht in seinem Büro — er war in der Hinterbühne, zwischen 21.14 und 21.27, an einer Kiste, die er nicht hätte öffnen müssen.",
   "<strong>Das Motiv.</strong> In Kolbs Notizbuch steht der Sonderfonds mit 40.000 Mark und ein Termin am 25.11. beim Prüfungsausschuss. In Kolbs Diktiergerät sagt er, er habe die Quittung gefunden und werde am Montag zum Prüfungsausschuss gehen. Für Bahlmann war das keine Unannehmlichkeit. Es war das Ende seiner Intendanz — und er wusste es seit dem 14.11., als Kolb ihn zum ersten Mal darauf ansprach.",
   "<strong>Der Zusammenbruch.</strong> Kolb hat sich nicht wehren können, weil er einen Kollegen sah, keinen Angreifer — und weil es dunkel war und seine Hand in einer Requisitenkiste lag. Er spielte weiter, weil er spielte. Er hat den Stich bis zur letzten Zeile durchgehalten, und das Publikum hat ihm dafür Beifall gegeben."
  ],
  "hergang": "Um 20.55 geht Bahlmann während der Pause nicht in die Loge und nicht in sein Büro, sondern in die Hinterbühne. Um 21.05 schließt die Inspizientin den Requisitenkasten auf und wieder ab; um 21.14 holt Bahlmann den Zweitschlüssel aus dem Schrank, trägt sich ein — weil das Buch geführt wird und ein fehlender Eintrag auffallen würde — und öffnet den Kasten. Er nimmt den Theaterdolch heraus, den er seit acht Wochen in jeder Probe gesehen hat, und legt ihn nicht zurück. Um 21.19 sagt die Inspizientin durch, der Dolch liege noch im Kasten: Sie blickt durch die Scheibe, sieht den Kasteninhalt und meint den echten. Um 21.27 steht Bahlmann wieder im Treppenhaus, gibt den Schlüssel zurück, geht in sein Büro und setzt sich an den Schreibtisch, in dem der Dolch liegt. Um 21.47 greift Severin Kolb in die Kiste und nimmt, was da ist. Er sticht zu, weil es das Stück so will — und weil es seine Rolle so will. Er merkt erst, dass etwas nicht stimmt, als er spielt und die Knie ihm weich werden. Er spielt weiter, weil das der einzige Ort war, an dem er sich sicher fühlte. Um 22.05 ist er tot, und der Intendant steht im Saal, weinend, mit dem Ausdruck des Mannes, der sein Haus verloren hat.",
  "warum_nicht": [
   ["Hedda Kolb", "Ab 21.38 in ihrer Szene auf der Bühne, sichtbar für 900 Menschen, in der Pause bei der Garderobenfrau. Sie hat ein Motiv — und ein Alibi, das ein voll besetztes Theater ist."],
   ["Milan Rehor", "Von 20.52 bis 21.18 unter der Laterne am Bühneneingang, gesehen vom Pförtner, danach auf seinem Platz, gesehen von der Platzanweiserin. Seine Durchsagen liegen lückenlos auf dem Band."],
   ["Traute Bäumler", "Sie war die Einzige, die um 21.19 wusste, dass der Dolch in der Kiste liegt — und sie hat es selbst über Sprechanlage gesagt, auf Band. Ein Mensch, der lügt, sagt so etwas nicht in ein Mikrofon, das bis 22.00 läuft."],
   ["Kai Uhlenbrock", "Er hat den echten Dolch in die Kiste gelegt, und das ist der Fehler, der die Tat möglich machte. Aber er war von 20.50 bis 21.55 mit zwei Technikern auf der Hinterbühne, sichtbar, und der Kasten war zwischen 21.05 und 21.08 verschlossen. Er hat den Fehler gemacht, nicht den Mord."]
  ],
  "fehler": "Bahlmann hat den Dolch in seine eigene Schreibtischschublade gelegt — zehn Meter vom Tatort, unter einem Notizblock. Und er hat sich im Schlüsselbuch eingetragen, weil er wusste, dass das Buch geführt wird, und weil er ein Mann ist, der Regeln für Ordnung hält. Beides war nicht der Fehler eines Dummen. Es war der Fehler eines Mannes, der glaubte, auf einer Bühne würde niemand nach Fragen suchen, solange die Vorstellung gut war.",
  "schluss": "Diese Akte ist vollständig: ein Cue auf Band, ein Dolch mit falscher Klingenbreite, ein fehlender Klappdolch in einer Schublade, ein Eintrag im Schlüsselbuch und ein Telefonat, das nie stattgefunden hat. Nichts davon ist Zierrat."
 },

 "codes": [
  {"nr": "01", "typ": "funk", "pflicht": True,
   "titel": "Tonband der Inspizientenleitung",
   "meta": "21.11.1987 · Spule 3 · 19.00–22.00 Uhr",
   "geraet": "Grundig TK 46 · Inspizientenloge",
   "kanal": "Sprechanlage Bühne",
   "log": """<div class="frow"><b>21.19</b> <span>„Requisite, der Dolch liegt noch im Kasten. Bühne, wir gehen in drei Minuten in den dritten Akt.“</span></div>
    <div class="frow"><b>21.30</b> <span>„Vorhang drei. Bühne frei. Pause vorbei.“</span></div>
    <div class="frow"><b>21.38</b> <span>„Cue: Abschied. Musik ab. Licht auf Mitte.“</span></div>
    <div class="frow"><b>21.47</b> <span>„Cue: Dolch-Einsatz. Jetzt.“</span></div>
    <div class="frow"><b>21.48</b> <span>„— (Bühnengeräusch, Schritte) —“</span></div>
    <div class="frow"><b>21.52</b> <span>„Cue: Vorhang. Vorhang zu.“</span></div>""",
   "audio": {"voice": "de-DE-TanjaNeural", "rate": "+0%", "filter": "funk",
     "text": "Requisite, der Dolch liegt noch im Kasten. Bühne, wir gehen in drei Minuten in den dritten Akt. ... Cue: Abschied. Musik ab. Licht auf Mitte. ... Cue: Dolch-Einsatz. Jetzt. ... Cue: Vorhang. Vorhang zu."},
   "transkript": """<p class='q' style='color:#8fb08a'>Tonband der Inspizientenleitung, Spule 3, aufgenommen über die Sprechanlage. Die Stimme gehört Traute Bäumler. Das Band läuft von 19.00 bis 22.00 Uhr ohne Unterbrechung; die Zeitangaben sind auf dem Band gesprochen und mit der Theateruhr abgeglichen.</p>
    <p><strong>21.19</strong> — „Requisite, der Dolch liegt noch im Kasten.“<br>
    <strong>21.47</strong> — „Cue: Dolch-Einsatz. Jetzt.“</p>
    <p class='q' style='color:#8fb08a'>Zwischen 21.19 und 21.47 liegt eine halbe Stunde. In dieser halben Stunde hat niemand den Saal verlassen, den das Band aufzeichnet.</p>"""},

  {"nr": "02", "typ": "dokument", "pflicht": True,
   "titel": "Schlüsselbuch",
   "meta": "21.11.1987 · Seite 118",
   "behoerde": "Stadttheater Kaltenbrunn · Hausmeisterei",
   "datum": "21.11.1987",
   "headline": "Schlüsselbuch · Entnahme und Rückgabe",
   "body": """<table>
      <tr><th>Zeit</th><th>Schlüssel</th><th>Kürzel</th></tr>
      <tr><td>17.40</td><td>Seiteneingang Ost</td><td>G.</td></tr>
      <tr><td>18.55</td><td>Foyer / Ofen</td><td>G.</td></tr>
      <tr><td>20.52</td><td>Bühneneingang</td><td>R.</td></tr>
      <tr><td><strong>21.14</strong></td><td><strong>Requisitenkasten (Zweitschlüssel)</strong></td><td><strong>B.</strong></td></tr>
      <tr><td><strong>21.27</strong></td><td><strong>Requisitenkasten (Rückgabe)</strong></td><td><strong>B.</strong></td></tr>
      <tr><td>22.10</td><td>Bühne / Saal</td><td>P.</td></tr>
    </table>
    <p class="dnote">Kürzelverzeichnis der Hausmeisterei: G. = Grimm, R. = Rehor, B. = <strong>Dr. Erik Bahlmann, Intendant</strong>, P. = Petersen (Polizei). Einträge in Schönschrift, mit Kugelschreiber, von Grimm geführt.</p>
    <span class="dokstamp">Seite 118</span>"""},

  {"nr": "03", "typ": "memo", "pflicht": False,
   "titel": "Kassette 4 · Die Frist",
   "meta": "14. November 1987 · Diktiergerät in Garderobe 1",
   "geraet": "Philips LFH 0084 · Kassette 4",
   "audio": {"voice": "de-DE-JonasNeural", "rate": "-2%", "filter": "diktier",
     "text": "Ich habe heute die Quittung gefunden, Erik. In der Mappe mit den Bühnenbau-Rechnungen, zwischen zwei Lieferscheinen. Vierzigtausend Mark für die Neueinrichtung. Der Beleg ist nicht dabei. Der Beleg ist nirgends. Ich sage es dir jetzt, weil ich es dir sagen will und nicht dem Ausschuss: Am fünfundzwanzigsten sitze ich im Prüfungsausschuss, und ich habe die Quittung. Wenn du mir bis dahin erklärst, wo das Geld ist, reden wir unter vier Augen. Wenn nicht, reden wir vor dem Ausschuss. Du hast mir die Rolle gegeben, Erik. Du hast mir neunzehn Jahre lang die Rollen gegeben. Jetzt gebe ich dir eine Frist."},
   "transkript": """<p class="q" style="color:#8b7a62;font-family:Consolas,monospace;font-size:11px">Sprachnotiz · Kassette 4 · aufgenommen in der Garderobe nach der Probe, 14.11.1987, 23.40 Uhr · Laufzeit 0:42</p>
    <p>„Ich habe heute die Quittung gefunden, Erik. In der Mappe mit den Bühnenbau-Rechnungen, zwischen zwei Lieferscheinen. Vierzigtausend Mark für die Neueinrichtung. Der Beleg ist nicht dabei. Der Beleg ist nirgends.<br><br>
    Ich sage es dir jetzt, weil ich es dir sagen will und nicht dem Ausschuss: Am fünfundzwanzigsten sitze ich im Prüfungsausschuss, und ich habe die Quittung. Wenn du mir bis dahin erklärst, wo das Geld ist, reden wir unter vier Augen. Wenn nicht, reden wir vor dem Ausschuss.<br><br>
    Du hast mir die Rolle gegeben, Erik. Du hast mir neunzehn Jahre lang die Rollen gegeben. Jetzt gebe ich dir eine Frist.“</p>
    <p class="q" style="color:#8b7a62;font-family:Consolas,monospace;font-size:11px">Kassette sichergestellt in der Garderobe, 22.20 Uhr. Kein zweites Gerät im Haus.</p>"""},

  {"nr": "04", "typ": "zeitung", "pflicht": False,
   "titel": "Der Kaltenbrunner Bote",
   "meta": "22. November 1987 · Titelseite",
   "blatt": "Der Kaltenbrunner Bote",
   "datum": "22. November 1987",
   "headline": "Ein Abend, der nicht enden wollte",
   "sub": "Premiere der „Maskerade“ endet mit dem Tod Severin Kolbs — das Publikum hielt es für Theater",
   "body": """<p>Kaltenbrunn. Es war die Premiere, auf die das Haus zwei Jahre gewartet hatte. Um 21.47 Uhr stach Severin Kolb auf offener Bühne zu — mit einem Dolch, der nicht aus Gummi war. Das Publikum klatschte. Erst als der Vorhang fiel und der Graf nicht aufstand, wurde es still.</p>
    <p>„Es war die beste Szene, die ich je gesehen habe“, sagte eine Besucherin, „bis mir klar wurde, dass er sich nicht mehr bewegt.“</p>
    <p>Die Polizei ermittelt. Der Intendant Dr. Erik Bahlmann sprach am Abend mit Tränen von einem „Unfall in der Requisite, der nicht zu erklären ist“. Das Haus bleibt bis auf Weiteres geschlossen.</p>
    <p>Severin Kolb wurde 54 Jahre alt. Er gehörte dem Ensemble seit 1968 an.</p>""",
   "transkript": """<p class='q' style='color:#6b5c45'>Die Ausgabe erscheint am Sonntag, einen Tag nach der Premiere. Der Artikel enthält die Formulierung „Unfall in der Requisite“ — sie stammt von Bahlmann.</p>"""},

  {"nr": "05", "typ": "foto", "pflicht": False,
   "titel": "Asservat 3 · Theaterdolch",
   "meta": "Sichergestellt 22.11.1987, 01.20 Uhr · Intendanz",
   "asservat": "Asservat 3 · Theaterdolch, Klappklinge",
   "datum": "Foto: 22.11.1987",
   "body": """<svg viewBox="0 0 320 150" role="img" aria-label="Skizze Theaterdolch">
      <rect x="0" y="0" width="320" height="150" fill="#efe6d4"/>
      <g stroke="#4b3f2f" fill="none" stroke-width="1.6">
        <path d="M28 104 L150 104"/>
        <path d="M150 96 L232 98 L246 104 L232 110 L150 112 Z" fill="#dcd0b8"/>
        <path d="M28 96 L28 112 M36 98 L36 110"/>
        <circle cx="120" cy="104" r="3"/>
      </g>
      <g stroke="#7a1f2b" stroke-width="1" stroke-dasharray="4 3">
        <path d="M150 88 L246 88"/><path d="M150 120 L150 88"/><path d="M246 120 L246 88"/>
      </g>
      <text x="198" y="80" text-anchor="middle" font-family="Consolas,monospace" font-size="10" fill="#7a1f2b">Klinge 2,1 cm · stumpf · klappbar</text>
      <text x="70" y="132" text-anchor="middle" font-family="Consolas,monospace" font-size="10" fill="#4b3f2f">Griff Holz</text>
      <text x="160" y="18" text-anchor="middle" font-family="Georgia,serif" font-size="12" fill="#4b3f2f">Kein Blut. Fingerabdrücke: Bahlmann.</text>
    </svg>
    <p class="dnote">Der Dolch lag in der zweiten Schublade des Intendantenschreibtischs, unter einem Notizblock, in ein Taschentuch gewickelt. Die Klinge ist 2,1 cm breit und stumpf — sie kann die Wunde nicht verursacht haben.</p>"""},

  {"nr": "06", "typ": "foto", "pflicht": False,
   "titel": "Asservat 1 · Der Fundusdolch",
   "meta": "Sichergestellt auf der Bühne, 22.10 Uhr",
   "asservat": "Asservat 1 · Dolch, Inv. 4471",
   "datum": "Foto: 21.11.1987",
   "body": """<svg viewBox="0 0 320 150" role="img" aria-label="Skizze Fundusdolch">
      <rect x="0" y="0" width="320" height="150" fill="#efe6d4"/>
      <g stroke="#4b3f2f" fill="none" stroke-width="1.6">
        <path d="M24 104 L120 104"/>
        <path d="M120 98 L214 94 L252 104 L214 114 L120 110 Z" fill="#cfc3aa"/>
        <path d="M24 96 L24 112 M32 98 L32 110"/>
      </g>
      <text x="212" y="78" text-anchor="middle" font-family="Consolas,monospace" font-size="10" fill="#7a1f2b">Klinge 4,2 cm · zweischneidig</text>
      <text x="70" y="132" text-anchor="middle" font-family="Consolas,monospace" font-size="10" fill="#4b3f2f">Griff Fischhaut · Messingknauf</text>
      <text x="160" y="18" text-anchor="middle" font-family="Georgia,serif" font-size="12" fill="#4b3f2f">Knauf graviert: 4471</text>
      <text x="160" y="36" text-anchor="middle" font-family="Consolas,monospace" font-size="9" fill="#6b5c45">Blut am Blatt · Fingerabdrücke: Kolb</text>
    </svg>
    <p class="dnote">Fundusinventar Nr. 4471, entliehen am 21.11. um 14.00 Uhr für Premierenfotos, Rückgabe nicht eingetragen. Die Klingenbreite von 4,2 cm entspricht der Stichwunde.</p>"""}
 ]
}
