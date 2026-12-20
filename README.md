# Krimifälle — fünf Akten zum Selberlösen

Ein Offline-Projekt: fünf geschlossene Kriminalfälle als HTML-Akten. Die entscheidenden
Spuren liegen als **QR-Codes** in der Akte. Wer sie mit dem Handy scannt, bekommt keine
saubere Beweismitteilung, sondern ein getarntes Alltagsmedium: einen Anrufbeantworter,
eine Sprachmemo, ein Diktiergerät, einen Funkspruch, ein Behördenformular, einen Chat.

Alles läuft lokal. Kein Internet, keine CDN-Abhängigkeit, keine Schriftarten von außen.

![Startseite der Krimifälle](docs/startseite.png)

**Live lesen:** <https://felixp04-creator.github.io/krimifaelle/> — die Akten und Code-Seiten
funktionieren dort vollständig; nur die QR-Bilder entstehen im lokalen Server.

---

## Starten

**`Spielen.cmd` doppelklicken.** Das Fenster zeigt die Adresse fürs Handy an, zum Beispiel:

```
Handy-Adresse: http://192.168.178.42:8099/
```

Das Handy muss im **gleichen WLAN** sein. Fenster offen lassen — es ist der Server.
Beenden mit `Strg+C` oder Fenster schließen.

Ohne Server geht es auch: `01_falkenmoor/akte.html` direkt im Browser öffnen. Dann fehlen
nur die QR-Bilder — jeder QR-Kasten ist gleichzeitig ein Link auf seine Spur, Ton spielt
aus dem Ordner `audio/`.

Von Hand geht es auch:

```bat
cd C:\Krimifälle
py -3 server.py
```

Dann am Rechner `http://127.0.0.1:8099/` öffnen.

---

## Spielen

1. Die Startseite öffnen und einen Fall wählen — jeder Fall läuft für sich, in beliebiger Reihenfolge.
2. In der Akte stehen sechs QR-Kästen: **Pflichtspur** oder **Ergänzung**.
3. Mit der Handy-Kamera scannen → die Spur öffnet sich als getarntes Medium.
   Jede Spur hat einen Abspielknopf (falls Ton vorhanden) und ein aufklappbares Transkript.
4. Zurück zur Akte, weiterlesen, Verdächtige prüfen, Zeitachse gegen die Belege halten.
5. Unten im Abschnitt **Verdächtige** einen Namen anklicken. Falscher Tipp → ein Stups,
   kein Urteil. Richtiger Tipp → Bestätigung.
6. Die vollständige Auflösung steht ganz unten hinter **„Lösung aufdecken“**.

**Ohne Handy:** Jeder QR-Kasten ist auch ein Link. Alternativ auf der Startseite
`03-04` eingeben (= Fall 03, Code 04).

Gescannte Codes werden im Browser gespeichert; in der Akte steht dann `Codes 3/6`.

**Startseite:** Fallkarten mit Jahr, Ort, Aktenzeichen, Kurzfassung und einer Spur-Anzeige
(sechs Punkte + `n/6`). Darüber liegt ein Gesamtfortschritt über alle 30 Spuren. Wer einen
Fall richtig anklagt, bekommt auf der Karte die Marke **Gelöst**. Tasten `1`–`5` öffnen den
Fall direkt, **Fortschritt löschen** setzt alles zurück. Der QR-Code rechts führt das Handy
im gleichen WLAN auf dieselbe Seite.

---

## Aufbau

```
Krimifälle\
├─ Spielen.cmd            Server starten (Doppelklick)
├─ server.py              lokaler Server, QR-Erzeugung, Code-Routing
├─ index.html             Startseite: Fallkarten, QR, Code-Eingabe (generiert)
├─ start.html             gleiche Seite unter altem Namen (generiert)
├─ _shared\
│   ├─ style.css          gemeinsame Optik aller Akten und Geräte
│   ├─ akte.js            Scan-Zähler, Urteil, Lösungs-Knopf
│   └─ code.js            Player, Transkript, Scan-Eintrag
├─ _bau\
│   ├─ build.py           Generator: Fall-Modul → akte.html + 6 Code-Seiten
│   ├─ landing.py         Generator: Startseite aus den Fall-Modulen
│   ├─ audio.py           TTS + Klangfilter → audio/NN.mp3
│   └─ cases\
│       ├─ case01_falkenmoor.py
│       ├─ case02_schlafwagen.py
│       ├─ case03_premiere.py
│       ├─ case04_hackathon.py
│       └─ case05_weinprobe.py
├─ 01_falkenmoor\         akte.html · code-01…06.html · audio\
├─ 02_schlafwagen\
├─ 03_premiere\
├─ 04_hackathon\
└─ 05_weinprobe\
```

Die Ordner `01_…` bis `05_…` sind **erzeugt**. Änderungen gehören in `_bau\cases\*.py`,
danach neu bauen.

---

## Die fünf Fälle

