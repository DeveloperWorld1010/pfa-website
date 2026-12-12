"""Shared helpers for the PFA static site generator.

Run `python3 tools/build.py` from the project root to regenerate every page.
Edit copy in build.py / lib.py, never in the generated .html files.
"""
import os, html, json, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_URL = "https://www.your-domain.example"   # <-- replace with the real domain before launch
SITE_NAME = "Passion For Asia"
CUR_YEAR_PLACEHOLDER = True

# Social links. Set a real URL to activate an icon; None keeps a clearly marked placeholder.
SOCIAL = [("facebook", "Facebook", None), ("instagram", "Instagram", None), ("youtube", "YouTube", None),
          ("twitter-x", "X (Twitter)", None), ("whatsapp", "WhatsApp", None)]

# ---------------------------------------------------------------- page registry
PAGES = {
    "home": "index.html",
    "why-pfa": "pages/about/why-pfa.html", "about-pfa": "pages/about/about-pfa.html", "mission-vision": "pages/about/mission-vision.html",
    "prayer": "pages/get-involved/prayer.html", "volunteer": "pages/get-involved/volunteer.html",
    "partnership": "pages/get-involved/partnership.html", "visit-india": "pages/get-involved/visit-india.html",
    "our-team": "pages/team/our-team.html", "our-staff": "pages/team/our-staff.html",
    "board": "pages/team/board-of-directors.html", "advisory": "pages/team/pfa-advisory.html",
    "children": "pages/sponsor/children.html", "children-education": "pages/sponsor/children-education.html",
    "orphans": "pages/sponsor/orphans.html", "daycare": "pages/sponsor/daycare.html", "project": "pages/sponsor/project.html",
    "pfa-india": "pages/sponsor/pfa-india.html", "conference": "pages/sponsor/conference-meeting.html",
    "labourers": "pages/sponsor/deploy-labourers.html",
    "gifts": "pages/gift-catalog/index.html", "gift-details": "pages/gift-catalog/gift-details.html",
    "contact": "pages/contact/index.html",
    "donate": "pages/donate/index.html", "donate-success": "pages/donate/success.html", "donate-failure": "pages/donate/failure.html",
    "updates": "pages/updates/index.html",
    "privacy": "pages/legal/privacy-policy.html", "terms": "pages/legal/terms-and-conditions.html", "donation-policy": "pages/legal/donation-policy.html",
}
LABELS = {
    "home": "Home", "why-pfa": "Why PFA", "about-pfa": "About PFA", "mission-vision": "Mission & Vision",
    "prayer": "Prayer", "volunteer": "Volunteer", "partnership": "Partnership", "visit-india": "Visit India",
    "our-team": "Our Team", "our-staff": "Our Staff", "board": "Board of Directors", "advisory": "PFA Advisory",
    "children": "Children", "children-education": "Children Education", "orphans": "Orphans", "daycare": "DayCare", "project": "Project",
    "pfa-india": "PFA India", "conference": "Conference & Meeting", "labourers": "Deploy Labourers",
    "gifts": "Gift Catalog", "gift-details": "Gift Details", "contact": "Contact", "donate": "Donate Now",
    "donate-success": "Thank You", "donate-failure": "Payment Unsuccessful", "updates": "Latest Updates",
    "privacy": "Privacy Policy", "terms": "Terms & Conditions", "donation-policy": "Donation Policy",
}

NAV = [
    ("home", "Home", "home", None),
    ("about", "About", None, [("why-pfa", "Why PFA", "What drives our work", "bi-heart"), ("about-pfa", "About PFA", "Who we are and how we serve", "bi-info-circle"), ("mission-vision", "Mission & Vision", "Our purpose and our hope", "bi-bullseye")]),
    ("involved", "Get Involved", None, [("prayer", "Prayer", "Stand with us in prayer", "bi-balloon-heart"), ("volunteer", "Volunteer", "Give your time and skills", "bi-people"), ("partnership", "Partnership", "Work with us as a partner", "bi-link-45deg"), ("visit-india", "Visit India", "See the work first-hand", "bi-airplane")]),
    ("team", "Team", None, [("our-team", "Our Team", "The people behind PFA", "bi-person-hearts"), ("our-staff", "Our Staff", "Those who serve day to day", "bi-person-badge"), ("board", "Board of Directors", "Governance and oversight", "bi-bank"), ("advisory", "PFA Advisory", "Guidance and counsel", "bi-lightbulb")]),
    ("sponsor", "Sponsor", "MEGA", None),
    ("contact", "Contact", "contact", None),
]
SPONSOR_CHILD = [("children-education", "bi-mortarboard"), ("orphans", "bi-house-heart"), ("daycare", "bi-balloon"), ("project", "bi-kanban")]
SPONSOR_OTHER = [("pfa-india", "bi-geo-alt"), ("conference", "bi-people-fill"), ("labourers", "bi-tools")]

