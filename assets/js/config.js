/* PFA site configuration – edit here, not in the page scripts. */
window.PFA_CONFIG = {
  // While true, forms validate but NOTHING is sent anywhere and the UI says so.
  // Set to false and set formEndpoint once a backend (e.g. Laravel route) exists.
  demoMode: true,
  formEndpoints: {            // e.g. '/api/newsletter'
    newsletter: null, contact: null, volunteer: null, partnership: null, prayer: null, visit: null, sponsor: null
  },
  donation: {
    // PLACEHOLDER suggested amounts – NOT confirmed by PFA. Replace with approved figures.
    currencies: { INR: { symbol: '₹', amounts: [500, 1000, 2500, 5000] }, USD: { symbol: '$', amounts: [10, 25, 50, 100] } },
    defaultCurrency: 'INR',
    provider: null            // 'razorpay' | 'stripe' | 'zeffy' once an adapter is registered
  }
};
