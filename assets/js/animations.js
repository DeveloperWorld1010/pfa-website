/* AOS, Swiper, GLightbox initialisation – every call is guarded so a CDN/vendor failure never breaks the page */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (window.AOS && !reduce) { AOS.init({ duration: 700, easing: 'ease-out-cubic', once: true, offset: 60 }); }
  else { document.documentElement.classList.add('no-aos'); }

  if (window.Swiper) {
    var heroEl = document.querySelector('.hero .swiper');
    if (heroEl) new Swiper(heroEl, {
      loop: true, speed: 900, effect: 'fade', fadeEffect: { crossFade: true },
      autoplay: reduce ? false : { delay: 7000, disableOnInteraction: false, pauseOnMouseEnter: true },
      pagination: { el: '.hero .swiper-pagination', clickable: true },
      navigation: { prevEl: '.hero-prev', nextEl: '.hero-next' }, a11y: { enabled: true }
    });
    var gift = document.querySelector('.gift-swiper');
    if (gift) new Swiper(gift, {
      slidesPerView: 1.15, spaceBetween: 18, pagination: { el: '.gift-swiper .swiper-pagination', clickable: true },
      breakpoints: { 576: { slidesPerView: 2.1 }, 992: { slidesPerView: 3 }, 1200: { slidesPerView: 4, spaceBetween: 24 } }
    });
    var tm = document.querySelector('.team-swiper');
    if (tm) new Swiper(tm, { slidesPerView: 1.2, spaceBetween: 18, pagination: { el: '.team-swiper .swiper-pagination', clickable: true },
      breakpoints: { 576: { slidesPerView: 2.2 }, 992: { slidesPerView: 3 }, 1200: { slidesPerView: 4 } } });
  }
  if (window.GLightbox && document.querySelector('.glightbox')) GLightbox({ selector: '.glightbox', touchNavigation: true, loop: true });
})();
