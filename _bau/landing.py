# -*- coding: utf-8 -*-
"""
Erzeugt die Startseite (index.html + start.html) aus den Fall-Modulen.

Eigenständig: kein CDN, keine Webfonts, kein Tracking.
Jede Fallzeile ist ein Link auf <slug>/akte.html; Fortschritt und
"gelöst"-Marke kommen aus localStorage (Schlüssel km_<slug>).
"""
import json, html

def esc(s):
    return html.escape(str(s), quote=True)

def _rgb(hexc):
    h = hexc.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def lighten(hexc, f=0.54):
    r, g, b = _rgb(hexc)
    r, g, b = (int(c + (255 - c) * f) for c in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"


CSS = r"""
*,*::before,*::after{box-sizing:border-box}
:root{
  --bg:#08090a; --panel:#101214;
  --line:rgba(255,255,255,.10); --line2:rgba(255,255,255,.19);
  --fg:#f0efe9; --mut:#b7b4ab; --mut2:#a3a098; --mut3:#807d76;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
  --sans:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  --mono:ui-monospace,"SF Mono",Menlo,Consolas,"Courier New",monospace;
  --max:1180px;
}
html{background:var(--bg); color-scheme:dark}
body{margin:0; font-family:var(--sans); color:var(--fg); background:var(--bg);
  -webkit-font-smoothing:antialiased; overflow-x:hidden}
body::before{content:""; position:fixed; inset:0; z-index:0; pointer-events:none;
  background:
    radial-gradient(880px 480px at 10% -8%, rgba(142,33,24,.22), transparent 62%),
    radial-gradient(720px 420px at 94% 0%, rgba(31,77,122,.20), transparent 64%),
    radial-gradient(900px 620px at 50% 112%, rgba(107,31,51,.16), transparent 68%)}
body::after{content:""; position:fixed; inset:0; z-index:0; pointer-events:none; opacity:.32;
  background-image:repeating-linear-gradient(180deg, rgba(255,255,255,.03) 0 1px, transparent 1px 3px);
  mix-blend-mode:overlay}
a{color:inherit; text-decoration:none}
::selection{background:rgba(200,160,110,.28)}
:focus-visible{outline:2px solid #c9a26a; outline-offset:3px; border-radius:3px}

#bar{position:fixed; top:0; left:0; height:2px; width:0%; z-index:60;
  background:linear-gradient(90deg,#8e2118,#c9a26a 55%,#4c8f7a);
  transition:width .5s cubic-bezier(.2,.7,.2,1)}
.wrap{position:relative; z-index:1; max-width:var(--max); margin:0 auto; padding:0 30px}

/* ---------- Kopfzeile ---------- */
.top{position:sticky; top:0; z-index:40; backdrop-filter:blur(14px); -webkit-backdrop-filter:blur(14px);
  background:rgba(8,9,10,.78); border-bottom:1px solid var(--line)}
.top .wrap{display:flex; align-items:center; gap:24px; height:60px}
.brand{display:flex; align-items:center; gap:11px; font-family:var(--mono); font-size:11.5px;
  letter-spacing:.3em; text-transform:uppercase; color:#e6e2d8; white-space:nowrap}
.brand i{width:9px;height:9px;border-radius:50%;background:#a82a1f;
  box-shadow:0 0 0 3px rgba(168,42,31,.25), 0 0 15px rgba(168,42,31,.7); animation:pulse 3.6s infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.42}}
.top nav{display:flex; gap:22px; margin-left:auto; font-family:var(--mono); font-size:11px;
  letter-spacing:.16em; text-transform:uppercase; color:#b6b3aa}
.top nav a{padding:7px 0; border-bottom:1px solid transparent; transition:.2s}
.top nav a:hover{color:#f0eee8; border-color:var(--line2)}
.top .prog{font-family:var(--mono); font-size:11px; letter-spacing:.12em; color:#a9a69d;
  border:1px solid var(--line2); padding:7px 11px; white-space:nowrap}
.top .prog b{color:#eccd9c; font-weight:600}

/* ---------- Hero ---------- */
.hero{display:grid; grid-template-columns:1.3fr .8fr; gap:44px; align-items:start;
  padding:42px 0 0}
.kick{font-family:var(--mono); font-size:11px; letter-spacing:.3em; text-transform:uppercase;
  color:#c2a375; display:flex; align-items:center; gap:12px; margin-bottom:22px}
.kick::before{content:""; width:32px; height:1px; background:linear-gradient(90deg,#c2a375,transparent)}
h1{margin:0 0 16px; font-family:var(--serif); font-weight:400; letter-spacing:-.028em;
  font-size:clamp(36px,4.7vw,62px); line-height:.97}
h1 em{font-style:italic; color:#eadcc4}
h1 .thin{display:block; color:#9b9890; font-size:.31em; letter-spacing:0; margin-top:15px;
  font-style:normal; font-family:var(--sans); line-height:1.42; max-width:40ch}
.lede{margin:0 0 24px; font-size:15.5px; line-height:1.7; color:#c4c1b8; max-width:51ch}
.lede b{color:#eae7de; font-weight:600}
.cta{display:flex; flex-wrap:wrap; gap:11px; align-items:center}
.btn{display:inline-flex; align-items:center; gap:9px; height:46px; padding:0 22px;
  border:1px solid var(--line2); font-family:var(--mono); font-size:11px; letter-spacing:.16em;
  text-transform:uppercase; color:#eeece5; background:rgba(255,255,255,.04);
  transition:transform .18s, background .2s, border-color .2s}
.btn:hover{transform:translateY(-2px); background:rgba(255,255,255,.09); border-color:rgba(255,255,255,.34)}
.btn.solid{background:#efe8da; color:#0b0c0d; border-color:#efe8da; font-weight:600}
.btn.solid:hover{background:#fff}
.btn .ar{transition:transform .2s}
.btn:hover .ar{transform:translateX(3px)}
.mobilehint{display:none; margin-top:18px; font-family:var(--mono); font-size:11px;
  letter-spacing:.1em; color:#a9a69d; line-height:1.7}

/* ---------- Statistikleiste ---------- */
.stats{grid-column:1/-1; display:flex; flex-wrap:wrap; gap:0;
  margin-top:32px; border-top:1px solid var(--line)}
.stats div{flex:1 1 150px; padding:17px 22px 20px 0;
  font-family:var(--mono); font-size:10.5px; letter-spacing:.16em; text-transform:uppercase; color:#adaaa2}
.stats b{display:block; font-family:var(--serif); font-size:27px; letter-spacing:0; color:#f0eee7;
  margin-bottom:6px; font-weight:400}

/* ---------- QR-Platte ---------- */
.qrplate{justify-self:end; margin-top:6px; width:100%; max-width:296px; border:1px solid var(--line);
  background:linear-gradient(160deg,rgba(255,255,255,.055),rgba(255,255,255,.012));
  padding:17px 17px 15px; position:relative; overflow:hidden}
.qrplate .lab{font-family:var(--mono); font-size:9.5px; letter-spacing:.16em; text-transform:uppercase;
  color:#aaa79e; margin-bottom:13px; display:flex; justify-content:space-between; align-items:center; gap:8px}
.qrplate .lab em{font-style:normal; border:1px solid var(--line2); padding:3px 7px; color:#c2a375}
.qrbox{position:relative; aspect-ratio:1; width:206px; margin:0 auto; background:#f7f5ef; padding:9px}
.qrbox img{width:100%; height:100%; display:block; image-rendering:pixelated}
.qrbox .fb{display:none; position:absolute; inset:0; background:#111315; color:#8f8c84;
  font-family:var(--mono); font-size:11px; letter-spacing:.08em; text-align:center;
  place-content:center; line-height:1.9; padding:22px}
.qrbox.fail .fb{display:grid}
.qrbox.fail img{display:none}
.qrnote{margin:14px 0 0; font-size:12.5px; line-height:1.55; color:#aeaba2}
.qrhint{margin:11px 0 0; font-size:11.5px; line-height:1.55; color:#8f8c84; border-top:1px solid var(--line); padding-top:10px}
.qrurl{display:block; margin-top:10px; font-family:var(--mono); font-size:11px; letter-spacing:.02em;
  color:#e8dcc4; background:rgba(0,0,0,.42); border:1px solid var(--line); padding:8px 10px;
  overflow:hidden; text-overflow:ellipsis; white-space:nowrap}

/* ---------- Fälle ---------- */
section{padding:0 0 14px}
.sechead{display:flex; align-items:flex-end; justify-content:space-between; gap:26px;
  padding:30px 0 20px; border-top:1px solid var(--line)}
#faelle .sechead{border-top:none; padding-top:4px}
.sechead h2{margin:0; font-family:var(--serif); font-weight:400; font-size:clamp(26px,3vw,36px);
  letter-spacing:-.02em}
.sechead p{margin:9px 0 0; color:#b3b0a7; font-size:14px; max-width:54ch; line-height:1.62}
.sechead .hint{font-family:var(--mono); font-size:10.5px; letter-spacing:.14em; text-transform:uppercase;
  color:#a09d95; text-align:right; white-space:nowrap}

.cases{display:grid; gap:13px}
.case{display:grid; grid-template-columns:96px 1fr 186px; gap:24px; align-items:center;
  position:relative; padding:22px 22px 22px 20px; border:1px solid var(--line);
  background:linear-gradient(100deg, rgba(255,255,255,.038), rgba(255,255,255,.009) 62%);
  transition:transform .22s cubic-bezier(.2,.7,.2,1), border-color .22s, background .22s;
  overflow:hidden}
.case::after{content:""; position:absolute; left:0; top:0; bottom:0; width:3px;
  background:var(--al); opacity:.55; transform:scaleY(.5); transform-origin:top; transition:.28s}
.case:hover{transform:translateY(-3px); border-color:rgba(255,255,255,.26);
  background:linear-gradient(100deg, rgba(255,255,255,.065), rgba(255,255,255,.016) 62%)}
.case:hover::after{transform:scaleY(1); opacity:1; box-shadow:0 0 22px var(--al)}
.cnum{font-family:var(--serif); font-size:48px; line-height:.8; color:var(--al); opacity:.78;
  letter-spacing:-.04em; transition:.24s}
.case:hover .cnum{opacity:1}
.cmeta{display:flex; flex-wrap:wrap; align-items:center; gap:9px; margin-bottom:8px;
  font-family:var(--mono); font-size:10px; letter-spacing:.16em; text-transform:uppercase; color:#a6a39b}
.cmeta span+span::before{content:"·"; margin-right:9px; color:#4a4844}
.badge{border:1px solid var(--line2); padding:2px 7px; color:#b8b4aa; letter-spacing:.16em}
.badge.run{border-color:rgba(201,162,106,.55); color:#eccd9c}
.badge.win{border-color:var(--al); color:#0a0b0c; background:var(--al); font-weight:600}
.case h3{margin:0 0 8px; font-family:var(--serif); font-weight:400; font-size:clamp(23px,2.4vw,30px);
  letter-spacing:-.015em; line-height:1.14}
.case p{margin:0; color:#bab7ae; font-size:14.5px; line-height:1.6; max-width:62ch}
.ctags{display:flex; flex-wrap:wrap; gap:6px; margin-top:12px}
.ctags i{font-style:normal; font-family:var(--mono); font-size:9.5px; letter-spacing:.12em;
  text-transform:uppercase; color:#a6a39b; border:1px solid rgba(255,255,255,.13); padding:3px 7px}
.cside{display:flex; flex-direction:column; align-items:flex-end; gap:11px; text-align:right}
.dots{display:flex; gap:5px}
.dots i{width:7px;height:7px;border-radius:50%;border:1px solid rgba(255,255,255,.46);display:block;
  transition:.2s}
.dots i.on{background:var(--al); border-color:var(--al); box-shadow:0 0 10px var(--al)}
.cprog{font-family:var(--mono); font-size:10.5px; letter-spacing:.14em; text-transform:uppercase; color:#a6a39b}
.cprog b{color:#e2ded4; font-weight:600}
.cgo{display:inline-flex; align-items:center; gap:8px; height:38px; padding:0 15px;
  border:1px solid var(--line2); font-family:var(--mono); font-size:10px; letter-spacing:.16em;
  text-transform:uppercase; color:#eae7df; transition:.2s}
.case:hover .cgo{background:var(--al); border-color:var(--al); color:#0a0b0c; font-weight:600}
.cgo .ar{transition:transform .2s}
.case:hover .cgo .ar{transform:translateX(3px)}

/* ---------- Ablauf ---------- */
.steps{display:grid; grid-template-columns:repeat(3,1fr); gap:15px; padding:6px 0 8px}
.step{border:1px solid var(--line); background:rgba(255,255,255,.026); padding:22px 20px 24px}
.step b.n{font-family:var(--mono); font-size:10px; letter-spacing:.22em; color:#c2a375;
  display:block; margin-bottom:14px}
.step h3{margin:0 0 7px; font-family:var(--serif); font-weight:400; font-size:20px}
.step p{margin:0; color:#b3b0a7; font-size:13.5px; line-height:1.62}

/* ---------- Code-Eingabe ---------- */
.codecard{border:1px solid var(--line); background:linear-gradient(120deg,rgba(255,255,255,.052),rgba(255,255,255,.012));
  padding:28px; display:grid; grid-template-columns:1fr auto; gap:26px; align-items:center; margin:8px 0 0}
.codecard h3{margin:0 0 6px; font-family:var(--serif); font-weight:400; font-size:23px}
.codecard p{margin:0; color:#bab7ae; font-size:14px; line-height:1.62; max-width:58ch}
.codecard p code{font-family:var(--mono); color:#e6d9c0}
.codeform{display:flex; gap:9px; align-items:center}
.codeform input{width:130px; height:46px; background:rgba(0,0,0,.45); border:1px solid var(--line2);
  color:#f2eee4; font-family:var(--mono); font-size:16px; letter-spacing:.2em; text-align:center;
  padding:0 6px; text-transform:uppercase}
.codeform input::placeholder{color:#8d8a82; letter-spacing:.2em}
.codelab{display:block; font-family:var(--mono); font-size:10px; letter-spacing:.18em;
  text-transform:uppercase; color:#a6a39b; margin-bottom:7px}
.codeform .btn{height:46px}
.codemsg{font-family:var(--mono); font-size:11px; letter-spacing:.06em; color:#d19486;
  margin-top:9px; min-height:14px}

/* ---------- Fuß ---------- */
footer{margin-top:52px; border-top:1px solid var(--line); padding:28px 0 44px;
  display:flex; flex-wrap:wrap; gap:16px; align-items:center; justify-content:space-between;
  font-family:var(--mono); font-size:11.5px; letter-spacing:.09em; text-transform:uppercase; color:#bab7ae}
footer .l{display:flex; flex-wrap:wrap; gap:18px; align-items:center}
footer a{color:#d9c7a9; border-bottom:1px solid rgba(217,199,169,.4); padding-bottom:2px}
footer a:hover{color:#f4f1ea; border-color:rgba(255,255,255,.5)}
footer button{background:none; border:1px solid rgba(200,140,125,.38); color:#cf9c8d; font:inherit;
  letter-spacing:.1em; text-transform:uppercase; padding:7px 11px; cursor:pointer; transition:.2s}
footer button:hover{color:#f0c4b6; border-color:rgba(232,179,162,.7); background:rgba(200,110,90,.1)}

.reveal{opacity:0; transform:translateY(14px)}
.reveal.in{opacity:1; transform:none; transition:opacity .55s ease, transform .55s cubic-bezier(.2,.7,.2,1)}
@media (prefers-reduced-motion:reduce){
  .reveal{opacity:1; transform:none}
  .case,.btn,.cgo,#bar{transition:none}
  .brand i{animation:none}
}

@media (max-width:1000px){
  .hero{grid-template-columns:1fr; gap:34px; padding-top:44px}
  .qrplate{justify-self:start; max-width:340px}
  .stats{margin-top:30px}
  .case{grid-template-columns:62px 1fr; gap:16px; padding:20px 17px}
  .cnum{font-size:36px}
  .cside{grid-column:1/-1; flex-direction:row; align-items:center; justify-content:space-between;
    border-top:1px solid var(--line); padding-top:13px; margin-top:2px; text-align:left}
  .steps{grid-template-columns:1fr}
  .codecard{grid-template-columns:1fr; gap:16px}
  .sechead{flex-direction:column; align-items:flex-start; gap:8px}
  .sechead .hint{display:none}
}
@media (max-width:760px){
  .qrplate{display:none}
  .mobilehint{display:block}
}
@media (max-width:640px){
  .wrap{padding:0 18px}
  .top nav{display:none}
  .top .prog{margin-left:auto}
  h1{font-size:clamp(34px,9.5vw,50px)}
  h1 .thin{font-size:.42em; margin-top:14px}
  .lede{font-size:15px}
  .stats div{flex:1 1 46%; padding:18px 12px 20px 0}
  .stats b{font-size:24px}
  .case h3{font-size:23px}
  .ctags{display:none}
  .codeform{width:100%}
  .codeform input{flex:1; width:auto}
  .btn{justify-content:center}
  .cta .btn{flex:1 1 100%}
}
"""

BODY = r"""
<div id="bar" aria-hidden="true"></div>

<header class="top">
  <div class="wrap">
    <div class="brand"><i></i>Krimifälle</div>
    <nav>
      <a href="#faelle">Fälle</a>
      <a href="#ablauf">Ablauf</a>
      <a href="#code">Code</a>
    </nav>
    <div class="prog"><b id="tcount">0</b> / __TOTAL__ Spuren</div>
  </div>
</header>

<main class="wrap">
  <section class="hero">
    <div>
      <div class="kick">Fünf Akten · Fünf Täter · Kein Geständnis</div>
      <h1>Fünf Akten.<br><em>Ein Täter</em> pro Fall.
        <span class="thin">Lies die Akte. Scanne die Spuren. Klage an — und erfahre erst danach, ob du recht hattest.</span>
      </h1>
      <p class="lede">Jeder Fall ist eine geschlossene Akte: Tatort, Obduktion, Kriminaltechnik, fünf Verdächtige und eine Zeitachse, in der genau eine Zeile unbelegt ist. Die entscheidenden Spuren liegen als QR-Codes <b>in der Akte selbst</b> — als Anruf, Sprachmemo, Funkspruch, Chat oder Behördenformular. Jeder Fall lässt sich einzeln lösen, in beliebiger Reihenfolge.</p>
      <div class="cta">
        <a class="btn solid" href="#faelle">Fall wählen <span class="ar">→</span></a>
        <a class="btn" href="#ablauf">So funktioniert’s</a>
      </div>
      <p class="mobilehint">Du liest das auf dem Handy — wähle unten einen Fall. Gescannte Spuren werden auf diesem Gerät gezählt.</p>
    </div>

    <aside class="qrplate">
      <div class="lab"><span>Vom Rechner aufs Telefon</span><em>WLAN</em></div>
      <div class="qrbox" id="qrbox">
        <img src="/qr/start" alt="QR-Code zur Startseite" onerror="this.parentNode.classList.add('fail')">
        <div class="fb">Code erscheint, sobald<br>der Server läuft:<br>Spielen.cmd doppelklicken</div>
      </div>
      <p class="qrnote">Handy ins gleiche WLAN, Code scannen — die Akte öffnet sich auf dem Telefon.</p>
      <code class="qrurl" id="lanurl">Startseite: Spielen.cmd starten</code>
      <p class="qrhint">Kein Handy zur Hand? In der Akte lässt sich jeder Code auch direkt anklicken.</p>
    </aside>

    <div class="stats">
      <div><b>5</b>Fälle</div>
      <div><b>30</b>QR-Spuren</div>
      <div><b>10</b>Hörspuren</div>
      <div><b>100 %</b>offline</div>
    </div>
  </section>

  <section id="faelle">
    <div class="sechead">
      <div>
        <h2>Die Fälle</h2>
        <p>Jeder Fall steht für sich. Öffne den, der dich interessiert — Fortschritt und Lösung bleiben pro Fall getrennt.</p>
      </div>
      <div class="hint">Tasten 1–5 öffnen einen Fall</div>
    </div>
    <div class="cases">
__ROWS__
    </div>
  </section>

  <section id="ablauf">
    <div class="sechead">
      <div>
        <h2>So läuft ein Fall</h2>
        <p>Kein Zeitlimit, keine Punkte, keine Hinweise, die man kaufen kann. Nur Papier und das, was die Figuren gesagt haben.</p>
      </div>
    </div>
    <div class="steps">
      <div class="step"><b class="n">01 — Lesen</b><h3>Akte öffnen</h3>
        <p>Auftrag, Hergang, Tatort, Obduktion, Kriminaltechnik, Verdächtige, Zeuge, Zeitachse. Alles, was die Polizei hatte — und die Fragen, die sie nicht beantworten konnte.</p></div>
      <div class="step"><b class="n">02 — Scannen</b><h3>Spuren freilegen</h3>
        <p>Sechs QR-Codes pro Fall. Scannen heißt anhören oder lesen: Anrufbeantworter, Memo, Funk, Brief, Zeitung, Asservat. Ohne Handy geht es per Klick auf den Kasten.</p></div>
      <div class="step"><b class="n">03 — Anklagen</b><h3>Urteil abgeben</h3>
        <p>Unten im Abschnitt „Verdächtige“ einen Namen wählen. Falscher Tipp: ein Stups, kein Urteil. Richtiger Tipp: Bestätigung. Die volle Auflösung gibt es nur auf Wunsch.</p></div>
    </div>
  </section>

  <section id="code">
    <div class="codecard">
      <div>
        <h3>Code eingeben</h3>
        <p>Die Nummern stehen auf jedem QR-Kasten: <code>03-04</code> heißt Fall 03, Spur 04. Praktisch, wenn die Kamera gerade nicht mitspielt.</p>
      </div>
      <div>
        <label class="codelab" for="codeinput">Spur-Code</label>
        <form class="codeform" id="codeform" autocomplete="off">
          <input id="codeinput" placeholder="03-04" inputmode="numeric" aria-label="Fall und Code, zum Beispiel 03-04">
          <button class="btn" type="submit">Öffnen</button>
        </form>
        <div class="codemsg" id="codemsg"></div>
      </div>
    </div>
  </section>

  <footer>
    <div class="l">
      <span>Offline · lokal · kein Tracking</span>
      <a href="#faelle">↑ Nach oben</a>
    </div>
    <div class="l">
      <span id="footprog">0 von __TOTAL__ Spuren</span>
      <button id="reset" type="button">Fortschritt löschen</button>
    </div>
  </footer>
</main>
"""

ROW = r"""
      <a class="case reveal" href="__SLUG__/akte.html" data-slug="__SLUG__" data-nr="__NR__" data-total="__NCODES__"
         style="--a:__ACCENT__;--al:__LIGHT__;--ar:__RGB__">
        <div class="cnum">__NR__</div>
        <div class="cmain">
          <div class="cmeta">
            <span>__JAHR__</span><span>__ORT__</span><span>__AZ__</span>
            <span class="badge new" data-badge>Neu</span>
          </div>
          <h3>__TITEL__</h3>
          <p>__TEASER__</p>
          <div class="ctags">__TAGS__</div>
        </div>
        <div class="cside">
          <div class="dots" data-dots aria-hidden="true">__DOTS__</div>
          <div class="cprog"><b data-p>0/__NCODES__</b> Spuren</div>
          <span class="cgo">Akte öffnen <span class="ar">→</span></span>
        </div>
      </a>
"""

JS = r"""
(function(){
  var KEY = 'km_';
  var cases = __CASEDATA__;
  var bar = document.getElementById('bar');
  var tcount = document.getElementById('tcount');
  var footp = document.getElementById('footprog');

  function read(slug){
    try { return JSON.parse(localStorage.getItem(KEY + slug) || '[]'); } catch(e){ return []; }
  }
  function solved(slug){
    try { return localStorage.getItem(KEY + slug + '_solved') === '1'; } catch(e){ return false; }
  }

  function paint(){
    var total = 0, done = 0;
    cases.forEach(function(c){
      var got = read(c.slug).filter(function(x){ return x >= 1 && x <= c.total; });
      var n = got.length;
      total += c.total; done += n;
      var el = document.querySelector('.case[data-slug="' + c.slug + '"]');
      if (!el) return;
      var p = el.querySelector('[data-p]');
      if (p) p.textContent = n + '/' + c.total;
      var dots = el.querySelectorAll('[data-dots] i');
      for (var i = 0; i < dots.length; i++){
        dots[i].className = (got.indexOf(i + 1) !== -1) ? 'on' : '';
      }
      var b = el.querySelector('[data-badge]');
      if (b){
        if (solved(c.slug)) { b.className = 'badge win'; b.textContent = 'Gelöst'; }
        else if (n > 0)     { b.className = 'badge run'; b.textContent = 'Angefangen'; }
        else                { b.className = 'badge new'; b.textContent = 'Neu'; }
      }
    });
    if (tcount) tcount.textContent = done;
    if (footp) footp.textContent = done + ' von ' + total + ' Spuren';
    if (bar) bar.style.width = (total ? (done / total * 100) : 0) + '%';
  }

  paint();
  window.addEventListener('focus', paint);
  document.addEventListener('visibilitychange', paint);
  setInterval(paint, 4000);

  document.addEventListener('keydown', function(e){
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    var t = (e.target.tagName || '').toUpperCase();
    if (t === 'INPUT' || t === 'TEXTAREA') return;
    var i = parseInt(e.key, 10);
    if (i >= 1 && i <= cases.length){
      var el = document.querySelector('.case[data-slug="' + cases[i - 1].slug + '"]');
      if (el) el.click();
    }
  });

  var form = document.getElementById('codeform');
  var inp = document.getElementById('codeinput');
  var msg = document.getElementById('codemsg');
  if (form) form.addEventListener('submit', function(e){
    e.preventDefault();
    var v = (inp.value || '').replace(/[^0-9]/g, '');
    if (v.length < 3) { msg.textContent = 'Format: 03-04'; return; }
    var nr = v.slice(0, 2), code = v.slice(2);
    nr = ('0' + nr).slice(-2);
    code = ('0' + code).slice(-2);
    var c = null, k;
    for (k = 0; k < cases.length; k++) if (cases[k].nr === nr) c = cases[k];
    if (!c) { msg.textContent = 'Kein Fall ' + nr + ' vorhanden.'; return; }
    if (+code < 1 || +code > c.total) { msg.textContent = 'Fall ' + nr + ' hat ' + c.total + ' Spuren.'; return; }
    msg.textContent = '';
    location.href = c.slug + '/code-' + code + '.html';
  });

  var reset = document.getElementById('reset');
  if (reset) reset.addEventListener('click', function(){
    if (!confirm('Allen Fortschritt auf diesem Gerät löschen?')) return;
    var kill = [], i;
    for (i = 0; i < localStorage.length; i++){
      var k = localStorage.key(i);
      if (k && k.indexOf(KEY) === 0) kill.push(k);
    }
    kill.forEach(function(k){ localStorage.removeItem(k); });
    paint();
  });

  var lan = document.getElementById('lanurl');
  if (lan && location.protocol.indexOf('http') === 0){
    lan.textContent = location.origin + location.pathname;
  }

  var rm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var els = document.querySelectorAll('.reveal');
  function showAll(){ for (var z = 0; z < els.length; z++) els[z].classList.add('in'); }
  if (rm || !('IntersectionObserver' in window)){
    showAll();
  } else {
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(en){
        if (en.isIntersecting){ en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0 });
    for (var y = 0; y < els.length; y++){ els[y].style.transitionDelay = (y * 55) + 'ms'; io.observe(els[y]); }
    setTimeout(showAll, 1800);
  }
})();
"""


def render(cases):
    rows, data, total = [], [], 0
    for c in cases:
        n = len(c["codes"])
        total += n
        acc = c.get("accent", "#8e2118")
        r, g, b = _rgb(acc)
        tags = "".join(f"<i>{esc(t)}</i>" for t in c.get("tags", []))
        dots = "".join("<i></i>" for _ in range(n))
        row = (ROW
               .replace("__SLUG__", esc(c["slug"]))
               .replace("__NR__", esc(c["nr"]))
               .replace("__NCODES__", str(n))
               .replace("__ACCENT__", acc)
               .replace("__LIGHT__", lighten(acc))
               .replace("__RGB__", f"{r},{g},{b}")
               .replace("__JAHR__", esc(c.get("jahr", "")))
               .replace("__ORT__", esc(c.get("ort", "")))
               .replace("__AZ__", esc(c.get("aktenzeichen", "")))
               .replace("__TITEL__", esc(c.get("titel", "")))
               .replace("__TEASER__", esc(c.get("teaser", "")))
               .replace("__TAGS__", tags)
               .replace("__DOTS__", dots))
        rows.append(row)
        data.append({"slug": c["slug"], "nr": c["nr"], "total": n})

    body = (BODY
            .replace("__ROWS__", "\n".join(rows))
            .replace("__TOTAL__", str(total)))
    js = JS.replace("__CASEDATA__", json.dumps(data, ensure_ascii=False))

    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Krimifälle — fünf Akten zum Selberlösen</title>
<meta name="description" content="Fünf geschlossene Kriminalfälle als Akten. QR-Spuren scannen, Verdächtige prüfen, anklagen. Offline, lokal, ohne Tracking.">
<meta name="color-scheme" content="dark">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'><rect width='16' height='16' fill='%230a0a0b'/><circle cx='8' cy='8' r='3' fill='%23a82a1f'/></svg>">
<style>{CSS}</style>
<noscript><style>.reveal{{opacity:1;transform:none}}.qrbox .fb{{display:none}}</style></noscript>
</head>
<body>
{body}
<script>{js}</script>
</body>
</html>
"""