# ---------------------------------------------------------------- image placeholder registry
IMAGES = {}

# Prefer the current site's own photos for matching page slots. Remote PFA
# assets are used only when no local photo exists in this checkout.
PFA_IMAGE_BASE = "https://pfaasia.org/asset/img/"
IMAGE_ALIASES = {
    "about/pfa-organization-introduction": "about/about-us-main.png",
    "about/pfa-introduction-secondary": "about/about-us-small.png",
    "about/mission-vision-community": "about/mission-vission.png",
    "about/mission-vision-page": "about/mission-vission.png",
    "about/about-pfa-organization": PFA_IMAGE_BASE + "about.jpg",
    "about/why-pfa-main": PFA_IMAGE_BASE + "about.jpg",
    "children/children-education": "children/children-education.jpg",
    "children/children-education-initiative": "children/children-education.jpg",
    "children/overview-children-education": "children/children-education.jpg",
    "children/orphan-sponsorship": "children/orphans.jpg",
    "children/overview-orphans": "children/orphans.jpg",
    "children/daycare-activities": "children/daycare.jpg",
    "children/overview-daycare": "children/daycare.jpg",
    "children/overview-project": "children/pfa-india.jpg",
    "children/conference-meeting": "children/confrence-meeting.jpg",
    "children/deploy-labourers": "children/deploye-labours.jpg",
    "children/project-sponsorship": "children/pfa-india.jpg",
    "children/sponsor-child-sponsorship": "children/sponsor-children.png",
    "children/sponsor-children-education": "children/support-children.png",
    "children/sponsor-orphans": "children/support-orphans.png",
    "children/sponsor-daycare": "children/support-care.png",
    "projects/pfa-india-community": PFA_IMAGE_BASE + "community.jpg",
    "projects/conference-meeting": "children/confrence-meeting.jpg",
    "projects/deploy-labourers": "children/deploye-labours.jpg",
    "projects/prayer": "community/prayer.jpg",
    "projects/volunteer-activities": "community/volunteer.jpg",
    "projects/partnership": "community/partnership.jpg",
    "projects/visit-india": "community/visit-india.jpg",
    "projects/gallery-childrens-activities": PFA_IMAGE_BASE + "home3.jpg",
    "projects/gallery-community-engagement": PFA_IMAGE_BASE + "community.jpg",
    "projects/gallery-educational-initiatives": PFA_IMAGE_BASE + "training.jpg",
    "projects/gallery-volunteer-service": PFA_IMAGE_BASE + "empower.jpg",
    "projects/gallery-team-gathering": PFA_IMAGE_BASE + "gallery.jpg",
    "projects/gallery-care-support": PFA_IMAGE_BASE + "gallery4.jpg",
    "projects/news-story-1": PFA_IMAGE_BASE + "home3.jpg",
    "projects/news-story-2": PFA_IMAGE_BASE + "training.jpg",
    "projects/news-story-3": PFA_IMAGE_BASE + "gallery4.jpg",
    "team/board-member-1": PFA_IMAGE_BASE + "director1.jpg",
    "team/board-member-2": PFA_IMAGE_BASE + "director2.jpg",
    "team/board-member-3": PFA_IMAGE_BASE + "director4.jpg",
    "team/board-member-4": PFA_IMAGE_BASE + "director3.jpg",
    "gifts/education-kit": "https://commons.wikimedia.org/wiki/Special:FilePath/School_Supplies.jpg?width=1200",
    "gifts/school-bag-and-supplies": "https://commons.wikimedia.org/wiki/Special:FilePath/School_bags.jpg?width=1200",
    "gifts/nutritious-meals": "https://commons.wikimedia.org/wiki/Special:FilePath/Rice.jpeg?width=1200",
    "gifts/warm-clothing": "https://commons.wikimedia.org/wiki/Special:FilePath/Distribution_of_blankets.jpg?width=1200",
    "gifts/hygiene-and-health-kit": "https://commons.wikimedia.org/wiki/Special:FilePath/An_Oxfam_hygiene_kit_(7550591314).jpg?width=1200",
    "gifts/play-and-sports-kit": "https://commons.wikimedia.org/wiki/Special:FilePath/Football_in_India.jpg?width=1200",
    "hero/pfa-hero-children-community": PFA_IMAGE_BASE + "home3.jpg",
    "hero/pfa-hero-education": PFA_IMAGE_BASE + "home2.jpg",
    "hero/pfa-hero-community": PFA_IMAGE_BASE + "home1.jpg",
    "hero/cta-support": PFA_IMAGE_BASE + "home3.jpg",
}

