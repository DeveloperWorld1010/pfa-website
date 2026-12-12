"""Homepage, About and Get Involved pages."""
from lib import *

MISSION = "To equip and empower people in underserved regions of Asia through training, sending and community-development initiatives rooted in the transformative power of the Gospel."
VISION = "PFA’s current website does not publish a separate vision statement. Please contact PFA for its approved wording."

INITIATIVES = [
    ("children-education", "Children Education", "Helping children access learning, school essentials and encouragement so education can open doors for their future.", "children", "children-education", "Children Education Initiative", "bi-mortarboard"),
    ("orphans", "Orphans", "Caring for children who have lost parental care, with support, belonging and the chance to thrive.", "children", "orphan-sponsorship", "Orphan Sponsorship", "bi-house-heart"),
    ("daycare", "DayCare", "Safe, caring spaces where children can learn and play while their families work.", "children", "daycare-activities", "DayCare Activities", "bi-balloon"),
    ("pfa-india", "PFA India", "Community-focused work in India that brings people together to build stronger, more hopeful neighbourhoods.", "projects", "pfa-india-community", "PFA India Community Projects", "bi-geo-alt"),
    ("conference", "Conference & Meeting", "Gatherings that bring supporters, partners and leaders together to share vision, learning and ways to serve.", "projects", "conference-meeting", "Conference and Meeting", "bi-people-fill"),
    ("labourers", "Deploy Labourers", "Sending and supporting dedicated workers who serve communities on the ground where practical help is needed.", "projects", "deploy-labourers", "Deploy Labourers", "bi-tools"),
]

MOBILE_HERO_IMAGES = {
    "pfa-hero-children-community": "assets/images/hero/mobile-image_one.jpg",
    "pfa-hero-education": "assets/images/hero/mobile-image_two.jpg",
    "pfa-hero-community": "assets/images/hero/mobile-image_three.jpg",
}


def hero_slide(idx, h, p, ctas, title_tag, slug, ph_label):
    real = None
    from lib import _find_real
    real = _find_real("hero", slug)
    from lib import _register
    _register("hero", slug, ph_label, 1920, 850, "Full-width hero background; keep the left 55% calm for text", CUR["page"])
    if real:
        mobile = MOBILE_HERO_IMAGES.get(slug)
        source = f'<source media="(max-width: 767.98px)" srcset="{R(mobile)}">' if mobile else ""
        img = f'<picture>{source}<img src="{IMG_SRC(real)}" alt="" width="2200" height="1465"{"" if idx == 0 else " loading=\"lazy\""}></picture>'
    else:
        img = f'<div class="hero-ph"><span><b>[IMAGE: {ph_label}</b> | 1920 × 850]</span><span>Replace: assets/images/hero/{slug}.jpg</span></div>'
    cls = "" if idx == 0 else f" alt{idx - 1}"
    btn = "".join(f'<a class="btn {c} btn-lg btn-shine" href="{u}">{t}</a>' for c, u, t in ctas)
    tag = f'<{title_tag} class="{"hero-title" if title_tag != "h1" else ""} reveal d1">{h}</{title_tag}>'
    return f'''<div class="swiper-slide"><div class="hero-slide"><div class="hero-bg{cls}" aria-hidden="true">{img}</div><div class="hero-overlay"></div>
<div class="container"><div class="hero-content"><span class="eyebrow light reveal">Passion For Asia</span>{tag}<p class="lead reveal d2">{p}</p><div class="d-flex flex-wrap gap-3 reveal d3">{btn}</div></div></div></div></div>'''


