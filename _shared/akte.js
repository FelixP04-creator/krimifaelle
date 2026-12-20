/* Akte: QR-Codes laden, Scan-Status, Urteil, Lösung */
(function () {
  var body = document.body;
  var slug = body.getAttribute('data-slug');
  var total = parseInt(body.getAttribute('data-total') || '0', 10);
  var KEY = 'km_' + slug;

  function gelesen() {
    try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { return []; }
  }

  /* ---- QR-Codes: kommen als <img> vom Server, Fallback bleibt sichtbar ---- */
  var blocks = document.querySelectorAll('.qrblock');

  /* ---- Scan-Status ---- */
  var done = gelesen();
  var counter = document.getElementById('codecount');
  function updateCount() {
    if (!counter) return;
    var n = done.filter(function (x) { return total && parseInt(x, 10) <= total; }).length;
    counter.textContent = 'Codes ' + n + '/' + total;
    counter.style.color = (n >= total) ? '#4c7a44' : '';
  }
  blocks.forEach(function (b) {
    if (done.indexOf(b.getAttribute('data-code')) !== -1) b.classList.add('done');
  });
  updateCount();

  /* ---- Urteil ---- */
  var picks = document.getElementById('picks');
  var verdict = document.getElementById('verdict');
  if (picks) picks.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    var k = b.getAttribute('data-k');
    if (k === window.CASE_TAETER) {
      try { localStorage.setItem(KEY + '_solved', '1'); } catch (e) {}
      verdict.innerHTML = '<div class="box" style="border-left-color:#3f6b3a;background:rgba(76,122,68,.10)">' +
        '<h3 style="margin-top:0">' + b.textContent + '</h3><p style="margin:0">' + window.CASE_OK + '</p></div>';
    } else {
      var n = (window.CASE_NUDGE || {})[k] || 'Prüfen Sie diese Spur noch einmal.';
      verdict.innerHTML = '<div class="box" style="border-left-color:#8a6b31">' +
        '<p style="margin:0"><strong>Das hält die Akte nicht.</strong> ' + n + '</p></div>';
    }
  });

  /* ---- Lösung ---- */
  var btn = document.getElementById('revealBtn');
  if (btn) btn.addEventListener('click', function () {
    document.getElementById('loesung').classList.add('on');
    this.style.display = 'none';
    document.getElementById('x').scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
})();
