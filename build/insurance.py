"""Side-by-side insurance options (every insurance partner we have a link for).

One shared table so each site has a single insurance page listing all of them.
Limits come from the insurers' own pages, checked 2026-12-21. {AFF} is filled in by
content.py; tracking.py adds the per-page sub-ID at build time.
"""
SITE = "kyushuvisitorguide"


def insurance_table(longstay):
    """longstay: how to describe the long-stay reader, e.g. 'moving to Japan'."""
    rows = [
        ("https://safetywing.com/nomad-insurance?referenceID=26645558&amp;utm_source=26645558&amp;utm_medium=Ambassador",
         "SafetyWing Nomad Insurance", "Travel medical", "Trips and longer travel, up to age 69"),
        ("https://genki.world/products/traveler?with=panamaexpatlife",
         "Genki Traveler", "Travel health, paid monthly", "Trips of up to 12 months, up to age 69"),
        ("https://genki.world/products/native?with=panamaexpatlife",
         "Genki Native", "International health", f"People {longstay} who are 55 or younger when they join"),
        (f"https://www.internationalinsurance.com/quote/global-health-plans/?utm_medium=cpl&amp;utm_source={SITE}&amp;a_bid=dedbdc12",
         "International Citizens Insurance", "Broker comparing international health plans", f"People {longstay} for a year or longer"),
    ]
    body = "".join(f'<tr><td><a href="{u}" {{AFF}}>{n}</a></td><td>{t}</td><td>{w}</td></tr>' for u, n, t, w in rows)
    return ('<div class="table-wrap"><table style="min-width:0"><thead><tr><th>Option</th><th>Type</th><th>Suits</th></tr></thead>'
            f'<tbody>{body}</tbody></table></div>')
