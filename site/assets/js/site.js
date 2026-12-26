(function () {
  var root = document.documentElement;
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }

  /* theme: saved choice, else system preference */
  var saved = store('aw-theme');
  var sys = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  function apply(t) {
    root.setAttribute('data-theme', t);
    var b = document.getElementById('theme');
    if (b) b.setAttribute('aria-pressed', t === 'dark' ? 'true' : 'false');
  }
  apply(saved || sys);

  document.addEventListener('DOMContentLoaded', function () {
    apply(root.getAttribute('data-theme'));
    var tb = document.getElementById('theme');
    if (tb) tb.addEventListener('click', function () {
      var t = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      apply(t); store('aw-theme', t);
    });

    /* mobile menu */
    var mb = document.getElementById('menu'), nl = document.getElementById('navlinks');
    if (mb && nl) {
      mb.addEventListener('click', function () {
        var open = nl.classList.toggle('open');
        mb.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
      nl.addEventListener('click', function (e) {
        if (e.target.tagName === 'A') { nl.classList.remove('open'); mb.setAttribute('aria-expanded', 'false'); }
      });
    }

    /* record validator demo */
    var v = document.getElementById('validator');
    if (!v) return;
    var btn = v.querySelector('.v-run'), log = v.querySelector('.v-log');
    var rows = Array.prototype.slice.call(v.querySelectorAll('tbody tr'));
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var done = false, busy = false;
    rows.forEach(function (r) {
      r.querySelectorAll('[data-fix]').forEach(function (c) { c.setAttribute('data-raw', c.textContent); });
    });
    function reset() {
      rows.forEach(function (r) {
        r.classList.remove('dup');
        r.querySelectorAll('[data-raw]').forEach(function (c) { c.textContent = c.getAttribute('data-raw'); c.className = c.className.replace(/\b(ok|bad)\b/g, '').trim(); });
        var s = r.querySelector('.v-state'); s.className = 'v-state'; s.textContent = v.dataset.pending;
      });
      log.textContent = v.dataset.idle; btn.textContent = v.dataset.run; done = false;
    }
    function step(r) {
      var s = r.querySelector('.v-state'), kind = r.dataset.result;
      r.querySelectorAll('[data-fix]').forEach(function (c) {
        if (c.dataset.fix === '!') { c.classList.add('bad'); }
        else { c.textContent = c.dataset.fix; c.classList.add('ok'); }
      });
      if (kind === 'dup') { r.classList.add('dup'); s.className = 'v-state flag'; s.textContent = v.dataset.dup; }
      else if (kind === 'flag') { s.className = 'v-state flag'; s.textContent = v.dataset.flag; }
      else if (kind === 'fixed') { s.className = 'v-state ok'; s.textContent = v.dataset.fixed; }
      else { s.className = 'v-state ok'; s.textContent = v.dataset.valid; }
    }
    btn.addEventListener('click', function () {
      if (busy) return;
      if (done) { reset(); return; }
      busy = true; log.textContent = v.dataset.working;
      var i = 0;
      (function next() {
        if (i < rows.length) { step(rows[i]); i++; setTimeout(next, reduce ? 0 : 420); }
        else { log.textContent = v.dataset.summary; btn.textContent = v.dataset.reset; done = true; busy = false; }
      })();
    });
  });
})();
