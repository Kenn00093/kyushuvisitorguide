"""Page content for KyushuVisitorGuide.com.

Each page: path, title, h1, kicker, description, lead, facts, body (HTML), faq [(q, a)],
sources [(name, url)], related [paths], checked (ISO date facts were last checked).

House rules: British/Canadian spelling. Every price, date and rule comes from a source listed
on the page, checked on the date shown. Affiliate links use {AFF}; tracking.py adds the
per-page sub-ID (kvg-<page>) at build time. No hotel affiliate links until a hotel programme
approves the site. Travelpayouts links are full tp.media links made with tp(); tracking.py
sets each one's sub_id to kvg-<page>-<brand> at build time.
"""
from urllib.parse import quote

AFF = 'rel="sponsored nofollow noopener" target="_blank"'
CHECKED = "2026-11-29"

from insurance import insurance_table


def gyg(q, label):
    return (f'<a href="https://www.getyourguide.com/s/?q={quote(q)}&partner_id=FSCTQJQ&utm_medium=online_publisher'
            f'&cmp=kyushuvisitorguide" {AFF}>{label}</a>')


def viator(q, label):
    return (f'<a href="https://www.viator.com/searchResults/all?text={quote(q)}&pid=P00334768&mcid=42383&medium=link'
            f'&campaign=kyushuvisitorguide" {AFF}>{label}</a>')


# Travelpayouts (project Kyushuvisitorguide, trs 613349). Brand: (campaign_id, p).
TP_TRS = 613349
TP = {"klook": (137, 4110), "kkday": (633, 9074), "airalo": (541, 8310), "saily": (629, 8979), "yesim": (224, 5998),
      "welcomepickups": (627, 8919), "kiwitaxi": (1, 647), "qeeq": (172, 4845), "economybookings": (10, 2018),
      "aviasales": (100, 4114), "radicalstorage": (209, 5867)}


def tp(brand, url, label):
    c, p = TP[brand]
    return (f'<a href="https://tp.media/r?campaign_id={c}&marker=796656&p={p}&trs={TP_TRS}'
            f'&u={quote(url, safe="")}" {AFF}>{label}</a>')


def klook(q, label):
    return tp("klook", f"https://www.klook.com/en-US/search/result/?query={quote(q)}", label)


def tours(q, what):
    return f'<p class="book">{gyg(q, what + " on GetYourGuide")} &middot; {viator(q, "on Viator")} &middot; {klook(q, "on Klook")}</p>'


ESIM = (f'<p class="book">{tp("airalo", "https://www.airalo.com/japan-esim", "Japan eSIMs on Airalo")} &middot; '
        f'{tp("saily", "https://saily.com/esim-japan/", "on Saily")} &middot; {tp("yesim", "https://yesim.app/", "on Yesim")}</p>')


CARS = (f'<a href="https://www.discovercars.com/japan?a_aid=panamaexpatlife" {AFF}>Compare car rental in Japan on Discover Cars</a>'
        f' &middot; {tp("qeeq", "https://www.qeeq.com/", "on QEEQ")}'
        f' &middot; {tp("economybookings", "https://www.economybookings.com/", "on EconomyBookings")}')
INSURANCE = (f'<a href="https://safetywing.com/nomad-insurance?referenceID=26645558&utm_source=26645558&utm_medium=Ambassador" {AFF}>'
             'SafetyWing</a>')

SRC_PASS = ("JR Kyushu: JR Kyushu Rail Pass price revision (from 1 April 2025)", "https://www.jrkyushu.co.jp/english/pdf/price_revision2025.pdf")
SRC_PASS_GUIDE = ("JR Kyushu: Rail Pass guidebook", "https://www.jrkyushu.co.jp/english/pdf/railpass_guidebook.pdf")
SRC_PASS_HOME = ("JR Kyushu: JR KYUSHU RAIL PASS", "https://www.jrkyushu.co.jp/english/kyushurailpass/")
SRC_YUFUIN_TRAIN = ("JR Kyushu: Yufuin no Mori", "https://www.jrkyushu.co.jp/english/train/yufuin_no_mori.html")
SRC_AIRPORT = ("japan-guide.com: Fukuoka Airport", "https://www.japan-guide.com/e/e2436.html")
SRC_SUBWAY = ("Fukuoka City Subway: fare table", "https://subway.city.fukuoka.lg.jp/cha/fare/deta/fare_table.pdf")
SRC_TOKYO_HAKATA = ("Ekitan: Tokyo to Hakata by Shinkansen", "https://ekitan.com/en/article/tokyo-to-hakata-shinkansen")
SRC_KYOTO_HAKATA = ("Ekitan: Kyoto to Hakata by Shinkansen", "https://ekitan.com/en/article/kyoto-to-hakata-shinkansen")
SRC_KAGOSHIMA_TRAIN = ("Ekitan: Hakata to Kagoshima-Chuo by Shinkansen", "https://ekitan.com/en/article/hakata-to-kagoshima-shinkansen")
SRC_KUMAMOTO_TRAIN = ("Ekitan: Hakata to Kumamoto by Shinkansen", "https://ekitan.com/en/article/hakata-to-kumamoto-shinkansen")
SRC_RELAY = ("Ekitan: Relay Kamome (Hakata to Takeo-Onsen)", "https://ekitan.com/en/article/relay-kamome")
SRC_CASTLE = ("Kumamoto Castle: visitor information", "https://castle.kumamoto-guide.jp/en/info/")
SRC_SAKURAJIMA = ("Kagoshima City: Sakurajima Ferry fares", "https://www.city.kagoshima.lg.jp/sakurajima-ferry/unchin/unchin.html")
SRC_SAKURAJIMA_HOURS = ("Kagoshima City: Sakurajima Ferry, first-time riders", "https://www.city.kagoshima.lg.jp/sakurajima-ferry/howtouse/hajimete.html")
SRC_SAKURAJIMA_EN = ("Kagoshima Yokanavi: Kagoshima Chuo Station to Sakurajima", "https://www.kagoshima-yokanavi.jp/en/feature/to-sakurajima_en")
SRC_HELLS = ("KKday: Beppu Hells common admission ticket", "https://www.kkday.com/en/product/122902")
SRC_HELLS_GUIDE = ("Japan Travel: guide to the Hells of Beppu", "https://en.japantravel.com/oita/your-guide-to-the-hells-of-beppu/72444")
SRC_KUROKAWA = ("Hidden Japan Gems: Kurokawa Onsen bath pass and buses (checked 28 Oct 2026)", "https://hiddenjapan-gems.com/kurokawa-onsen/")
SRC_KUROKAWA_40 = ("SoraNews24: Kurokawa's bath pass turns 40", "https://soranews24.com/2026/07/09/kurokawa-onsen-celebrates-40-years-of-its-beloved-bathing-pass-with-redesign-summer-festivities/")
SRC_GUNKAN = ("Discover Nagasaki: Gunkanjima landing tours", "https://www.discover-nagasaki.com/en/featured-topics/gunkanjima-landing-tour")
SRC_GUNKAN_FEE = ("Japan Cheapo: Gunkanjima landing fee rise, April 2026", "https://japancheapo.com/tag/haikyo/")
SRC_ABOMB = ("Japan Travel: Nagasaki Atomic Bomb Museum", "https://en.japantravel.com/places/japan/nagasaki-atomic-bomb-museum/296")
SRC_ASO = ("Ministry of the Environment: Aso volcanic alert levels", "https://www.env.go.jp/en/park/aso/data/mtasovc/preparing-for-disasters.html")
SRC_ASO_STATUS = ("AD HOC NEWS: Mount Aso Level 2 continued, 23 October 2026", "https://www.ad-hoc-news.de/unterhaltung/reisen/mount-aso-keeps-crater-restriction-on-23-october/70405716")
SRC_YATAI = ("Yokanavi (Fukuoka City official guide): yatai", "https://yokanavi.com/assets/uploads/2024/12/f6b6de945f3cea356ac615572d96c82e.pdf")
SRC_YATAI_COUNT = ("Fukuoka City: recruiting yatai operators, April 2026", "https://aeo.washinmura.jp/ai/%E7%A6%8F%E5%B2%A1%E5%B8%82%E5%BD%B9%E6%89%80/en/news/2026-04-27-want-to-operate-a-yatai-in-fukuoka-recru")
SRC_SEASONS = ("Visit Kyushu (official): seasons", "https://www.visit-kyushu.com/en/seasons/")

