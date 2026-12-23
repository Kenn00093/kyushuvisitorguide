"""Builds the site into ../site as plain static HTML.

No JavaScript anywhere: every word is in the HTML that crawlers and AI answer engines
download. Run:  python3 build/build.py
"""

import hashlib
import tracking
import os
import html
import json
import re
import shutil
from datetime import date
from pathlib import Path

from titles import short_title
from config import LANG, NAV, SECTIONS, SITE_LIVE, SITE_NAME, SITE_TAGLINE, SITE_URL, SITE_CODE, THEME_COLOR, BOOK_WORD, SOURCES_NOTE
from content import PAGES

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
STATIC = ROOT / "build" / "static"
CSS_VERSION = hashlib.md5((STATIC / "style.css").read_bytes()).hexdigest()[:8]
PAGE_BY_PATH = {p["path"]: p for p in PAGES}
from booking import STAY  # Booking.com (CJ) boxes
for _path, _html in STAY.items():
    if _path in PAGE_BY_PATH:
        PAGE_BY_PATH[_path]["body"] += _html


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def human_date(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B %Y')}"


import hashlib, urllib.parse
LIC_URL = {"CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/", "CC BY 2.5": "https://creativecommons.org/licenses/by/2.5/",
    "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/", "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/", "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
    "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/", "CC0": "https://creativecommons.org/publicdomain/zero/1.0/"}


def commons_thumb(title, width=1280):
    name = title.replace(" ", "_")
    h = hashlib.md5(name.encode("utf-8")).hexdigest()
    q = urllib.parse.quote(name)
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{width}px-{q}"


IMAGES = {}
for _line in open(os.path.join(os.path.dirname(__file__), "images.tsv"), encoding="utf-8"):
    _p = _line.rstrip("\n").split("\t")
    if len(_p) == 7:
        IMAGES[_p[0]] = {"title": _p[1], "license": _p[2], "artist": _p[3], "w": int(_p[4]), "h": int(_p[5]), "alt": _p[6],
                         "src": commons_thumb(_p[1], int(_p[4])), "card": commons_thumb(_p[1], 500), "big": commons_thumb(_p[1], 1920), "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(_p[1].replace(" ", "_"))}


def figure_html(img):
    lic = img["license"]
    lic_html = f'<a href="{LIC_URL[lic]}" rel="license noopener" target="_blank">{lic}</a>' if lic in LIC_URL else lic
    return (f'<figure class="hero-img"><img src="{img["src"]}" width="{img["w"]}" height="{img["h"]}" alt="{html.escape(img["alt"])}" '
            f'fetchpriority="high" decoding="async">'
            f'<figcaption>Photo: <a href="{img["page"]}" rel="noopener" target="_blank">{html.escape(img["artist"])}</a>, {lic_html}, via Wikimedia Commons</figcaption></figure>')


def sec_of(path):
    return path.strip("/").split("/")[0]


def card_img(path):
    i = IMAGES.get(path)
    return (f'<img src="{i["card"]}" width="500" height="{round(500 * i["h"] / i["w"])}" alt="" loading="lazy" decoding="async">') if i else ""


HERO_POS = {'/': '50% 60%', '/plan/': '50% 30%', '/things-to-do/': '50% 60%', '/where-to-stay/': '50% 55%'}  # keeps the subject in frame on wide screens


def photo_hero(path, kicker, h1, lead="", extra="", cls=""):
    i = IMAGES[path]
    lic = f'<a href="{LIC_URL[i["license"]]}" rel="license noopener" target="_blank">{i["license"]}</a>' if i["license"] in LIC_URL else i["license"]
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f"""
<section class="hero hero-photo {cls}">
  <img src="{i["src"]}" srcset="{i["src"]} 1280w, {i["big"]} 1920w" sizes="100vw" width="{i["w"]}" height="{i["h"]}" alt="{html.escape(i["alt"])}" style="object-position:{HERO_POS.get(path, '50% 50%')}" fetchpriority="high" decoding="async">
  <div class="wrap hero-inner">
    <p class="kicker">{kicker}</p>
    <h1>{h1}</h1>
    {lead_html}{extra}
  </div>
  <p class="photo-credit">Photo: <a href="{i["page"]}" rel="noopener" target="_blank">{html.escape(i["artist"])}</a>, {lic}</p>
</section>"""


def credits_html():
    items = "".join(
        f'<li><a href="{i["page"]}" rel="noopener" target="_blank">{html.escape(i["title"].rsplit(".", 1)[0])}</a> by {html.escape(i["artist"])}, '
        + (f'<a href="{LIC_URL[i["license"]]}" rel="license noopener" target="_blank">{i["license"]}</a>' if i["license"] in LIC_URL else i["license"]) + "</li>"
        for i in {v["title"]: v for v in IMAGES.values()}.values())
    return f"<p>Every photo on this site is a freely licensed image from Wikimedia Commons. Photos are shown resized and may be cropped to fit. Thank you to the photographers.</p><ul class=\"credits\">{items}</ul>"


def ld(obj):
    return ('<script type="application/ld+json">'
            + json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            + "</script>")


ORG = {"@type": "Organization", "@id": SITE_URL + "/#organization", "name": SITE_NAME,
       "url": SITE_URL + "/", "logo": SITE_URL + "/assets/logo-512.png", "description": SITE_TAGLINE}
WEBSITE = {"@type": "WebSite", "@id": SITE_URL + "/#website", "name": SITE_NAME, "url": SITE_URL + "/",
           "inLanguage": LANG, "publisher": {"@id": SITE_URL + "/#organization"}}


def nav_html(current):
    out = []
    for path, label in NAV:
        cur = ' aria-current="page"' if current and current.startswith(path) else ""
        out.append(f'<li><a href="{path}"{cur}>{label}</a></li>')
    return "\n        ".join(out)


def layout(*, path, title, description, body, current="", schema=None, og_type="website", noindex=False, og_image=None):
    url = SITE_URL + path
    robots = ('<meta name="robots" content="noindex">' if (noindex or not SITE_LIVE) else
              '<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">')
    schema_html = ld({"@context": "https://schema.org", "@graph": [ORG, WEBSITE] + (schema or [])})
    return f"""<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{short_title(path, title)}</title>
<meta name="description" content="{description}">
{robots}
<link rel="canonical" href="{url}">
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{short_title(path, title)}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image or SITE_URL + '/assets/og-image.png'}">
<meta name="theme-color" content="{THEME_COLOR}">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Nunito:wght@700;800&display=swap">
<link rel="stylesheet" href="/style.css?v={CSS_VERSION}">
{schema_html}
</head>
<body data-sec="{sec_of(path)}">
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="{SITE_NAME} home">
      <picture><source srcset="/assets/logo-white.svg" media="(prefers-color-scheme: dark)"><img src="/assets/logo.svg" width="180" height="46" alt="{SITE_NAME}"></picture>
    </a>
    <nav aria-label="Main">
      <ul class="nav">
        {nav_html(current)}
      </ul>
    </nav>
  </div>
</header>
<div class="stripe" aria-hidden="true"></div>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-brand">{SITE_NAME}</p>
      <p>{SITE_TAGLINE}. Prices, hours and rules are checked against official sources, with the date shown on every page.</p>
    </div>
    <div>
      <p class="footer-head">Guides</p>
      <ul class="footer-links">
        {"".join(f'<li><a href="{p}">{l}</a></li>' for p, l in NAV)}
      </ul>
    </div>
    <div>
      <p class="footer-head">About</p>
      <ul class="footer-links">
        <li><a href="/about/">About us</a></li>
        <li><a href="/about/#disclosure">Disclosure</a></li>
        <li><a href="/privacy/">Privacy</a></li>
        <li><a href="/photo-credits/">Photo credits</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap disclosure">
    <p>Some links on this site are affiliate links. If you {BOOK_WORD} through them we may earn a commission, at no extra cost to you.</p>
    <p>&copy; {date.today().year} {SITE_NAME}. Published by <a href="https://nortongm.com/" rel="noopener">NGM Holdings Inc</a>.</p>
  </div>
</footer>
</body>
</html>
"""


def breadcrumb(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL + p}
        for i, (n, p) in enumerate(items)]}