def home():
    CUR["depth"] = 0; CUR["page"] = "home"
    slides = hero_slide(0, "Together, We Can Create a <em>Brighter Future.</em>", "Passion For Asia is committed to making a meaningful difference through compassion, education, community development, and opportunities that empower lives.",
                        [("btn-pfa-red", L("donate"), "Support Our Mission"), ("btn-outline-light-pfa", "#get-involved", "Get Involved")], "h1", "pfa-hero-children-community", "PFA Hero – Children and Community Activities")
    slides += hero_slide(1, "Every Child Deserves a Chance to <em>Learn and Grow.</em>", "Through education, care and sponsorship, your support can help create opportunities that change a child’s journey.",
                         [("btn-pfa-yellow", L("children"), "Sponsor a Child"), ("btn-outline-light-pfa", L("children-education"), "Children Education")], "h2", "pfa-hero-education", "PFA Hero – Children’s Education")
    slides += hero_slide(2, "Communities Grow Stronger When We <em>Walk Together.</em>", "Volunteer, pray, partner or visit. There is a place for you in the work of Passion For Asia.",
                         [("btn-pfa-red", L("volunteer"), "Become a Volunteer"), ("btn-outline-light-pfa", L("mission-vision"), "Our Mission")], "h2", "pfa-hero-community", "PFA Hero – Community Engagement")

    hero = f'''<section class="hero" aria-label="Welcome to Passion For Asia"><div class="swiper" aria-roledescription="carousel"><div class="swiper-wrapper">{slides}</div><div class="swiper-pagination"></div></div>
<div class="hero-nav"><button class="hero-prev" type="button" aria-label="Previous slide"><i class="bi bi-arrow-left"></i></button><button class="hero-next" type="button" aria-label="Next slide"><i class="bi bi-arrow-right"></i></button></div>
<a class="scroll-cue" href="#about" aria-label="Scroll to content"><i class="bi bi-chevron-double-down"></i></a></section>'''

    intro = f'''<section class="section" id="about" aria-labelledby="intro-h"><div class="container"><div class="row align-items-center g-5">
<div class="col-lg-6" data-aos="fade-right"><div class="collage"><div class="main">{media("about", "pfa-organization-introduction", "PFA Organization Introduction", 700, 550, "Main introduction image: PFA team and children together", "bi-people")}</div>
<div class="overlap">{media("about", "pfa-introduction-secondary", "PFA Community Moment", 400, 400, "Secondary overlapping image", "bi-balloon-heart", cls="ph-sm")}</div>
<div class="badge-float"><i class="bi bi-heart-fill" aria-hidden="true"></i><span>Compassion<br>in action</span></div></div></div>
<div class="col-lg-6" data-aos="fade-left"><span class="eyebrow">About Passion For Asia</span><h2 id="intro-h" class="section-title">A Mission Built on Compassion and Hope</h2>
<p class="section-lead mb-3">Passion For Asia (PFA) is an NGO that works through compassion, education and community development to help children and families build a hopeful future.</p>
<p class="text-muted-pfa">We believe lasting change begins with relationships: caring people standing alongside children, families and communities. Whether you give, pray, volunteer or partner with us, you become part of that story.</p>
<div class="d-flex flex-wrap gap-3 mt-4"><a class="btn btn-pfa-navy btn-lg" href="{L("about-pfa")}">Read More <i class="bi bi-arrow-right ms-1"></i></a><a class="btn btn-outline-pfa btn-lg" href="{L("why-pfa")}">Why PFA?</a></div></div></div></div></section>'''

    whys = [("bi-balloon-heart", "Empowering Children", "Supporting children with education, care and encouragement so they can grow with confidence."),
            ("bi-houses", "Supporting Communities", "Working alongside families and neighbourhoods to build stronger, more hopeful communities."),
            ("bi-stars", "Creating Opportunities", "Opening doors through learning, skills and practical support that help people move forward."),
            ("bi-people", "Building Lasting Relationships", "Connecting supporters, volunteers and partners with the people they serve, with transparency and trust.")]
    why = f'''<section class="section bg-light-pfa" aria-labelledby="why-h"><div class="container">{section_head("Why Passion For Asia?", "Why People Choose to Walk With Us", "Four principles shape how we approach every initiative.")}
<div class="row g-4 mt-3">{"".join(info_card(ic, t, d, L("why-pfa"), "Learn more", i * 100, "col-sm-6 col-lg-3") for i, (ic, t, d) in enumerate(whys))}</div></div></section>'''.replace('<h2 class="section-title">', '<h2 id="why-h" class="section-title">')

    mv = f'''<section class="section mv-section" aria-labelledby="mv-h"><div class="container"><div class="row g-5 align-items-center">
<div class="col-lg-5" data-aos="fade-right"><span class="eyebrow">Our Mission &amp; Vision</span><h2 id="mv-h" class="section-title">Purpose Today, Hope for Tomorrow</h2><p class="section-lead">What we do and why we do it, and the future we are working towards together.</p>
<div class="mt-4">{media("about", "mission-vision-community", "Mission and Vision – Community", 600, 480, "Supporting image for the mission and vision section", "bi-bullseye")}</div><a class="btn btn-pfa-navy mt-4" href="{L("mission-vision")}">Explore our mission &amp; vision <i class="bi bi-arrow-right ms-1"></i></a></div>
<div class="col-lg-7"><div class="row g-4"><div class="col-md-6" data-aos="fade-up"><div class="mv-card mission"><i class="bi bi-bullseye mv-icon" aria-hidden="true"></i><h3>Our Mission</h3><p class="mb-0">{MISSION}</p></div></div>
<div class="col-md-6" data-aos="fade-up" data-aos-delay="150"><div class="mv-card vision"><i class="bi bi-eye mv-icon" aria-hidden="true"></i><h3>Our Vision</h3><p class="mb-0 text-muted-pfa">{VISION}</p></div></div></div>
<p class="mt-3 mb-0"><span class="placeholder-note"><i class="bi bi-pencil-square"></i> Draft wording – to be confirmed by PFA</span></p></div></div></div></section>'''

    cards = ""
    for i, (pid, t, d, folder, slug, phtitle, ic) in enumerate(INITIATIVES):
        cards += f'<div class="col-md-6 col-lg-4" data-aos="fade-up" data-aos-delay="{(i % 3) * 100}"><article class="card-pfa"><div class="card-media"><div class="zoom-wrap">{ph(folder, slug, phtitle, 800, 600, f"Card image for {t}", ic, cls="ph-sm")}</div></div><div class="card-body-pfa"><h3>{t}</h3><p>{d}</p><a class="link-arrow card-cta" href="{L(pid)}" aria-label="Explore more about {t}">Explore More <i class="bi bi-arrow-right"></i></a></div></article></div>'
    init = f'<section class="section" aria-labelledby="init-h"><div class="container">{section_head("What We Do", "Our Key Initiatives", "Six areas of work through which PFA serves children, communities and partners.").replace("<h2 ", "<h2 id=\"init-h\" ", 1)}<div class="row g-4 mt-3">{cards}</div></div></section>'

    sp = [("bi-balloon-heart", "Sponsor a Child", "Walk alongside a child through education, care and encouragement.", "child-sponsorship", "Sponsor a Child", "children", "badge"),
          ("bi-book", "Support Children’s Education", "Help children access learning and the support they need to stay in school.", "children-education", "Children’s Education Support", "children-education", ""),
          ("bi-house-heart", "Support Orphans", "Help provide care, belonging and opportunity for children without parental care.", "orphans", "Orphan Support", "orphans", ""),
          ("bi-balloon", "Support DayCare", "Support safe, nurturing daytime care and learning for children.", "daycare", "DayCare Support", "daycare", "")]
    scards = ""
    for i, (ic, t, d, slug, phtitle, pid, flag) in enumerate(sp):
        scards += f'''<div class="col-md-6 col-xl-3" data-aos="fade-up" data-aos-delay="{i * 100}"><article class="card-pfa sponsor-card{" featured" if flag else ""}"><div class="card-media">{'<span class="chip badge-corner" style="background:var(--pfa-red);color:#fff">Featured</span>' if flag else ""}<div class="zoom-wrap">{ph("children", "sponsor-" + slug, phtitle, 800, 600, f"Sponsorship card image: {t}", ic, cls="ph-sm")}</div></div>
<div class="card-body-pfa"><h3>{t}</h3><p>{d}</p><div class="card-cta d-flex gap-2 flex-wrap"><a class="btn btn-pfa-red btn-sm" href="{L(pid)}">{"Sponsor Now" if flag else "Learn &amp; Support"}</a><a class="btn btn-outline-pfa btn-sm" href="{L("donate")}?purpose={slug}">Give</a></div></div></article></div>'''
    spons = f'''<section class="section sponsor-section" aria-labelledby="sp-h"><div class="container"><div class="row align-items-end g-4"><div class="col-lg-7" data-aos="fade-right"><span class="eyebrow">Sponsorship</span><h2 id="sp-h" class="section-title">Be Part of a Child’s Journey</h2><p class="section-lead mb-0">Your support can help create opportunities for children through education, care, and sponsorship initiatives.</p></div>
<div class="col-lg-5 text-lg-end" data-aos="fade-left"><a class="btn btn-pfa-navy btn-lg" href="{L("children")}">All sponsorship options <i class="bi bi-arrow-right ms-1"></i></a></div></div>
<div class="row g-4 mt-2">{scards}</div><p class="small text-muted-pfa mt-4 mb-0"><i class="bi bi-info-circle me-1"></i>Sponsorship amounts and terms will be confirmed by PFA before you commit to any support.</p></div></section>'''

    inv = [("bi-balloon-heart", "Prayer", "Stand with children, families and our team through prayer.", "prayer", "prayer", "Prayer – Community in Prayer"),
           ("bi-people", "Volunteer", "Give your time, skills and energy to serve alongside us.", "volunteer", "volunteer-activities", "Volunteer Activities"),
           ("bi-link-45deg", "Partnership", "Churches, businesses and organisations can partner with PFA.", "partnership", "partnership", "Partnership Meeting"),
           ("bi-airplane", "Visit India", "See the work first-hand and meet the people it serves.", "visit-india", "visit-india", "Visit India Experience")]
    icards = "".join(f'<div class="col-sm-6 col-xl-3" data-aos="fade-up" data-aos-delay="{i * 100}"><a class="involve-card text-decoration-none" href="{L(pid)}">{ph("projects", slug, pt, 800, 800, f"Background image for {t}", ic, dark=True, cls="ph-sm")}<div class="inner"><span class="i-icon"><i class="bi {ic}" aria-hidden="true"></i></span><h3>{t}</h3><p>{d}</p><span class="btn btn-pfa-yellow btn-sm">{t if t != "Visit India" else "Plan a Visit"} <i class="bi bi-arrow-right ms-1"></i></span></div></a></div>' for i, (ic, t, d, pid, slug, pt) in enumerate(inv))
    involve = f'<section class="section" id="get-involved" aria-labelledby="gi-h"><div class="container">{section_head("Get Involved", "There Is a Place for You", "Four ways to become part of the PFA family.").replace("<h2 ", "<h2 id=\"gi-h\" ", 1)}<div class="row g-4 mt-3">{icards}</div></div></section>'

    gal = [("Children’s Activities", "gallery-childrens-activities", True), ("Community Engagement", "gallery-community-engagement", False), ("Educational Initiatives", "gallery-educational-initiatives", False), ("Volunteer Service", "gallery-volunteer-service", False), ("Team Gathering", "gallery-team-gathering", False), ("Care and Support", "gallery-care-support", True)]
    gitems = ""
    for t, slug, wide in gal:
        w, h = (1200, 600) if wide else (600, 600)
        real = None
        from lib import _find_real
        real = _find_real("projects", slug)
        inner = ph("projects", slug, t, w, h, f"Gallery photo: {t}", "bi-images", cls="ph-sm")
        if real:
            gitems += f'<a class="g-item{" wide" if wide else ""} glightbox" href="{IMG_SRC(real)}" data-gallery="pfa" data-title="{t}">{inner}<span class="g-cap">{t}</span></a>'
        else:
            gitems += f'<div class="g-item{" wide" if wide else ""}">{inner}<span class="g-cap">{t}</span></div>'
    act = [("bi-balloon", "Children’s Activities", "Play, learning and creativity that help children grow."), ("bi-people", "Community Engagement", "Bringing neighbours, supporters and partners together."), ("bi-mortarboard", "Educational Initiatives", "Learning support that builds confidence and skills.")]
    stats = "".join(f'<div class="col-6 col-lg-3" data-aos="fade-up" data-aos-delay="{i * 80}"><div class="stat-tile"><div class="stat-num" aria-label="Number to be added">[ 00 ]</div><div class="stat-label">{l}</div><span class="stat-flag">Placeholder – add verified figure</span></div></div>' for i, l in enumerate(["Children supported", "Communities served", "Volunteers engaged", "Years of service"]))
    impact = f'''<section class="section impact-section" aria-labelledby="imp-h"><div class="container">{section_head("Impact &amp; Activities", "Life Together: Activities in Action", "A glimpse of the activities and community life at the heart of PFA’s work.").replace("<h2 ", "<h2 id=\"imp-h\" ", 1)}
<div class="row g-4 mt-3">{"".join(f'<div class="col-md-4" data-aos="fade-up" data-aos-delay="{i * 100}"><div class="feature-row bg-white p-4 rounded-4 shadow-sm h-100"><span class="icon-box"><i class="bi {ic}" aria-hidden="true"></i></span><div><h3 class="h5">{t}</h3><p class="mb-0 text-muted-pfa">{d}</p></div></div></div>' for i, (ic, t, d) in enumerate(act))}</div>
<div class="gallery-grid mt-4" data-aos="fade-up">{gitems}</div>
<div class="row g-3 mt-4">{stats}</div><p class="small text-muted-pfa mt-3 mb-0"><i class="bi bi-exclamation-circle me-1"></i>These figures are placeholders only. Replace them with PFA’s verified numbers before publishing.</p></div></section>'''

    gifts = ""
    from_gifts = [("Education Kit", "education-kit", "bi-backpack2", "Notebooks and learning essentials for a child at school."), ("School Bag &amp; Supplies", "school-bag-and-supplies", "bi-bag-heart", "Help a child start the school year prepared."),
                  ("Nutritious Meals", "nutritious-meals", "bi-cup-hot", "Contribute towards healthy meals for children."), ("Clothing &amp; Blankets", "warm-clothing", "bi-snow2", "Comfortable clothing and blankets for families in need."),
                  ("Hygiene &amp; Health Kit", "hygiene-and-health-kit", "bi-heart-pulse", "Everyday essentials that support health and dignity."), ("Play &amp; Sports Kit", "play-and-sports-kit", "bi-trophy", "Games and equipment that bring joy and teamwork.")]
    for t, slug, ic, d in from_gifts:
        gifts += f'<div class="swiper-slide h-auto"><article class="gift-card">{ph("gifts", slug, t.replace("&amp;", "&") + " – Gift Catalog Product", 600, 600, "Square product photo for the gift", ic, cls="ph-sm")}<div class="gift-body"><h3>{t}</h3><p>{d}</p><div class="price-tag">₹ [ price ] <small>placeholder</small></div><a class="btn btn-pfa-red btn-sm align-self-start" href="{L("gift-details")}?gift={slug}">View Gift Details</a></div></article></div>'
    gift = f'''<section class="section gift-section on-dark" aria-labelledby="gift-h"><div class="container"><div class="row align-items-end g-4 mb-4"><div class="col-lg-8" data-aos="fade-right"><span class="eyebrow light">Gift Catalog</span><h2 id="gift-h" class="section-title">Give a Gift That Makes a Difference</h2><p class="section-lead mb-0">Explore meaningful ways to support children and communities through our gift catalog.</p></div>
<div class="col-lg-4 text-lg-end" data-aos="fade-left"><a class="btn btn-pfa-yellow btn-lg" href="{L("gifts")}"><i class="bi bi-gift me-2"></i>View Full Gift Catalog</a></div></div>
<div class="swiper gift-swiper pb-5" data-aos="fade-up"><div class="swiper-wrapper">{gifts}</div><div class="swiper-pagination"></div></div></div></section>'''

    stories = [("Stories", "Stories from the Field", "A first look at the people and moments behind PFA’s work.", "story-1", "news-story-1"), ("Education", "Learning That Opens Doors", "How education support can change what a child believes is possible.", "story-2", "news-story-2"), ("Community", "Walking Together as a Community", "Highlights from gatherings, volunteers and partners serving together.", "story-3", "news-story-3")]
    ncards = "".join(f'''<div class="col-md-6 col-lg-4" data-aos="fade-up" data-aos-delay="{i * 100}"><article class="card-pfa news-card"><div class="card-media"><div class="zoom-wrap">{ph("projects", slug, t + " – Featured Image", 800, 500, "Featured image for the story", "bi-newspaper", cls="ph-sm")}</div></div><div class="card-body-pfa">
<div class="meta"><span><i class="bi bi-calendar3" aria-hidden="true"></i> [Publish date]</span><span class="chip chip-navy">{cat}</span></div><h3><a href="{L("updates", "#" + a)}">{t}</a></h3><p>{d}</p><a class="link-arrow card-cta" href="{L("updates", "#" + a)}" aria-label="Read more: {t}">Read More <i class="bi bi-arrow-right"></i></a></div></article></div>''' for i, (cat, t, d, a, slug) in enumerate(stories))
    news = f'''<section class="section" aria-labelledby="news-h"><div class="container"><div class="row align-items-end g-4"><div class="col-lg-8" data-aos="fade-right"><span class="eyebrow">Latest Updates</span><h2 id="news-h" class="section-title">News and Stories</h2><p class="section-lead mb-0">Updates from the PFA family. Story titles and dates below are placeholders for your team to replace.</p></div><div class="col-lg-4 text-lg-end"><a class="btn btn-outline-pfa" href="{L("updates")}">All updates <i class="bi bi-arrow-right ms-1"></i></a></div></div><div class="row g-4 mt-2">{ncards}</div></div></section>'''

    body = hero + intro + why + mv + init + spons + involve + impact + gift + news + cta_band() + newsletter()
    page("home", "Passion For Asia | NGO for Children's Education, Sponsorship & Community Development",
         "Passion For Asia (PFA) is an NGO supporting children and communities through education, child sponsorship, volunteering and community development. Support our mission today.",
         body, section="home", hero=True, libs=("swiper", "glightbox"))


