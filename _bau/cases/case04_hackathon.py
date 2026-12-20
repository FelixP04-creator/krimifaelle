# -*- coding: utf-8 -*-
CASE = {
 "nr": "04",
 "slug": "04_hackathon",
 "titel": "Hackathon",
 "untertitel": "LOOPWISE · Kesselhaus Berlin · Nacht zum 16. März 2024",
 "aktenzeichen": "AZ 2403-117",
 "dienststelle": "LKA Berlin 4 · Fachkommissariat Kapitaldelikte",
 "kicker2": "Todesfall Yannick Böhm · Loft Kesselhaus",
 "stand": "16.03.2024, 04.10 Uhr",
 "stempel": "Vertraulich",
 "accent": "#12705e",
 "paper": "#f1f2ee",
 "paper2": "#e6e9e2",
 "jahr": "2024",
 "ort": "Berlin, Kesselhaus",
 "teaser": "Um 23.55 Uhr finden sie den Gründer tot im Studio. Alle waren sicher, dass er bis kurz nach elf noch gearbeitet hat — sein Chat war online, sein Account schrieb Nachrichten, ein Anruf ging auf die Mailbox. Die Uhr sagt etwas anderes.",
 "tags": ["Start-up", "Zeitbetrug", "Türprotokoll", "6 Codes"],

 "auftrag": {
  "html": """<p style="margin-bottom:10px">Das Loft Kesselhaus, ein alter Industriebau in Berlin-Mitte. LOOPWISE, 14 Mitarbeiter, drei Jahre alt, gerade die erste große Finanzierungsrunde geschlossen. Am Freitagabend läuft ein internes Hackathon, rund um die Uhr. Am Samstag um 23.55 Uhr findet die Mitgründerin Yannick Böhm im Studio im zweiten Obergeschoss.</p>
    <p style="margin-bottom:10px">Der Todeszeitpunkt passt zu keinem Alibi — und zu keinem Zeugen. Denn alle im Haus glaubten, Yannick habe bis kurz vor Mitternacht gearbeitet. Das ist der Kern dieser Akte: nicht die Frage, wer im Haus war, sondern <strong>wann ein Mensch aufgehört hat, anwesend zu sein</strong>.</p>
    <p style="margin-bottom:0"><strong>Zwei Pflichtspuren:</strong> die Sprachnachricht, die Yannick um 19.10 Uhr an seine Mitgründerin geschickt hat (Code 03), und der Chatverlauf von 21.42 Uhr (Code 05).</p>""",
  "fragen": [
   "Wann starb Yannick Böhm — und warum glaubten alle, er lebe vier Stunden länger?",
   "Welche Geräte halten einen Menschen für anwesend, obwohl er es nicht mehr ist?",
   "Wer hat um 21.44 Uhr die Gastkarte benutzt — und wer hatte sie vorher in der Hand?",
   "Nils sagt, er habe um 23.15 Uhr mit Yannick telefoniert. Prüfen Sie den Anruf."],
  "warn": "Alles, was zum Täter führt, steht in dieser Akte oder hinter einem ihrer Codes. In diesem Fall lügen keine Menschen — es lügen Zeitstempel."
 },

 "hergang": [
  "Freitag, 15. März 2024, 18.00 Uhr: LOOPWISE lädt zum internen Hackathon. Sechs Teams, Pizza, Mate, ein Loft mit Glasfront und offenen Leitungen. Gegen 21.00 Uhr wird es ruhig, die meisten gehen essen oder nach Hause. Yannick Böhm, 34, Gründer und CEO, bleibt im Studio im zweiten Obergeschoss.",
  "Um 23.41 Uhr kommt Lea Winter, Mitgründerin und CPO, mit dem Aufzug nach oben, weil sie ihre Ladekabel vergessen hat. Sie findet die Studiotür offen, das Licht an, den Laptop angeschlossen, das iPad aktiv. Und Yannick, der hinter dem Glastisch auf dem Boden liegt, das Gesicht zur Wand.",
  "Der Notarzt ist um 00.02 Uhr da. Yannick Böhm ist seit Stunden tot. Die Rechtsmedizin sagt am Morgen: Tod zwischen 21.45 und 22.05 Uhr, stumpfe Gewalt gegen den Kopf, Sturz gegen die Glaskante. Und die Akte, die bis dahin alle im Kopf hatten — Yannick habe noch um 23.37 Uhr eine Nachricht in den Firmenchat geschickt — ist ein Irrtum, den man nachschlagen kann. {{c:02}}"
 ],

 "plan": {
  "titel": "Das Loft",
  "lede": "Zwei Ebenen. Erdgeschoss: Eingang mit Kartenterminal, Küche, Besprechungsraum, Haupttreppe. Zweites Obergeschoss: das Studio mit dem Glastisch, daneben die Dachterrasse. Die Studiotür öffnet nur mit Firmenkarte oder mit der einen Gastkarte, die in der Küchenschublade liegt.",
  "paper": "#f1f2ee",
  "w": 680, "h": 350,
  "rooms": [
   {"l": "Eingang · Terminal", "x": 40, "y": 30, "w": 280, "h": 44},
   {"l": "Küche", "x": 40, "y": 74, "w": 135, "h": 86},
   {"l": "Besprechung", "x": 175, "y": 74, "w": 145, "h": 86},
   {"l": "Lounge", "x": 40, "y": 160, "w": 200, "h": 120},
   {"l": "Treppe", "x": 240, "y": 160, "w": 80, "h": 120, "fill": "#e9ece4"},
   {"l": "Treppe", "x": 380, "y": 30, "w": 70, "h": 60, "fill": "#e9ece4"},
   {"l": "Studio 2. OG", "x": 450, "y": 30, "w": 190, "h": 170, "fill": "#eef1e8"},
   {"l": "Dachterrasse", "x": 380, "y": 90, "w": 70, "h": 190, "fill": "#f4f6ef"},
   {"l": "Flur", "x": 380, "y": 280, "w": 260, "h": 40}],
  "gaps": [[175, 120, 175, 150], [300, 200, 320, 200], [470, 200, 490, 200]],
  "texts": [
   [180, 56, "Eingang · Kartenterminal", 11, "#3b463f"],
   [107, 120, "Küche", 13, "#3b463f"],
   [247, 120, "Besprechung", 12, "#3b463f"],
   [140, 224, "Lounge", 13, "#3b463f"],
   [280, 224, "Treppe", 11, "#3b463f"],
   [415, 64, "Treppe", 11, "#3b463f"],
   [545, 118, "Studio", 16, "#3b463f"],
   [415, 190, "Dachterrasse", 10, "#3b463f"],
   [510, 305, "Flur / Aufzug", 11, "#3b463f"]],
  "extras": """<g stroke="#12705e" stroke-width="1.4" fill="none">
      <rect x="470" y="60" width="120" height="52" rx="3"/>
      <path d="M470 86 L590 86"/>
    </g>
    <text x="530" y="80" text-anchor="middle" font-family="Consolas,monospace" font-size="9" fill="#12705e">Glastisch</text>
    <text x="530" y="102" text-anchor="middle" font-family="Consolas,monospace" font-size="8" fill="#5c6b60">Tatort: Boden dahinter</text>
    <text x="360" y="22" text-anchor="middle" font-family="Consolas,monospace" font-size="9" fill="#5c6b60">1. Ebene links · 2. Ebene rechts</text>
    <text x="360" y="338" text-anchor="middle" font-family="Consolas,monospace" font-size="9" fill="#5c6b60">Die Gastkarte liegt in der Küchenschublade, linker Auszug.</text>""",
  "caption": "Schematische Skizze. Jede Türöffnung am Terminal und an der Studiotür wird elektronisch protokolliert."
 },

 "befund": {
  "lede": "Studio, 2. OG, gesichert 00.15–03.40 durch das LKA Berlin. Tatortfotografie, Spurensicherung, Asservate.",
  "items": [
   ["B-1", "Yannick Böhm lag hinter dem Glastisch auf dem Rücken, Kopf zur Wand, Beine angezogen. Blut am Hinterkopf, eine Lache von etwa 40 cm Durchmesser, bereits angetrocknet."],
   ["B-2", "Glastisch (160 × 90 cm, 12 mm Sicherheitsglas): die südwestliche Ecke ist <strong>ausgebrochen</strong>, splitternd, mit Blut und Haaren am Bruchrand. Der Tisch steht 80 cm von der Stelle, an der der Kopf lag."],
   ["B-3", "Neben dem Tisch auf dem Boden: ein umgestoßener Bürostuhl, ein Kugelschreiber, ein Notizblock. Auf dem obersten Blatt: <em>„N.A. — Export 12.03. — 2,3 Mio — Käufer? Konto?“</em>"],
   ["B-4", "Auf dem Tisch: Laptop (offen, gesperrt, Netzteil angeschlossen), iPad (aktiv, entsperrt, Chat-App offen), zwei Kaffeetassen, eine Wasserflasche, eine leere Tablettenpackung Ibuprofen."],
   ["B-5", "Die oberste Schreibtischschublade ist offen. Darin: ein <strong>leerer Festplattenrahmen</strong> (2,5-Zoll), ein USB-C-Kabel, ein Notizbuch. Kein Datenträger. Das Asservat liegt hinter Code 06. {{c:06}}"],
   ["B-6", "Am Türgriff innen und an der Klinke außen: keine verwertbaren Abdrücke. Das Türschloss ist elektronisch, unbeschädigt."],
   ["B-7", "Am Boden zwischen Tisch und Tür: ein einzelner Schuhabdruck, glatte Sohle, Größe 44, ohne Profil — keinem Schuh zuzuordnen."],
   ["B-8", "In der Küche, erdgeschossig: die Schublade mit den Gastkarten ist geschlossen, nicht verschlossen. Karte 07 fehlt im Fach. Sie wird um 00.40 Uhr im Fach gefunden, mit einem feuchten Fingerabdruck auf der Rückseite."],
   ["B-9", "Kein Blut außerhalb des Studios. Keine Spuren eines Kampfes. Die Studiotür stand offen, das Licht brannte."],
   ["B-10", "Yannicks Handy lag unter dem Tisch, Display gesprungen, Akku bei 61 Prozent, entsperrt. Letzte App im Vordergrund: der Chat. Der Verlauf von 21.42 Uhr liegt hinter Code 05. {{c:05}}"],
   ["B-11", "Die Dachterrasse: Tür geschlossen, nicht abgeschlossen. Auf dem Boden eine umgeworfene Wasserflasche, sonst nichts. <span class='q'>(nachrichtlich)</span>"]
  ]
 },

 "obduktion": {
  "lede": "Dr. med. Antje Kroll, Rechtsmedizin Berlin, 16.03.2024, 09.20 Uhr.",
  "items": [
   ["O-1", "<strong>Todeszeit: 21.45 bis 22.05 Uhr.</strong> Körpertemperatur, Totenstarre, Totenflecke, Mageninhalt (Pizza 20.10, weitgehend entleert). „Mit den Uhrendaten ist 21.50 bis 21.55 sehr wahrscheinlich.“"],
   ["O-2", "Todesursache: <strong>epidurales Hämatom</strong> nach Schädelfraktur links okzipital, Folge eines Aufpralls gegen eine scharfe Glasunterkante. Der Tod trat nach wenigen Minuten ein, nicht sofort."],
   ["O-3", "Zweite Verletzung: eine <strong>Prellmarke an der rechten Schläfe</strong>, 3 × 2 cm, frisch, mit leichter Unterblutung — passend zu einem Stoß oder Schlag mit einer flachen, harten Fläche."],
   ["O-4", "Keine Abwehrverletzungen an Händen und Unterarmen. Der Verstorbene hat den Angriff nicht kommen sehen."],
   ["O-5", "Kein Alkohol über 0,4 Promille, keine Drogen, kein Medikament außer Ibuprofen. Gesund, 1,86 m, 82 kg."],
   ["O-6", "Nach dem Sturz war der Verstorbene noch 2 bis 6 Minuten handlungsfähig; es gibt keine Hinweise auf einen Rettungsversuch. <span class='q'>(nachrichtlich)</span>"]
  ]
 },

 "technik": {
  "lede": "Gerätejournale, Plattform-Exporte, Türprotokoll, Asservate. Zwei Spuren sind Pflichtspuren.",
  "items": [
   ["K-1", "<strong>Smartwatch (Apple Watch Series 7), ausgelesen:</strong> Pulsaufzeichnung endet am 15.03. um <strong>21.52.14 Uhr</strong>. Die Sturzerkennung war in den Einstellungen <strong>deaktiviert</strong>; deshalb kein Notruf. Keine weiteren Bewegungsdaten."],
   ["K-2", "<strong>Türprotokoll Kesselhaus</strong> (Terminal Eingang und Studio 2. OG), 15.03.:<br><span class='q' style='color:#241f19'>21.29 · Karte 04 (Nils Achterberg) · Ausgang<br>21.44 · <strong>Gastkarte 07</strong> · Eingang<br>21.44 · Gastkarte 07 · Studio 2. OG<br>22.03 · Gastkarte 07 · Ausgang<br>22.03 · Gastkarte 07 · Studio 2. OG (Ausgang)<br>23.41 · Karte 02 (Lea Winter) · Eingang<br>23.55 · Karte 02 · Ausgang (Rettung)</span> {{c:01}}"],
   ["K-3", "<strong>WLAN-Zugriffspunkte:</strong> Yannicks Handy meldet sich am Studio-AP letztmalig um <strong>21.51.07 Uhr</strong>. Danach offline. Sein <strong>iPad</strong> bleibt durchgehend online und verbunden bis 23.58 Uhr — es hält den Chat-Status „aktiv“."],
   ["K-4", "<strong>Slack-Export:</strong> Die Nachricht „Ich pushe den letzten Commit, bis gleich“ um 23.37 Uhr wurde von Yannicks Konto gesendet — als <strong>geplante Nachricht</strong>, erstellt am 15.03. um 20.12 Uhr („später senden“). Zusätzlich: ein Bot-Post um 23.37 („nightly build started“). {{c:02}}"],
   ["K-5", "<strong>Yannicks Mailbox:</strong> Anruf von Nils Achterberg, 23.15 Uhr, Dauer 0:16, nicht angenommen. Transkript der Ansage ist nicht vorhanden. In der Akte: Nils behauptet, er habe „kurz mit ihm gesprochen“. {{c:04}}"],
   ["K-6", "<strong>Gastkarte 07:</strong> Rückseite mit feuchtem Fingerabdruck — Daumen, passend zu Nils Achterberg (Vergleich mit Kaffeetasse in seinem Büro). Die Karte liegt in der Küchenschublade, Zugang für alle Mitarbeiter."],
   ["K-7", "<strong>Festplattenrahmen</strong> in der Schreibtischschublade: leer, Kabel abgezogen, Schrauben von Hand gelöst. Kein Datenträger im Raum, in Yannicks Tasche oder im Spind."],
   ["K-8", "<strong>Sprachnachricht 19.10 Uhr</strong> (Code 03) und <strong>Chat 21.42 Uhr</strong> (Code 05) sind die beiden Pflichtspuren. Ohne sie lässt sich Motiv und Anwesenheit nicht schließen."]
  ]
 },

 "verdacht": {
  "lede": "Fünf Menschen mit Zugang, fünf Erklärungen. Vier davon halten einer Überprüfung stand — eine nicht.",
  "keys": ["nils", "lea", "baran", "sophie", "timo"],
  "taeter_key": "nils",
  "nudges": {
   "lea": "Frau Winter saß von 21.00 bis 22.10 Uhr in einem Video-Call mit zwei Investoren — Aufzeichnung, Teilnehmerliste, Bildschirmfreigabe. Sie hat Yannick um 23.55 gefunden und den Notruf gewählt.",
   "baran": "Herr Yildiz hat um 21.47 einen Deploy ausgelöst. Der Push zur Zwei-Faktor-Bestätigung ging auf sein Handy und wurde bestätigt — mit seinem Finger, an seinem Gerät. Ein Mensch kann nicht gleichzeitig deployen und zuschlagen.",
   "sophie": "Frau Marquardt saß von 20.45 bis 23.10 Uhr beim Abendessen im Restaurant gegenüber, mit sechs Zeugen und einer Kellnerrechnung. Sie ist die Einzige, die den ganzen Abend außerhalb des Hauses war — und die Einzige, die es beweisen kann.",
   "timo": "Herr Reck saß im Kino, 21.30 bis 23.20 Uhr, mit einem Freund. Er hat den Bot gebaut, der um 23.37 Uhr gepostet hat — das macht ihn verdächtig und unschuldig zugleich."
  },
  "cards": [
   {"name": "Nils Achterberg", "role": "CTO", "age": "39",
    "intro": "Mitgründer und Technikchef von LOOPWISE. Verantwortet die Datenplattform, hat den Export-Mechanismus gebaut. Verheiratet, ein Kind, wohnt in Prenzlauer Berg, zehn Minuten mit dem Rad.",
    "motive": "Yannick hatte am 12.03. entdeckt, dass 2,3 Millionen anonymisierte Nutzerprofile über eine Exportfunktion an einen Datenhändler gegangen waren — gebaut und freigegeben von Nils. Am Samstagmorgen wollte Yannick die Belege an die Aufsicht und an die Investoren geben. {{c:03}}",
    "quote": "„Ich bin um zwanzig nach neun gegangen, ich war müde. Yannick war noch oben, ich habe ihm gesagt, er soll nicht so lange machen. Um Viertel nach elf habe ich ihn angerufen — er ist nicht rangegangen, ich habe auf die Mailbox gesprochen. Ich habe ihn heute Nacht nicht gesehen. Die Gastkarte? Die liegt in der Küche, die kann jeder nehmen.“ ",
    "quote_src": "Vernehmung 16.03., 01.50 Uhr",
    "notes": "Türprotokoll: eigene Karte 21.29 raus. Danach Gastkarte 07 um 21.44 rein und 22.03 raus. Auf der Rückseite der Gastkarte sein Daumenabdruck. Am rechten Handrücken eine frische, oberflächliche Kratzspur. Er sagt, er sei um 21.20 Uhr gegangen — das Protokoll sagt 21.29."},

   {"name": "Lea Winter", "role": "CPO", "age": "31",
    "intro": "Mitgründerin, Produktchefin, hält 22 Prozent der Anteile. Hat Yannick 2021 kennengelernt, sie gründeten LOOPWISE zu zweit. Sie hat ihn gefunden.",
    "motive": "Der Streit der letzten Wochen: Yannick wollte sie als Produktchefin ablösen, weil sie die Finanzierungsrunde aus ihrer Sicht zu billig abgeschlossen hatte. Sie hätte Anteile und Posten verloren.",
    "quote": "„Ich war um neun im Call mit Griffin und Nakamura, das hat bis zehn nach zehn gedauert, ich habe noch die Aufzeichnung. Danach bin ich nach Hause, geduscht, und um halb zwölf zurück, weil ich mein Ladekabel vergessen hatte. Ich habe ihn gefunden. Ich habe den Notruf gewählt. Ich habe nicht angefasst.“ ",
    "quote_src": "Vernehmung 16.03., 00.40 Uhr",
    "notes": "Video-Call 21.00–22.10 Uhr, Aufzeichnung und Teilnehmerliste der Plattform liegen vor. Restaurant? Nein — sie war zu Hause, allein, nach dem Call. Das ist ihr einziger unbestätigter Zeitraum: 22.10 bis 23.41. Für die Tatzeit 21.52 hat sie ein maschinelles Alibi."},

   {"name": "Baran Yildiz", "role": "Entwickler", "age": "26",
    "intro": "Backend-Entwickler, seit zwei Jahren im Team. Hat die Export-Pipeline mitgebaut, aber nicht freigegeben. Yannick hatte ihm im Januar eine Abmahnung geschrieben.",
    "motive": "Die Abmahnung: Baran hatte ohne Freigabe Daten in die Staging-Umgebung kopiert. Er fürchtete, bei der Aufklärung als Sündenbock dazustehen — und er wusste, wie der Export funktioniert.",
    "quote": "„Ich war am Rechner, ich habe den Deploy für das Demo-Feature gemacht, um 21.47. Danach habe ich Pizza geholt und bin um halb zwölf gefahren. Ich war nicht oben im Studio, ich war die ganze Zeit im Erdgeschoss, im Besprechungsraum.“ ",
    "quote_src": "Vernehmung 16.03., 02.30 Uhr",
    "notes": "CI-Log: Deploy 21.47.12 von seinem Token, 2FA-Push auf sein Gerät, Bestätigung 21.47.29, Geräte-ID eindeutig. Zwei Kollegen sahen ihn bis 22.30 im Besprechungsraum. Kein Zugang zur Gastkarte? Doch — jeder. Aber er hat sie nicht benutzt."},

   {"name": "Sophie Marquardt", "role": "Investorin", "age": "38",
    "intro": "Partnerin bei Griffin Ventures, Lead-Investorin der Runde. Sitzt seit der Finanzierung im Beirat. War am Freitag zum Hackathon eingeladen und blieb bis zum Abendessen.",
    "motive": "Yannick hatte ihr am Donnerstag am Telefon gesagt, er werde „die Zahlen vor der Unterschrift offenlegen“ — ein Hinweis auf Bewertungsbetrug. Für Griffin stand eine halbe Million auf dem Spiel.",
    "quote": "„Ich war ab Viertel vor neun im Restaurant gegenüber, mit dem gesamten Griffin-Team und zwei Beratern. Wir haben bis kurz nach elf gegessen. Danach bin ich ins Hotel gefahren. Ich war heute Nacht nicht in diesem Gebäude.“ ",
    "quote_src": "Vernehmung 16.03., 03.10 Uhr",
    "notes": "Restaurant „Osteria Nero“, Reservierung 20.45 Uhr für acht Personen, Kellner bestätigt Anwesenheit bis 23.10 Uhr, Rechnung 23.12 Uhr. Hotel-Check-in 23.40 Uhr, bestätigt. Kein Motivzugriff auf die Gebäudekarten."},

   {"name": "Timo Reck", "role": "Praktikant", "age": "22",
    "intro": "Praktikant im dritten Monat, baut den Nightly-Bot und die Statusautomatisierung. Kennt das Loft besser als die meisten, weil er jeden Abend als Letzter geht.",
    "motive": "Keines. Er hat Yannick bewundert. Er hat den Bot gebaut, der um 23.37 Uhr die Nachricht in den Chat gestellt hat — und damit den Zeitirrtum ausgelöst, ohne es zu wissen.",
    "quote": "„Ich war im Kino, ich und mein Kumpel, der Film ging um halb zehn los. Danach sind wir noch was essen gegangen. Ich bin gegen eins nach Hause. Den Bot habe ich Donnerstag fertig gebaut, der läuft nach Zeitplan, ich habe damit nichts zu tun.“ ",
    "quote_src": "Vernehmung 16.03., 03.40 Uhr",
    "notes": "Kino Cinestar, Ticket 15.03., 21.30 Uhr, Saal 4, Platz F7; Freund bestätigt. Bot-Konfiguration: täglicher Post um 23.37 Uhr aus dem Repo, unabhängig von Personen. Kein Zugang zur Studio-Ebene (Praktikantenkarte öffnet nur EG)."}
  ]
 },

 "zeuge": {
  "name": "Hakan Demir", "rolle": "Hakan Demir, 44, Facility-Manager des Kesselhaus. Kein Verdächtiger: er war zur Tatzeit im Erdgeschoss mit der jährlichen Brandmelderprüfung beschäftigt, hat das Türsystem administriert und die Gastkarte ausgegeben.",
  "quote": """„Die Gastkarte 07 hängt in der Küchenschublade, linker Auszug, das weiß jeder im Haus. Sie öffnet das Erdgeschoss und das Studio im zweiten Obergeschoss, weil wir sie für Handwerker brauchen.<br><br>
    Das System protokolliert jede Öffnung, mit Karte und Uhrzeit, auf die Sekunde. Es gibt keine Ausnahme, kein Passwort, keinen Generalschlüssel für die Studiotür — außer meinem, und mein Schlüssel hängt seit Freitagabend in meinem Büro, versiegelt, weil ich im Haus war.<br><br>
    Und ich sage Ihnen eines: Am Freitag war die halbe Firma da. Aber um Viertel vor zehn war nur noch einer oben, und das war der Chef.“ """,
  "src": "Vernehmung 16.03., 02.55 Uhr"
 },

 "zeit": {
  "lede": "Zwei Uhren in dieser Akte sind falsch: der Chat und der Anruf. Alle Gerätezeiten sind maschinell, alle Aussagen als solche gekennzeichnet.",
  "rows": [
   ["18.00", "Beginn des Hackathons, 14 Personen im Haus.", "Teilnehmerliste"],
   ["19.10", "Yannick schickt Lea eine Sprachnachricht zum Export.", "Code 03"],
   ["20.10", "Yannick isst Pizza mit dem Team im Erdgeschoss.", "Lieferbeleg, Zeugen"],
   ["20.12", "Yannick erstellt eine Slack-Nachricht und plant sie für 23.30 Uhr.", "Slack-Export (K-4)"],
   ["21.00", "Lea beginnt den Video-Call mit Griffin und Nakamura.", "Aufzeichnung"],
   ["21.20", "Nils sagt im Team, er gehe jetzt nach Hause.", "Zeugen (Baran, Timo)"],
   ["21.29", "<strong>Nils verlässt das Gebäude mit Karte 04.</strong>", "Türprotokoll (K-2)"],
   ["21.42", "Yannick schreibt Nils: „Ich habe die Platte. Komm hoch.“", "Chat (Code 05)"],
   ["21.43", "Nils antwortet: „Bin gleich da.“", "Chat (Code 05)"],
   ["21.44", "<strong>Gastkarte 07 öffnet die Eingangstür und die Studiotür.</strong>", "Türprotokoll (K-2)"],
   ["21.47", "Baran löst den Deploy aus und bestätigt per Zwei-Faktor-App.", "CI-Log (K-7)"],
   ["21.51.07", "Yannicks Handy meldet sich letztmalig am Studio-AP.", "WLAN (K-3)"],
   ["21.52.14", "<strong>Yannicks Puls endet.</strong>", "Smartwatch (K-1)"],
   ["22.03", "<strong>Gastkarte 07 verlässt das Gebäude.</strong>", "Türprotokoll (K-2)"],
   ["22.10", "Leas Video-Call endet, sie fährt nach Hause.", "Aufzeichnung"],
   ["23.10", "Sophie Marquardt verlässt das Restaurant.", "Kellner, Rechnung"],
   ["23.15", "<strong>Nils ruft Yannick an — der Anruf geht auf die Mailbox, 0:16.</strong>", "Mailbox (Code 04)"],
   ["23.37", "Slack: „Ich pushe den letzten Commit, bis gleich“ — geplante Nachricht; dazu der Bot-Post.", "Slack-Export (Code 02)"],
   ["23.41", "Lea betritt das Gebäude mit Karte 02.", "Türprotokoll (K-2)"],
   ["23.55", "Lea findet Yannick und wählt den Notruf.", "Notrufprotokoll"],
   ["00.02", "Notarzt trifft ein, Yannick ist seit Stunden tot.", "Rettungsdienst"],
   ["00.40", "Gastkarte 07 wird in der Küchenschublade gefunden.", "Asservat (K-6)"],
   ["01.50", "Nils gibt an, um 21.20 Uhr gegangen zu sein und um 23.15 mit Yannick gesprochen zu haben.", "Vernehmung"],
   ["04.10", "Aktenlage liegt vor.", "LKA Berlin"]
  ],
  "claims": [
   ["21.20", "Nils will das Gebäude um 21.20 Uhr verlassen haben. Das Türprotokoll sagt 21.29."],
   ["23.15", "Nils will „kurz mit Yannick gesprochen“ haben. Der Anruf dauerte 22 Sekunden und ging auf die Mailbox."],
   ["23.37", "Alle im Haus glaubten, Yannick habe um 23.37 noch geschrieben. Die Nachricht war geplant."]
  ]
 },

 "hinweise": [
  ["Hinweis 1 — Zeit", "Die Obduktion sagt 21.45 bis 22.05. Die Uhr am Handgelenk sagt 21.52. Damit ist der Fall entschieden — aber nur, wenn Sie erklären können, warum fünf Menschen fest davon überzeugt waren, Yannick habe vier Stunden später noch gearbeitet."],
  ["Hinweis 2 — Anwesenheit", "Ein Mensch ist anwesend, solange seine Geräte es sind. Prüfen Sie, welches Gerät bis 23.58 online blieb, obwohl sein Besitzer es nicht mehr war. Und prüfen Sie, ob die Nachricht um 23.37 wirklich um 23.37 geschrieben wurde."],
  ["Hinweis 3 — Tür", "Zwischen 21.29 und 22.03 wurde das Gebäude zweimal mit derselben Karte betreten und verlassen, die niemandem gehört. Diese Karte liegt in einer Schublade, die jeder öffnen kann — aber nur einer hat seine Fingerabdrücke darauf hinterlassen."],
  ["Hinweis 4 — Chat", "Um 21.42 Uhr schreibt Yannick einer Person, sie solle hochkommen. Um 21.43 antwortet sie. Um 21.44 öffnet die Gastkarte die Studiotür. Der Chat ist Code 05 — lesen Sie ihn zweimal, und dann rechnen Sie: elf Minuten bis zum Pulsstillstand."],
  ["Hinweis 5 — Anruf", "Nils sagt, er habe um 23.15 mit Yannick gesprochen. Die Mailbox hat 22 Sekunden aufgezeichnet. Hören Sie sich die Nachricht an: Wer auf eine Mailbox spricht, spricht mit einem Toten — und weiß es in diesem Fall nicht."]
 ],

 "loesung": {
  "taeter": "Nils Achterberg",
  "bestaetigung": "Richtig. Aber begründen Sie es ohne die Sprachnachricht: ein Türprotokoll, ein Fingerabdruck, elf Minuten.",
  "steps": [
   "<strong>Die Tatzeit.</strong> Die Obduktion grenzt den Tod auf 21.45 bis 22.05 Uhr ein. Die Smartwatch liefert die Sekunde: 21.52.14. Ab 21.51 ist Yannicks Handy nicht mehr im WLAN; das iPad bleibt online und hält den Chat-Status „aktiv“. Genau daraus entstand der Irrtum, der die ganze Nacht beherrschte.",
   "<strong>Der Zeitbetrug.</strong> Drei Dinge ließen Yannick bis 23.37 Uhr lebendig erscheinen: sein iPad, das weiter online war; die Slack-Nachricht um 23.37, die er um 20.12 selbst verfasst und für später geplant hatte; und der Bot-Post seines Praktikanten, der täglich um 23.37 läuft. Keine dieser drei Nachrichten wurde von einem lebenden Menschen geschrieben.",
   "<strong>Wer war im Haus?</strong> Das Türprotokoll ist die einzige harte Quelle. Nils verlässt das Gebäude um 21.29 mit seiner Karte. Um 21.44 öffnet <strong>Gastkarte 07</strong> die Eingangstür und die Studiotür, um 22.03 verlässt dieselbe Karte das Gebäude. Auf der Rückseite der Karte: sein Daumenabdruck.",
   "<strong>Warum er zurückkam.</strong> Um 21.42 schreibt Yannick ihm: „Ich habe die Platte. Komm hoch.“ Um 21.43 antwortet Nils: „Bin gleich da.“ Elf Minuten später endet der Puls. Yannicks Notizblock nennt den Export vom 12.03., 2,3 Millionen Profile, ein Konto, einen Käufer. In der Schreibtischschublade liegt ein leerer Festplattenrahmen — der Datenträger fehlt.",
   "<strong>Das Motiv.</strong> Die Sprachnachricht von 19.10 Uhr ist der Schlüssel: Yannick hatte entdeckt, dass Nils die Exportfunktion gebaut und 2,3 Millionen Nutzerprofile an einen Datenhändler verkauft hatte. Am Samstagmorgen wollte er die Belege an Aufsicht und Investoren geben. Für Nils bedeutete das nicht Kündigung, sondern Strafrecht.",
   "<strong>Die Lüge.</strong> Nils sagt, er sei um 21.20 Uhr gegangen und habe um 23.15 Uhr „kurz mit Yannick gesprochen“. Das Protokoll sagt 21.29. Die Mailbox hat 22 Sekunden aufgezeichnet — er hat auf ein Totengespräch gesprochen, ohne es zu wissen. Und er hat eine Erklärung für die Gastkarte, aber keine dafür, dass sein Fingerabdruck darauf ist.",
   "<strong>Der eine Fehler.</strong> Er hat die Gastkarte nicht abgewischt. Er hat sie zurückgelegt, weil ihr Fehlen am Morgen aufgefallen wäre — und weil er ein Mann ist, der Systeme ordentlich hinterlässt. Diese Ordnung hat ihn überführt."
  ],
  "hergang": "Um 21.20 sagt Nils im Team, er gehe nach Hause. Er verlässt das Gebäude um 21.29, geht um die Ecke und bleibt stehen, weil sein Telefon vibriert: Yannick hat ihm geschrieben, dass er die Platte hat. Nils antwortet, er sei gleich da, geht zurück, nimmt die Gastkarte aus der Küchenschublade und fährt mit dem Aufzug ins zweite Obergeschoss. Sie streiten — leise, weil im Erdgeschoss noch zwei Leute sitzen. Yannick steht hinter dem Glastisch, zeigt auf den Notizblock, sagt den Namen des Käufers. Nils stößt ihn weg, Yannick fällt, schlägt mit dem Hinterkopf gegen die Glaskante und bleibt liegen. Nils nimmt die Festplatte aus dem Rahmen, steckt sie ein, wischt sich die Hände an der Jeans ab und geht. Um 22.03 ist er draußen. Er hat geglaubt, es sei ein Unfall in einem Streit, und er hat geglaubt, niemand könne wissen, dass er noch einmal im Haus war. Um 23.15 ruft er an, um zu hören, ob Yannick rangeht — und spricht auf die Mailbox. Am nächsten Morgen sagt er, er sei um 21.20 Uhr gegangen. Das Protokoll sagt 21.29. Und die Karte in seinem Namen sagt 21.44.",
  "warum_nicht": [
   ["Lea Winter", "Video-Call mit zwei Investoren von 21.00 bis 22.10 Uhr, Aufzeichnung und Teilnehmerliste. Für die Tatzeit ist sie maschinell gedeckt. Für 22.10 bis 23.41 hat sie kein Alibi — aber zu diesem Zeitpunkt war Yannick seit zwanzig Minuten tot."],
   ["Baran Yildiz", "Deploy um 21.47.12, bestätigt per Zwei-Faktor-App auf seinem eigenen Gerät um 21.47.29. Ein Mensch kann nicht gleichzeitig in der CI-Konsole und im Studio stehen. Zwei Kollegen sahen ihn bis 22.30 im Besprechungsraum."],
   ["Sophie Marquardt", "Restaurant gegenüber, acht Personen, Kellner, Rechnung 23.12 Uhr, Hotel-Check-in 23.40 Uhr. Sie ist die Einzige, die den gesamten Abend außerhalb des Gebäudes war."],
   ["Timo Reck", "Kino 21.30 bis 23.20 Uhr, Ticket und Freund. Er hat den Bot gebaut, der den Zeitirrtum auslöste — der Bot ist sein Alibi für die falsche Zeit, nicht sein Motiv."]
  ],
  "fehler": "Nils hat an alles gedacht, was ein Techniker denkt: Zeitstempel, Bot, geplante Nachricht, Festplatte. Er hat nicht daran gedacht, dass eine Karte aus Plastik Fingerabdrücke behält. Und er hat nicht gewusst, dass die Nachricht um 23.37 nicht seine Idee war, sondern Yannicks letzte Vorbereitung für einen Montag, den er nicht mehr erlebte.",
  "schluss": "Die Akte ist vollständig: eine Uhr, die um 21.52 stehen bleibt, ein iPad, das bis 23.58 online bleibt, eine geplante Nachricht um 23.37, ein Türprotokoll mit einer fremden Karte und ein Fingerabdruck auf deren Rückseite. Kein Indiz ist Zierrat."
 },

 "codes": [
  {"nr": "01", "typ": "dokument", "pflicht": False,
   "titel": "Türprotokoll Kesselhaus",
   "meta": "15./16.03.2024 · Terminal EG und Studio 2. OG",
   "behoerde": "Kesselhaus Facility · Zutrittssystem K7",
   "datum": "16.03.2024, 00.40 Uhr",
   "headline": "Zutrittsprotokoll (Auszug, Karten 01–09)",
   "body": """<table>
      <tr><th>Zeit</th><th>Tür</th><th>Karte</th><th>Person / Richtung</th></tr>
      <tr><td>21.29.04</td><td>Eingang</td><td>04</td><td>Nils Achterberg · Ausgang</td></tr>
      <tr><td><strong>21.44.10</strong></td><td><strong>Eingang</strong></td><td><strong>07 (Gast)</strong></td><td><strong>Eingang</strong></td></tr>
      <tr><td><strong>21.44.38</strong></td><td><strong>Studio 2. OG</strong></td><td><strong>07 (Gast)</strong></td><td><strong>Öffnung</strong></td></tr>
      <tr><td><strong>22.03.12</strong></td><td><strong>Studio 2. OG</strong></td><td><strong>07 (Gast)</strong></td><td><strong>Öffnung</strong></td></tr>
      <tr><td><strong>22.03.31</strong></td><td><strong>Eingang</strong></td><td><strong>07 (Gast)</strong></td><td><strong>Ausgang</strong></td></tr>
      <tr><td>23.41.02</td><td>Eingang</td><td>02</td><td>Lea Winter · Eingang</td></tr>
      <tr><td>23.55.47</td><td>Eingang</td><td>02</td><td>Lea Winter · Ausgang (Rettung)</td></tr>
    </table>
    <p class="dnote">Das System zeichnet Öffnungen auf die Sekunde auf. Karte 07 ist die Gastkarte, sie wird in der Küchenschublade aufbewahrt und öffnet Erdgeschoss und Studio. Zwischen 21.29 und 23.41 wurde keine andere Karte benutzt.</p>
    <span class="dokstamp">Auszug</span>"""},

  {"nr": "02", "typ": "dokument", "pflicht": False,
   "titel": "Slack-Export",
   "meta": "15.03.2024 · Kanal #general",
   "behoerde": "LOOPWISE · Plattform-Export",
   "datum": "16.03.2024, 03.05 Uhr",
   "headline": "Nachrichten und Metadaten",
   "body": """<table>
      <tr><th>Zeit</th><th>Absender</th><th>Nachricht</th><th>Metadaten</th></tr>
      <tr><td>21.42.11</td><td>Yannick Böhm</td><td>„Ich habe die Platte. Komm hoch.“</td><td>DM an N. Achterberg</td></tr>
      <tr><td>21.43.02</td><td>Nils Achterberg</td><td>„Bin gleich da.“</td><td>Mobil, WLAN „Kesselhaus-EG“</td></tr>
      <tr><td>23.37.00</td><td>Yannick Böhm</td><td>„Ich pushe den letzten Commit, bis gleich“</td><td><strong>scheduled_message</strong><br>erstellt 15.03., 20.12.44</td></tr>
      <tr><td>23.37.04</td><td>Nightly Bot</td><td>„nightly build started (#2841)“</td><td>Webhook, Repo LOOPWISE/core</td></tr>
    </table>
    <p class="dnote">Die Nachricht um 23.37 wurde nicht zu diesem Zeitpunkt geschrieben: Sie wurde um 20.12 verfasst und für 23.30 geplant („Später senden“). Der Zeitstempel der Zustellung ist echt, der Zeitpunkt des Schreibens liegt vier Stunden früher.</p>
    <span class="dokstamp">Export</span>"""},

  {"nr": "03", "typ": "memo", "pflicht": True,
   "titel": "Sprachnachricht an Lea",
   "meta": "15.03.2024 · 19.10 Uhr · LOOPWISE intern",
   "geraet": "iPhone · Messenger-Sprachnachricht",
   "audio": {"voice": "de-DE-ChristophNeural", "rate": "+3%", "filter": "memo",
     "text": "Lea, ich habe es. Ich sitze seit heute Mittag an dem Export-Log. Nils hat am zwölften zwei Komma drei Millionen Profile rausgeschoben, über die alte Funktion, die er gebaut hat. An einen Händler, ich habe die Mail, ich habe die Rechnung. Es gibt eine Festplatte, die liegt in meiner Schublade, da ist alles drauf. Ich rede morgen früh mit ihm, allein. Wenn er mir eine Erklärung gibt, gehen wir sauber damit um. Wenn nicht, geht es an die Aufsicht. Und an Griffin. Sag noch nichts, ja? Nicht an Sophie, nicht an das Team. Ich will nicht, dass es aussieht wie eine Intrige."},
   "transkript": """<p>„Lea, ich habe es. Ich sitze seit heute Mittag an dem Export-Log. Nils hat am zwölften zwei Komma drei Millionen Profile rausgeschoben, über die alte Funktion, die er gebaut hat. An einen Händler, ich habe die Mail, ich habe die Rechnung. Es gibt eine Festplatte, die liegt in meiner Schublade, da ist alles drauf. Ich rede morgen früh mit ihm, allein. Wenn er mir eine Erklärung gibt, gehen wir sauber damit um. Wenn nicht, geht es an die Aufsicht. Und an Griffin. Sag noch nichts, ja? Nicht an Sophie, nicht an das Team. Ich will nicht, dass es aussieht wie eine Intrige.“</p>
    <p class='q' style='color:#8b93aa'>Aufnahme 19.10.22, Dauer 0:40. Empfangsbestätigung 19.10.24. Lea hat die Nachricht um 23.47 gehört, nach dem Notruf.</p>"""},

  {"nr": "04", "typ": "anruf", "pflicht": False,
   "titel": "Mailbox · 23.15 Uhr",
   "meta": "15.03.2024 · Anruf Nils Achterberg · nicht angenommen",
   "geraet": "iPhone von Y. Böhm · Mailbox",
   "audio": {"voice": "de-DE-ChristophNeural", "rate": "+7%", "filter": "telefon",
     "text": "Yannick, ich bin's. Ich habe noch mal über heute Abend nachgedacht. Ich glaube, wir sollten das morgen machen, nicht am Telefon, nicht in diesem Ton. Wenn du wach bist, ruf mich an. Egal wann. Aber ruf mich an."},
   "transkript": """<p>„Yannick, ich bin's. Ich habe noch mal über heute Abend nachgedacht. Ich glaube, wir sollten das morgen machen, nicht am Telefon, nicht in diesem Ton. Wenn du wach bist, ruf mich an. Egal wann. Aber ruf mich an.“</p>
    <p class='q' style='color:#8b93aa'>Anruf 23.15.04, Dauer 0:16, auf die Mailbox gesprochen. Kein Gespräch zustande gekommen. Ein Hinweis darauf, dass der Anrufer am Abend zuvor Kontakt hatte und ihn nun vermeidet.</p>"""},

  {"nr": "05", "typ": "chat", "pflicht": True,
   "titel": "Direktnachricht 21.42",
   "meta": "15.03.2024 · DM Yannick Böhm ↔ Nils Achterberg",
   "avatar": "NA",
   "chatname": "Nils Achterberg",
   "chatmeta": "zuletzt online 15.03., 21.43",
   "body": """<div class="msg in">Ich habe die Platte. Komm hoch. Wir reden jetzt.<span class="mt">21.42</span></div>
    <div class="msg in">Nicht morgen, nicht Montag. Jetzt. Ich habe keine Lust mehr auf Deals.<span class="mt">21.42</span></div>
    <div class="msg out">Ich bin noch um die Ecke. Bin gleich da.<span class="mt">21.43</span></div>
    <div class="msg in">Tür ist offen. Beeil dich.<span class="mt">21.43</span></div>
    <div class="msg out">Zwei Minuten.<span class="mt">21.43</span></div>
    <p style="font-family:Consolas,monospace;font-size:10px;letter-spacing:.12em;color:#5f7386;text-align:center;margin:16px 0 0">Keine weiteren Nachrichten in diesem Verlauf.</p>"""},

  {"nr": "06", "typ": "foto", "pflicht": False,
   "titel": "Asservat 4 · Festplattenrahmen",
   "meta": "Sichergestellt 16.03.2024, 01.05 Uhr · Studio",
   "asservat": "Asservat 4 · leerer Wechselrahmen",
   "datum": "Foto: 16.03.2024",
   "body": """<svg viewBox="0 0 320 160" role="img" aria-label="Skizze Asservat">
      <rect x="0" y="0" width="320" height="160" fill="#eef0e8"/>
      <g stroke="#2f3a33" fill="none" stroke-width="1.6">
        <rect x="70" y="42" width="180" height="76" rx="4" fill="#dfe3d6"/>
        <rect x="86" y="56" width="148" height="48" rx="2" stroke-dasharray="5 4"/>
        <circle cx="80" cy="50" r="2.2" fill="#2f3a33"/>
        <circle cx="240" cy="50" r="2.2" fill="#2f3a33"/>
        <path d="M250 80 L292 80" stroke="#12705e" stroke-width="2"/>
      </g>
      <text x="160" y="34" text-anchor="middle" font-family="Consolas,monospace" font-size="10" fill="#2f3a33">2,5-Zoll-Rahmen · Fach leer</text>
      <text x="160" y="86" text-anchor="middle" font-family="Georgia,serif" font-size="12" fill="#6b7a6e">kein Datenträger</text>
      <text x="160" y="140" text-anchor="middle" font-family="Consolas,monospace" font-size="9" fill="#4a5a4f">Schrauben von Hand gelöst · Kabel abgezogen · kein Blut</text>
      <text x="298" y="74" text-anchor="end" font-family="Consolas,monospace" font-size="9" fill="#12705e">SATA</text>
    </svg>
    <p class="dnote">Der Rahmen lag in der obersten Schreibtischschublade, geöffnet. Die Festplatte fehlt. Sie wurde weder im Gebäude noch in der Wohnung des Beschuldigten gefunden — sie ist bis heute nicht aufgetaucht.</p>"""}
 ]
}
