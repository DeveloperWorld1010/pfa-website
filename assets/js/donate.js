/* Donation page UI: amount chips, custom amount, one-time/recurring, summary, hand-off to PFA_PAYMENT */
(function () {
  'use strict';
  var form = document.getElementById('donationForm'); if (!form) return;
  var cfg = window.PFA_CONFIG.donation, cur = cfg.defaultCurrency, amount = 0, freq = 'one-time';
  var grid = form.querySelector('.amount-grid'), custom = document.getElementById('customAmount');
  var curSel = document.getElementById('currency');
  function fmt(n) { return (cfg.currencies[cur].symbol) + Number(n).toLocaleString(cur === 'INR' ? 'en-IN' : 'en-US'); }
  function paintAmounts() {
    grid.innerHTML = '';
    cfg.currencies[cur].amounts.forEach(function (a) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'amount-btn'; b.textContent = fmt(a); b.dataset.v = a; b.setAttribute('aria-pressed', 'false');
      b.addEventListener('click', function () { amount = a; custom.value = ''; sync(); }); grid.appendChild(b);
    });
  }
  function sync() {
    grid.querySelectorAll('.amount-btn').forEach(function (b) { b.setAttribute('aria-pressed', String(Number(b.dataset.v) === amount)); });
    document.getElementById('sumAmount').textContent = amount > 0 ? fmt(amount) : '—';
    document.getElementById('sumFreq').textContent = freq === 'one-time' ? 'One-time' : 'Monthly';
    var sel = document.getElementById('purpose'); document.getElementById('sumPurpose').textContent = sel.value ? sel.options[sel.selectedIndex].text : 'Not selected';
    document.getElementById('sumTotal').textContent = amount > 0 ? fmt(amount) + (freq === 'recurring' ? ' / month' : '') : '—';
    document.getElementById('amountError').hidden = true;
  }
  curSel.addEventListener('change', function () { cur = curSel.value; amount = 0; custom.value = ''; paintAmounts(); sync(); });
  custom.addEventListener('input', function () { var v = parseFloat(custom.value); amount = v > 0 ? v : 0; sync(); });
  form.querySelectorAll('.freq-toggle button').forEach(function (b) { b.addEventListener('click', function () {
    freq = b.dataset.freq; form.querySelectorAll('.freq-toggle button').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); sync(); }); });
  document.getElementById('purpose').addEventListener('change', sync);
  // pre-select purpose from ?purpose=
  var q = new URLSearchParams(location.search).get('purpose'); if (q) { var o = document.querySelector('#purpose option[value="' + q + '"]'); if (o) o.selected = true; }
  paintAmounts(); sync();

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var err = document.getElementById('amountError'), msg = form.querySelector('.form-status');
    var ok = true, first = null;
    if (!(amount > 0)) { err.hidden = false; ok = false; first = custom; }
    ['donorName', 'donorEmail', 'purpose', 'consent'].forEach(function (id) {
      var f = document.getElementById(id), v = (f.value || '').trim(), bad = false;
      if (f.type === 'checkbox') bad = !f.checked; else if (!v) bad = true; else if (f.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) bad = true;
      f.classList.toggle('is-invalid', bad); if (bad) { ok = false; first = first || f; }
    });
    if (!ok) { msg.className = 'form-status show err'; msg.textContent = 'Please choose an amount and complete the highlighted fields.'; if (first) first.focus(); return; }
    var data = { amount: amount, currency: cur, frequency: freq, purpose: document.getElementById('purpose').value,
      donor: { name: document.getElementById('donorName').value.trim(), email: document.getElementById('donorEmail').value.trim(), phone: document.getElementById('donorPhone').value.trim(), message: document.getElementById('donorNote').value.trim() } };
    PFA_PAYMENT.start(data).catch(function (er) {
      msg.className = 'form-status show info';
      msg.textContent = (er && er.code === 'NO_PROVIDER')
        ? 'Online payment is not enabled yet. No payment was taken and nothing was submitted. Please contact PFA to give for now.'
        : 'We could not start the payment. Please try again.';
    });
  });
})();