# ------------------------------------------------------------------ ABOUT
def about_pages():
    # WHY PFA
    c = [("Home", "home"), ("About", None), ("Why PFA", "why-pfa")]
    reasons = [("bi-heart", "Compassion first", "Every initiative begins with people, not programmes. We aim to treat every child, family and partner with dignity and care."),
               ("bi-book", "Education that opens doors", "Learning is one of the most powerful ways to help a child look to the future with hope."),
               ("bi-diagram-3", "Community development", "We work with communities so that change is shared, practical and lasting."),
               ("bi-shield-check", "Transparency and trust", "Supporters deserve clarity about how their gifts are used. PFA is committed to open, honest communication."),
               ("bi-globe-asia-australia", "A heart for Asia", "Our name reflects our passion: to serve and encourage people across Asia."),
               ("bi-people", "Relationships that last", "We connect supporters, volunteers and partners directly with the work they care about.")]
    body = banner("Why Passion For Asia?", "What drives us, and why so many people choose to stand with us.", c, "banner-split") + f'''
<section class="section"><div class="container"><div class="row g-5 align-items-center"><div class="col-lg-6" data-aos="fade-right"><span class="eyebrow">Our Reason</span><h2 class="section-title">Because Every Child and Community Matters</h2>
<p class="section-lead">Passion For Asia exists to turn compassion into practical action: education, care, sponsorship and community development that help people move towards a hopeful future.</p>
<p class="text-muted-pfa">We are guided by a simple belief: when caring people are connected to real needs, lives and communities can change. Our task is to make that connection clear, trustworthy and easy to join.</p><a class="btn btn-pfa-red mt-3" href="{L("donate")}">Support our mission</a></div>
<div class="col-lg-6" data-aos="fade-left">{media("about", "why-pfa-main", "Why PFA – Children and Community", 800, 600, "Warm, authentic photo of children or community with PFA staff", "bi-heart")}</div></div></div></section>
<section class="section bg-light-pfa"><div class="container">{section_head("Our Principles", "Six Reasons to Walk With PFA")}<div class="row g-4 mt-3">{"".join(info_card(ic, t, d, None, "", i * 80) for i, (ic, t, d) in enumerate(reasons))}</div></div></section>
<section class="section"><div class="container"><div class="row g-4 align-items-center"><div class="col-lg-7" data-aos="fade-up"><h2 class="section-title">See how you can help</h2>{check_list(["Sponsor a child’s education and care", "Give a gift from our catalog", "Volunteer your time or skills", "Pray with us for children and communities", "Partner with us as an organisation or church"])}</div>
<div class="col-lg-5" data-aos="fade-up"><div class="callout"><h3 class="h5">Ready to begin?</h3><p>Choose a path that fits you, or contact us and we’ll help you find one.</p><div class="d-flex gap-2 flex-wrap"><a class="btn btn-pfa-navy" href="{L("children")}">Sponsor</a><a class="btn btn-outline-pfa" href="{L("contact")}">Contact us</a></div></div></div></div></div></section>'''
    body += cta_band()
    page("why-pfa", "Why Passion For Asia? Compassion, Education & Community Development", "Discover why people choose Passion For Asia: compassion, education, community development and transparent support for children and families.", body, "about", crumbs=c)

    # ABOUT PFA
    c = [("Home", "home"), ("About", None), ("About PFA", "about-pfa")]
    body = banner("About Passion For Asia", "An NGO working through compassion, education and community development.", c) + f'''
<section class="section"><div class="container"><div class="row g-5"><div class="col-lg-7 prose" data-aos="fade-up"><span class="eyebrow">Who We Are</span><h2 class="section-title mt-0">A Mission Built on Compassion and Hope</h2>
<p>Passion For Asia (PFA) is a non-governmental organisation committed to making a meaningful difference in the lives of children, families and communities. Our work brings together education, care, community development and opportunities that empower lives.</p>
<p>PFA invites individuals, churches, businesses and partner organisations to join in practical, trustworthy ways: through sponsorship, giving, prayer, volunteering, partnership and visits.</p>
<h3>What we do</h3>{check_list(["Children’s education and sponsorship", "Care for orphans and vulnerable children", "DayCare and learning programmes", "Community projects through PFA India", "Conferences and meetings that bring partners together", "Deploying and supporting labourers who serve on the ground"])}</div>
<div class="col-lg-5" data-aos="fade-left">{media("about", "about-pfa-organization", "About PFA – Organization Photo", 700, 800, "Portrait photo of the PFA team or a community moment", "bi-people")}</div></div></div></section>
<section class="section bg-light-pfa"><div class="container"><div class="row g-5 align-items-center"><div class="col-lg-6" data-aos="fade-right"><span class="eyebrow">Organisation Details</span><h2 class="section-title">Verified Information</h2><p class="text-muted-pfa">Supporters trust organisations that are open about who they are. PFA will publish its verified legal and registration details here.</p></div>
<div class="col-lg-6" data-aos="fade-left"><div class="form-card"><dl class="row mb-0 gy-3">
<dt class="col-sm-5">Published name</dt><dd class="col-sm-7">Passion For Asia (PFA)</dd>
<dt class="col-sm-5">Registration number</dt><dd class="col-sm-7"><span class="placeholder-note">[To be added]</span></dd>
<dt class="col-sm-5">Year established</dt><dd class="col-sm-7"><span class="placeholder-note">[To be added]</span></dd>
<dt class="col-sm-5">Mailing address</dt><dd class="col-sm-7">PO Box 108 N Maple Rd, Saline, Michigan 48176, USA</dd>
<dt class="col-sm-5">Tax-exemption status</dt><dd class="col-sm-7">501(c)(3) tax-exempt organization <span class="small text-muted-pfa">(as stated on PFA’s website)</span></dd></dl></div></div></div></div></section>
<section class="section"><div class="container">{section_head("Explore", "Learn More About PFA")}<div class="row g-4 mt-3">{info_card("bi-heart", "Why PFA", "What drives our work.", L("why-pfa"), "Read more")}{info_card("bi-bullseye", "Mission &amp; Vision", "Our purpose and our hope.", L("mission-vision"), "Read more", 100)}{info_card("bi-person-hearts", "Our Team", "The people behind PFA.", L("our-team"), "Meet the team", 200)}</div></div></section>'''
    body += cta_band()
    page("about-pfa", "About PFA | Passion For Asia NGO", "Learn about Passion For Asia (PFA), an NGO working through compassion, education and community development to support children and families.", body, "about", crumbs=c)

    # MISSION & VISION
    c = [("Home", "home"), ("About", None), ("Mission &amp; Vision", "mission-vision")]
    body = banner("Mission &amp; Vision", "Why we exist and the future we are working towards.", c, "banner-red") + f'''
<section class="section"><div class="container"><div class="row g-4 g-lg-5 align-items-stretch"><div class="col-lg-6" data-aos="fade-right"><div class="mv-card mission h-100"><i class="bi bi-bullseye mv-icon"></i><h2 class="h2">Our Mission</h2><p class="fs-5 mb-3">{MISSION}</p>{check_list(["Education and learning", "Care for vulnerable children", "Community development", "Connecting people who care"]).replace('class="check-list"', 'class="check-list" style="color:#fff"')}</div></div>
<div class="col-lg-6" data-aos="fade-left"><div class="mv-card vision h-100"><i class="bi bi-eye mv-icon"></i><h2 class="h2">Vision Statement</h2><p class="fs-5 text-muted-pfa mb-3">{VISION}</p></div></div></div>
<div class="row g-4 mt-4 align-items-center"><div class="col-lg-6" data-aos="fade-up">{media("about", "mission-vision-page", "Mission and Vision – Community Photo", 800, 560, "Wide image reflecting hope and community", "bi-sunrise")}</div>
<div class="col-lg-6" data-aos="fade-up"><h2 class="section-title">Our Values in Practice</h2><div class="row g-4">{feature("bi-heart", "Compassion", "We lead with care for every person.")}{feature("bi-shield-check", "Integrity", "We aim to be honest and accountable.")}{feature("bi-people", "Partnership", "We serve best alongside others.")}{feature("bi-lightbulb", "Hope", "We believe in a brighter future.")}</div></div></div>
{dev_note("PFA’s website publishes its mission but does not state a separate vision. Add the approved vision wording here when PFA provides it.")}</div></section>'''
    body += cta_band()
    page("mission-vision", "Mission & Vision | Passion For Asia", "Read the mission and vision of Passion For Asia: creating opportunities through education, care and community development for a hopeful future.", body, "about", crumbs=c)