PFA_BANNERS = {
    "about-pfa": "about.jpg", "why-pfa": "home3.jpg",
    "mission-vision": "home2.jpg", "prayer": "home1.jpg",
    "volunteer": "home1.jpg", "partnership": "partnership.jpg",
    "visit-india": "home1.jpg", "our-team": "home1.jpg",
    "our-staff": "home1.jpg", "board": "home1.jpg",
    "advisory": "home1.jpg", "children": "home3.jpg",
    "children-education": "home2.jpg", "orphans": "home3.jpg",
    "daycare": "home2.jpg", "project": "community.jpg",
    "pfa-india": "community.jpg", "conference": "training.jpg",
    "labourers": "community.jpg", "gifts": "home2.jpg",
    "gift-details": "home2.jpg", "contact": "home1.jpg",
    "donate": "home3.jpg", "donate-success": "home2.jpg",
    "donate-failure": "home2.jpg", "updates": "home1.jpg",
    "privacy": "home2.jpg", "terms": "home2.jpg",
    "donation-policy": "home2.jpg",
}

def _find_real(folder, slug):
    for ext in ("webp", "jpg", "jpeg", "png"):
        p = os.path.join(ROOT, "assets", "images", folder, f"{slug}.{ext}")
        if os.path.exists(p):
            return f"assets/images/{folder}/{slug}.{ext}"
    key = f"{folder}/{slug}"
    alias = IMAGE_ALIASES.get(key)
    if alias:
        if alias.startswith(("https://", "http://")):
            return alias
        p = os.path.join(ROOT, "assets", "images", alias)
        if os.path.exists(p):
            return f"assets/images/{alias}"
    if folder == "banners":
        return PFA_IMAGE_BASE + PFA_BANNERS.get(slug, "home2.jpg")
    return None

PENDING = []

def _register(folder, slug, title, w, h, purpose, page):
    key = f"{folder}/{slug}"
    IMAGES.setdefault(key, dict(folder=folder, slug=slug, title=title, w=w, h=h, purpose=purpose, pages=set()))
    PENDING.append(key)

CUR = {"depth": 0, "page": ""}

def R(path=""):
    """Root-relative URL token; resolved to the right ../ depth when the page is written."""
    return "\x01" + path + "\x02"

def IMG_SRC(path):
    """Resolve local image paths relative to the current page; keep web URLs absolute."""
    return path if path.startswith(("https://", "http://")) else R(path)

def L(pid, anchor=""):
    return R(PAGES[pid]) + anchor

def esc(s):
    return html.escape(s, quote=True)

def ph(folder, slug, title, w, h, purpose, icon="bi-image", cls="", dark=False, wrap=True):
    """Image placeholder. Drop assets/images/<folder>/<slug>.jpg|webp|png and rebuild to swap in the real photo."""
    _register(folder, slug, title, w, h, purpose, CUR["page"])
    real = _find_real(folder, slug)
    ratio = f"{w} / {h}"
    if real:
        return f'<div class="media {cls}" style="--ph-ratio:{ratio}"><img src="{IMG_SRC(real)}" alt="{esc(title)}" width="{w}" height="{h}" loading="lazy" decoding="async"></div>'
    d = " ph-dark" if dark else ""
    small = " ph-sm" if w <= 700 and h <= 600 else ""
    return (f'<div class="img-ph{d}{small} {cls}" style="--ph-ratio:{ratio}" role="img" aria-label="Image placeholder: {esc(title)}, {w} by {h} pixels" data-image="{folder}/{slug}">'
            f'<i class="bi {icon} ph-icon" aria-hidden="true"></i><span class="ph-title">[IMAGE: {esc(title)}]</span>'
            f'<span class="ph-size">{w} × {h}</span><span class="ph-purpose">{esc(purpose)}</span></div>')

def media(*a, **k):
    return f'<div class="zoom-wrap">{ph(*a, **k)}</div>'

# ---------------------------------------------------------------- header
def _dd(pid, desc, icon, active):
    a = " active" if active == pid else ""
    return (f'<a class="dd-link{a}" href="{L(pid)}"{" aria-current=\"page\"" if active == pid else ""}><i class="bi {icon}" aria-hidden="true"></i>'
            f'<span><strong>{LABELS[pid]}</strong><small>{esc(desc)}</small></span></a>')

