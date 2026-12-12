/* PFA main: loader, back-to-top, footer year, accessible form validation */
(function () {
  'use strict';
  var cfg = window.PFA_CONFIG || { demoMode: true, formEndpoints: {} };

  window.addEventListener('load', function () { var l = document.querySelector('.page-loader'); if (l) { l.classList.add('done'); setTimeout(function () { l.remove(); }, 600); } });
  setTimeout(function () { var l = document.querySelector('.page-loader'); if (l) l.classList.add('done'); }, 3500); // never block the page

  var bt = document.querySelector('.back-top');
  if (bt) bt.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });
  document.addEventListener('click', function (e) { var a = e.target.closest('a[data-placeholder]'); if (a) e.preventDefault(); });
  document.querySelectorAll('[data-year]').forEach(function (n) { n.textContent = new Date().getFullYear(); });

  /* ---- Forms ---- */
  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function setErr(field, msg) {
    field.classList.add('is-invalid'); field.setAttribute('aria-invalid', 'true');
    var fb = field.parentElement.querySelector('.invalid-feedback'); if (fb) fb.textContent = msg;
  }
  function clearErr(field) { field.classList.remove('is-invalid'); field.removeAttribute('aria-invalid'); }
  function validate(form) {
    var ok = true, first = null;
    form.querySelectorAll('input, select, textarea').forEach(function (f) {
      if (f.type === 'hidden' || f.classList.contains('hp-input')) return;
      clearErr(f);
      var v = (f.value || '').trim(), msg = '';
      if (f.required && f.type === 'checkbox' && !f.checked) msg = 'Please tick this box to continue.';
      else if (f.required && !v && f.type !== 'checkbox') msg = 'This field is required.';
      else if (v && f.type === 'email' && !EMAIL.test(v)) msg = 'Please enter a valid email address.';
      else if (v && f.type === 'tel' && !/^[+()\d\s-]{7,20}$/.test(v)) msg = 'Please enter a valid phone number.';
      else if (v && f.minLength > 0 && v.length < f.minLength) msg = 'Please enter at least ' + f.minLength + ' characters.';
      if (msg) { setErr(f, msg); ok = ok && false; if (!first) first = f; }
    });
    if (first) first.focus();
    return ok;
  }
  function status(form, type, text) {
    var s = form.querySelector('.form-status'); if (!s) return;
    s.className = 'form-status show ' + type; s.textContent = text; s.setAttribute('role', type === 'err' ? 'alert' : 'status');
  }
  document.querySelectorAll('form[data-pfa-form]').forEach(function (form) {
    form.setAttribute('novalidate', '');
    form.addEventListener('input', function (e) { if (e.target.classList) clearErr(e.target); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var hp = form.querySelector('.hp-input'); if (hp && hp.value) return; // honeypot
      if (!validate(form)) { status(form, 'err', 'Please correct the highlighted fields and try again.'); return; }
      var type = form.getAttribute('data-pfa-form'), endpoint = (cfg.formEndpoints || {})[type];
      var name = (form.querySelector('[name="name"]') || {}).value || '';
      var okMsg = form.getAttribute('data-success') || 'Thank you! Your message has been received.';
      if (cfg.demoMode || !endpoint) {
        status(form, 'info', 'Form checked successfully. Demo mode: no data was sent, because no backend is connected yet.');
        form.reset(); return;
      }
      var btn = form.querySelector('[type="submit"]'); if (btn) btn.disabled = true;
      fetch(endpoint, { method: 'POST', body: new FormData(form), headers: { 'Accept': 'application/json' } })
        .then(function (r) { if (!r.ok) throw new Error(r.status); status(form, 'ok', okMsg.replace('{name}', name)); form.reset(); })
        .catch(function () { status(form, 'err', 'Sorry, something went wrong. Please try again in a moment.'); })
        .finally(function () { if (btn) btn.disabled = false; });
    });
  });
})();
