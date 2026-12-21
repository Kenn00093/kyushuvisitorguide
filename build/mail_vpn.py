"""Mail and VPN guides (Traveling Mailbox and NordVPN), added 2026-12-21.

PAGES_MV holds the two pages. INBOUND adds one line to existing guides so they link here.
NordVPN runs on CJ: tracking.py adds sid=<site>-<page>. Traveling Mailbox has one code for all sites.
"""

PAGES_MV = [
{
"path": '/plan/getting-your-mail/',
"title": 'How to Get Your Mail in Kyushu: Post Offices, Hotels and Virtual Mailboxes',
"h1": "Getting your mail while you're in Kyushu",
"kicker": 'Plan your trip',
"description": 'How to receive letters and parcels in Kyushu: post office pickup, hotels, and how a virtual mailbox lets you read mail from home on a longer stay.',
"lead": "If you're touring Kyushu by train, send parcels to a hotel where you'll stay at least two nights, or to a post office for pickup. For a longer stay, a virtual mailbox lets you read letters from home online.",
"checked": '2026-12-21',
"facts": [
    ('Touring by train', 'Post office or hotel'),
    ('Longer stay', 'Add a virtual mailbox'),
    ('Post office holds mail', '10 days'),
    ('Bring', 'Your passport'),
],
"body": """
<h2 id="hotel">Send it to a hotel</h2>
<p>Most Kyushu trips move every night or two, so timing matters. Pick a hotel where you'll stay longest, often in <a href="/destinations/fukuoka/">Fukuoka</a>, and ask before you send anything. Put your booking name and check-in date on the label.</p>
<p>Onsen inns in small towns such as Kurokawa are a poor choice for parcels: you'll usually stay one night, and a late delivery will miss you.</p>
<h2 id="post-office">Collect it at a post office (kyoku-dome)</h2>
<p>Japan Post lets you use a post office as your delivery address. The service is called <em>kyoku-dome</em> (局留め).</p>
<ul>
<li>Use your full name exactly as it appears on your passport. Nicknames aren't accepted.</li>
<li>Bring your passport when you collect.</li>
<li>Collect within 10 days, or the item goes back to the sender.</li>
</ul>
<p>A post office near Hakata Station works well, because most rail trips pass through it at least twice.</p>
<h2 id="virtual-mailbox">Letters from the US: use a virtual mailbox</h2>
<p><a href="https://travelingmailbox.com/?ref=3957" rel="sponsored nofollow noopener" target="_blank">Traveling Mailbox</a> gives you a US street address. Your letters go there instead of to your old home, and you read them online from Kyushu. You can have mail opened and scanned, forwarded anywhere in the world, or shredded.</p>
<ul>
<li><strong>Price:</strong> US$15 a month for up to 40 envelopes and 35 scanned pages, or US$25 for 100 envelopes and 80 pages. Junk mail doesn't count.</li>
<li><strong>Forwarding:</strong> postage plus US$2 a shipment, by USPS, UPS or FedEx.</li>
<li><strong>Cheques:</strong> they can be posted to your bank for deposit for US$4.95 each, plus postage.</li>
</ul>
<h3>Setting it up</h3>
<ol>
<li>Sign up at <a href="https://travelingmailbox.com/?ref=3957" rel="sponsored nofollow noopener" target="_blank">Traveling Mailbox</a> and choose your address.</li>
<li>Fill in USPS Form 1583, which lets the company receive your mail. You need two forms of ID.</li>
<li>Confirm your identity on a video call. You can do this from abroad, but it's easier before you leave.</li>
<li>File a change of address with USPS, then update your bank, card companies and tax office.</li>
</ol>
<p>Ask your bank first whether it accepts a mailbox service as your address. Some want a home address on file as well.</p>
<h2 id="not-american">If your mail isn't from the US</h2>
<p>The address is in the US, so it only helps with mail sent there. For Canada, the UK, Australia and elsewhere, use your own post office's redirection service or a trusted relative, and switch every account you can to paperless.</p>
<h2 id="long-stay">Staying for a month or more</h2>
<p>If you're working remotely from Fukuoka, do three things before you fly: set up the mailbox, switch bills to paperless and check that no bank card expires while you're away.</p>
""",
"faq": [
    ('Can I receive a parcel at my hotel in Kyushu?', "Usually yes, but ask first and allow for delays. Choose a hotel where you're staying more than one night."),
    ('How long will a Japanese post office hold my mail?', 'Items sent for collection (kyoku-dome) are held for 10 days, then returned to the sender.'),
    ('How much does Traveling Mailbox cost?', 'Plans start at US$15 a month for up to 40 envelopes and 35 scanned pages.'),
],
"sources": [
    ('Get Around Japan: receiving mail at a post office', 'https://www.getaroundjapan.jp/archives/2373'),
    ('USPS: Form 1583, delivery of mail through an agent (PDF)', 'https://about.usps.com/forms/ps1583.pdf'),
],
"related": ['/destinations/fukuoka/', '/plan/vpn/', '/plan/getting-around/'],
},
{
"path": '/plan/vpn/',
"title": 'Do You Need a VPN in Japan? A Guide for Kyushu Travellers',
"h1": 'Using a VPN in Kyushu',
"kicker": 'Plan your trip',
"description": 'Why a VPN is useful in Kyushu: station, train and hotel Wi-Fi, home banking and streaming, plus how to set up NordVPN before you fly.',
"lead": 'Travelling Kyushu by train means using a lot of different Wi-Fi networks. A VPN keeps your browsing private on all of them and lets you connect through your home country for banking. We suggest NordVPN, set up before you fly.',
"checked": '2026-12-21',
"facts": [
    ('Legal in Japan', 'Yes'),
    ('Most useful for', 'Banking and shared Wi-Fi'),
    ('Our pick', 'NordVPN'),
    ('Set up', 'Before you fly'),
],
"body": """
<h2 id="why">When it helps in Kyushu</h2>
<ul>
<li><strong>Stations and cafés:</strong> free Wi-Fi is common, and you'll use a new network at almost every stop.</li>
<li><strong>Banking:</strong> some banks flag logins from abroad. Connecting through your home country can avoid that.</li>
<li><strong>Remote work:</strong> if you're working from a Fukuoka café or shared office, a VPN keeps your browsing private from others on the network. Your employer may require its own.</li>
<li><strong>Evenings in:</strong> streaming apps may show a different catalogue in Japan.</li>
</ul>
<h2 id="what">What a VPN does, and what it doesn't</h2>
<p>A VPN encrypts your connection and sends it through a server in a country you choose. The Wi-Fi owner can't see which sites you visit, and websites see the server's location instead of yours.</p>
<p>It isn't a cure-all. The US Federal Trade Commission says public Wi-Fi is now usually safe, because most websites encrypt your data. A VPN adds privacy on top of that, but it won't protect you from a scam site or a weak password.</p>
<h2 id="nordvpn">Why we suggest NordVPN</h2>
<p><a href="https://www.jdoqocy.com/click-101955742-15545954" rel="sponsored nofollow noopener" target="_blank">NordVPN</a> is a well-known paid service that suits travel:</p>
<ul>
<li>One account covers up to 10 devices, so a family can share it.</li>
<li>It has servers in most countries, including the US, Canada and the UK, as well as Japan.</li>
<li>There are apps for phones, computers and many TVs.</li>
<li>It has a 30-day money-back guarantee, so you can test it before you travel.</li>
</ul>
<p class="book"><a href="https://www.jdoqocy.com/click-101955742-15545954" rel="sponsored nofollow noopener" target="_blank">See NordVPN plans</a></p>
<h2 id="setup">Set it up before you leave</h2>
<ol>
<li>Install <a href="https://www.jdoqocy.com/click-101955742-15545954" rel="sponsored nofollow noopener" target="_blank">NordVPN</a> on every device while you're still at home.</li>
<li>Connect to a server in your home country and test your bank, email and streaming apps.</li>
<li>Turn on automatic connection for unknown Wi-Fi networks.</li>
<li>Check how your bank sends login codes. If it uses text messages, keep your home number working.</li>
</ol>
<p>If a site refuses to load with the VPN on, try another server or turn it off for that site. Check each streaming service's terms too, because some limit use outside your home country.</p>
<p>For maps and train times, use your own data rather than relying on free Wi-Fi. See the eSIM options in <a href="/plan/getting-there/">getting to Kyushu</a>.</p>
""",
"faq": [
    ('Is it legal to use a VPN in Japan?', 'Yes. VPNs are legal in Japan. Anything that is illegal without one is still illegal with one.'),
    ('Do I need a VPN in Kyushu?', "It isn't essential, but it's useful if you use hotel or café Wi-Fi a lot, log in to a home bank account, or want extra privacy."),
    ('Are free VPNs good enough?', 'Usually not for regular use. Many are slow or limit your data, and some make money from your browsing data. A paid service with a refund period is a safer choice.'),
],
"sources": [
    ('US Federal Trade Commission: are public Wi-Fi networks safe?', 'https://consumer.ftc.gov/articles/are-public-wi-fi-networks-safe-what-you-need-know'),
    ('NordVPN: features and guarantee', 'https://nordvpn.com/pro/'),
    ('Comparitech: where VPNs are legal', 'https://www.comparitech.com/vpn/where-are-vpns-legal-banned/'),
],
"related": ['/plan/getting-there/', '/plan/getting-your-mail/', '/plan/travel-insurance/'],
},
]

INBOUND = {
    '/plan/getting-there/': '<p>Before you fly, two more things are worth sorting out: <a href="/plan/vpn/">a VPN for shared Wi-Fi</a> and, on a longer stay, <a href="/plan/getting-your-mail/">your mail</a>.</p>',
}


def add_mail_vpn(pages):
    have = {p['path'] for p in pages}
    assert set(INBOUND) <= have, set(INBOUND) - have
    for p in pages:
        p['body'] += INBOUND.get(p['path'], '')
    return pages + PAGES_MV