def header(active, section, hero):
    cls = "site-header" + ("" if hero else " always-solid")
    d = []
    for key, label, tgt, items in NAV:
        on = " active" if section == key else ""
        if tgt == "MEGA":
            kids = "".join(_dd(p, {"children-education": "Learning opportunities", "orphans": "Care and belonging", "daycare": "Safe, nurturing days", "project": "Special projects"}[p], ic, active) for p, ic in SPONSOR_CHILD)
            oth = "".join(_dd(p, {"pfa-india": "Community work in India", "conference": "Gatherings and learning", "labourers": "Supporting workers"}[p], ic, active) for p, ic in SPONSOR_OTHER)
            d.append(f'''<li class="has-dd has-mega"><button class="nav-link-pfa{on}" type="button" aria-expanded="false" aria-haspopup="true" aria-controls="mega-sponsor">{label.upper()} <i class="bi bi-chevron-down" aria-hidden="true"></i></button>
<div class="dd-panel mega-panel" id="mega-sponsor"><div class="mega-grid">
<div class="mega-col"><h6>Children</h6>{_dd("children", "Overview of child sponsorship", "bi-balloon-heart", active)}{kids}</div>
<div class="mega-col"><h6>More ways to sponsor</h6>{oth}</div>
<div class="mega-feature"><span class="chip" style="background:var(--pfa-yellow);color:#111;align-self:flex-start">Child sponsorship</span><h5>Be part of a child’s journey</h5><p>Your support can help create opportunities through education, care and sponsorship.</p><a class="btn btn-pfa-red btn-sm align-self-start" href="{L("children")}">Explore sponsorship <i class="bi bi-arrow-right"></i></a></div>
</div></div></li>''')
        elif items:
            links = "".join(_dd(p, ds, ic, active) for p, _l, ds, ic in [(i[0], i[1], i[2], i[3]) for i in items])
            d.append(f'<li class="has-dd"><button class="nav-link-pfa{on}" type="button" aria-expanded="false" aria-haspopup="true">{label.upper()} <i class="bi bi-chevron-down" aria-hidden="true"></i></button><div class="dd-panel">{links}</div></li>')
        else:
            cur = ' aria-current="page"' if section == key else ""
            d.append(f'<li><a class="nav-link-pfa{on}" href="{L(tgt)}"{cur}>{label.upper()}</a></li>')
    desktop = '<ul class="main-nav">' + "".join(d) + "</ul>"

    # mobile
    m = []
    for key, label, tgt, items in NAV:
        on = " active" if section == key else ""
        if tgt == "MEGA":
            kid = "".join(f'<li><a href="{L(p)}"{" class=\"active\"" if active == p else ""}>{LABELS[p]}</a></li>' for p, _ in SPONSOR_CHILD)
            oth = "".join(f'<li><a href="{L(p)}"{" class=\"active\"" if active == p else ""}>{LABELS[p]}</a></li>' for p, _ in SPONSOR_OTHER)
            m.append(f'''<li><button class="m-toggle{on}" type="button" data-bs-toggle="collapse" data-bs-target="#m-sponsor" aria-expanded="false" aria-controls="m-sponsor">SPONSOR <i class="bi bi-chevron-down" aria-hidden="true"></i></button>
<div class="collapse" id="m-sponsor"><ul class="m-sub"><li><button class="m-toggle sub" type="button" data-bs-toggle="collapse" data-bs-target="#m-children" aria-expanded="false" aria-controls="m-children">Children <i class="bi bi-chevron-down" aria-hidden="true"></i></button>
<div class="collapse" id="m-children"><ul class="m-sub"><li><a href="{L("children")}">Children Overview</a></li>{kid}</ul></div></li>{oth}</ul></div></li>''')
        elif items:
            sub = "".join(f'<li><a href="{L(i[0])}"{" class=\"active\"" if active == i[0] else ""}>{i[1]}</a></li>' for i in items)
            m.append(f'<li><button class="m-toggle{on}" type="button" data-bs-toggle="collapse" data-bs-target="#m-{key}" aria-expanded="false" aria-controls="m-{key}">{label.upper()} <i class="bi bi-chevron-down" aria-hidden="true"></i></button><div class="collapse" id="m-{key}"><ul class="m-sub">{sub}</ul></div></li>')
        else:
            m.append(f'<li><a class="m-link{on}" href="{L(tgt)}">{label.upper()}</a></li>')
    m.append(f'<li><a class="m-link{" active" if section == "gifts" else ""}" href="{L("gifts")}"><span><i class="bi bi-gift text-danger me-2"></i>GIFT CATALOG</span></a></li>')

    return f'''<header class="{cls}" id="top">
<nav class="navbar" aria-label="Main navigation"><div class="container-xxl container-fluid px-3 px-xl-4 d-flex align-items-center justify-content-between gap-3">
<a class="brand-logo" href="{L("home")}" aria-label="Passion For Asia – home"><img src="{R("assets/images/logo/pfa-logo-600.png")}" alt="Passion For Asia logo" width="300" height="121"></a>
<div class="desktop-nav d-none d-xl-flex flex-grow-1 justify-content-center">{desktop}</div>
<div class="nav-actions">
<a class="gift-link d-none d-xl-inline-flex" href="{L("gifts")}"><i class="bi bi-gift" aria-hidden="true"></i> Gift Catalog</a>
<a class="btn btn-donate btn-shine" href="{L("donate")}"><i class="bi bi-heart-fill" aria-hidden="true"></i> <span class="d-none d-sm-inline">Donate Now</span><span class="d-sm-none">Donate</span></a>
<button class="nav-toggler d-xl-none" type="button" data-bs-toggle="offcanvas" data-bs-target="#mobileNav" aria-controls="mobileNav" aria-label="Open menu"><i class="bi bi-list" aria-hidden="true"></i></button>
</div></div></nav></header>
<div class="offcanvas offcanvas-end offcanvas-pfa offcanvas-pfa-wrap" tabindex="-1" id="mobileNav" aria-labelledby="mobileNavLabel">
<div class="offcanvas-header"><a href="{L("home")}" id="mobileNavLabel"><img src="{R("assets/images/logo/pfa-logo-600.png")}" alt="Passion For Asia" width="300" height="121"></a><button type="button" class="btn-close" data-bs-dismiss="offcanvas" aria-label="Close menu"></button></div>
<div class="offcanvas-body p-0"><ul class="m-nav">{"".join(m)}</ul>
<div class="m-actions"><a class="btn btn-pfa-red btn-lg" href="{L("donate")}"><i class="bi bi-heart-fill me-2"></i>Donate Now</a><a class="btn btn-outline-pfa" href="{L("volunteer")}">Become a Volunteer</a></div></div></div>'''

