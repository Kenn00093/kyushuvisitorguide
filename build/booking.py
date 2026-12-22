"""Booking.com links through CJ Affiliate (approved 10 Dec 2026, advertiser Booking.com LATAM 7864342).

Deep links: https://www.kqzyfj.com/click-<site PID>-<link AID>?url=<Booking.com page>.
tracking.py adds sid=<site code>-<page> to every CJ link at build time.
"""
import urllib.parse as _up

CJ_PID = "101955742"      # this site's CJ promotional property ID
CJ_AID = "17293137"     # Booking.com LATAM evergreen deep link
_AFF = 'rel="sponsored nofollow noopener" target="_blank"'


def booking_url(place=None):
    """Booking.com search results for a place (or the home page)."""
    dest = "https://www.booking.com/"
    if place:
        dest = "https://www.booking.com/searchresults.html?ss=" + _up.quote_plus(place)
    return f"https://www.kqzyfj.com/click-{CJ_PID}-{CJ_AID}?url=" + _up.quote(dest, safe="")


def booking_link(place, text):
    return f'<a href="{booking_url(place)}" {_AFF}>{text}</a>'


def _box(place, what):
    return (f'<p class="book">Compare {what} on {booking_link(place, "Booking.com")}, '
            'with recent guest reviews and the cancellation terms shown before you book.</p>')


# Booking.com boxes appended to page bodies at build time (build.py).
STAY = {path: _box(place, what) for path, place, what in [
    ("/where-to-stay/fukuoka/", "Fukuoka, Japan", "hotels in Hakata, Tenjin and Nakasu"),
    ("/destinations/fukuoka/", "Fukuoka, Japan", "hotels in Fukuoka"),
    ("/destinations/nagasaki/", "Nagasaki, Japan", "hotels in Nagasaki"),
    ("/destinations/kumamoto/", "Kumamoto, Japan", "hotels in Kumamoto"),
    ("/destinations/kagoshima/", "Kagoshima, Japan", "hotels in Kagoshima"),
    ("/onsen/beppu/", "Beppu, Oita", "onsen hotels and ryokan in Beppu"),
    ("/onsen/yufuin/", "Yufuin, Oita", "ryokan in Yufuin"),
    ("/onsen/kurokawa/", "Kurokawa Onsen, Kumamoto", "ryokan in Kurokawa Onsen"),
    ('/where-to-stay/', 'Kyushu, Japan', 'hotels across Kyushu'),
    ('/plan/kyushu-itinerary/', 'Kyushu, Japan', 'hotels for each stop on your route'),
    ('/plan/getting-there/', 'Fukuoka, Japan', 'hotels in Fukuoka for your first night'),
    ('/things-to-do/gunkanjima/', 'Nagasaki, Japan', 'hotels in Nagasaki'),
]}