# ------------------------------------------------------------------ GET INVOLVED
def involve_pages():
    tail = cta_band("Ready to Get Involved?", "Every prayer, hour and gift helps. Choose the way that fits you.")

    # PRAYER
    c = [("Home", "home"), ("Get Involved", None), ("Prayer", "prayer")]
    body = banner("Prayer", "Stand with children, families, staff and communities through prayer.", c, "banner-split") + f'''
<section class="section"><div class="container"><div class="row g-5 align-items-center"><div class="col-lg-6" data-aos="fade-right">{media("projects", "prayer", "Prayer – Community in Prayer", 800, 600, "Peaceful, respectful photo of people praying together", "bi-balloon-heart")}</div>
<div class="col-lg-6" data-aos="fade-left"><span class="eyebrow">Pray With Us</span><h2 class="section-title">Prayer Is a Gift Anyone Can Give</h2><p class="section-lead">Whatever your circumstances, you can be part of what PFA does. Join us in remembering children, families, our team and the communities we serve.</p>
{check_list(["Pray for children’s safety, health and education", "Pray for families and communities", "Pray for PFA staff, volunteers and leaders", "Pray for wisdom in every decision"])}</div></div></div></section>
<section class="section bg-light-pfa"><div class="container"><div class="row g-5"><div class="col-lg-5" data-aos="fade-up"><span class="eyebrow">Prayer Requests</span><h2 class="section-title">Share a Request</h2><p class="text-muted-pfa">Would you like PFA to pray for you or someone you care about? Send a request and tell us whether you are happy for it to be shared with our prayer team.</p></div>
<div class="col-lg-7" data-aos="fade-up"><div class="form-card">{form("prayer", [field("name", "Your name (optional)", "text", False, col="col-md-6", auto="name"), field("email", "Email (optional)", "email", False, col="col-md-6", auto="email"), field("request", "Prayer request", "textarea", True, rows=5, minlen=10), field("consent", "I am happy for my request to be shared with the PFA prayer team.", "checkbox", True)], "Send prayer request", "Thank you. Your prayer request has been received.")}</div></div></div></div></section>''' + tail
    page("prayer", "Prayer | Pray for Children & Communities | Passion For Asia", "Join Passion For Asia in prayer for children, families, staff and communities, or share a prayer request with our team.", body, "involved", crumbs=c)

    # VOLUNTEER
    c = [("Home", "home"), ("Get Involved", None), ("Volunteer", "volunteer")]
    body = banner("Volunteer With PFA", "Give your time, skills and energy to serve alongside us.", c) + f'''
<section class="section"><div class="container"><div class="row g-5"><div class="col-lg-6" data-aos="fade-right"><span class="eyebrow">Volunteer Opportunities</span><h2 class="section-title">Your Time Can Change a Child’s Day</h2>
<p class="section-lead">Volunteers bring energy, skills and friendship to PFA’s work. Tell us about yourself and where you would like to help, and our team will be in touch.</p>
<div class="row g-4 mt-1">{feature("bi-mortarboard", "Education support", "Help with learning activities and tutoring.")}{feature("bi-balloon", "Children’s activities", "Lead games, creative sessions and sports.")}{feature("bi-laptop", "Skills-based help", "Offer design, media, IT, finance or admin skills.")}{feature("bi-calendar-event", "Events", "Support conferences, meetings and outreach.")}</div>
<div class="mt-4">{media("projects", "volunteer-activities", "Volunteer Activities", 800, 600, "Volunteers working with children or in the community", "bi-people")}</div></div>
<div class="col-lg-6" data-aos="fade-left"><div class="form-card"><h3 class="h4 mb-3">Volunteer enquiry</h3>{form("volunteer", [field("name", "Full name", "text", True, col="col-md-6", auto="name"), field("email", "Email", "email", True, col="col-md-6", auto="email"), field("phone", "Phone (optional)", "tel", False, col="col-md-6", auto="tel"), field("country", "Country", "text", True, col="col-md-6", auto="country-name"), field("interest", "Where would you like to help?", "select", True, ["Education support", "Children’s activities", "Skills-based help", "Events and conferences", "Not sure yet"]), field("message", "Tell us a little about yourself", "textarea", True, rows=4, minlen=10), field("consent", "I agree to PFA contacting me about volunteering.", "checkbox", True)], "Submit volunteer enquiry", "Thank you, {name}! We have received your volunteer enquiry.")}</div></div></div></div></section>
<section class="section bg-light-pfa"><div class="container">{section_head("How It Works", "From Enquiry to Serving")}<div class="row justify-content-center mt-4"><div class="col-lg-8">{steps([("Tell us about you", "Complete the enquiry form with your interests and availability."), ("We get in touch", "A PFA team member will respond to discuss opportunities and answer questions."), ("Orientation", "Understand PFA’s values, child safeguarding expectations and what to expect."), ("Start serving", "Join the team and make a difference.")])}</div></div>{dev_note("Safeguarding, screening and onboarding steps should be confirmed by PFA before this page is published.")}</div></section>''' + tail
    page("volunteer", "Volunteer Opportunities | Volunteer With Passion For Asia", "Volunteer with Passion For Asia. Share your time and skills in education, children's activities, events and community development.", body, "involved", crumbs=c)

    # PARTNERSHIP
    c = [("Home", "home"), ("Get Involved", None), ("Partnership", "partnership")]
    body = banner("Partnership", "Churches, businesses and organisations working together for lasting impact.", c, "banner-red") + f'''
<section class="section"><div class="container">{section_head("Partner With Us", "Greater Impact Together", "We believe the needs of children and communities are best met through collaboration.")}
<div class="row g-4 mt-3">{info_card("bi-building", "Churches &amp; ministries", "Serve alongside PFA and connect your congregation with children and communities.", None, "", 0)}{info_card("bi-briefcase", "Businesses", "Explore corporate giving, volunteering and community partnership.", None, "", 100)}{info_card("bi-bank", "Organisations &amp; foundations", "Collaborate on projects that match shared goals.", None, "", 200)}</div></div></section>
<section class="section bg-light-pfa"><div class="container"><div class="row g-5"><div class="col-lg-5" data-aos="fade-right"><h2 class="section-title">What partnership can look like</h2>{check_list(["Sponsoring children or projects", "Joint events, conferences and meetings", "Skills, resources and volunteer teams", "Prayer and encouragement"])}<div class="mt-4">{media("projects", "partnership", "Partnership Meeting", 800, 600, "Photo of a partnership meeting or handshake", "bi-link-45deg")}</div></div>
<div class="col-lg-7" data-aos="fade-left"><div class="form-card"><h3 class="h4 mb-3">Start a partnership conversation</h3>{form("partnership", [field("name", "Contact name", "text", True, col="col-md-6", auto="name"), field("org", "Organisation", "text", True, col="col-md-6", auto="organization"), field("email", "Email", "email", True, col="col-md-6", auto="email"), field("phone", "Phone (optional)", "tel", False, col="col-md-6", auto="tel"), field("type", "Type of partner", "select", True, ["Church or ministry", "Business", "NGO or foundation", "School or university", "Other"]), field("message", "How would you like to partner?", "textarea", True, rows=5, minlen=10)], "Send partnership enquiry", "Thank you, {name}. We will be in touch soon.")}</div></div></div></div></section>''' + tail
    page("partnership", "Partnership | Partner With Passion For Asia NGO", "Partner with Passion For Asia: churches, businesses and organisations can join us to support children, education and community development.", body, "involved", crumbs=c)

    # VISIT INDIA
    c = [("Home", "home"), ("Get Involved", None), ("Visit India", "visit-india")]
    body = banner("Visit India", "See the work first-hand and meet the people it serves.", c, "banner-split") + f'''
<section class="section"><div class="container"><div class="row g-5 align-items-center"><div class="col-lg-6" data-aos="fade-right"><span class="eyebrow">Visit &amp; Experience</span><h2 class="section-title">Come and See</h2>
<p class="section-lead">A visit lets supporters, groups and partners see PFA’s initiatives first-hand and build real relationships with the people involved.</p><p class="text-muted-pfa">Visit arrangements, timing and any requirements will be confirmed with you directly by the PFA team, so that every trip is well prepared, respectful and safe for everyone, especially children.</p></div>
<div class="col-lg-6" data-aos="fade-left">{media("projects", "visit-india", "Visit India Experience", 800, 600, "Visitors meeting children or community members in India", "bi-airplane")}</div></div></div></section>
<section class="section bg-light-pfa"><div class="container">{section_head("Plan Your Visit", "How a Visit Works")}<div class="row g-5 mt-2"><div class="col-lg-6">{steps([("Send an enquiry", "Tell us who is coming, roughly when, and what you would like to see."), ("Plan together", "PFA will discuss possible programmes and practical arrangements."), ("Prepare", "Receive guidance on travel, conduct and child safeguarding."), ("Visit &amp; connect", "Meet the people behind the work and see its reality.")])}</div>
<div class="col-lg-6"><div class="form-card"><h3 class="h4 mb-3">Visit enquiry</h3>{form("visit", [field("name", "Full name", "text", True, col="col-md-6", auto="name"), field("email", "Email", "email", True, col="col-md-6", auto="email"), field("group", "Group size", "select", True, ["Just me", "2–5 people", "6–15 people", "16+ people"], col="col-md-6"), field("when", "Preferred time of year", "text", False, col="col-md-6"), field("message", "What would you like to see or do?", "textarea", True, rows=4, minlen=10)], "Send visit enquiry", "Thank you, {name}. We will contact you about your visit.")}</div></div></div>{dev_note("Visit logistics (dates, locations, costs, travel guidance) are intentionally not stated. Add them once PFA confirms them.")}</div></section>''' + tail
    page("visit-india", "Visit India | Experience PFA's Work First-Hand", "Plan a visit to India with Passion For Asia and see our work with children and communities first-hand.", body, "involved", crumbs=c)