# ---------------------------------------------------------------- footer
def footer():
    soc = ""
    for ic, name, url in SOCIAL:
        if url:
            soc += f'<a href="{url}" target="_blank" rel="noopener" aria-label="PFA on {name}"><i class="bi bi-{ic}"></i></a>'
        else:
            soc += f'<a href="#" data-placeholder="social" aria-label="{name} (link to be added)" title="{name} – add PFA’s official page URL"><i class="bi bi-{ic}"></i></a>'
    q = "".join(f'<li><a href="{L(p)}">{t}</a></li>' for p, t in [("home", "Home"), ("about-pfa", "About PFA"), ("why-pfa", "Why PFA"), ("mission-vision", "Mission &amp; Vision"), ("our-team", "Our Team")])
    g = "".join(f'<li><a href="{L(p)}">{LABELS[p]}</a></li>' for p in ["prayer", "volunteer", "partnership", "visit-india"])
    s = "".join(f'<li><a href="{L(p)}">{LABELS[p]}</a></li>' for p in ["children-education", "orphans", "daycare", "pfa-india", "gifts"])
    return f'''<footer class="site-footer"><div class="footer-main"><div class="container"><div class="row g-5">
<div class="col-lg-4 col-md-12"><a class="footer-logo" href="{L("home")}" aria-label="Passion For Asia – home"><img src="{R("assets/images/logo/pfa-logo-600.png")}" alt="Passion For Asia logo" width="300" height="121" loading="lazy"></a>
<p>Passion For Asia (PFA) is an NGO committed to compassion, education and community development, helping children and families build a hopeful future.</p>
<div class="social-row mt-3">{soc}</div></div>
<div class="col-lg-2 col-md-4 col-6"><h5>Quick Links</h5><ul class="footer-links">{q}</ul></div>
<div class="col-lg-2 col-md-4 col-6"><h5>Get Involved</h5><ul class="footer-links">{g}</ul></div>
<div class="col-lg-2 col-md-4 col-6"><h5>Sponsorship</h5><ul class="footer-links">{s}</ul></div>
<div class="col-lg-2 col-md-12 col-6"><h5>Contact</h5><ul class="footer-contact">
<li><i class="bi bi-geo-alt-fill" aria-hidden="true"></i><span>PO Box 108 N Maple Rd<br>Saline, Michigan 48176, USA</span></li>
<li><i class="bi bi-envelope-fill" aria-hidden="true"></i><a href="mailto:info@pfaasia.org">info@pfaasia.org</a></li>
<li><i class="bi bi-telephone-fill" aria-hidden="true"></i><a href="tel:+17346806352">+1 (734) 680-6352</a></li></ul>
<a class="btn btn-pfa-red btn-sm mt-3" href="{L("contact")}">Contact us</a></div>
</div></div></div>
<div class="footer-bottom"><div class="container d-md-flex justify-content-between align-items-center gap-3">
<div>© <span data-year>2026</span> Passion For Asia. All rights reserved.</div>
<div class="legal"><a href="{L("privacy")}">Privacy Policy</a><span class="sep">|</span><a href="{L("terms")}">Terms &amp; Conditions</a><span class="sep">|</span><a href="{L("donation-policy")}">Donation Policy</a></div>
</div></div></footer>
<button class="back-top" type="button" aria-label="Back to top"><i class="bi bi-arrow-up" aria-hidden="true"></i></button>'''

