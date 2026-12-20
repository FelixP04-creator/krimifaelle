#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator für die Krimifälle.
Liest _bau/cases/*.py und schreibt pro Fall:
  <slug>/akte.html, <slug>/code-XX.html, start.html

Aufruf:  python _bau/build.py            (alle Fälle)
         python _bau/build.py 01         (nur Fall 01)
"""
import sys, re, json, html, importlib.util, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CASEDIR = pathlib.Path(__file__).resolve().parent / "cases"

# ---------------------------------------------------------------- Helfer

def esc(s):
    return html.escape(str(s), quote=False)

def code_widget(case, c):
    """QR-Block, der in beliebigen HTML-Feldern per {{c:04}} eingesetzt wird.

    Achtung: Der Block steht meist mitten in einem <p>. Deshalb ausschließlich
    Phrasing-Content (span/img/a) verwenden — ein <div> würde den Absatz
    schließen und der HTML-Parser würde das <a> in mehrere Stücke zerreißen.
    """
    tag = "Pflichtspur" if c.get("pflicht") else "Ergänzung"
    return f'''<a class="qrblock" href="code-{c["nr"]}.html" data-code="{c["nr"]}" data-slug="{case["slug"]}"><span class="qrart"><span class="qrfail"><b>{c["nr"]}</b><span>QR erscheint im Server-Modus</span></span><img alt="QR-Code {c["nr"]}" loading="lazy" src="/qr/{case["slug"]}/{c["nr"]}" onerror="this.style.display='none'"></span><span class="qrtext"><span class="qrtag">{tag}</span><b>{esc(c["titel"])}</b><span>{esc(c.get("meta",""))}<br>Mit dem Handy scannen · oder hier klicken</span></span></a>'''

def inject(case, s):
    if not s:
        return ""
    def rep(m):
        nr = m.group(1)
        c = next((x for x in case["codes"] if x["nr"] == nr), None)
        return code_widget(case, c) if c else m.group(0)
    return re.sub(r"\{\{c:(\d{2})\}\}", rep, s)

def plan_svg(p):
    W, H = p.get("w", 660), p.get("h", 400)
    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Schematischer Grundriss">']
    out.append('''<defs><pattern id="hatch" width="7" height="7" patternTransform="rotate(45)" patternUnits="userSpaceOnUse">
      <line x1="0" y1="0" x2="0" y2="7" stroke="#cbb896" stroke-width="1"/></pattern></defs>''')
    if p.get("terrace"):
        x, y, w, h = p["terrace"]
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#hatch)" stroke="#cbb896"/>')
    # Räume
    for r in p.get("rooms", []):
        out.append(f'<rect x="{r["x"]}" y="{r["y"]}" width="{r["w"]}" height="{r["h"]}" fill="{r.get("fill","#f0e5cd")}" stroke="#6d6154" stroke-width="3"/>')
    # Öffnungen (weiße Linien)
    for (x1, y1, x2, y2) in p.get("gaps", []):
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{p.get("paper","#f5eddc")}" stroke-width="4"/>')
    # Treppe
    if p.get("stairs"):
        x, y, w, h = p["stairs"]
        out.append('<g stroke="#8a7a60" stroke-width="1.4">')
        n = max(4, int(w / 8))
        for k in range(n + 1):
            xx = x + k * (w / n)
            out.append(f'<line x1="{xx:.1f}" y1="{y}" x2="{xx:.1f}" y2="{y+h}"/>')
        out.append('</g>')
    # Beschriftungen
    for t in p.get("texts", []):
        x, y, label = t[0], t[1], t[2]
        size = t[3] if len(t) > 3 else 13
        color = t[4] if len(t) > 4 else "#3a322a"
        rot = f' transform="rotate({t[5]} {x} {y})"' if len(t) > 5 else ""
        fam = "Consolas,monospace" if (len(t) > 4 and t[4].startswith("#8e")) else "Georgia,serif"
        out.append(f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{color}" '
                   f'text-anchor="middle"{rot}{" font-style=\'italic\'" if size>12 else ""}>{esc(label)}</text>')
    if p.get("extras"):
        out.append(p["extras"])
    out.append("</svg>")
    return "\n".join(out)

# ---------------------------------------------------------------- Akte

def render_akte(case):
    c = case
    codes = c["codes"]
    nav = [("i", "Hergang"), ("ii", "Das Haus" if c.get("plan") else "Der Ort"),
           ("iii", "Tatort"), ("iv", "Obduktion"), ("v", "Kriminaltechnik"),
           ("vi", "Verdächtige"), ("vii", "Zeuge"), ("viii", "Zeitachse"),
           ("ix", "Hinweise"), ("x", "Lösung")]
    navhtml = "\n".join(f'<a href="#{a}">{b}</a>' for a, b in nav)

    def finds(block, cls="find"):
        if not block: return ""
        lede = f'<p class="lede">{block["lede"]}</p>' if block.get("lede") else ""
        items = "\n".join(
            f'<li><span class="id">{i}</span><span>{inject(c, txt)}</span></li>'
            for i, txt in block["items"])
        return f'{lede}<ul class="{cls}">{items}</ul>'

    cards = []
    for s in c["verdacht"]["cards"]:
        cards.append(f'''<article class="card">
      <header><h3>{esc(s["name"])}</h3><span class="role">{esc(s["role"])}</span><span class="age">{esc(s.get("age",""))}</span></header>
      <p>{inject(c, s["intro"])}</p>
      <span class="lbl">Motivlage</span><p>{inject(c, s["motive"])}</p>
      <span class="lbl">Eigene Angaben</span>
      <blockquote>{s["quote"]}<span class="who">{esc(s.get("quote_src",""))}</span></blockquote>
      <span class="lbl">Sonstiges</span><p>{inject(c, s["notes"])}</p>
    </article>''')

    z = c["zeit"]
    zrows = "\n".join(
        f'<tr><td class="t">{esc(t)}</td><td>{inject(c, e)}</td><td>{esc(src)}</td></tr>'
        for t, e, src in z["rows"])
    zclaims = "\n".join(
        f'<tr class="claim"><td class="t">{esc(t)}</td><td>{inject(c, e)}</td><td>keine Bestätigung</td></tr>'
        for t, e in z.get("claims", []))

    hints = "\n".join(
        f'<details><summary>{esc(t)}</summary><p>{inject(c, h)}</p></details>' for t, h in c["hinweise"])

    sol = c["loesung"]
    steps = "\n".join(f"<li>{inject(c, s)}</li>" for s in sol["steps"])
    why = "\n".join(
        f'<li style="margin-bottom:10px"><strong>{esc(n)}</strong> — {inject(c, t)}</li>' for n, t in sol["warum_nicht"])

    picks = "\n".join(
        f'<button data-k="{esc(k)}">{esc(s["name"])}</button>'
        for k, s in zip(c["verdacht"]["keys"], c["verdacht"]["cards"]))

    h = c["hergang"]
    hhtml = "\n".join(f"<p>{inject(c, p)}</p>" for p in h)

    witness = c["zeuge"]
    planblock = ""
    if c.get("plan"):
        planblock = f'''<h2 id="ii"><span class="num">II</span> {esc(c["plan"].get("titel","Der Ort"))}</h2>
  <p class="lede">{inject(c, c["plan"].get("lede",""))}</p>
  <figure>{plan_svg(c["plan"])}<figcaption>{esc(c["plan"].get("caption",""))}</figcaption></figure>'''

    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(c["titel"])} — Akte {esc(c["aktenzeichen"])}</title>
<link rel="stylesheet" href="../_shared/style.css">
</head>
<body class="akte" data-slug="{c["slug"]}" data-total="{len(codes)}" style="--accent:{c.get("accent","#8e2118")};--paper:{c.get("paper","#f5eddc")};--paper2:{c.get("paper2","#efe4cc")}">
<main class="sheet">

  <div class="kicker">
    <span>{esc(c["dienststelle"])} &nbsp;·&nbsp; Akte {esc(c["aktenzeichen"])}</span>
    <span>{esc(c["kicker2"])}</span>
    <span>Stand: {esc(c["stand"])}</span>
  </div>

  <div class="stamp">{esc(c.get("stempel","Geheim"))}</div>

  <h1>{esc(c["titel"])}<span>{esc(c["untertitel"])}</span></h1>

  <div class="box">
    <h3>Auftrag an den Bearbeiter</h3>
    {c["auftrag"]["html"]}
    <p style="margin-bottom:6px"><strong>Vier Fragen führen zum Ziel:</strong></p>
    <ol>{"".join(f"<li>{inject(c, q)}</li>" for q in c["auftrag"]["fragen"])}</ol>
    <p class="warn">{inject(c, c["auftrag"].get("warn", "Alles, was zum Täter führt, steht in dieser Akte. Nichts davon ist Zufall. Aber nicht alles, was jemand sagt, ist wahr."))}</p>
  </div>

  <nav>
    {navhtml}
    <span class="spring"></span>
    <span class="codecount" id="codecount">Codes 0/{len(codes)}</span>
  </nav>

  <h2 id="i"><span class="num">I</span> Was geschehen ist</h2>
  {hhtml}

  {planblock}

  <h2 id="iii"><span class="num">III</span> Tatortbefund</h2>
  {finds(c["befund"])}

  <h2 id="iv"><span class="num">IV</span> Obduktion</h2>
  {finds(c["obduktion"])}

  <h2 id="v"><span class="num">V</span> Kriminaltechnik und Auskünfte</h2>
  {finds(c["technik"])}

  <h2 id="vi"><span class="num">VI</span> Die {len(c["verdacht"]["cards"])} Verdächtigen</h2>
  <p class="lede">{inject(c, c["verdacht"]["lede"])}</p>
  <div class="cards">
    {"".join(cards)}
  </div>

  <h2 id="vii"><span class="num">VII</span> Der Zeuge</h2>
  <p class="lede">{esc(witness["rolle"])}</p>
  <blockquote>{witness["quote"]}<span class="who">{esc(witness.get("src",""))}</span></blockquote>

  <h2 id="viii"><span class="num">VIII</span> Zeitachse</h2>
  <p class="lede">{esc(z["lede"])}</p>
  <div class="tw">
  <table>
    <thead><tr><th>Zeit</th><th>Ereignis</th><th>Belegt durch</th></tr></thead>
    <tbody>
    {zrows}
    {zclaims}
    </tbody>
  </table>
  </div>

  <h2 id="ix"><span class="num">IX</span> Bevor Sie raten</h2>
  <p class="lede">Fünf Hinweise, eskalierend. Jeder öffnet sich einzeln.</p>
  {hints}

  <h3 style="margin-top:34px">Ihr Urteil</h3>
  <p>Wen klagt die Akte an?</p>
  <div class="picks" id="picks">
    {picks}
  </div>
  <div id="verdict"></div>

  <h2 id="x"><span class="num">X</span> Lösung</h2>
  <p class="lede">Nicht klicken, solange Sie eine eigene Theorie haben.</p>
  <button class="reveal" id="revealBtn">Lösung aufdecken</button>

  <div id="loesung">
    <div class="solution">
      <p class="kicker" style="border:0;padding:0;margin-bottom:6px"><span>Aktenauszug · Auswertung</span><span>{esc(c["aktenzeichen"])}</span></p>
      <p class="killer">Der Täter ist <b>{esc(sol["taeter"])}</b>.</p>
      <ol class="steps">{steps}</ol>
      <h3>Was in jener Nacht geschah</h3>
      <p>{inject(c, sol["hergang"])}</p>
      <h3>Warum nicht die anderen</h3>
      <ul style="margin:0 0 0 20px;padding:0">{why}</ul>
      <h3>Der eine Fehler</h3>
      <p>{inject(c, sol["fehler"])}</p>
      <p class="warn" style="margin-top:22px">{inject(c, sol.get("schluss","Alles, was zu diesem Ergebnis führt, steht in dieser Akte."))}</p>
    </div>
  </div>

  <p class="fine">{esc(c.get("fussnote", "Akte " + c["aktenzeichen"] + " · " + c["dienststelle"] + " · Fiktiver Fall. Jede Person, jeder Ort und jedes Unternehmen ist erfunden."))}</p>
</main>
<script src="../_shared/akte.js"></script>
<script>window.CASE_NUDGE = {json.dumps(c["verdacht"]["nudges"], ensure_ascii=False)}; window.CASE_TAETER = {json.dumps(c["verdacht"]["taeter_key"], ensure_ascii=False)}; window.CASE_OK = {json.dumps(sol.get("bestaetigung","Richtig. Aber eine Anklage ist eine Begründung, kein Gefühl: Können Sie die anderen ausschließen und die Spuren nennen, die nur auf diese Person zeigen?"), ensure_ascii=False)};</script>
</body>
</html>
'''

# ---------------------------------------------------------------- Code-Seiten

DEV = {}

def dev_anruf(c):
    nr = c["nr"]
    return f'''<div class="cdev dev-anruf" id="dev">
  <div class="ab-top"><span>Anrufbeantworter</span><span>{esc(c.get("geraet",""))}</span></div>
  <div class="ab-lcd">
    <div class="ab-msg" id="lcd">Neue Nachricht</div>
    <div class="ab-num" id="lcdnum">1</div>
  </div>
  <div class="ab-tape"><div class="reel" id="reelA"></div><div class="reel" id="reelB"></div></div>
  <div class="ab-ctrl">
    <button class="playbtn" id="play" aria-label="Nachricht abspielen">&#9654;</button>
    <div class="ab-bar"><i id="bar"></i></div>
    <span class="ab-time" id="time">0:00</span>
  </div>
</div>'''

def dev_memo(c):
    return f'''<div class="cdev dev-memo" id="dev">
  <div class="memo-top"><span>Sprachnotiz</span><span>{esc(c.get("geraet",""))}</span></div>
  <div class="wave" id="wave"></div>
  <div class="memo-play">
    <button class="playbtn" id="play" aria-label="Notiz abspielen">&#9654;</button>
    <div class="memo-bar"><i id="bar"></i></div>
    <span class="memo-time" id="time">0:00</span>
  </div>
</div>'''

def dev_funk(c):
    return f'''<div class="cdev dev-funk" id="dev">
  <div class="funk-top"><span>Funkverkehr · Kanal {esc(c.get("kanal","4"))}</span><span>{esc(c.get("geraet",""))}</span></div>
  <div class="funk-log" id="funklog">{c.get("log","")}</div>
  <div class="funk-ctrl">
    <button class="playbtn" id="play" aria-label="Mitschnitt abspielen">&#9654;</button>
    <div class="funk-bar"><i id="bar"></i></div>
    <span class="memo-time" id="time">0:00</span>
  </div>
</div>'''

def dev_brief(c):
    return f'''<div class="cdev dev-brief">
  <div class="bhead"><span>{esc(c.get("absender",""))}</span><span>{esc(c.get("datum",""))}</span></div>
  {c["body"]}
</div>'''

def dev_zeitung(c):
    return f'''<div class="cdev dev-zeitung">
  <div class="zh">{esc(c.get("blatt",""))} · {esc(c.get("datum",""))}</div>
  <h2>{esc(c.get("headline",""))}</h2>
  <div class="zsub">{esc(c.get("sub",""))}</div>
  <div class="ztext">{c["body"]}</div>
</div>'''

def dev_dok(c):
    return f'''<div class="cdev dev-dok">
  <div class="dhead"><span>{esc(c.get("behoerde",""))}</span><span>{esc(c.get("datum",""))}</span></div>
  <h2>{esc(c.get("headline",""))}</h2>
  {c["body"]}
</div>'''

def dev_chat(c):
    return f'''<div class="cdev dev-chat">
  <div class="chat-top"><div class="chat-av">{esc(c.get("avatar",""))}</div>
    <div class="chat-name">{esc(c.get("chatname",""))}<small>{esc(c.get("chatmeta",""))}</small></div></div>
  {c["body"]}
</div>'''

def dev_foto(c):
    return f'''<div class="cdev dev-foto">
  <div class="fimg">{c.get("body","")}</div>
  <div class="flabel"><span>{esc(c.get("asservat",""))}</span><span>{esc(c.get("datum",""))}</span></div>
</div>'''

DEVS = {"anruf": dev_anruf, "memo": dev_memo, "funk": dev_funk,
        "brief": dev_brief, "zeitung": dev_zeitung, "dokument": dev_dok,
        "chat": dev_chat, "foto": dev_foto}

def render_code(case, c):
    dev = DEVS[c["typ"]](c)
    tr = ""
    if c.get("transkript"):
        tr = f'<details class="ctrans"><summary>Mitschrift / Transkript</summary>{c["transkript"]}</details>'
    audio = ""
    if c.get("audio"):
        audio = f'<audio id="audio" src="audio/{c["nr"]}.mp3" preload="metadata"></audio>'
    pflicht = "Pflichtspur" if c.get("pflicht") else "Ergänzung"
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#100f0d">
<title>Code {c["nr"]} — {esc(c["titel"])}</title>
<link rel="stylesheet" href="../_shared/style.css">
</head>
<body class="clue" data-slug="{case["slug"]}" data-code="{c["nr"]}">
<div class="cphone">
  <header class="chead">
    <div class="cno">Code {c["nr"]} / {len(case["codes"]):02d} · {pflicht}</div>
    <h1>{esc(c["titel"])}</h1>
    <div class="cmeta">{esc(c.get("meta",""))}</div>
  </header>
  {dev}
  {audio}
  {tr}
  <div class="cfoot">
    Spur aus der Akte <em>{esc(case["titel"])}</em> · {esc(case["aktenzeichen"])}<br>
    <a href="akte.html">← Zurück zur Akte</a> &nbsp;·&nbsp; <a href="../start.html">Alle Fälle</a>
  </div>
</div>
<script src="../_shared/code.js"></script>
</body>
</html>
'''

# ---------------------------------------------------------------- Startseite

def render_start(cases):
    cards = []
    for c in cases:
        cards.append(f'''<a class="fcard" href="{c["slug"]}/akte.html">
      <div class="fno">{c["nr"]}</div>
      <div class="fbody">
        <div class="fmeta">{esc(c["jahr"])} · {esc(c["ort"])}</div>
        <h3>{esc(c["titel"])}</h3>
        <p>{esc(c["teaser"])}</p>
        <div class="ftags">{''.join(f'<span>{esc(t)}</span>' for t in c["tags"])}</div>
      </div>
    </a>''')
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Krimifälle — fünf Fälle zum Selberlösen</title>
<style>
  *{{box-sizing:border-box}}
  body{{margin:0;background:#0f0e0c;color:#efe6d4;
    font-family:Georgia,"Iowan Old Style",serif;font-size:17px;line-height:1.6;
    background-image:radial-gradient(1100px 520px at 50% -10%,#26221c 0%,#0f0e0c 72%);
    padding:0 18px 60px}}
  .wrap{{max-width:920px;margin:0 auto}}
  header.top{{padding:52px 0 26px;border-bottom:1px solid #332e26}}
  .mono{{font-family:"Consolas",ui-monospace,monospace;letter-spacing:.2em;font-size:11px;
    text-transform:uppercase;color:#a1907a}}
  h1{{font-size:clamp(34px,6vw,58px);line-height:1;margin:14px 0 10px;letter-spacing:-.02em}}
  .sub{{font-style:italic;color:#b7a993;max-width:60ch}}
  .howto{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin:26px 0 30px}}
  .howto div{{border:1px solid #332e26;background:#17150f;padding:14px 16px}}
  .howto b{{display:block;font-family:"Consolas",monospace;font-size:11px;letter-spacing:.16em;
    text-transform:uppercase;color:#c08b5a;margin-bottom:6px}}
  .howto p{{margin:0;font-size:14.5px;color:#cdbfa8}}
  .cases{{display:grid;gap:14px;margin:28px 0}}
  .fcard{{display:grid;grid-template-columns:74px 1fr;gap:18px;align-items:start;
    text-decoration:none;color:inherit;border:1px solid #332e26;background:#14120d;
    padding:18px 20px;transition:.16s}}
  .fcard:hover{{border-color:#7d6543;background:#1a1710;transform:translateY(-1px)}}
  .fno{{font-family:"Consolas",monospace;font-size:30px;color:#6c5b42;line-height:1}}
  .fmeta{{font-family:"Consolas",monospace;font-size:10.5px;letter-spacing:.16em;
    text-transform:uppercase;color:#8c7b63}}
  .fcard h3{{margin:6px 0 6px;font-size:22px}}
  .fcard p{{margin:0 0 10px;color:#c3b49d;font-size:15.5px;max-width:none}}
  .ftags span{{display:inline-block;font-family:"Consolas",monospace;font-size:9.5px;
    letter-spacing:.12em;text-transform:uppercase;border:1px solid #3d372c;color:#9c8b74;
    padding:1px 7px;margin:0 6px 4px 0}}
  .qrstart{{display:grid;grid-template-columns:120px 1fr;gap:16px;align-items:center;
    border:1px solid #332e26;background:#14120d;padding:16px;margin-top:34px}}
  .qrstart img{{width:120px;height:120px;background:#fff;padding:4px}}
  .qrstart .ph{{width:120px;height:120px;display:grid;place-items:center;border:1px dashed #4a4336;
    font-family:"Consolas",monospace;font-size:10px;color:#7d6f5b;text-align:center;padding:6px}}
  code.inp{{font-family:"Consolas",monospace;background:#1c1913;border:1px solid #3d372c;
    color:#e7dcc6;padding:7px 10px;font-size:14px;width:120px}}
  footer{{margin-top:40px;border-top:1px solid #332e26;padding-top:16px;
    font-family:"Consolas",monospace;font-size:11px;color:#7d6f5b;line-height:1.9}}
  footer a{{color:#c9a26a}}
</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <div class="mono">Fünf Akten · Fünf Täter · Kein Geständnis</div>
    <h1>Krimifälle</h1>
    <p class="sub">Jeder Fall ist eine geschlossene Akte: Befunde, Obduktion, Zeugen, Zeitachse — und fünf Verdächtige, von denen einer lügt. Die entscheidenden Spuren liegen als QR-Codes in der Akte. Scannen, anhören, lesen — dann anklagen.</p>
  </header>

  <div class="howto">
    <div><b>1 · Spielen.cmd starten</b><p>Der Server läuft, solange das Fenster offen ist. Er zeigt die Adresse für dein Handy an.</p></div>
    <div><b>2 · Handy ins gleiche WLAN</b><p>Kamera-App öffnen, QR-Code in der Akte scannen. Die Spur öffnet sich als Anruf, Memo oder Funkspruch.</p></div>
    <div><b>3 · Ohne Handy</b><p>Jeder Code funktioniert auch per Klick auf den QR-Kasten — oder über die Code-Eingabe unten.</p></div>
  </div>

  <div class="cases">
    {''.join(cards)}
  </div>

  <div class="qrstart">
    <div style="position:relative;width:120px;height:120px">
      <img src="/qr/start" alt="QR-Code zur Startseite" style="position:absolute;inset:0"
           onerror="this.style.display='none';document.getElementById('qrph').style.display='grid'">
      <div id="qrph" class="ph" style="position:absolute;inset:0;display:none">QR nur im<br>Server-Modus</div>
    </div>
    <div>
      <div class="mono" style="margin-bottom:8px">Code eingeben</div>
      <p style="margin:0 0 10px;color:#c3b49d;font-size:15px">Format <code class="inp">03-04</code> = Fall 03, Code 04. Die Nummern stehen auf jedem QR-Kasten.</p>
      <input class="inp" id="codeinput" placeholder="03-04" inputmode="numeric" autocomplete="off">
      <button id="go" style="font:inherit;padding:8px 16px;background:#7d6543;color:#0f0e0c;border:0;cursor:pointer">Öffnen</button>
    </div>
  </div>

  <footer>
    Lokaler Server · keine Cloud · alle Dateien liegen in diesem Ordner.<br>
    Anleitung: <a href="README.txt">README.txt</a> · Fälle: 01 Falkenmoor · 02 Schlafwagen · 03 Premiere · 04 Hackathon · 05 Weinprobe
  </footer>
</div>
<script>
  document.getElementById('go').addEventListener('click', function(){{
    var v=document.getElementById('codeinput').value.trim();
    var m=v.match(/(\\d{{1,2}})\\D+(\\d{{1,2}})/);
    if(m) location.href='/f/'+m[1].padStart(2,'0')+'/'+m[2].padStart(2,'0');
    else alert('Bitte im Format 03-04 eingeben.');
  }});
  document.getElementById('codeinput').addEventListener('keydown', function(e){{ if(e.key==='Enter') document.getElementById('go').click(); }});
</script>
</body>
</html>
'''

# ---------------------------------------------------------------- main

def load_cases(only=None):
    cases = []
    for f in sorted(CASEDIR.glob("*.py")):
        if f.name.startswith("_"):
            continue
        spec = importlib.util.spec_from_file_location("case_" + f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        case = mod.CASE
        if only and case["nr"] != only:
            continue
        cases.append(case)
    return cases

def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    cases = load_cases(only)
    if not cases:
        print("keine Fälle gefunden"); return
    for case in cases:
        d = ROOT / case["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "akte.html").write_text(render_akte(case), encoding="utf-8")
        for c in case["codes"]:
            (d / f"code-{c['nr']}.html").write_text(render_code(case, c), encoding="utf-8")
        print(f'  {case["nr"]} {case["slug"]:<16} akte + {len(case["codes"])} Codes')
    allcases = load_cases()
    import landing
    page = landing.render(allcases)
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    (ROOT / "start.html").write_text(page, encoding="utf-8")
    print(f"index.html + start.html mit {len(allcases)} Fällen")

if __name__ == "__main__":
    main()
