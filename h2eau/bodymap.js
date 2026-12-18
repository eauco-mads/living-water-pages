/* Body map: hover or tap a part of the body and the droplet fills to that part's water content.
   Figures from the USGS Water Science School (Mitchell et al., 1945) unless noted. */
(function () {
  var PARTS = {
    brain:   [73, 'Your brain'],
    eyes:    [98, 'The gel inside your eyes'],
    heart:   [73, 'Your heart'],
    lungs:   [83, 'Your lungs'],
    blood:   [90, 'Your blood plasma'],
    kidneys: [79, 'Your kidneys'],
    muscles: [79, 'Your muscles'],
    skin:    [64, 'Your skin'],
    bones:   [31, 'Even your bones']
  };
  function init(bm) {
    var fill = bm.querySelector('.dropfill'), pct = bm.querySelector('.drop-pct'), lbl = bm.querySelector('.drop-lbl'), hint = bm.querySelector('.drop-hint');
    var shapes = bm.querySelectorAll('svg [data-part]'), chips = bm.querySelectorAll('.chip[data-part]');
    function set(name) {
      var p = PARTS[name]; if (!p) return;
      fill.style.transform = 'scaleY(' + (p[0] / 100) + ')';
      pct.textContent = '~' + p[0] + '%';
      lbl.textContent = p[1];
      if (hint) hint.textContent = 'is water';
      shapes.forEach(function (s) { s.classList.toggle('on', s.getAttribute('data-part') === name); });
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c.getAttribute('data-part') === name ? 'true' : 'false'); });
    }
    shapes.forEach(function (s) {
      var n = s.getAttribute('data-part');
      s.addEventListener('mouseenter', function () { set(n); });
      s.addEventListener('click', function () { set(n); });
    });
    chips.forEach(function (c) { c.addEventListener('click', function () { set(c.getAttribute('data-part')); }); });
  }
  document.addEventListener('DOMContentLoaded', function () { document.querySelectorAll('.bodymap').forEach(init); });
})();
