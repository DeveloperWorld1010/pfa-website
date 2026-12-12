/* PFA payment gateway adapter registry.
   NO real payment is implemented. To go live, register an adapter after eligibility
   and credentials are confirmed, e.g.:

     PFA_PAYMENT.register('razorpay', {
       start: function (donation) { ...server call to create an order, then open checkout... }
     });

   Then set PFA_CONFIG.donation.provider = 'razorpay'.
   `donation` = { amount, currency, frequency, purpose, donor: {name,email,phone,...} }.
   Always create orders/sessions on the SERVER; never put secret keys in this file. */
window.PFA_PAYMENT = (function () {
  var adapters = {};
  return {
    register: function (name, adapter) { adapters[name] = adapter; },
    start: function (donation) {
      var p = (window.PFA_CONFIG.donation || {}).provider;
      if (!p || !adapters[p]) return Promise.reject({ code: 'NO_PROVIDER', message: 'Online payment is not yet enabled.' });
      return adapters[p].start(donation);
    }
  };
})();