PAGES = [
# ------------------------------------------------------------------ PLAN
{
"path": "/plan/best-time-to-visit/",
"title": "Best Time to Visit Kyushu: Season by Season, Rainy Season and Typhoons",
"h1": "The best time to visit Kyushu",
"kicker": "Plan your trip",
"description": "When to go to Kyushu: spring (late March to May) and autumn (October to November) for the best weather, winter for onsen, and how to plan around June's rain and late-summer typhoons.",
"lead": "The most comfortable months in Kyushu are late March to May and October to November. Winter is mild and the best time for onsen towns such as Beppu and Kurokawa. The rainy season arrives in early June and lasts into July, and typhoons are most likely from August to September.",
"checked": CHECKED,
"facts": [
    ("Best weather", "Late March to May; October to November"),
    ("Rainy season", "Early June to mid July"),
    ("Typhoon risk", "Highest August to September"),
    ("Busiest weeks", "Golden Week, Obon (mid August), New Year"),
],
"body": """
<h2 id="spring">Spring (March to May)</h2>
<p>Cherry blossom reaches Fukuoka, Kumamoto and Kagoshima from late March, a little ahead of Tokyo. Castle grounds and riverbanks fill with picnics, and the weather is warm without the humidity of summer. In late April and early May the wisteria at Kawachi Fujien in Kitakyushu is in flower. Avoid Golden Week (late April to early May) if you can: Japanese families travel, and trains and rooms book out.</p>
<h2 id="summer">Summer (June to August)</h2>
<p>The rainy season (tsuyu) usually reaches northern Kyushu in early June and lasts into July. It brings showers rather than constant rain, and hydrangeas in bloom, but hiking and volcano views are hit and miss. July and August are hot and humid, and August has festivals and fireworks. Southern Kyushu's beaches and islands are at their best, but this is also the start of typhoon season.</p>
<h2 id="autumn">Autumn (September to November)</h2>
<p>September still carries typhoon risk; a strong storm can stop Shinkansen services for a day. From October the weather settles, and autumn colour arrives in the mountains around Yufuin, Aso and the Kuju highlands from late October into November. This is one of the best times for a rail trip around the island.</p>
<h2 id="winter">Winter (December to February)</h2>
<p>Kyushu's winters are mild compared with the rest of Japan, and this is the classic season for hot springs. Beppu's steam stands out in the cold air, Kurokawa lights its bamboo lanterns, and the big sights are quieter. Mountain roads around Aso and Kurokawa can ice up, so take care if you are driving.</p>
<p>Planning the route? See <a href="/plan/kyushu-itinerary/">our 7-day Kyushu itinerary</a> and <a href="/plan/getting-around/">the JR Kyushu Rail Pass</a>.</p>
""",
"faq": [
    ("What is the best month to visit Kyushu?", "April and November are hard to beat: mild, mostly dry weather, with cherry blossom in spring and autumn colour in the mountains."),
    ("When is the rainy season in Kyushu?", "It usually starts in early June in northern Kyushu and ends around mid July."),
    ("When are typhoons a risk?", "Mostly from August to September, though they can arrive outside those months. Shinkansen and ferries can be suspended for a day or so."),
],
"sources": [SRC_SEASONS, ("Rexby: best time to visit northern Kyushu", "https://www.rexby.com/Tarobreeze/t/best-time-to-visit-northern-kyushu"), ("You in Japan: Kyushu overview", "https://youinjapan.net/kyushu/index.php")],
"related": ["/plan/kyushu-itinerary/", "/plan/getting-around/", "/onsen/beppu/"],
},
{
"path": "/plan/getting-there/",
"title": "How to Get to Kyushu: Flights to Fukuoka and the Shinkansen from Tokyo",
"h1": "How to get to Kyushu",
"kicker": "Plan your trip",
"description": "Getting to Kyushu: fly into Fukuoka Airport, five minutes by subway from Hakata Station, or take the Nozomi Shinkansen from Tokyo (about 4 h 45 min to 5 h) or Kyoto (about 2 h 45 min).",
"lead": "Most visitors arrive through Fukuoka Airport, one of the most central airports in the world: the subway reaches Hakata Station in five minutes. From Tokyo, the Nozomi Shinkansen runs to Hakata in about 4 hours 45 minutes to 5 hours; from Kyoto it takes about 2 hours 45 minutes.",
"checked": CHECKED,
"facts": [
    ("Main airport", "Fukuoka (FUK)"),
    ("Airport to Hakata", "Subway, 5 min, ¥260 (domestic terminal)"),
    ("Tokyo to Hakata", "Nozomi, about 4 h 45 min to 5 h"),
    ("Kyoto to Hakata", "Nozomi, about 2 h 45 min"),
],
"body": """
<h2 id="fly">Flying in</h2>
<p>Fukuoka Airport has international flights from across East and Southeast Asia and frequent domestic flights from Tokyo, Osaka and Sapporo. Travellers from North America, Europe and Australia usually connect through Tokyo, Seoul or another Asian hub. Kumamoto, Kagoshima, Nagasaki, Oita and Miyazaki also have airports, which work well if you plan to fly into one end of the island and out of the other.</p>
<p class="book">""" + tp("aviasales", "https://www.aviasales.com/", "Search flights to Fukuoka on Aviasales") + """</p>
<h2 id="airport">From Fukuoka Airport into the city</h2>
<p>The domestic terminal sits directly above Fukuoka Airport Station on the subway's Airport Line. Hakata Station is two stops and about five minutes away, and Tenjin about 11 minutes; both cost ¥260. The international terminal is across the runway and has no subway station: take the free shuttle bus to the domestic terminal, or the Nishitetsu bus straight to Hakata Station (about 15 minutes).</p>
<p>Arriving late, with children or with a lot of luggage? A pre-booked car meets you in the arrivals hall and drives you to your hotel.</p>
<p class="book">""" + tp("welcomepickups", "https://www.welcomepickups.com/fukuoka/airport-taxi/", "Fukuoka Airport transfers on Welcome Pickups") + " &middot; " + tp("kiwitaxi", "https://kiwitaxi.com/", "on Kiwitaxi") + """</p>
<h2 id="data">Mobile data</h2>
<p>Free Wi-Fi is common in stations and hotels, but maps, train apps and translation work better with data of your own. A data-only eSIM can be installed before you fly and switched on when you land, as long as your phone supports eSIM and is unlocked.</p>
""" + ESIM + """
<h2 id="train">By Shinkansen from Tokyo, Osaka or Kyoto</h2>
<p>Only the Nozomi runs directly from Tokyo to Hakata, stopping at Shinagawa, Shin-Yokohama, Nagoya, Kyoto, Shin-Osaka and Hiroshima. The trip takes about 4 hours 45 minutes to 5 hours; a reserved seat costs ¥23,810 one way. From Kyoto it takes about 2 hours 45 minutes. The <a href="/plan/getting-around/">JR Kyushu Rail Pass</a> does not cover the journey to Kyushu, only travel within it.</p>
<h2 id="insurance">Travel insurance</h2>
<p>Japan's hospitals are excellent but expensive for visitors without cover; our <a href="/plan/travel-insurance/">Kyushu travel insurance guide</a> compares the options. {INSURANCE} sells travel medical insurance you can buy before you go or once you are already travelling. <a href="https://genki.world/products/traveler?with=panamaexpatlife" rel="sponsored nofollow noopener" target="_blank">Genki Traveler</a> is another option, sold as a monthly subscription for people up to 69.</p>
<p>If you fly several times a year, an annual <a href="https://airhelp.tpx.lu/RZRNYqWm" rel="sponsored nofollow noopener" target="_blank">AirHelp+ or TravelPass membership</a> can sit alongside it. It pays set amounts for covered flight disruptions and lowers or removes AirHelp's fee on airline compensation claims, and some plans add Fast Track and airport lounge access. Most plans don't include medical cover, so it isn't a replacement for travel insurance.</p>
<h2 id="sister">Combining Kyushu with Okinawa or Hokkaido</h2>
<p>Fukuoka has direct flights to Naha and to Sapporo, so it is easy to add beaches or snow. See our sister sites, <a href="https://okinawaislandguide.com/plan/getting-there/" rel="noopener" target="_blank">Okinawa Island Guide</a> and <a href="https://hokkaidovisitorguide.com/plan/getting-there/" rel="noopener" target="_blank">Hokkaido Visitor Guide</a>.</p>
""",
"faq": [
    ("How do I get from Fukuoka Airport to Hakata Station?", "From the domestic terminal, take the subway Airport Line: about five minutes, ¥260. From the international terminal, take the free shuttle to the domestic terminal or a Nishitetsu bus to Hakata."),
    ("Is it faster to fly or take the train from Tokyo to Fukuoka?", "The flight itself is shorter, but Fukuoka Airport's city-centre location makes the two close once you add airport time. The Nozomi takes about 4 h 45 min to 5 h station to station."),
],
"sources": [SRC_AIRPORT, SRC_SUBWAY, SRC_TOKYO_HAKATA, SRC_KYOTO_HAKATA],
"related": ["/plan/getting-around/", "/destinations/fukuoka/", "/plan/kyushu-itinerary/"],
},
{
"path": "/plan/getting-around/",
"title": "JR Kyushu Rail Pass 2026: Prices, Which Pass to Buy, and Getting Around Kyushu",
"h1": "Getting around Kyushu and the JR Kyushu Rail Pass",
"kicker": "Plan your trip",
"description": "JR Kyushu Rail Pass prices: All Kyushu ¥22,000 (3 days), ¥24,000 (5) or ¥26,000 (7); Northern Kyushu ¥15,000 or ¥17,000; Southern Kyushu ¥12,000. Plus sightseeing trains and when to rent a car.",
"lead": "The JR Kyushu Rail Pass gives foreign visitors unlimited travel on JR Kyushu trains, including the Kyushu Shinkansen and the sightseeing trains. The All Kyushu pass costs ¥22,000 for 3 days, ¥24,000 for 5 days and ¥26,000 for 7 days at stations and travel agencies, and JR Kyushu's own online booking site sells it for ¥1,000 less.",
"checked": CHECKED,
"facts": [
    ("All Kyushu", "3 days ¥22,000 · 5 days ¥24,000 · 7 days ¥26,000"),
    ("Northern Kyushu", "3 days ¥15,000 · 5 days ¥17,000"),
    ("Southern Kyushu", "3 days ¥12,000"),
    ("Children 6 to 11", "Half price"),
],
"body": """
<h2 id="pass">Which JR Kyushu Rail Pass?</h2>
<p>There are three versions. Prices below are the regular prices JR Kyushu set from 1 April 2025; the dedicated <em>JR KYUSHU RAIL PASS Online Booking</em> site has been selling them for ¥1,000 less.</p>
<ul>
<li><b>All Kyushu</b> (¥22,000 / ¥24,000 / ¥26,000 for 3, 5 or 7 days): the whole island, including the Shinkansen from Hakata to Kagoshima-Chuo and the Nishi-Kyushu Shinkansen to Nagasaki. Unlimited free seat reservations.</li>
<li><b>Northern Kyushu</b> (¥15,000 / ¥17,000 for 3 or 5 days): Fukuoka, Nagasaki, Kumamoto, Beppu and Yufuin. Up to six seat reservations.</li>
<li><b>Southern Kyushu</b> (¥12,000 for 3 days): Kumamoto, Kagoshima, Miyazaki and the south. Up to six seat reservations.</li>
</ul>
<p class="book">""" + klook("JR Kyushu Rail Pass", "Compare JR Kyushu Rail Pass offers on Klook") + """</p>
<p>The days are consecutive, and the pass is only for visitors on a temporary visitor stay. It is good value if you are covering distance: a return trip from Hakata to Kagoshima-Chuo alone comes close to the 3-day All Kyushu price.</p>
<h2 id="shinkansen">The Kyushu Shinkansen</h2>
<p>The Mizuho, the fastest train, links Hakata and Kumamoto in about 33 minutes and Kagoshima-Chuo in about 1 hour 16 to 20 minutes. To reach Nagasaki, take the Relay Kamome limited express to Takeo-Onsen and cross the platform to the Kamome Shinkansen; the whole trip takes about 1 hour 30 minutes.</p>
<h2 id="sightseeing">Sightseeing trains</h2>
<p>JR Kyushu is known for its "D&amp;S" (design and story) trains. The best known is the Yufuin no Mori, an all-reserved train from Hakata to Yufuin and Beppu; seats go on sale at 10:00 one month before travel and sell out on weekends. The regular Limited Express Yufu covers the same line if it is full. See <a href="/onsen/yufuin/">Yufuin</a>.</p>
<h2 id="car">When to rent a car</h2>
<p>Trains cover the cities well, but the Aso caldera, Kurokawa Onsen and the Kuju highlands are much easier by car. Many travellers ride the train between cities and rent a car for a day or two in Kumamoto or Oita. You need an International Driving Permit (or an official translation for some licences).</p>
<p class="book">{CARS}</p>
""",
"faq": [
    ("How much is the JR Kyushu Rail Pass?", "All Kyushu: ¥22,000 (3 days), ¥24,000 (5) or ¥26,000 (7). Northern Kyushu: ¥15,000 or ¥17,000. Southern Kyushu: ¥12,000. JR Kyushu's online booking site has been ¥1,000 cheaper."),
    ("Does the JR Kyushu Rail Pass cover the Shinkansen?", "Yes, within Kyushu: the Kyushu Shinkansen and the Nishi-Kyushu Shinkansen to Nagasaki. It does not cover the Sanyo Shinkansen from Honshu."),
    ("Is the Yufuin no Mori included?", "Yes, with the Northern or All Kyushu pass, but you need a seat reservation because every seat is reserved."),
],
"sources": [SRC_PASS, SRC_PASS_GUIDE, SRC_PASS_HOME, SRC_KUMAMOTO_TRAIN, SRC_KAGOSHIMA_TRAIN, SRC_RELAY, SRC_YUFUIN_TRAIN],
"related": ["/plan/kyushu-itinerary/", "/onsen/yufuin/", "/destinations/nagasaki/"],
},
{
"path": "/plan/kyushu-itinerary/",
"title": "Kyushu Itinerary: 7 Days by Train from Fukuoka (with a 5-Day Option)",
"h1": "A 7-day Kyushu itinerary by train",
"kicker": "Plan your trip",
"description": "A 7-day Kyushu itinerary using the JR Kyushu Rail Pass: Fukuoka, Nagasaki, Kumamoto, Kagoshima and Sakurajima, Beppu and Yufuin, with a shorter 5-day northern loop.",
"lead": "This loop starts and ends in Fukuoka and fits a 7-day All Kyushu Rail Pass (¥26,000). It takes in Nagasaki, Kumamoto Castle, Kagoshima and the Sakurajima volcano, then the onsen towns of Beppu and Yufuin. With five days, skip Kagoshima and use the cheaper Northern Kyushu pass.",
"checked": CHECKED,
"facts": [
    ("Start and end", "Fukuoka (Hakata)"),
    ("Best pass", "All Kyushu, 7 days (¥26,000)"),
    ("Shorter version", "5 days, Northern Kyushu pass (¥17,000)"),
    ("Book ahead", "Yufuin no Mori seats; Gunkanjima tours"),
],
"body": """
<h2 id="day1">Day 1: Fukuoka</h2>
<p>Arrive at Fukuoka Airport, five minutes from Hakata Station. Spend the afternoon around Tenjin and Ohori Park, then eat at the <a href="/destinations/fukuoka/">yatai food stalls</a> in Nakasu. Set up mobile data before you land (see <a href="/plan/getting-there/#data">getting there</a>).</p>
<h2 id="day2">Days 2 and 3: Nagasaki</h2>
<p>Take the Relay Kamome and the Kamome Shinkansen to Nagasaki (about 1 hour 30 minutes). Visit the Peace Park and the Atomic Bomb Museum, Glover Garden and the Chinatown. On day 3, join a <a href="/things-to-do/gunkanjima/">Gunkanjima (Battleship Island) tour</a> in the morning, and take the night view from Mount Inasa. See <a href="/destinations/nagasaki/">Nagasaki</a>.</p>
<h2 id="day4">Day 4: Kumamoto</h2>
<p>Return towards Hakata and ride the Shinkansen south to Kumamoto. See the rebuilt keep of <a href="/destinations/kumamoto/">Kumamoto Castle</a> and Suizenji garden. If the volcanic alert allows, a day trip into the Aso caldera is the highlight of central Kyushu.</p>
<h2 id="day5">Day 5: Kagoshima and Sakurajima</h2>
<p>The Mizuho reaches Kagoshima-Chuo in under an hour from Kumamoto. Cross to the active Sakurajima volcano on the 15-minute ferry (¥250) and watch the evening view from Shiroyama. See <a href="/destinations/kagoshima/">Kagoshima</a>.</p>
<h2 id="day6">Day 6: Beppu</h2>
<p>Travel north to Beppu by Shinkansen and limited express (it is a long travel day, so start early). Tour the <a href="/onsen/beppu/">Hells of Beppu</a> and soak in a public bathhouse or a sand bath.</p>
<h2 id="day7">Day 7: Yufuin and back to Fukuoka</h2>
<p>Take a morning train or bus to <a href="/onsen/yufuin/">Yufuin</a> for Lake Kinrin and the Yunotsubo street, then ride the Yufuin no Mori back to Hakata in the afternoon (book seats a month ahead).</p>
<h2 id="five">The 5-day northern loop</h2>
<p>Fukuoka (1 day), Nagasaki (2 days), Kumamoto (1 day, skip Kagoshima), then Beppu and Yufuin, returning to Hakata. A 5-day Northern Kyushu pass (¥17,000) covers all of it.</p>
""" + tours("Kyushu", "Browse Kyushu tours and day trips"),
"faq": [
    ("How many days do you need in Kyushu?", "Five days covers the north (Fukuoka, Nagasaki, Kumamoto, Beppu, Yufuin). Seven to ten lets you add Kagoshima, Aso or Kurokawa without rushing."),
    ("Is the JR Kyushu Rail Pass worth it for this route?", "Yes. The 7-day route includes two long Shinkansen legs (to Nagasaki and to Kagoshima) that would cost more than the pass on their own."),
],
"sources": [SRC_PASS, SRC_RELAY, SRC_KAGOSHIMA_TRAIN, SRC_SAKURAJIMA, SRC_YUFUIN_TRAIN],
"related": ["/plan/getting-around/", "/destinations/nagasaki/", "/onsen/beppu/", "/destinations/kagoshima/"],
},
# ------------------------------------------------------------------ DESTINATIONS
{
"path": "/destinations/fukuoka/",
"title": "Things to Do in Fukuoka: Yatai Food Stalls, Tenjin, Ohori Park and Day Trips",
"h1": "Fukuoka: things to do",
"kicker": "Destinations",
"description": "The best things to do in Fukuoka, Kyushu's biggest city: about 100 yatai food stalls in Nakasu, Tenjin and Nagahama, Hakata ramen, Ohori Park, Kushida Shrine and easy day trips.",
"lead": "Fukuoka is Kyushu's largest city and the usual start of a trip: the airport is five minutes from Hakata Station. It is best known for food, above all its street-side yatai stalls, of which the city counts about 100, mostly in Nakasu, Tenjin and Nagahama.",
"checked": CHECKED,
"facts": [
    ("Yatai", "About 100 stalls; most open from early evening"),
    ("Yatai areas", "Nakasu, Tenjin, Nagahama"),
    ("Airport to centre", "5 min to Hakata, 11 min to Tenjin by subway"),
    ("Main districts", "Hakata, Tenjin, Nakasu"),
],
"body": """
<h2 id="yatai">Eat at the yatai</h2>
<p>Fukuoka is the only Japanese city that still has street food stalls in such numbers; the city counts about 100 for the 2026 fiscal year. Each has a counter and a handful of stools and serves ramen, oden, yakitori and drinks. The riverside row in Nakasu is the most photogenic; Tenjin's stalls draw more office workers. Most open in the early evening and stay open late, each closes on its own days, and many take cash only. At busy stalls, eat and give up your seat.</p>
<h2 id="ramen">Hakata ramen</h2>
<p>Fukuoka's tonkotsu (pork bone) ramen has thin noodles and a rich white broth. Order <em>kaedama</em> (an extra serving of noodles) when you finish the first. Nagahama, near the fish market, is the traditional ramen area.</p>
<h2 id="sights">Sights</h2>
<ul>
<li><b>Ohori Park</b>: a large lake with a walking path, next to the Fukuoka Castle ruins.</li>
<li><b>Kushida Shrine</b>: Hakata's guardian shrine, home of the Gion Yamakasa festival floats.</li>
<li><b>Canal City Hakata</b> and the Tenjin underground mall for shopping.</li>
<li><b>Momochi seaside</b> and Fukuoka Tower for sunset over Hakata Bay.</li>
</ul>
<h2 id="daytrips">Day trips</h2>
<p>Dazaifu Tenmangu shrine is about 30 to 40 minutes away by Nishitetsu train. Kumamoto is 33 minutes by Shinkansen, and Yufuin about 2 hours 15 minutes on the Yufuin no Mori.</p>
""" + tours("Fukuoka", "Fukuoka food tours and day trips"),
"faq": [
    ("How many yatai are there in Fukuoka?", "Fukuoka City counts about 100 for 2026, mostly in Nakasu, Tenjin and Nagahama. Not all of them open every night."),
    ("Do yatai accept cards?", "Many are cash only. Bring yen."),
],
"sources": [SRC_YATAI, SRC_YATAI_COUNT, SRC_AIRPORT, SRC_KUMAMOTO_TRAIN],
"related": ["/where-to-stay/fukuoka/", "/plan/getting-there/", "/plan/kyushu-itinerary/"],
},
{
"path": "/destinations/nagasaki/",
"title": "Nagasaki Travel Guide: Peace Park, Glover Garden, Gunkanjima and Getting There",
"h1": "Nagasaki",
"kicker": "Destinations",
"description": "Nagasaki in two days: the Peace Park and Atomic Bomb Museum (¥200), Glover Garden, Dejima, Chinatown, the Mount Inasa night view and Gunkanjima, about 1 h 30 min from Hakata.",
"lead": "Nagasaki is a harbour city with a history unlike anywhere else in Japan: the Dutch and Chinese trading posts of the Edo period, the hillside Western houses of Glover Garden, and the atomic bombing of 9 August 1945. From Hakata it takes about 1 hour 30 minutes by the Relay Kamome and the Kamome Shinkansen.",
"checked": CHECKED,
"facts": [
    ("From Hakata", "About 1 h 30 min (change at Takeo-Onsen)"),
    ("Atomic Bomb Museum", "¥200 adults"),
    ("Peace Park", "Free"),
    ("Gunkanjima", "Licensed tours only; see our guide"),
],
"body": """
<h2 id="peace">The Peace Park and Atomic Bomb Museum</h2>
<p>In the Urakami district, the Peace Park with its Peace Statue and the Hypocenter Park are free and open at all times. The Atomic Bomb Museum costs ¥200 for adults and covers the bombing, its aftermath and the history of nuclear weapons; allow at least an hour and a half. Take the tram to the Atomic Bomb Museum stop.</p>
<h2 id="glover">Glover Garden, Oura and Dejima</h2>
<p>Glover Garden preserves the houses of 19th-century foreign merchants on the hill above the harbour, next to Oura Cathedral. Dejima, the fan-shaped island where the Dutch traded for two centuries, has been rebuilt as a museum.</p>
<h2 id="night">Mount Inasa night view</h2>
<p>The ropeway up Mount Inasa gives one of Japan's best-known night views over the harbour.</p>
<h2 id="gunkanjima">Gunkanjima (Battleship Island)</h2>
<p>The abandoned coal-mining island off the coast can only be visited on a licensed tour, and landing depends on the sea. See <a href="/things-to-do/gunkanjima/">our Gunkanjima guide</a>.</p>
<h2 id="food">Food</h2>
<p>Try champon noodles in Chinatown and castella sponge cake, which arrived with Portuguese traders.</p>
""" + tours("Nagasaki", "Nagasaki tours"),
"faq": [
    ("How do you get from Fukuoka to Nagasaki?", "Take the Relay Kamome limited express from Hakata to Takeo-Onsen and cross the platform to the Kamome Shinkansen. The trip takes about 1 h 30 min and is covered by the Northern and All Kyushu rail passes."),
    ("How much is the Nagasaki Atomic Bomb Museum?", "¥200 for adults; school-age visitors are free."),
],
"sources": [SRC_RELAY, SRC_ABOMB, SRC_GUNKAN],
"related": ["/things-to-do/gunkanjima/", "/plan/kyushu-itinerary/", "/plan/getting-around/"],
},
{
"path": "/destinations/kumamoto/",
"title": "Kumamoto and Mount Aso: Kumamoto Castle Tickets and Visiting the Aso Caldera",
"h1": "Kumamoto and Mount Aso",
"kicker": "Destinations",
"description": "Kumamoto Castle costs ¥800 (open 9:00 to 17:00), 33 minutes from Hakata by Shinkansen. Plus how to visit the Aso caldera, and why the Nakadake crater is often closed.",
"lead": "Kumamoto is 33 minutes from Hakata on the fastest Shinkansen. Its castle, badly damaged in the 2016 earthquakes, has a rebuilt keep you can enter again, and the city is the gateway to the Aso caldera, one of the largest in the world. The active Nakadake crater is often closed: it was at volcanic alert Level 2, with no entry within about 1 km, in late October 2026.",
"checked": CHECKED,
"facts": [
    ("Castle admission", "¥800 adults, ¥300 children"),
    ("Castle hours", "9:00 to 17:00 (last entry 16:00)"),
    ("From Hakata", "About 33 min by Mizuho"),
    ("Aso crater", "Closed at alert Level 2 or above"),
],
"body": """
<h2 id="castle">Kumamoto Castle</h2>
<p>The castle opens from 9:00 to 17:00 (last admission 16:00; last entry to the keep 16:30). Admission is ¥800 for high school students and over, ¥300 for elementary and junior high school students, and free under six. On weekdays you enter and leave through the South Gate only. The stone walls are still being restored, and an elevated walkway takes you past the damage to the keep.</p>
<h2 id="aso">The Aso caldera</h2>
<p>The caldera holds towns, farmland and five peaks. Nakadake, the active one, is one of the few volcanoes where you can normally look into the crater from the rim. Access depends on the Japan Meteorological Agency's volcanic alert level: at Level 2, the area within about 1 km of the crater is closed; at Level 3 or above the mountain-top area closes. The alert was raised to Level 3 in August 2026 and lowered to Level 2 on 1 September, and Level 2 was still in place on 23 October 2026.</p>
<p>Even when the crater is closed, the Kusasenri grassland and the Aso Volcano Museum are usually open. Check the current alert before you go.</p>
<h2 id="getting">Getting to Aso</h2>
<p>JR trains and buses run from Kumamoto to Aso Station, but a car gives you far more freedom, and combines well with <a href="/onsen/kurokawa/">Kurokawa Onsen</a>.</p>
<p class="book">{CARS}</p>
""" + tours("Mount Aso", "Aso and Kumamoto tours"),
"faq": [
    ("How much does Kumamoto Castle cost?", "¥800 for high school students and over, ¥300 for elementary and junior high students, free under six."),
    ("Can you see the Aso crater?", "Only when the volcanic alert allows. At Level 2 (as in late October 2026) the area within about 1 km of Nakadake's crater is closed."),
],
"sources": [SRC_CASTLE, SRC_KUMAMOTO_TRAIN, SRC_ASO, SRC_ASO_STATUS],
"related": ["/onsen/kurokawa/", "/plan/kyushu-itinerary/", "/destinations/kagoshima/"],
},
{
"path": "/destinations/kagoshima/",
"title": "Kagoshima and Sakurajima: Ferry Fares, What to See and How to Get There",
"h1": "Kagoshima and Sakurajima",
"kicker": "Destinations",
"description": "Kagoshima and its active volcano, Sakurajima: the ferry takes about 15 minutes and costs ¥250, Kagoshima-Chuo is about 1 h 16 min from Hakata, plus the best viewpoints.",
"lead": "Kagoshima sits across the bay from Sakurajima, one of Japan's most active volcanoes, which regularly sends up plumes of ash. The Sakurajima Ferry crosses in about 15 minutes for ¥250 per adult, and the fastest Shinkansen reaches Kagoshima-Chuo from Hakata in about 1 hour 16 to 20 minutes.",
"checked": CHECKED,
"facts": [
    ("Sakurajima Ferry", "About 15 min; ¥250 adults, ¥130 children"),
    ("Ferry hours", "4:00 to 23:30 (since 1 October 2025)"),
    ("From Hakata", "About 1 h 16 to 20 min by Mizuho"),
    ("Pay", "On arrival at the Sakurajima side"),
],
"body": """
<h2 id="ferry">Crossing to Sakurajima</h2>
<p>The Sakurajima Ferry runs every day between Kagoshima Port and Sakurajima Port. The crossing takes about 15 minutes (up to 20 in rough weather). You board without a ticket and pay on arrival on the Sakurajima side: ¥250 for adults, ¥130 for children. Since 1 October 2025 the ferry no longer runs 24 hours; it operates from 4:00 to 23:30.</p>
<h2 id="island">On Sakurajima</h2>
<p>The Sakurajima Island View bus loops to the lava-field observatories, including Yunohira, the closest viewpoint to the summit. There is a free foot bath by the ferry terminal. Ash falls on the city several times a year, so carry a mask and keep your camera covered.</p>
<h2 id="city">In Kagoshima</h2>
<ul>
<li><b>Shiroyama</b>: the hilltop park with the classic view of Sakurajima across the bay.</li>
<li><b>Sengan-en</b>: the Shimazu clan's garden, with the volcano as its borrowed scenery.</li>
<li>Black pork (kurobuta) and shochu, the local spirit.</li>
</ul>
<h2 id="passes">Day passes</h2>
<p>Kagoshima City sells "CUTE", a 1-day or 2-day digital pass for the city buses, trams, the City View bus, the Island View bus and the Sakurajima Ferry. Check current prices on the city's site.</p>
""" + tours("Kagoshima", "Kagoshima and Sakurajima tours"),
"faq": [
    ("How much is the Sakurajima ferry?", "¥250 for adults and ¥130 for children, paid on arrival at the Sakurajima side."),
    ("Does the Sakurajima ferry run all night?", "Not any more. Since 1 October 2025 it runs from 4:00 to 23:30."),
],
"sources": [SRC_SAKURAJIMA, SRC_SAKURAJIMA_HOURS, SRC_SAKURAJIMA_EN, SRC_KAGOSHIMA_TRAIN],
"related": ["/plan/kyushu-itinerary/", "/destinations/kumamoto/", "/plan/getting-around/"],
},
# ------------------------------------------------------------------ ONSEN
{
"path": "/onsen/beppu/",
"title": "Beppu Onsen Guide: The Hells of Beppu, Ticket Prices and Where to Bathe",
"h1": "Beppu onsen and the Hells of Beppu",
"kicker": "Onsen",
"description": "Beppu, Japan's hot spring capital: the seven Hells of Beppu (common ticket ¥2,200 for adults), steam-cooked jigoku mushi, sand baths, and how to get there from Fukuoka.",
"lead": "Beppu has more hot spring sources than almost anywhere on earth, and steam rises from vents across the city. Its best-known sight is the Jigoku Meguri, a route through seven 'hells': hot springs too hot to bathe in, from the cobalt-blue Umi Jigoku to the red Chinoike Jigoku. A common ticket for all seven costs ¥2,200 for adults.",
"checked": CHECKED,
"facts": [
    ("Seven hells", "Five in Kannawa, two in Shibaseki"),
    ("Common ticket", "¥2,200 adults, ¥1,100 children"),
    ("Time needed", "Half a day for all seven"),
    ("From Hakata", "About 2 h by limited express"),
],
"body": """
<h2 id="hells">The seven Hells of Beppu</h2>
<p>Five hells sit within walking distance of each other in the Kannawa district: Umi Jigoku (Sea Hell, a cobalt-blue pond about 200 m deep), Oniishibozu Jigoku (bubbling grey mud), Shiraike Jigoku (White Pond), Kamado Jigoku (Cooking Pot Hell) and Oniyama Jigoku. The other two, Chinoike Jigoku (Blood Pond) and Tatsumaki Jigoku (a geyser), are in Shibaseki, about 3 km away by bus or a five-minute drive.</p>
<p>A common ticket for all seven costs ¥2,200 for adults (high school age and over) and ¥1,100 for elementary and junior high students. If you only want two or three, pay at each gate instead.</p>
<p class="book">""" + tp("kkday", "https://www.kkday.com/en/product/122902", "Beppu Hells common ticket on KKday") + """</p>
<h2 id="bathe">Where to bathe</h2>
<ul>
<li><b>Takegawara Onsen</b>: a historic public bathhouse near Beppu Station, with a sand bath.</li>
<li><b>Kannawa</b>: small neighbourhood baths, steam baths and foot baths among the hells.</li>
<li><b>Myoban</b>: hillside mud and mineral baths with a view of the city.</li>
</ul>
<p>Many public baths do not allow visible tattoos; private family baths (kazoku-buro) are the easy way round this.</p>
<h2 id="food">Jigoku mushi</h2>
<p>In Kannawa you can steam vegetables, eggs and seafood over the hot spring vents yourself; the dish is called jigoku mushi (hell-steamed).</p>
<h2 id="getting">Getting to Beppu</h2>
<p>From Hakata, the Sonic limited express runs to Beppu, and the Yufuin no Mori runs one service a day through to Beppu. Beppu is also an easy bus ride from <a href="/onsen/yufuin/">Yufuin</a>.</p>
""" + tours("Beppu", "Beppu tours and tickets"),
"faq": [
    ("How much is the Beppu hells ticket?", "The common ticket for all seven hells is ¥2,200 for adults and ¥1,100 for elementary and junior high students."),
    ("Can you bathe in the Hells of Beppu?", "No. They are too hot. Bathe at Takegawara, the Kannawa baths or Myoban instead; some hells have foot baths."),
],
"sources": [SRC_HELLS, SRC_HELLS_GUIDE, SRC_YUFUIN_TRAIN],
"related": ["/onsen/yufuin/", "/onsen/kurokawa/", "/plan/kyushu-itinerary/"],
},
{
"path": "/onsen/yufuin/",
"title": "Yufuin Onsen Guide: Lake Kinrin, the Yufuin no Mori Train and Day Trips",
"h1": "Yufuin onsen",
"kicker": "Onsen",
"description": "Yufuin, the onsen village below Mount Yufu: Lake Kinrin's morning mist, the Yunotsubo shopping street, ryokan with private baths, and the Yufuin no Mori train from Hakata (about 2 h 15 min).",
"lead": "Yufuin is a quieter, prettier onsen town than Beppu, set in a valley below the twin peaks of Mount Yufu. Most visitors arrive on the Yufuin no Mori, JR Kyushu's all-reserved sightseeing train from Hakata, which takes about 2 hours 15 minutes.",
"checked": CHECKED,
"facts": [
    ("From Hakata", "Yufuin no Mori, about 2 h 15 min (all reserved)"),
    ("Seats on sale", "10:00, one month before travel"),
    ("Alternative train", "Limited Express Yufu"),
    ("Best time", "Early morning for the lake mist"),
],
"body": """
<h2 id="train">The Yufuin no Mori</h2>
<p>The Yufuin no Mori is a green, wood-panelled train with a buffet car and raised seats for the view. As of January 2026 it ran two round trips a day between Hakata and Yufuin and one between Hakata and Beppu. All seats are reserved, and they go on sale at 10:00 one month before the travel date; weekends sell out quickly. Rail pass holders still need a seat reservation. If it is full, the Limited Express Yufu runs on the same line.</p>
<h2 id="lake">Lake Kinrin</h2>
<p>Lake Kinrin is fed by hot and cold springs, so on cold mornings mist rises from the water. Come early, before the day-trippers.</p>
<h2 id="town">Yunotsubo street</h2>
<p>The main street from the station towards the lake is lined with snack shops, galleries and small museums. It is busy from late morning.</p>
<h2 id="stay">Staying the night</h2>
<p>Yufuin is known for ryokan with private open-air baths, which also suit travellers with tattoos. Staying overnight lets you see the town quiet in the evening and the lake mist at dawn.</p>
<h2 id="beppu">Combining with Beppu</h2>
<p>Buses link Yufuin and <a href="/onsen/beppu/">Beppu</a> in about an hour, so you can see both in a day or stay in one and visit the other.</p>
""" + tours("Yufuin", "Yufuin tours and day trips"),
"faq": [
    ("How do I book the Yufuin no Mori?", "Seats go on sale at 10:00 one month before travel, through JR Kyushu's online reservations, ticket offices and machines. Rail pass holders still need a reserved seat."),
    ("Is Yufuin worth an overnight stay?", "Yes, if you can. The town is crowded in the middle of the day; evenings and early mornings at Lake Kinrin are much quieter."),
],
"sources": [SRC_YUFUIN_TRAIN, ("Ekitan: Yufuin no Mori timetable and tickets", "https://ekitan.com/en/article/yufuinnomori-jikoku-ryoukin"), SRC_PASS_GUIDE],
"related": ["/onsen/beppu/", "/onsen/kurokawa/", "/plan/getting-around/"],
},
{
"path": "/onsen/kurokawa/",
"title": "Kurokawa Onsen: the ¥1,500 Bath-Hopping Pass, Buses and Day Trip or Overnight",
"h1": "Kurokawa onsen",
"kicker": "Onsen",
"description": "Kurokawa Onsen in Kumamoto: the ¥1,500 nyuto tegata pass gets you into three outdoor baths, there is no railway, the last buses leave by 16:25, and why staying the night is worth it.",
"lead": "Kurokawa is a village of about 30 ryokan in a wooded valley at around 700 metres, north of the Aso caldera. Its wooden bath pass, the nyuto tegata, costs ¥1,500 for adults and lets you bathe in three of the outdoor baths on its list. There is no railway, and the last buses leave by 16:25.",
"checked": CHECKED,
"facts": [
    ("Bath pass", "¥1,500 adults; three outdoor baths"),
    ("Pass validity", "Six months"),
    ("Getting there", "Bus or car only; no railway"),
    ("Last buses out", "By 16:25"),
],
"body": """
<h2 id="pass">The nyuto tegata bath pass</h2>
<p>Buy the round wooden pass at the information centre (Kaze no Ya) or at participating ryokan. Each pass gets three stamps, one for each outdoor bath (rotenburo) you visit, from about 25 on the list. It is valid for six months, so you can keep unused stamps for a later visit. 2026 is the pass's 40th year, and a special design is on sale from July 2026 to the end of March 2027.</p>
<h2 id="choose">Choosing your three baths</h2>
<p>Pick up the English map with the pass: it shows which baths are mixed, which are separate for men and women, and their day-visitor hours, which change by season and maintenance day. Riverside baths and cave baths are the most popular.</p>
<h2 id="getting">Getting there</h2>
<p>Direct highway buses run from Fukuoka (about 2 hours 45 minutes), and other buses connect with Kumamoto, Aso and Yufuin. Seats are limited, so reserve ahead. Because the last buses leave by 16:25, a day trip by bus gives you only a few hours.</p>
<p class="book">{CARS}</p>
<h2 id="stay">Day trip or overnight?</h2>
<p>Stay if you can. In the evening the village lights its lanterns (in winter, the bamboo "Yuakari" lights), and you have the baths at your own inn after the day visitors leave.</p>
""" + tours("Kurokawa Onsen", "Kurokawa and Aso tours"),
"faq": [
    ("How much is the Kurokawa onsen pass?", "The nyuto tegata costs ¥1,500 for adults and covers three outdoor baths. It is valid for six months."),
    ("Can you visit Kurokawa Onsen by train?", "No. There is no railway. Take a highway bus from Fukuoka or a bus from Kumamoto, Aso or Yufuin, or drive."),
],
"sources": [SRC_KUROKAWA, SRC_KUROKAWA_40, ("Watabi: Kurokawa Onsen guide 2026", "https://watabi.org/en/articles/kurokawa-onsen-guide")],
"related": ["/destinations/kumamoto/", "/onsen/yufuin/", "/onsen/beppu/"],
},
# ------------------------------------------------------------------ THINGS TO DO
{
"path": "/things-to-do/gunkanjima/",
"title": "Gunkanjima (Battleship Island) Tours from Nagasaki: Prices, Landing Fee and Tips",
"h1": "Visiting Gunkanjima (Battleship Island)",
"kicker": "Things to do",
"description": "How to visit Gunkanjima (Hashima) from Nagasaki: licensed landing tours only, about ¥4,200 to ¥5,500 plus a city landing fee that rose to ¥650 in April 2026, and landing depends on the sea.",
"lead": "Gunkanjima, officially Hashima, is an abandoned coal-mining island off Nagasaki and part of a UNESCO World Heritage site. You can only land on a licensed cruise tour from Nagasaki Port, typically about ¥4,200 to ¥5,500, plus a landing fee set by Nagasaki City that rose to ¥650 for adults in April 2026.",
"checked": CHECKED,
"facts": [
    ("Access", "Licensed tour operators only"),
    ("Tour price", "About ¥4,200 to ¥5,500"),
    ("Landing fee", "¥650 adults (from April 2026)"),
    ("Landing", "Not guaranteed; weather and sea permitting"),
],
"body": """
<h2 id="what">What it is</h2>
<p>Hashima was a coal-mining island crowded with concrete apartment blocks; seen from the sea, it looks like a warship, hence its nickname. It was abandoned in 1974 and is now part of the World Heritage listing for Japan's Meiji industrial sites. Its history includes forced labour during the war, which the tours and the island's heritage centre now address.</p>
<h2 id="tours">Booking a tour</h2>
<p>Several companies run cruise-and-landing tours from Nagasaki Port, lasting about three hours. Reservations are needed in advance. On the island you walk a short fenced route with guides; you cannot go into the buildings.</p>
<h2 id="fee">The landing fee</h2>
<p>Nagasaki City charges a landing fee for preservation, paid to the tour company on top of the fare. It doubled from ¥310 to ¥650 for adults in April 2026. Some operators include it in the price and some charge it separately.</p>
<h2 id="weather">If you cannot land</h2>
<p>The city only allows landings when the sea and weather meet its safety rules, and it closes the pier when it is damaged. If landing is cancelled, tours usually circle the island instead and refund the landing fee. Book for early in your Nagasaki stay so you have a second chance.</p>
""" + tours("Gunkanjima", "Gunkanjima landing tours"),
"faq": [
    ("How much does it cost to visit Gunkanjima?", "Tours usually cost about ¥4,200 to ¥5,500, plus Nagasaki City's landing fee of ¥650 for adults (from April 2026)."),
    ("Can you go to Gunkanjima on your own?", "No. Landing is only allowed on licensed tours."),
],
"sources": [SRC_GUNKAN, SRC_GUNKAN_FEE, ("TripToJapan: visiting Hashima Island", "https://www.triptojapan.com/th/blog/gunkanjima-exploring-nagasaki-s-abandoned-battleship-island")],
"related": ["/destinations/nagasaki/", "/plan/kyushu-itinerary/"],
},
# ------------------------------------------------------------------ WHERE TO STAY
{
"path": "/where-to-stay/fukuoka/",
"title": "Where to Stay in Fukuoka: Hakata vs Tenjin vs Nakasu",
"h1": "Where to stay in Fukuoka",
"kicker": "Where to stay",
"description": "Where to stay in Fukuoka: Hakata for trains and the airport, Tenjin for shopping and nightlife, Nakasu for the riverside yatai. Which area suits a Kyushu rail trip.",
"lead": "For a Kyushu trip with a rail pass, stay near Hakata Station: the Shinkansen, the limited expresses and the airport subway all leave from there. Choose Tenjin for shopping and restaurants, or Nakasu if you want to walk back from the yatai.",
"checked": CHECKED,
"facts": [
    ("Best for trains", "Hakata"),
    ("Best for shopping", "Tenjin"),
    ("Best for nightlife", "Nakasu"),
    ("Airport", "5 min from Hakata by subway"),
],
"body": """
<h2 id="hakata">Hakata</h2>
<p>Hakata Station is Kyushu's transport hub: Shinkansen to Kumamoto and Kagoshima, the Relay Kamome towards Nagasaki, the Yufuin no Mori, highway buses, and the subway to the airport in five minutes. Business hotels surround the station, and Canal City is a short walk away. It is the most practical base if you will be making day trips.</p>
<h2 id="tenjin">Tenjin</h2>
<p>Tenjin is the city's shopping and dining centre, with department stores, the underground mall and many restaurants. It is 11 minutes from the airport by subway and a few minutes from Hakata.</p>
<h2 id="nakasu">Nakasu</h2>
<p>Nakasu, the island between the Naka and Hakata rivers, is the nightlife district and home to the riverside yatai. It is lively and central, but noisy late at night in parts.</p>
<h2 id="tips">Tips</h2>
<p>Book early for the Hakata Dontaku festival (early May) and Gion Yamakasa (July), and for weekends when concerts or baseball games are on.</p>
<p>Station coin lockers at Hakata fill up quickly, especially the large ones. If you arrive before check-in or have a late flight out, you can book bag storage in shops and hotels near the station in advance.</p>
<p class="book">""" + tp("radicalstorage", "https://radicalstorage.com/luggage-storage/fukuoka", "Book luggage storage in Fukuoka on Radical Storage") + """</p>
""",
"faq": [
    ("Is Hakata or Tenjin better to stay in?", "Hakata if you are taking trains around Kyushu; Tenjin if you want shopping and restaurants on your doorstep. They are five minutes apart by subway."),
],
"sources": [SRC_AIRPORT, SRC_YATAI],
"related": ["/destinations/fukuoka/", "/plan/getting-there/", "/plan/getting-around/"],
},
{
"path": "/plan/travel-insurance/",
"title": "Travel Insurance for Kyushu and Japan: What to Check Before You Go",
"h1": "Travel insurance for Kyushu",
"kicker": "Plan your trip",
"description": "Travel insurance for Kyushu: why visitors need medical cover in Japan, what to check for typhoons, volcano hikes and driving, and the main insurance options side by side.",
"lead": "Japan strongly recommends that every visitor has travel insurance, because you pay the full cost of any treatment yourself. For Kyushu, also check cover for typhoon delays in late summer and for hiking if you plan to walk around Aso, Kirishima or Yakushima.",
"checked": "2026-12-21",
"facts": [
    ("Required", "No, but strongly recommended"),
    ("Look for", "Medical cover, cashless treatment"),
    ("Late summer", "Check typhoon delays"),
    ("Ambulance", "Call 119"),
],
"body": """
<h2 id="why">Why you need it in Japan</h2>
<p>Medical care in Japan is very good but can be expensive, and visitors aren't covered by Japan's national health insurance. Since 2021, foreigners with unpaid medical bills in Japan may be refused entry on a later trip.</p>
<h2 id="what">What to look for</h2>
<ul>
<li><b>Cashless treatment,</b> where the insurer pays the hospital directly. Otherwise you may have to pay up front, and some clinics don't take credit cards.</li>
<li><b>Delays and cancellation:</b> typhoons in late summer can stop flights, ferries and trains. Travel medical plans may cover only a little of this, so check if you've prepaid hotels. See <a href="/plan/best-time-to-visit/">the best time to visit Kyushu</a>.</li>
<li><b>Hiking and activities:</b> check that hiking and any water sports you plan are covered, and whether mountain rescue is included. SafetyWing, for example, excludes search and rescue.</li>
<li><b>Rental cars:</b> damage to the car is normally handled by the rental company's cover, not travel insurance. See <a href="/plan/getting-around/">getting around Kyushu</a>.</li>
<li><b>Your credit card:</b> some include travel insurance, so see what you already have.</li>
</ul>
<h2 id="options">Insurance options compared</h2>
<p>The first two are for trips. The last two are for people moving to Japan or staying long term.</p>
""" + insurance_table("moving to Japan") + """
<p>Read the full policy wording before you buy, especially the age, activity and pre-existing condition rules.</p>
<h2 id="when">When to buy</h2>
<p>Buy when you book, so that any cancellation cover starts early. If you're already in Japan, the national tourism organization lists policies you can buy after arrival.</p>
""",
"faq": [
    ("Do I need travel insurance to visit Kyushu?", "It isn't mandatory, but Japan strongly recommends it. Visitors pay the full cost of medical treatment themselves."),
    ("Can I buy travel insurance after arriving in Japan?", "Yes, some policies can be bought after you arrive. Japan's national tourism organization lists them."),
],
"sources": [("JNTO: travel insurance (official)", "https://www.japan.travel/en/plan/travel-insurance-in-japan/"), ("SafetyWing: Nomad Insurance policy wording", "https://safetywing.com/nomad-insurance/policy"), ("Genki: what Genki Traveler covers", "https://help.genki.world/en/articles/10769959-what-is-covered-by-genki-traveler")],
"related": ["/plan/getting-there/", "/plan/best-time-to-visit/", "/plan/getting-around/"],
},
]

from mail_vpn import add_mail_vpn  # noqa: E402
PAGES = add_mail_vpn(PAGES)

for _p in PAGES:
    _p["body"] = (_p["body"].replace("{AFF}", AFF).replace("{CARS}", CARS).replace("{INSURANCE}", INSURANCE))
