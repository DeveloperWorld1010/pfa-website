/* Header behaviour: transparent -> solid on scroll, desktop dropdown a11y, mobile offcanvas */
(function () {
  'use strict';
  var header = document.querySelector('.site-header');
  if (!header) return;
  var hasHero = document.body.hasAttribute('data-hero');
  function onScroll() {
    var y = window.scrollY || document.documentElement.scrollTop;
    if (hasHero) header.classList.toggle('is-solid', y > 40);
    var bt = document.querySelector('.back-top'); if (bt) bt.classList.toggle('show', y > 600);
    var pr = document.querySelector('.progress-top');
    if (pr) { var h = document.documentElement.scrollHeight - window.innerHeight; pr.style.width = h > 0 ? (y / h * 100) + '%' : '0'; }
  }
  var ticking = false;
  window.addEventListener('scroll', function () { if (!ticking) { requestAnimationFrame(function () { onScroll(); ticking = false; }); ticking = true; } }, { passive: true });
  onScroll();

  // Desktop dropdowns: hover is CSS; add click/keyboard support + Escape
  var items = document.querySelectorAll('.main-nav > li.has-dd');
  function closeAll(except) { items.forEach(function (li) { if (li !== except) { li.classList.remove('open'); var b = li.querySelector(':scope > .nav-link-pfa'); if (b) b.setAttribute('aria-expanded', 'false'); } }); }
  items.forEach(function (li) {
    var btn = li.querySelector(':scope > .nav-link-pfa');
    if (!btn) return;
    li.addEventListener('mouseenter', function () { btn.setAttribute('aria-expanded', 'true'); });
    li.addEventListener('mouseleave', function () { if (!li.classList.contains('open')) btn.setAttribute('aria-expanded', 'false'); });
    btn.addEventListener('click', function (e) {
      if (btn.tagName === 'A') return;
      var open = !li.classList.contains('open'); closeAll(li); li.classList.toggle('open', open); btn.setAttribute('aria-expanded', open);
    });
    li.addEventListener('keydown', function (e) { if (e.key === 'Escape') { li.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.focus(); } });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.main-nav')) closeAll(); });

  // Close mobile offcanvas when a link inside it is chosen
  var oc = document.getElementById('mobileNav');
  if (oc) oc.addEventListener('click', function (e) {
    var a = e.target.closest('a[href]'); if (!a) return;
    var inst = window.bootstrap && bootstrap.Offcanvas.getInstance(oc); if (inst) inst.hide();
  });
})();
