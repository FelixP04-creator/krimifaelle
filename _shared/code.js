/* Code-Seite: als gelesen markieren, Audio abspielen, Waveform bauen */
(function () {
  var body = document.body;
  var slug = body.getAttribute('data-slug');
  var nr = body.getAttribute('data-code');
  var KEY = 'km_' + slug;

  /* ---- als gelesen markieren ---- */
  try {
    var arr = JSON.parse(localStorage.getItem(KEY) || '[]');
    if (arr.indexOf(nr) === -1) { arr.push(nr); localStorage.setItem(KEY, JSON.stringify(arr)); }
  } catch (e) { /* file:// ohne Storage */ }

  /* ---- Waveform dekorativ ---- */
  var wave = document.getElementById('wave');
  if (wave) {
    var n = 42;
    for (var i = 0; i < n; i++) {
      var b = document.createElement('i');
      var h = 18 + Math.round(Math.abs(Math.sin(i * 1.7) * 52) + Math.random() * 22);
      b.style.height = Math.min(100, h) + '%';
      b.style.animationDelay = (Math.random() * 1.4).toFixed(2) + 's';
      b.style.animationDuration = (0.9 + Math.random() * 1.1).toFixed(2) + 's';
      wave.appendChild(b);
    }
  }

  /* ---- Player ---- */
  var audio = document.getElementById('audio');
  var play = document.getElementById('play');
  var bar = document.getElementById('bar');
  var time = document.getElementById('time');
  var dev = document.getElementById('dev');

  function fmt(s) {
    if (!isFinite(s)) return '0:00';
    var m = Math.floor(s / 60), r = Math.floor(s % 60);
    return m + ':' + (r < 10 ? '0' : '') + r;
  }

  if (audio && play) {
    audio.addEventListener('loadedmetadata', function () {
      if (time) time.textContent = '0:00 / ' + fmt(audio.duration);
    });
    audio.addEventListener('timeupdate', function () {
      if (bar && audio.duration) bar.style.width = (audio.currentTime / audio.duration * 100) + '%';
      if (time) time.textContent = fmt(audio.currentTime) + ' / ' + fmt(audio.duration);
    });
    audio.addEventListener('play', function () {
      play.innerHTML = '&#10074;&#10074;';
      if (dev) dev.classList.add('isplaying');
      var lcd = document.getElementById('lcd');
      if (lcd) lcd.textContent = 'Wiedergabe …';
    });
    audio.addEventListener('pause', function () {
      play.innerHTML = '&#9654;';
      if (dev) dev.classList.remove('isplaying');
    });
    audio.addEventListener('ended', function () {
      play.innerHTML = '&#9654;';
      if (dev) dev.classList.remove('isplaying');
      if (bar) bar.style.width = '100%';
      var lcd = document.getElementById('lcd');
      var num = document.getElementById('lcdnum');
      if (lcd) lcd.textContent = 'Ende der Nachricht';
      if (num) num.textContent = '—';
    });
    play.addEventListener('click', function () {
      if (audio.paused) { audio.play().catch(function () {}); } else { audio.pause(); }
    });
    /* Tippen auf den Balken: springen */
    var track = play.parentElement.querySelector('.ab-bar, .memo-bar, .funk-bar');
    if (track) track.addEventListener('click', function (e) {
      var r = track.getBoundingClientRect();
      if (audio.duration) audio.currentTime = ((e.clientX - r.left) / r.width) * audio.duration;
    });
  }
})();
