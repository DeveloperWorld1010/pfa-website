/* Gift Details page: renders one gift from PFA_GIFTS using ?gift=<slug>. */
(function () {
  'use strict';
  var box = document.getElementById('giftDetail'); if (!box) return;
  var gifts = window.PFA_GIFTS || [], slug = new URLSearchParams(location.search).get('gift');
  var g = gifts.filter(function (x) { return x.slug === slug; })[0] || gifts[0];
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }
  function ph(x, big) {
    if (x.image) return '<div class="media" style="--ph-ratio:1/1"><img src="' + esc(x.image) + '" alt="' + esc(x.title) + ' – illustrative gift photo" width="600" height="600" loading="lazy" decoding="async"></div>';
    return '<div class="img-ph' + (big ? '' : ' ph-sm') + '" style="--ph-ratio:1/1" role="img" aria-label="Image placeholder: ' + esc(x.title) + ', 600 by 600 pixels"><i class="bi ' + x.icon + ' ph-icon" aria-hidden="true"></i><span class="ph-title">[IMAGE: ' + esc(x.title) + ' – Gift Catalog Product]</span><span class="ph-size">600 × 600</span><span class="ph-purpose">Square product photo for this gift</span></div>';
  }
  document.title = g.title + ' | Gift Catalog | Passion For Asia';
  var crumb = document.getElementById('giftCrumb'); if (crumb) crumb.textContent = g.title;
  var price = g.price ? ('₹' + g.price) : '₹ [ price to be confirmed ]';
  var related = gifts.filter(function (x) { return x.slug !== g.slug; }).slice(0, 3).map(function (x) {
    return '<div class="col-md-4"><article class="card-pfa"><div class="card-media"><div class="zoom-wrap">' + ph(x) + '</div></div><div class="card-body-pfa"><h3>' + esc(x.title) + '</h3><p>' + esc(x.short) + '</p><a class="link-arrow card-cta" href="gift-details.html?gift=' + x.slug + '">View Gift Details <i class="bi bi-arrow-right"></i></a></div></article></div>';
  }).join('');
  box.innerHTML = '<div class="row g-5 align-items-start"><div class="col-lg-5"><div class="zoom-wrap">' + ph(g, true) + '</div></div>' +
    '<div class="col-lg-7"><span class="chip">Gift Catalog</span><h2 class="section-title mt-3">' + esc(g.title) + '</h2><p class="section-lead">' + esc(g.short) + '</p><p>' + esc(g.long) + '</p>' +
    '<p class="price-tag fs-4">' + price + ' <small>placeholder – amount not yet confirmed</small></p>' +
    '<div class="d-flex flex-wrap gap-3 mt-4"><a class="btn btn-pfa-red btn-lg btn-shine" href="../donate/index.html?purpose=gift-catalog&amp;gift=' + encodeURIComponent(g.slug) + '"><i class="bi bi-gift me-2"></i>Give This Gift</a><a class="btn btn-outline-pfa btn-lg" href="index.html">Back to Gift Catalog</a></div>' +
    '<div class="callout mt-4"><strong>How gifts work:</strong> Gift details, pricing and how gifts are used will be confirmed by PFA before any payment is taken.</div></div></div>' +
    '<h3 class="mt-5 mb-4">More gifts you may like</h3><div class="row g-4">' + related + '</div>';
})();
