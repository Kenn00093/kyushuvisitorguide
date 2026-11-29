"""Site-wide settings for KyushuVisitorGuide.com."""

SITE_NAME = "Kyushu Visitor Guide"
SITE_URL = "https://kyushuvisitorguide.com"
SITE_TAGLINE = "A practical, up-to-date guide to travelling in Kyushu, Japan"
SITE_CODE = "kvg"          # affiliate sub-ID prefix
THEME_COLOR = "#1D3B36"
LANG = "en-CA"
BOOK_WORD = "book"
SOURCES_NOTE = "Prices and hours change. Check the official site before you travel."

# While False, every page is noindex. Flip to True at launch (and submit the sitemap).
SITE_LIVE = True

NAV = [
    ("/plan/", "Plan your trip"),
    ("/destinations/", "Destinations"),
    ("/onsen/", "Onsen"),
    ("/things-to-do/", "Things to do"),
    ("/where-to-stay/", "Where to stay"),
]

SECTIONS = {
    "plan": ("Plan your trip", "/plan/"),
    "destinations": ("Destinations", "/destinations/"),
    "onsen": ("Onsen", "/onsen/"),
    "things-to-do": ("Things to do", "/things-to-do/"),
    "where-to-stay": ("Where to stay", "/where-to-stay/"),
}