# ---------------------------------------------------------------- banner / breadcrumb
def banner(h1, sub, crumbs, variant="", img_slug=None):
    items = ""
    for i, (label, pid) in enumerate(crumbs):
        if pid and i < len(crumbs) - 1:
            items += f'<li class="breadcrumb-item"><a href="{L(pid)}">{label}</a></li>'
        elif i < len(crumbs) - 1:
            items += f'<li class="breadcrumb-item">{label}</li>'
        else:
            items += f'<li class="breadcrumb-item active" aria-current="page">{label}</li>'
    slug = img_slug or CUR["page"]
    _register("banners", slug, f"Banner – {h1}", 1920, 450, "Wide page banner background (kept subtle behind the heading)", CUR["page"])
    real = _find_real("banners", slug)
    bg = f'<div class="banner-bg"><img src="{IMG_SRC(real)}" alt="" width="1920" height="450"></div>' if real else ""
    return f'''<section class="page-banner {variant}" aria-labelledby="page-title">{bg}<div class="container">
<nav aria-label="Breadcrumb" class="reveal"><ol class="breadcrumb">{items}</ol></nav>
<h1 id="page-title" class="reveal d1">{h1}</h1><p class="reveal d2">{sub}</p></div>
<span class="banner-ph" aria-hidden="true">{"" if real else f"[IMAGE: Banner – {esc(h1)} | 1920 × 450]"}</span></section>'''

# ---------------------------------------------------------------- reusable blocks
def section_head(eyebrow, title, lead="", center=True, dark=False):
    c = " text-center" if center else ""
    return f'<div class="{c.strip()}" data-aos="fade-up"><span class="eyebrow{" light" if dark else ""}">{eyebrow}</span><h2 class="section-title">{title}</h2>{f"<p class=\"section-lead\">{lead}</p>" if lead else ""}</div>'

def cta_band(title="Your Support Can Make a Difference.", text="Join Passion For Asia in supporting meaningful initiatives and creating opportunities for a better future.", slug="cta-support"):
    _register("hero", slug, "Donation Banner – Children and Community", 1920, 600, "Full-width call-to-action background with dark overlay", CUR["page"])
    real = _find_real("hero", slug)
    bg = f'<img src="{IMG_SRC(real)}" alt="" width="1920" height="600" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">' if real else '<div class="hero-ph"><span>[IMAGE: Donation Banner – Children and Community | 1920 × 600]</span></div>'
    return f'''<section class="cta-band section" aria-labelledby="cta-h"><div class="cta-bg" aria-hidden="true">{bg}</div><div class="container" data-aos="zoom-in">
<span class="eyebrow light">Make a difference</span><h2 id="cta-h">{title}</h2><p class="section-lead mx-auto mb-4" style="color:rgba(255,255,255,.9)">{text}</p>
<div class="d-flex flex-wrap gap-3 justify-content-center"><a class="btn btn-pfa-red btn-lg btn-shine" href="{L("donate")}"><i class="bi bi-heart-fill me-2"></i>Donate Now</a><a class="btn btn-outline-light-pfa btn-lg" href="{L("volunteer")}">Become a Volunteer</a></div></div></section>'''

