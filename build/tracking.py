"""Affiliate tracking for every page this site builds.

Called from build.py's write() for each .html file. It:
  1. tags every affiliate link with the site code and the page it sits on, so
     each network's report shows which site AND which page earned the sale;
  2. fails the build if a sponsored link points somewhere this file doesn't
     know how to track (so an untracked link can't go live by accident);
  3. warns when one Travelpayouts short link is used on more than one page
     (tpx.lu links carry a fixed sub-ID, so each page needs its own link).

Sub-ID format everywhere: <site code>-<page>, e.g. pvg-destinations-boquete.
The home page is <site code>-home. Travelpayouts sub-IDs add the brand:
pvg-destinations-boquete-qeeq. When a new page reuses a tpx.lu link, create
that page's own link in Travelpayouts (Tools > Links, the site's project, Sub ID
as above) and add it to build/tpx_page_links.json.
"""
import re
import sys
import urllib.parse as up
from collections import defaultdict

# Networks whose reports only show one referral code per site (no sub-ID field).
SITE_LEVEL_ONLY = {"contenedorpro.com", "travelingmailbox.com", "www.italki.com", "www.shipito.com"}
# CJ Affiliate click domains.
CJ_HOSTS = {"www.anrdoezrs.net", "www.jdoqocy.com", "www.tkqlhce.com", "www.dpbolvw.net", "www.kqzyfj.com"}
# Travelpayouts brands that only offer ready-made links (no per-page sub-ID possible).
TPX_SHARED_OK = {"gigsky.tpx.lu"}


# Travelpayouts full links (tp.media/r?campaign_id=...): the build sets sub_id per page and brand,
# e.g. kvg-onsen-beppu-kkday, so no per-page short link has to be made by hand.
TP_BRANDS = {"137": "klook", "633": "kkday", "89": "tiqets", "541": "airalo", "629": "saily", "224": "yesim",
             "627": "welcomepickups", "1": "kiwitaxi", "147": "gettransfer", "172": "qeeq", "10": "economybookings",
             "87": "localrent", "222": "getrentacar", "100": "aviasales", "111": "kiwi", "209": "radicalstorage"}

_TPX_PAGES = defaultdict(set)
_ERRORS = []

# Per-page Travelpayouts links: {"/page/path/": {"shared tpx.lu link": "this page's own link"}}.
# Content files keep one link per brand; the build swaps in each page's own link here.
import json as _json
import os as _os
_MAP_FILE = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "tpx_page_links.json")
TPX_PAGE_LINKS = _json.load(open(_MAP_FILE, encoding="utf-8")) if _os.path.exists(_MAP_FILE) else {}


def page_key(code, rel):
    p = rel.lstrip("/")
    p = re.sub(r"(^|/)index\.html$", "", p).strip("/")
    p = re.sub(r"\.html$", "", p)
    slug = re.sub(r"[^a-z0-9]+", "-", p.lower()).strip("-") or "home"
    return f"{code}-{slug}"[:80]


def _set(url, **params):
    u = up.urlsplit(url)
    q = up.parse_qsl(u.query, keep_blank_values=True)
    keys = {k.lower() for k in params}
    q = [(k, v) for k, v in q if k.lower() not in keys] + list(params.items())
    return up.urlunsplit(u._replace(query=up.urlencode(q, quote_via=up.quote, safe="")))


def tag_url(url, code, sub):
    """Return (new_url, status). status is 'page', 'site', 'tpx' or None (unknown)."""
    host = up.urlsplit(url).netloc.lower()
    if host.endswith("getyourguide.com") and "partner_id=" in url:
        return _set(url, cmp=sub), "page"
    if host.endswith("viator.com") and "pid=" in url:
        return _set(url, campaign=sub), "page"
    if host.endswith("discovercars.com") and "a_aid=" in url:
        return _set(url, data1=sub), "page"
    if host == "safetywing.com" and "referenceID=" in url:
        return _set(url, utm_campaign=code, utm_content=sub), "page"
    if host == "wise.prf.hn":
        new = re.sub(r"/pubref:[^/?#]*", "", url).rstrip("/") + f"/pubref:{sub}"
        return new, "page"
    if host.endswith(".sjv.io") or host.endswith(".pxf.io") or host.endswith(".7eer.net"):  # Impact
        return _set(url, subId1=sub), "page"
    if host == "www.internationalinsurance.com" and "a_bid=" in url:
        return _set(url, utm_campaign=sub), "page"
    if host == "tp.media" and "marker=" in url:
        cid = dict(up.parse_qsl(up.urlsplit(url).query)).get("campaign_id", "")
        brand = TP_BRANDS.get(cid, "tp" + cid)
        return _set(url, sub_id=f"{sub}-{brand}"[:100]), "page"
    if host == "genki.world" and "with=" in url:  # Genki: commission tracked by the with= code (site level); UTMs carry the page
        return _set(url, utm_source=code, utm_content=sub), "site"
    if host in CJ_HOSTS and "/click-" in url:  # CJ Affiliate (sid = page sub-ID)
        return _set(url, sid=sub), "page"
    if host.endswith("tpx.lu"):
        return url, "tpx"
    if host in SITE_LEVEL_ONLY:
        return url, "site"
    return url, None


_A = re.compile(r'<a\s[^>]*>', re.S)


def page_path(rel):
    p = re.sub(r"(^|/)index\.html$", "", rel.lstrip("/")).strip("/")
    return "/" + (p + "/" if p else "")


def tag_html(html, code, rel):
    sub = page_key(code, rel)
    for old, new in TPX_PAGE_LINKS.get(page_path(rel), {}).items():
        html = html.replace(f'href="{old}"', f'href="{new}"')

    def fix(m):
        tag = m.group(0)
        h = re.search(r'href="(https?://[^"]+)"', tag)
        if not h:
            return tag
        raw = h.group(1)
        url = raw.replace("&amp;", "&")
        new, status = tag_url(url, code, sub)
        sponsored = "sponsored" in tag
        if status is None:
            if sponsored:
                _ERRORS.append(f"{rel}: sponsored link with no known tracking: {url}")
            return tag
        if status == "tpx":
            host = up.urlsplit(url).netloc.lower()
            if host not in TPX_SHARED_OK:
                _TPX_PAGES[url].add(sub)
        if not sponsored:
            _ERRORS.append(f"{rel}: affiliate link missing rel=sponsored: {url}")
        return tag.replace(f'href="{raw}"', 'href="' + new.replace("&", "&amp;") + '"')

    return _A.sub(fix, html)


def finish():
    """Call once at the end of the build."""
    shared = {u: p for u, p in _TPX_PAGES.items() if len(p) > 1}
    if shared:
        print(f"TRACKING WARNING: {len(shared)} Travelpayouts link(s) are used on more than one page; "
              "sales from those pages can't be told apart. Create one link per page (sub-ID = page code):")
        for u, p in sorted(shared.items()):
            print("  ", u, "->", ", ".join(sorted(p)))
    if _ERRORS:
        print("TRACKING ERRORS:")
        for e in _ERRORS:
            print("  ", e)
        sys.exit("Build stopped: fix the affiliate links above.")