| Nr | Titel | Ort und Zeit | Täter | Was den Fall entscheidet |
|----|-------|--------------|-------|--------------------------|
| 01 | Der Fall Falkenmoor | Lüneburger Heide, 1994 | Lindqvist | Regen, verriegelte Terrassentür, ungestörte Kiesschicht |
| 02 | Schlafwagen 9 | Nachtzug Wien–Hamburg, 2023 | Lass | Schließsystem: Öffnung 02.09, die er bestreitet |
| 03 | Die Premiere | Stadttheater, 1987 | Bahlmann | Cue 21.47 auf Band, fehlender Theaterdolch in seiner Schublade |
| 04 | Hackathon | Berlin, 2024 | Achterberg | Türkarte 07 um 21.44, Fingerabdruck auf der Rückseite |
| 05 | Die Weinprobe | Mosel, 1978 | Scherf | Kontrollbuch 22.01, postmortale Rippenbrüche, Thermograph 23.12 |

Jeder Fall hat fünf Verdächtige, ein Zeugenprotokoll, eine Zeitachse mit einer
ausdrücklich unbelegten Zeile und fünf eskalierende Hinweise.

---

## Neu bauen

```bat
py -3 _bau\build.py 03      REM nur Fall 03
py -3 _bau\build.py         REM alle Fälle + start.html
py -3 _bau\audio.py 03      REM nur die Audios von Fall 03
```

Immer `py -3` (Python 3.14) verwenden. Ein blankes `python` zeigt in dieser Umgebung
auf die virtuelle Umgebung von Hermes (Python 3.11) — die kann die f-Strings in
`build.py` nicht übersetzen.

`build.py` schreibt `akte.html`, `code-01.html` … `code-06.html` und die Startseite
(`index.html` + `start.html`) neu.
`audio.py` braucht Internet (edge-tts) und `ffmpeg`; es legt `<fall>\audio\NN.mp3` an.
Fehlt eine mp3, zeigt die Code-Seite den Player ohne Ton — die Seite selbst bleibt gültig.

---

## Einen neuen Fall schreiben

1. `_bau\cases\case06_<name>.py` anlegen, Aufbau wie einer der vorhandenen Fälle.
2. **Deutsche Anführungszeichen nie als ASCII-`"` in einen String schreiben.** Entweder
   `„…“` als echte Typografie verwenden (U+201E / U+201C) oder die Konstanten `Q`/`Z`
   aus `case02` übernehmen. Sonst bricht der String und Python meldet
   `SyntaxError: invalid character '—'`.
3. `{{c:NN}}` im Fließtext setzt den QR-Kasten für Code NN ein. **Jeder der sechs Codes
   muss mindestens einmal referenziert sein**, sonst ist er im Spiel nicht auffindbar.
4. Bauen, Audio erzeugen, Codes prüfen (siehe unten).

## Prüfen, ob alles steht

```bat
py -3 _bau\build.py
py -3 -c "import urllib.request,zxingcpp,io;from PIL import Image;d=urllib.request.urlopen('http://127.0.0.1:8099/qr/01_falkenmoor/01').read();print(zxingcpp.read_barcodes(Image.open(io.BytesIO(d)))[0].text)"
```

Erwartete Ausgabe: `http://<LAN-IP>:8099/f/01_falkenmoor/01`.
Der QR-Code wird als PNG ausgeliefert (nicht als SVG) — das lesen Handykameras zuverlässiger.

---

## Fair-Play-Regeln dieses Projekts

Diese Regeln gelten für jeden Fall und sind der Grund, warum die Akten funktionieren:

- **Erst die Lösung, dann die Beweise, dann der Text.** Kein Indiz ohne Funktion.
- **Jeder Unschuldige hat ein Alibi, das nicht von seiner eigenen Aussage abhängt** —
  ein Türprotokoll, eine Videoaufzeichnung, ein Deploy-Log, acht Zeugen.
- **Die Lüge des Täters bricht an Mechanik, nicht an Gefühl:** eine Klinge ist zu schmal,
  Rippen brechen ohne Blutung, ein Puls endet um 21.52, ein Schlüsselbuch führt Uhrzeiten.
- **Genau eine Zeile der Zeitachse ist unbelegt** — und sie gehört dem Täter.
- **Falscher Tipp = Stups, nicht Strafe.** Die Auflösung gibt es nur auf Wunsch.
- **Alles Lösungsrelevante steht in der Akte oder hinter einem ihrer Codes.** Nichts
  bleibt im Kopf des Autors.

---

## Technisches

- Server: `server.py`, Port **8099**, bindet `0.0.0.0`.
- Routen: `/` und `/start.html` · `/<slug>/akte.html` · `/f/<slug>/<nr>` ·
  `/qr/<slug>/<nr>` (PNG) · `/qr/start`.
- Pakete: `qrcode`, `pillow`, `edge-tts` (nur zum Bauen von Audio), `ffmpeg` im PATH.
- Wenn das Handy die Seite nicht erreicht: Windows-Firewall fragen, ob Python im
  **privaten Netzwerk** eingehend darf.
- Auf GitHub ist die Seite nur lesbar: die QR-Codes entstehen im Server (sie enthalten die
  jeweilige WLAN-Adresse). Der Screenshot oben zeigt deshalb die Beispiel-Adresse
  `192.0.2.10`, einen reservierten Platzhalter.

---

## Lizenz

© Felix — alle Rechte vorbehalten. Klonen, spielen und lesen ist ausdrücklich erlaubt;
Weiterveröffentlichung der Fälle oder kommerzielle Nutzung nur mit Erlaubnis.