def field(name, label, typ="text", req=False, opts=None, col="col-12", rows=4, help_=None, auto=None, minlen=None):
    fid = f"f-{name}-{abs(hash(label)) % 9999}"
    r = ' required aria-required="true"' if req else ""
    star = ' <span class="req" aria-hidden="true">*</span>' if req else ""
    a = f' autocomplete="{auto}"' if auto else ""
    ml = f' minlength="{minlen}"' if minlen else ""
    if typ == "textarea":
        ctl = f'<textarea class="form-control" id="{fid}" name="{name}" rows="{rows}"{r}{ml}></textarea>'
    elif typ == "select":
        o = '<option value="">Please select…</option>' + "".join(f'<option>{esc(x)}</option>' for x in opts)
        ctl = f'<select class="form-select" id="{fid}" name="{name}"{r}>{o}</select>'
    elif typ == "checkbox":
        return f'<div class="{col}"><div class="form-check"><input class="form-check-input" type="checkbox" id="{fid}" name="{name}"{r}><label class="form-check-label" for="{fid}">{label}</label><div class="invalid-feedback"></div></div></div>'
    else:
        ctl = f'<input class="form-control" type="{typ}" id="{fid}" name="{name}"{r}{a}{ml}>'
    h = f'<div class="form-text">{help_}</div>' if help_ else ""
    return f'<div class="{col}"><label class="form-label" for="{fid}">{label}{star}</label>{ctl}{h}<div class="invalid-feedback"></div></div>'

def form(kind, fields, submit="Send message", success="Thank you! Your message has been received.", extra_hidden=""):
    hp = '<div class="hp-field" aria-hidden="true"><label>Leave this empty<input class="hp-input" type="text" name="website_url" tabindex="-1" autocomplete="off"></label></div>'
    return (f'<form data-pfa-form="{kind}" data-success="{esc(success)}" novalidate method="post" action="#"><div class="row g-3">{"".join(fields)}</div>{extra_hidden}{hp}'
            f'<button class="btn btn-pfa-red btn-lg mt-4 btn-shine" type="submit">{submit}</button><div class="form-status" aria-live="polite"></div></form>')

def newsletter():
    return f'''<section class="newsletter section-sm" aria-labelledby="nl-h"><div class="container"><div class="newsletter-box" data-aos="fade-up"><div class="row align-items-center g-4">
<div class="col-lg-5"><span class="eyebrow">Newsletter</span><h2 id="nl-h" class="section-title" style="font-size:1.9rem">Stay connected with Passion For Asia</h2><p class="mb-0 text-muted-pfa">Receive updates, stories and ways to get involved. You can unsubscribe at any time.</p></div>
<div class="col-lg-7"><form data-pfa-form="newsletter" data-success="Thank you, {{name}}! You are subscribed." novalidate method="post" action="#"><div class="row g-3 align-items-start">
{field("name", "Your name", "text", True, col="col-md-6", auto="name")}{field("email", "Email address", "email", True, col="col-md-6", auto="email")}
<div class="hp-field" aria-hidden="true"><input class="hp-input" type="text" name="website_url" tabindex="-1" autocomplete="off"></div>
<div class="col-12"><button class="btn btn-pfa-red btn-lg btn-shine" type="submit">Subscribe <i class="bi bi-send ms-1"></i></button></div></div><div class="form-status" aria-live="polite"></div></form></div></div></div></div></section>'''

def check_list(items):
    return '<ul class="check-list">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def feature(icon, title, text, delay=0):
    return f'<div class="col-md-6" data-aos="fade-up" data-aos-delay="{delay}"><div class="feature-row"><span class="icon-box"><i class="bi {icon}" aria-hidden="true"></i></span><div><h3 class="h5 mb-1">{title}</h3><p class="mb-0 text-muted-pfa">{text}</p></div></div></div>'

def info_card(icon, title, text, link=None, cta="Learn more", delay=0, cols="col-md-6 col-lg-4"):
    lk = f'<a class="link-arrow mt-2" href="{link}">{cta} <i class="bi bi-arrow-right"></i></a>' if link else ""
    return f'<div class="{cols}" data-aos="fade-up" data-aos-delay="{delay}"><div class="card-pfa why-card"><span class="icon-box"><i class="bi {icon}" aria-hidden="true"></i></span><h3>{title}</h3><p>{text}</p>{lk}</div></div>'

def steps(items):
    return "".join(f'<div class="step" data-step="{i}" data-aos="fade-up"><h3>{t}</h3><p class="text-muted-pfa mb-0">{d}</p></div>' for i, (t, d) in enumerate(items, 1))