def crumbs_for(p):
    seg = p["path"].strip("/").split("/")[0]
    trail = [("Home", "/")]
    if seg in SECTIONS:
        trail.append(SECTIONS[seg])
    trail.append((text(p["h1"]).split(":")[0], p["path"]))
    return trail


def article_page(p):
    path = p["path"]
    toc = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', p["body"])
    toc_html = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    facts = "".join(f"<li><b>{k}</b>{v}</li>" for k, v in p["facts"])
    faq_html = "".join(f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in p["faq"])
    sources = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{n}</a></li>' for n, u in p["sources"])
    related = "".join(
        f'<li><a class="card-link" data-sec="{sec_of(r)}" href="{r}">{card_img(r)}<span class="card-kicker">{PAGE_BY_PATH[r]["kicker"]}</span>'
        f'<span class="card-title">{PAGE_BY_PATH[r]["h1"]}</span></a></li>'
        for r in p["related"] if r in PAGE_BY_PATH)
    trail = crumbs_for(p)
    crumbs = "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in trail[:-1]) + \
        f'<li aria-current="page">{trail[-1][0]}</li>'
    affiliate_note = '<p class="small">Some links on this page are affiliate links.</p>' if 'rel="sponsored' in p["body"] else ""
    body = f"""
<article class="article">
  <div class="wrap article-head">
    <nav class="crumbs" aria-label="Breadcrumb"><ol>{crumbs}</ol></nav>
    <p class="kicker">{p['kicker']}</p>
    <h1>{p['h1']}</h1>
    <p class="lead">{p['lead']}</p>
    {figure_html(IMAGES[path]) if path in IMAGES else ''}
    <ul class="facts">{facts}</ul>
    <p class="meta">By the {SITE_NAME} team &middot; Facts checked <time datetime="{p['checked']}">{human_date(p['checked'])}</time></p>
    {affiliate_note}
  </div>
  <div class="wrap article-grid">
    <aside class="toc" aria-label="On this page">
      <p class="toc-head">On this page</p>
      <ol>{toc_html}<li><a href="#faq">Common questions</a></li></ol>
    </aside>
    <div class="prose">
      {p['body']}
      <section id="faq" class="faq" aria-labelledby="faq-title">
        <h2 id="faq-title">Common questions</h2>
        {faq_html}
      </section>
      <section class="sources" aria-labelledby="src-title">
        <h2 id="src-title">Sources</h2>
        <ul>{sources}</ul>
        <p>{SOURCES_NOTE}</p>
      </section>
    </div>
  </div>
  {f'<section class="wrap related" aria-labelledby="rel-title"><h2 id="rel-title">Keep planning</h2><ul class="cards">{related}</ul></section>' if related else '<div class="related"></div>'}
</article>
"""
    schema = [
        {"@type": "Article", "@id": SITE_URL + path + "#article", "headline": text(p["h1"]),
         "description": text(p["description"]), "inLanguage": LANG,
         "dateModified": p["checked"], "datePublished": p["checked"],
         "mainEntityOfPage": SITE_URL + path, "author": {"@id": SITE_URL + "/#organization"},
         "publisher": {"@id": SITE_URL + "/#organization"},
         **({"image": IMAGES[path]["src"]} if path in IMAGES else {})},
        breadcrumb(trail),
        {"@type": "FAQPage", "@id": SITE_URL + path + "#faq", "mainEntity": [
            {"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(a)}}
            for q, a in p["faq"]]},
    ]
    return layout(path=path, title=p["title"], description=p["description"], body=body,
                  current=trail[1][1] if len(trail) > 2 else "", schema=schema, og_type="article",
                  og_image=IMAGES[path]["src"] if path in IMAGES else None)


from site_text import HOME_IMG_DATA, HOME_TITLE, HOME_DESC, HOME_HTML
HOME_IMG = dict(HOME_IMG_DATA) if HOME_IMG_DATA else None
if HOME_IMG:
    HOME_IMG["src"] = commons_thumb(HOME_IMG["title"])
    HOME_IMG["page"] = "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(HOME_IMG["title"].replace(" ", "_"))


def home_groups():
    """Home page: one colour band per section, six picture cards, then links to the rest."""
    hubs = {}
    for seg, (label, hub) in SECTIONS.items():
        hubs.setdefault((label, hub), []).append(seg)
    out = []
    for (label, hub), segs in hubs.items():
        key = hub.strip("/")
        items = [p for p in PAGES if sec_of(p["path"]) in segs or p["path"].startswith(hub)]
        cards = "".join(
            f'<li><a class="card-link" data-sec="{key}" href="{p["path"]}">{card_img(p["path"])}<span class="card-kicker">{p["kicker"]}</span>'
            f'<span class="card-title">{p["h1"]}</span><span class="card-text">{p["description"]}</span></a></li>'
            for p in items[:6])
        rest = "".join(f'<li><a href="{p["path"]}">{p["h1"]}</a></li>' for p in items[6:])
        out.append(f'<section class="band" data-sec="{key}" aria-labelledby="g-{key}"><div class="wrap"><h2 id="g-{key}">{label}</h2>'
                   f'<ul class="cards">{cards}</ul>' + (f'<ul class="more-guides">{rest}</ul>' if rest else "")
                   + f'<p class="all"><a href="{hub}">See everything in {label} &rarr;</a></p></div></section>')
    return "".join(out)


def home_page():
    body = HOME_HTML.format(hero=photo_hero("/", 'Kyushu travel guide', 'Kyushu, planned properly', "Hot spring towns, active volcanoes, castle cities and Japan's best street food stalls. Every price, timetable and booking rule is checked against official sources and dated, so you can plan with confidence."), groups=home_groups())
    schema = [{"@type": "WebPage", "@id": SITE_URL + "/#webpage", "url": SITE_URL + "/", "name": SITE_NAME,
               "isPartOf": {"@id": SITE_URL + "/#website"}}]
    return layout(path="/", title=HOME_TITLE, description=HOME_DESC, body=body, schema=schema, og_image=HOME_IMG["src"] if HOME_IMG else None)


def simple_page(path, title, description, kicker, h1, inner):
    body = f"""
<article class="article">
  <div class="wrap article-head"><p class="kicker">{kicker}</p><h1>{h1}</h1></div>
  <div class="wrap prose" style="padding-bottom:56px">{inner}</div>
</article>"""
    return layout(path=path, title=title, description=description, body=body)


from site_text import HUBS, ABOUT, PRIVACY


def hub_page(path, h1, title, description, intro, segs):
    items = [p for p in PAGES if p["path"].strip("/").split("/")[0] in segs and p["path"] != path]
    cards = "".join(
        f'<li><a class="card-link" data-sec="{sec_of(p["path"])}" href="{p["path"]}">{card_img(p["path"])}<span class="card-kicker">{p["kicker"]}</span>'
        f'<span class="card-title">{p["h1"]}</span><span class="card-text">{p["description"]}</span></a></li>'
        for p in items)
    inner = intro + (f'<ul class="cards">{cards}</ul>' if cards else "")
    if path in STAY:
        inner += '<div style="margin-top:1.75rem">' + STAY[path] + '</div><p class="small">Some links on this page are affiliate links.</p>'
    body = f"""
<article class="article">
  {photo_hero(path, "Guides", h1, cls="hub-photo")}
  <div class="wrap hub-body">{inner}</div>
</article>"""
    schema = [breadcrumb([("Home", "/"), (h1, path)])]
    return layout(path=path, title=title, description=description, body=body, schema=schema, og_image=IMAGES[path]["src"])


def sitemap(paths):
    urls = "".join(f"<url><loc>{SITE_URL}{p}</loc></url>" for p in paths)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n'


def robots():
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
            "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot"]
    return ("User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots)
            + f"Sitemap: {SITE_URL}/sitemap.xml\n")


