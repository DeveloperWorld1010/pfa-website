# Passion For Asia (PFA) – NGO website

Static, multi-page website: HTML5, CSS3, ES6+, Bootstrap 5.3, Bootstrap Icons, AOS, Swiper, GLightbox.
All libraries are vendored in `assets/vendor/` (no CDN dependency except Google Fonts: Poppins + Inter).
Deploy by uploading this folder to any standard web host. Open `index.html` to preview locally.

## Structure
- `index.html`, `404.html`, `pages/**` – 31 generated pages (about, get-involved, team, sponsor, gift-catalog, donate, contact, updates, legal)
- `assets/css` (style, responsive, animations), `assets/js` (config, navigation, animations, main, donate, payment-gateway, gifts-data)
- `tools/` – the page generator (shared header, mega menu, footer, SEO head live in `tools/lib.py`; page copy in `tools/pages_a.py` and `pages_b.py`)
- `IMAGE-GUIDE.md` – every image slot: exact file name, size, purpose and pages. `sitemap.xml`, `robots.txt`

## Editing content
Edit copy in `tools/*.py`, then run `python3 tools/build.py` (Python 3.9+, no packages needed). Do not hand-edit the generated HTML.
Before launch set `SITE_URL` in `tools/lib.py` (canonical URLs, sitemap, Open Graph) and rebuild.

## Replacing image placeholders
Save the photo as listed in `IMAGE-GUIDE.md` (e.g. `assets/images/children/daycare-activities.jpg`) and rebuild: the placeholder becomes a lazy-loaded `<img>`.

## Placeholders that need real PFA information (nothing was invented)
- Address, email, phone, registration details, hours; social URLs (`SOCIAL` in `tools/lib.py`)
- Team names, roles, bios and photos; story titles, dates and articles
- Impact numbers on the homepage (shown as `[ 00 ]`), gift names/prices, sponsorship amounts
- Mission/Vision wording is draft copy (`MISSION`, `VISION` in `tools/pages_a.py`)
- Legal pages are templates; have them reviewed by a lawyer
- Wording for "Deploy Labourers" and "Prayer" pages is generic; confirm it matches PFA's intent

## Forms and Laravel integration
Forms validate on the front end. `PFA_CONFIG.demoMode` (in `assets/js/config.js`) is `true`, so nothing is sent and the UI says so. Set `demoMode:false` and a `formEndpoints` URL per form (e.g. Laravel routes returning JSON; include the CSRF token). Pages map cleanly to Blade layouts: header/footer/banner/CTA/form helpers in `tools/lib.py` are the reusable components.

## Donations
No payment is implemented. Suggested amounts in `config.js` are placeholders. To integrate Razorpay, Stripe or Zeffy, register an adapter with `PFA_PAYMENT.register(...)` (see `assets/js/payment-gateway.js`) and create orders server-side only. Enable only after eligibility and credentials are confirmed. Success/failure pages are `pages/donate/success.html` and `failure.html`.

## Tested
All internal links, anchors and icons resolve; one H1 and unique title/description per page; no console errors and no horizontal scroll at 1440, 1024, 768, 425, 375 and 320 px; mega menu, mobile nested menu, form validation, donation flow and gift details exercised in a browser. Not yet run: Lighthouse, and a test with real photographs.
