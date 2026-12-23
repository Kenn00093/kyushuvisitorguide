"""Short <title> tags (about 60 characters) so Google does not cut them off. Page headings are unchanged."""
import html

from config import SITE_NAME

SHORT_TITLES = {
    '/': 'Kyushu Visitor Guide: Fukuoka, Onsen and Volcanoes',
    '/destinations/fukuoka/': 'Things to Do in Fukuoka: Yatai Stalls, Parks, Day Trips',
    '/destinations/kagoshima/': 'Kagoshima and Sakurajima: Ferry Fares and What to See',
    '/destinations/kumamoto/': 'Kumamoto and Mount Aso: Castle Tickets and the Caldera',
    '/destinations/nagasaki/': 'Nagasaki Travel Guide: Peace Park and Glover Garden',
    '/onsen/beppu/': 'Beppu Onsen Guide: The Hells, Prices and Where to Bathe',
    '/onsen/kurokawa/': 'Kurokawa Onsen: Bath-Hopping Pass, Buses and Overnight',
    '/onsen/yufuin/': 'Yufuin Onsen Guide: Lake Kinrin and the Yufuin no Mori',
    '/plan/best-time-to-visit/': 'Best Time to Visit Kyushu: Seasons, Rain and Typhoons',
    '/plan/getting-around/': 'JR Kyushu Rail Pass 2026: Prices and Which Pass to Buy',
    '/plan/getting-there/': 'How to Get to Kyushu: Flights to Fukuoka and Shinkansen',
    '/plan/getting-your-mail/': 'How to Get Your Mail in Kyushu: Post, Hotels, Mailboxes',
    '/plan/': 'Plan Your Kyushu Trip: When to Go and Rail Passes',
    '/plan/kyushu-itinerary/': 'Kyushu Itinerary: 7 Days by Train from Fukuoka',
    '/plan/travel-insurance/': 'Travel Insurance for Kyushu and Japan: What to Check',
    '/things-to-do/gunkanjima/': 'Gunkanjima (Battleship Island) Tours: Prices and Tips',
}


def short_title(path, title):
    """Title tag text: a short version where one is set, and the site name only when it fits (Google shows it anyway)."""
    title = SHORT_TITLES.get(path, title)
    full = title if SITE_NAME in title else f"{title} | {SITE_NAME}"
    return full if len(html.unescape(full)) <= 62 else title.replace(f" | {SITE_NAME}", "")