def llms_txt():
    lines = [f"# {SITE_NAME}", "", f"> {SITE_TAGLINE}. Each page shows the date its facts were checked.", "", "## Guides", ""]
    lines += [f"- [{text(p['h1'])}]({SITE_URL}{p['path']}): {text(p['lead'])}" for p in PAGES]
    return "\n".join(lines) + "\n"


HEADERS = """/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN

/style.css
  Cache-Control: public, max-age=86400

/assets/*
  Cache-Control: public, max-age=86400
"""


def write(rel, content):
    if str(rel).endswith(".html"):
        content = tracking.tag_html(content, SITE_CODE, str(rel))
    f = OUT / rel.lstrip("/")
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding="utf-8")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(STATIC, OUT)
    paths = ["/"]
    write("index.html", home_page())
    for p in PAGES:
        write(p["path"] + "index.html", article_page(p))
        paths.append(p["path"])
    for hp, h in HUBS.items():
        write(hp + "index.html", hub_page(hp, *h)); paths.append(hp)
    write("about/index.html", simple_page("/about/", f"About {SITE_NAME}: Who We Are and Our Disclosure",
          f"Who publishes {SITE_NAME}, how we keep facts current, and our affiliate disclosure.",
          "About", f"About {SITE_NAME}", ABOUT)); paths.append("/about/")
    write("privacy/index.html", simple_page("/privacy/", f"Privacy Policy | {SITE_NAME}",
          f"How {SITE_NAME} handles your information: no cookies, and cookie-free visitor statistics.", "Privacy", "Privacy policy", PRIVACY)); paths.append("/privacy/")
    write("photo-credits/index.html", simple_page("/photo-credits/", f"Photo Credits | {SITE_NAME}",
          f"Photographers and licences for the photos used on {SITE_NAME}.", "Photos", "Photo credits", credits_html())); paths.append("/photo-credits/")
    write("404.html", layout(path="/404.html", title=f"Page not found | {SITE_NAME}", description="Page not found.",
          body='<section class="wrap article-head notfound"><h1>We couldn\'t find that page</h1><p class="lead">It may have moved, or it\'s still being written. <a href="/">Go to the home page</a>.</p></section>',
          noindex=True))
    write("sitemap.xml", sitemap(paths))
    write("robots.txt", robots())
    write("llms.txt", llms_txt())
    write("_headers", HEADERS)
    print(f"Built {len(paths)} pages into {OUT} (live={SITE_LIVE})")
    tracking.finish()


if __name__ == "__main__":
    main()