def dev_note(text):
    return f'<div class="callout dev mt-4"><span class="placeholder-note"><i class="bi bi-pencil-square"></i> Editable placeholder</span><p class="mb-0 mt-2">{text}</p></div>'

def accordion(aid, items):
    out = f'<div class="accordion" id="{aid}">'
    for i, (q, a) in enumerate(items):
        out += (f'<div class="accordion-item"><h3 class="accordion-header"><button class="accordion-button{"" if i == 0 else " collapsed"}" type="button" data-bs-toggle="collapse" data-bs-target="#{aid}-{i}" aria-expanded="{"true" if i == 0 else "false"}" aria-controls="{aid}-{i}">{q}</button></h3>'
                f'<div id="{aid}-{i}" class="accordion-collapse collapse{" show" if i == 0 else ""}" data-bs-parent="#{aid}"><div class="accordion-body">{a}</div></div></div>')
    return out + "</div>"

# ---------------------------------------------------------------- page wrapper
SITEMAP = []

def page(pid, title, desc, body, section="", hero=False, libs=(), noindex=False, schema=None, crumbs=None, extra_js=()):
    import re
    CUR["depth"] = PAGES[pid].count("/")
    CUR["page"] = pid
    for k in PENDING:
        IMAGES[k]["pages"].add(pid)
    PENDING.clear()
    url = SITE_URL + "/" + PAGES[pid].replace("index.html", "")
    if not noindex and pid not in ("home",):
        SITEMAP.append((url, "0.8"))
    css = [("vendor/bootstrap/bootstrap.min.css"), ("vendor/icons/bootstrap-icons.min.css"), ("vendor/aos/aos.css")]
    if "swiper" in libs: css.append("vendor/swiper/swiper-bundle.min.css")
    if "glightbox" in libs: css.append("vendor/glightbox/glightbox.min.css")
    css += ["css/style.css", "css/animations.css", "css/responsive.css"]
    js = ["vendor/bootstrap/bootstrap.bundle.min.js", "vendor/aos/aos.js"]
    if "swiper" in libs: js.append("vendor/swiper/swiper-bundle.min.js")
    if "glightbox" in libs: js.append("vendor/glightbox/glightbox.min.js")
    js += ["js/config.js"] + [f"js/{x}" for x in extra_js] + ["js/navigation.js", "js/animations.js", "js/main.js"]
    robots = '<meta name="robots" content="noindex, nofollow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    ld = []
    if pid == "home":
        ld.append({"@context": "https://schema.org", "@type": "NGO", "name": SITE_NAME, "alternateName": "PFA", "url": SITE_URL + "/", "logo": SITE_URL + "/assets/images/logo/pfa-logo.png",
                   "description": "Passion For Asia (PFA) is an NGO committed to compassion, education and community development."})
        ld.append({"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": SITE_URL + "/"})
    elif crumbs:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": c[0].replace("&amp;", "&"), "item": SITE_URL + "/" + PAGES[c[1] if c[1] else pid].replace("index.html", "")} for i, c in enumerate(crumbs)]})
    ldtxt = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    full_title = title if "Passion For Asia" in title else f"{title} | Passion For Asia"
    og_img = SITE_URL + "/assets/images/logo/og-image.jpg"
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}
<meta name="theme-color" content="#1D347B">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Passion For Asia">
<meta property="og:title" content="{esc(full_title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{og_img}"><meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(full_title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{og_img}">
<link rel="icon" href="{R("assets/images/logo/favicon.ico")}" sizes="48x48"><link rel="icon" type="image/png" href="{R("assets/images/logo/pfa-icon.png")}"><link rel="apple-touch-icon" href="{R("assets/images/logo/apple-touch-icon.png")}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=Poppins:wght@500;600;700;800&amp;display=swap" rel="stylesheet">
{"".join(f'<link rel="stylesheet" href="{R("assets/" + c)}">' for c in css)}
{ldtxt}
</head>
<body{" data-hero" if hero else ""}>
<a class="skip-link" href="#main">Skip to main content</a>
<div class="page-loader" aria-hidden="true"><div class="bar"></div></div><div class="progress-top" aria-hidden="true"></div>
{header(pid, section, hero)}
<main id="main">
{body}
</main>
{footer()}
{"".join(f'<script src="{R("assets/" + j)}"></script>' for j in js)}
</body>
</html>
'''
    doc = re.sub("\x01(.*?)\x02", lambda m: "../" * CUR["depth"] + m.group(1), doc)
    out = os.path.join(ROOT, PAGES[pid])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
