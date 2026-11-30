"""Home page, section hubs, About and Privacy text for KyushuVisitorGuide.com."""

SITE_NAME = "Kyushu Visitor Guide"

HOME_IMG_DATA = {"title": "Le volcan Sakurajima et la ville - A70945X.jpg", "license": "CC BY-SA 4.0", "artist": "Dumas Roger",
                 "w": 1280, "h": 950, "alt": "The Sakurajima volcano rising across the bay from Kagoshima city"}

HOME_TITLE = "Kyushu Visitor Guide: Fukuoka, Onsen, Volcanoes and the JR Kyushu Rail Pass"
HOME_DESC = ("A practical, up-to-date guide to Kyushu: Fukuoka's yatai, Nagasaki, Kumamoto, Kagoshima and Sakurajima, "
             "the onsen towns of Beppu, Yufuin and Kurokawa, and the JR Kyushu Rail Pass, with every price and date checked.")

HOME_HTML = """
<section class="hero">
  <div class="wrap hero-inner">
    <p class="kicker">Kyushu travel guide</p>
    <h1>Kyushu, planned properly</h1>
    <p class="lead">Hot spring towns, active volcanoes, castle cities and Japan's best street food stalls. Every price, timetable and booking rule is checked against official sources and dated, so you can plan with confidence.</p>
    {figure}
  </div>
</section>
<section class="wrap answer" aria-labelledby="quick-title">
  <h2 id="quick-title">Kyushu in one paragraph</h2>
  <p>Kyushu is Japan's third-largest island, at the south-western end of the main chain. Most visitors fly into Fukuoka, whose airport is five minutes by subway from Hakata Station, or arrive by Shinkansen from Osaka or Tokyo. The Kyushu Shinkansen runs south through Kumamoto to Kagoshima, and the JR Kyushu Rail Pass covers it along with the sightseeing trains. The island is known for onsen (Beppu, Yufuin, Kurokawa), volcanoes (Aso and Sakurajima), Nagasaki's unique history and Fukuoka's food. Spring and autumn have the best weather; June is rainy and late summer brings typhoons.</p>
</section>
<section class="wrap" style="margin-top:44px;padding-bottom:56px" aria-labelledby="guides-title">
  <h2 id="guides-title">Latest guides</h2>
  <ul class="cards">{cards}</ul>
</section>
"""

HUBS = {
    "/plan/": ("Plan your Kyushu trip", "Plan Your Kyushu Trip: When to Go, Getting There and Rail Passes | " + SITE_NAME,
        "Everything to sort before a Kyushu trip: the best time to visit, flights to Fukuoka, the Shinkansen, the JR Kyushu Rail Pass and a 7-day itinerary.",
        "<p>Start with <a href=\"/plan/best-time-to-visit/\">when to go</a>, then <a href=\"/plan/getting-there/\">how to get there</a> and <a href=\"/plan/getting-around/\">which rail pass to buy</a>.</p>",
        ("plan",)),
    "/destinations/": ("Kyushu destinations", "Kyushu Destinations: Fukuoka, Nagasaki, Kumamoto and Kagoshima | " + SITE_NAME,
        "Guides to Kyushu's main cities: Fukuoka, Nagasaki, Kumamoto and Mount Aso, and Kagoshima with Sakurajima.",
        "<p>Most trips start in Fukuoka. Nagasaki is about 90 minutes west, and the Shinkansen runs south through Kumamoto to Kagoshima.</p>",
        ("destinations",)),
    "/onsen/": ("Onsen in Kyushu", "Kyushu Onsen Guide: Beppu, Yufuin and Kurokawa | " + SITE_NAME,
        "Kyushu's best hot spring towns: Beppu and its seven hells, Yufuin below Mount Yufu, and Kurokawa's bath-hopping pass.",
        "<p>Kyushu is Japan's hot spring heartland. Start with <a href=\"/onsen/beppu/\">Beppu</a>, the biggest and busiest, then the quieter villages of Yufuin and Kurokawa.</p>",
        ("onsen",)),
    "/things-to-do/": ("Things to do in Kyushu", "Things to Do in Kyushu: Tours, Islands and Day Trips | " + SITE_NAME,
        "The best things to do in Kyushu, from Gunkanjima (Battleship Island) to volcano views and food tours.",
        "<p>Experiences worth planning around, with prices and booking tips.</p>",
        ("things-to-do",)),
    "/where-to-stay/": ("Where to stay in Kyushu", "Where to Stay in Kyushu: Fukuoka and the Onsen Towns | " + SITE_NAME,
        "Where to base yourself in Kyushu: which Fukuoka neighbourhood suits a rail trip, and when to stay the night in an onsen town.",
        "<p>For a rail trip, Fukuoka makes the best base. Start with <a href=\"/where-to-stay/fukuoka/\">where to stay in Fukuoka</a>.</p>",
        ("where-to-stay",)),
}

ABOUT = """
<p>Kyushu Visitor Guide is a practical travel guide to Kyushu, Japan's third-largest island, published by <a href="https://nortongm.com/" rel="noopener">NGM Holdings Inc</a>. Our sister sites are <a href="https://okinawaislandguide.com/" rel="noopener" target="_blank">Okinawa Island Guide</a> and <a href="https://hokkaidovisitorguide.com/" rel="noopener" target="_blank">Hokkaido Visitor Guide</a>.</p>
<h2 id="standards">How we keep it accurate</h2>
<ul>
  <li>Every price, timetable and booking rule comes from the official source where one exists, and each page lists its sources.</li>
  <li>Every page shows the date its facts were last checked.</li>
  <li>Volcano access in Kyushu changes with the alert level, so we date those notes and point you to the live source.</li>
</ul>
<h2 id="disclosure">Disclosure</h2>
<p>Some links on this site are affiliate links to booking sites such as tour, ticket, car rental and insurance providers. If you book through them we may earn a commission, at no extra cost to you. Partners never pay to change what a guide says.</p>
"""

PRIVACY = """
<p>This site does not use cookies or advertising networks.</p>
<h2 id="analytics">Visitor statistics</h2>
<p>We use Cloudflare Web Analytics to count page views and see which guides are read. It does not use cookies and does not track you across other sites.</p>
<h2 id="logs">Server logs</h2>
<p>Our hosting provider, Cloudflare, may keep standard technical logs (such as IP addresses) for security and performance.</p>
<h2 id="photos">Photos</h2>
<p>Photos on our guides are freely licensed images from Wikimedia Commons, credited under each photo. They load from Wikimedia's servers, which may log standard technical data such as your IP address under the <a href="https://foundation.wikimedia.org/wiki/Policy:Privacy_policy" rel="noopener" target="_blank">Wikimedia privacy policy</a>.</p>
<h2 id="links">Links to other sites</h2>
<p>Booking partners and other external sites have their own privacy policies.</p>
"""
