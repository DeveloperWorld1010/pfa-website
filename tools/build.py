#!/usr/bin/env python3
"""Regenerates the whole PFA static website.   Usage: python3 tools/build.py"""
import os, sys, re, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
from lib import ROOT, SITE_URL, SITEMAP, IMAGES, esc
import pages_a, pages_b

pages_b.write_gift_assets()
pages_a.home(); pages_a.about_pages(); pages_a.involve_pages()
pages_b.team_pages(); pages_b.sponsor_pages(); pages_b.gift_pages(); pages_b.contact_page(); pages_b.donate_pages(); pages_b.updates_page(); pages_b.legal_pages(); pages_b.not_found()

# sitemap + robots
today = datetime.date.today().isoformat()
urls = [(SITE_URL + "/", "1.0")] + SITEMAP
xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><priority>{p}</priority></url>\n" for u, p in urls) + "</urlset>\n"
open(os.path.join(ROOT, "sitemap.xml"), "w").write(xml)
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /pages/donate/success.html\nDisallow: /pages/donate/failure.html\n\nSitemap: {SITE_URL}/sitemap.xml\n")

# image guide for the content team
rows = sorted(IMAGES.values(), key=lambda e: (e["folder"], e["slug"]))
md = ["# PFA image guide", "", f"Image slots use matching local assets first, then the image-source mappings in `tools/lib.py`. PFA-hosted photos are loaded directly from pfaasia.org; Commons images are loaded from their credited source pages. All {len(IMAGES)} image slots are listed below. Portraits for the staff, team and advisory pages still need verified PFA source files. The homepage hero uses separate 1170 × 2080 mobile crops in `assets/images/hero/mobile-image_one.jpg`, `mobile-image_two.jpg` and `mobile-image_three.jpg`; its original 2200 × 1465 desktop photos are kept intact. To replace a placeholder, save the photo using the **exact file name** below (jpg, webp or png), then run `python3 tools/build.py`.", "",
      "Export at the stated size (or 2× for sharp screens), compress to WebP/JPEG under ~250 KB, and keep faces away from the edges because images are cropped with `object-fit: cover`.", "",
      "| File to add | Title | Size (px) | Purpose | Used on |", "|---|---|---|---|---|"]
for e in rows:
    md.append(f"| `assets/images/{e['folder']}/{e['slug']}.jpg` | {e['title'].replace('|', '/')} | {e['w']} × {e['h']} | {e['purpose']} | {', '.join(sorted(e['pages']))} |")
open(os.path.join(ROOT, "IMAGE-GUIDE.md"), "w").write("\n".join(md) + "\n")
print(f"Built {len(urls)} indexable pages, {len(IMAGES)} image slots documented.")
