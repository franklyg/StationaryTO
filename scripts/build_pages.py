#!/usr/bin/env python3
"""Generate crawlable editorial pages into dist/. Deploy stays buildless; commit the output."""
from __future__ import annotations

import json
import subprocess
from html import escape
from pathlib import Path

from guides import GUIDES
from station_copy import COPY

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
BASE = "https://www.stationaryto.com"
PUB = "ca-pub-4828497861843155"
LINES = {
    1: ("Yonge–University", "#f0c020"),
    2: ("Bloor–Danforth", "#009949"),
    4: ("Sheppard", "#b01068"),
    5: ("Eglinton", "#e7792b"),
    6: ("Finch West", "#8c8c8c"),
}

BRAND = """<span class="brandmark"><svg viewBox="0 0 28 28" fill="none" aria-hidden="true"><rect x="6" y="3" width="16" height="19" rx="5" stroke="currentColor" stroke-width="2"/><path d="M7 13h14M10 22l-3 4m11-4 3 4M10 7h8" stroke="currentColor" stroke-width="2"/><circle cx="11" cy="17" r="1.5" fill="currentColor"/><circle cx="17" cy="17" r="1.5" fill="currentColor"/></svg></span>Stationary<span class="toronto">TO</span>"""

NAV = [
    ("/", "Map"),
    ("/stations/", "Stations"),
    ("/guides/", "Guides"),
    ("/about/", "About"),
]


def load_stations():
    code = r"""
const fs=require('fs');
const vm=require('vm');
const c={};
vm.createContext(c);
vm.runInContext(fs.readFileSync('dist/data.js','utf8')+'\nthis.__stations=stations;this.__routes=routes;', c);
const routes={};
for (const [line, list] of Object.entries(c.__routes)) {
  routes[line]=list.map(s=>s.id);
}
console.log(JSON.stringify({stations:c.__stations.map(s=>({id:s.id,name:s.name,lines:s.lines,lat:s.lat,lon:s.lon})),routes}));
"""
    raw = subprocess.check_output(["node", "-e", code], cwd=ROOT)
    return json.loads(raw)


def json_ld(*objs):
    return "\n".join(f'<script type="application/ld+json">\n{json.dumps(obj, ensure_ascii=False)}\n</script>' for obj in objs)


def breadcrumbs(*parts):
    items = [{"@type": "ListItem", "position": i, "name": name, "item": url} for i, (name, url) in enumerate(parts, 1)]
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def layout(title, description, canonical, body, current=None, extra="", crumbs="", ads=False):
    active = ' aria-current="page"'
    nav = "".join(
        f'<a href="{href}"{active if current == href else ""}>{label}</a>'
        for href, label in NAV
    )
    article = f"<article>\n{body}\n</article>"
    inner = f"{crumbs}\n{article}"
    return f"""<!doctype html>
<html lang="en-CA">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#000000">
<meta name="color-scheme" content="dark">
<meta name="google-adsense-account" content="{PUB}">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="sitemap" type="application/xml" href="{BASE}/sitemap.xml">
<meta property="og:site_name" content="StationaryTO">
<meta property="og:type" content="article">
<meta property="og:locale" content="en_CA">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:image" content="{BASE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(description)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;650;700&family=Manrope:wght@400;500;600;650;700;750;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css">
<script src="/analytics.js"></script>
{f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={PUB}" crossorigin="anonymous"></script>' if ads else ''}
{extra}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
<a class="brand" href="/" aria-label="StationaryTO home">{BRAND}</a>
<nav class="site-nav" aria-label="Site">{nav}</nav>
</header>
<main id="main" class="wrap">
{inner}
</main>
<footer class="site-footer">
<div class="wrap">
<a href="/about/">About</a>
<a href="/guides/">Guides</a>
<a href="/stations/">Stations</a>
<a href="/contact/">Contact</a>
<a href="/privacy/">Privacy</a>
<a href="/terms/">Terms</a>
<a href="/sources/">Sources</a>
<a href="/disclaimer/">Disclaimer</a>
<a href="/ads.txt">ads.txt</a>
<a href="/sitemap.xml">Sitemap</a>
<span>Independent of the TTC. Map data © OpenStreetMap contributors.</span>
</div>
</footer>
</body>
</html>
"""


def write(path: Path, html: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html.rstrip() + "\n", encoding="utf8")


def line_pills(lines):
    bits = []
    for n in lines:
        name, color = LINES[n]
        bits.append(f'<span class="pill"><span class="dot" style="background:{color}"></span>Line {n} {escape(name)}</span>')
    return "".join(bits)


def ttc_station_url(sid):
    slug = {
        "queen-s-park": "queens-park-station",
        "york-university": "york-university",
        "aga-khan-park-museum": "Aga-Khan-Park-Museum-Station",
        "jane-finch": "jane-and-finch-station",
        "tmu": "TMU-station",
        "o-connor": "oconnor-station",
    }.get(sid, f"{sid}-station")
    return f"https://www.ttc.ca/subway-stations/{slug}"


def station_link(stop):
    return f'<a href="/stations/{stop["id"]}/">{escape(stop["name"])}</a>'


def directions(station, by_id, routes):
    cards = []
    for line in station["lines"]:
        ids = routes[str(line)]
        i = ids.index(station["id"])
        for onward in (ids[:i][::-1], ids[i+1:]):
            if not onward:
                continue
            end = by_id[onward[-1]]
            first = by_id[onward[0]]
            goal = next((by_id[k] for k in onward if len(by_id[k]["lines"]) > 1), end)
            changes = [str(n) for n in goal["lines"] if n != line]
            count = onward.index(goal["id"]) + 1
            note = "Next stop" if count == 1 else f"{count} stops"
            if changes:
                note += " · Change for Line " + " or ".join(changes)
            else:
                note += " · End of the line"
            intermediate = "" if count == 1 else f'<p>Next stop · {station_link(first)}</p>'
            cards.append(f"""<div class="card">
<strong><span class="dot" style="background:{LINES[line][1]}"></span> Line {line} toward {escape(end['name'])}</strong>
{intermediate}<p>{station_link(goal)}<br><span>{note}</span></p>
</div>""")
    return '<div class="card-grid">' + "".join(cards) + "</div>"


def station_page(station, by_id, routes):
    sid = station["id"]
    area, lede, more, tip = COPY[sid]
    name = station["name"]
    line_text = ", ".join(f"Line {n}" for n in station["lines"])
    title = f"{name} Station · {line_text} · StationaryTO"
    description = f"{name} on {line_text} · {tip}"
    canonical = f"{BASE}/stations/{station['id']}/"
    crumbs = f'<p class="crumbs"><a href="/">Home</a> / <a href="/stations/">Stations</a> / {escape(name)}</p>'
    local_guides = [g for g in GUIDES if f"/stations/{sid}/" in g["body"]]
    related = "".join(f'<li><a href="/guides/{g["slug"]}/">{escape(g["title"])}</a></li>' for g in local_guides)
    if related:
        related = f"<h2>Trips featuring {escape(name)}</h2><ul>{related}</ul>"
    city = "Vaughan" if sid in ("highway-407", "vaughan-metropolitan-centre") else "Toronto"
    ld = {
        "@context": "https://schema.org",
        "@type": "TrainStation",
        "name": f"{name} Station",
        "url": canonical,
        "sameAs": ttc_station_url(sid),
        "description": description,
        "geo": {"@type": "GeoCoordinates", "latitude": station["lat"], "longitude": station["lon"]},
        "containedInPlace": {"@type": "City", "name": city, "addressCountry": "CA"},
    }
    bc = breadcrumbs(("Home", f"{BASE}/"), ("Stations", f"{BASE}/stations/"), (f"{name} Station", canonical))
    body = f"""
<p class="eyebrow">{escape(area)}</p>
<h1>{escape(name)} Station</h1>
<div class="meta-row">{line_pills(station['lines'])}</div>
<p class="lede">{escape(lede)}</p>
<p>{escape(more)}</p>
<h2>Finding your way</h2>
<p>{escape(tip)}</p>
<p><a href="{ttc_station_url(sid)}">TTC station details for {escape(name)}</a> · <a href="https://www.ttc.ca/service-advisories">Service advisories</a></p>
<p><a class="cta" href="/?station={sid}">Explore {escape(name)} on the map</a></p>
<h2>Which direction to take</h2>
<p>Choose the train by its destination. Counts include the stop where you get off and assume regular service.</p>
{directions(station, by_id, routes)}
{related}
<p class="note">See <a href="/guides/ttc-tourist-guide/">how transfers work</a> or <a href="/contact/">suggest a correction</a>.</p>
"""
    return layout(title, description, canonical, body, current="/stations/", extra=json_ld(ld, bc), crumbs=crumbs)


def stations_index(by_id, routes):
    blocks = []
    for n, (name, color) in LINES.items():
        links = "".join(station_link(by_id[sid]) for sid in routes[str(n)])
        blocks.append(f'<h2><span class="dot" style="background:{color};display:inline-block;margin-right:8px"></span>Line {n} {escape(name)}</h2><div class="station-list">{links}</div>')
    body = f"""
<p class="eyebrow">The network</p>
<h1>Toronto stations by line</h1>
<p class="lede">Follow Line 1 from Vaughan through Union to Finch. The other lines run west to east below. Pick a stop for walking tips, train directions and connections.</p>
{''.join(blocks)}
"""
    return layout(
        "TTC subway stations · StationaryTO",
        "Index of Toronto subway and light-rail stations on Lines 1, 2, 4, 5, and 6, with original StationaryTO walking notes for each stop.",
        f"{BASE}/stations/",
        body,
        current="/stations/",
        crumbs='<p class="crumbs"><a href="/">Home</a> / Stations</p>',
    )


def guides_index():
    def teaser(text):
        return text if len(text) <= 160 else text[:157].rsplit(" ", 1)[0] + "…"

    cards = "".join(
        f'<a class="card" href="/guides/{g["slug"]}/"><strong>{escape(g["title"])}</strong><span>{escape(teaser(g["lede"]))}</span></a>'
        for g in GUIDES
    )
    body = f"""
<p class="eyebrow">Toronto by subway</p>
<h1>Guides</h1>
<p class="lede">Start with a ride from Union, plan two days around the lake and the Danforth, or choose a walk with a different station at each end.</p>
<div class="card-grid">{cards}</div>
"""
    return layout(
        "Toronto subway guides · StationaryTO",
        "Original StationaryTO travel guides: how to ride the TTC, which stops to get off at, free walks, food neighbourhoods, and a weekend without a car.",
        f"{BASE}/guides/",
        body,
        current="/guides/",
        crumbs='<p class="crumbs"><a href="/">Home</a> / Guides</p>',
    )


def guide_page(g):
    canonical = f"{BASE}/guides/{g['slug']}/"
    crumbs = f'<p class="crumbs"><a href="/">Home</a> / <a href="/guides/">Guides</a> / {escape(g["title"])}</p>'
    others = "".join(
        f'<a class="card" href="/guides/{o["slug"]}/"><strong>{escape(o["title"])}</strong><span>{escape(o["eyebrow"])}</span></a>'
        for o in GUIDES if o["slug"] != g["slug"]
    )
    ld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": g["title"],
        "dateModified": g["updated"],
        "description": g["description"],
        "inLanguage": "en-CA",
        "author": {"@type": "Organization", "name": "StationaryTO", "url": BASE},
        "publisher": {"@type": "Organization", "name": "StationaryTO", "url": BASE},
        "mainEntityOfPage": canonical,
        "image": f"{BASE}/og.png",
        "about": {"@type": "City", "name": "Toronto"},
    }
    bc = breadcrumbs(("Home", f"{BASE}/"), ("Guides", f"{BASE}/guides/"), (g["title"], canonical))
    body = f"""
<p class="eyebrow">{escape(g["eyebrow"])}</p>
<h1>{escape(g["title"])}</h1>
<p class="lede">{escape(g["lede"])}</p>
<p class="byline">By StationaryTO · Updated <time datetime="{g["updated"]}">{g["updated"]}</time></p>
{g["body"]}
<p class="note">Check <a href="https://www.ttc.ca/service-advisories">TTC service advisories</a> before heading out. <a href="/contact/">Report a change to this guide</a>.</p>
<h2>More guides</h2>
<div class="card-grid">{others}</div>
"""
    return layout(f'{g["title"]} · StationaryTO', g["description"], canonical, body, current="/guides/", extra=json_ld(ld, bc), crumbs=crumbs, ads=True)


def legal_about():
    return """
<p class="eyebrow">Independent</p>
<h1>About StationaryTO</h1>
<p class="lede">StationaryTO is a Toronto tourism guide powered by an interactive subway map. It is not the TTC’s map, a trip planner, or a live service board.</p>
<h2>Choosing a walk</h2>
<p>Start with a place you want to end up. For a skyline view and dinner, for instance, <a href="/stations/broadview/">Broadview</a> puts the Riverdale hill first. Starting at <a href="/stations/chester/">Chester</a> lets you eat along the Danforth before the walk to the view. Our <a href="/guides/line-2-hidden-gems/">Line 2 walks</a> pair stations so you can finish without retracing every block.</p>
<h2>How we put the guides together</h2>
<p>StationaryTO is independent of the TTC. We use the operator’s station descriptions for street access, and count stops along the lines shown on our diagram. The directions highlight the next rail connection or the end of the line. They assume regular service. Walking budgets in the guides are suggestions for planning your day, not timed field tests.</p>
<p>Our neighbourhood recommendations are separate from the map’s live results. The map queries <a href="/sources/">outside services</a> for listings when you explore. Its distances add 25% to a straight line. A ravine, a rail corridor or a single entrance can make the real walk much longer.</p>
<h2>Recent corrections</h2>
<p><time datetime="2026-12-13">13 December 2026</time> · We corrected the <a href="/guides/weekend-itinerary/">ride from Union to Queen</a> to include King, clarified <a href="/guides/ttc-tourist-guide/">when to tap during a transfer</a> and put interchange stations in travel order in the <a href="/stations/">line directory</a>.</p>
<p>Spotted a changed entrance or a misleading direction? <a href="/contact/">Send the page and the correction</a>. For today’s closures, use <a href="https://www.ttc.ca/service-advisories">TTC service advisories</a>.</p>
<p><a class="cta" href="/">Open the map</a><a class="cta secondary" href="/sources/">Data sources</a></p>
"""


def legal_contact():
    return """
<p class="eyebrow">Write</p>
<h1>Contact</h1>
<p class="lede">StationaryTO is a small independent site. For corrections or licensing questions, use our public GitHub issue tracker. A GitHub account is required.</p>
<p><a class="cta" href="https://github.com/franklyg/StationaryTO/issues">Open an issue on GitHub</a></p>
<p>Include the page URL, what changed, when you noticed it and a public source if available. Leave out personal information and travel records. Do not send transit emergency reports here. For service, safety, or lost property, use the TTC. For police or medical emergencies in Toronto, call 911.</p>
<p>There is no telephone support line and no in-station kiosk. Advertising inquiries can use the same GitHub issue tracker with a subject that starts with “Advertising”.</p>
"""


def legal_privacy():
    return f"""
<p class="eyebrow">Your data</p>
<h1>Privacy policy</h1>
<p class="lede">This policy describes what StationaryTO collects in a browser, what Google and other vendors may collect, and what never leaves your device.</p>
<p>Last updated 13 December 2026.</p>
<h2>Who we are</h2>
<p>StationaryTO is an independent website at {BASE}. It is not operated by the Toronto Transit Commission. Contact: <a href="/contact/">Contact</a>.</p>
<h2>What the site stores on your device</h2>
<p>The exploration checklist is saved in this browser with local storage. It is not sent to StationaryTO. Clearing the site data deletes it. The map also remembers interface state in the usual way a static page does, in memory, until you leave.</p>
<h2>Analytics</h2>
<p>Google Analytics 4 (measurement ID G-NK467TX2RP) records page views and a small set of events: opening a station, exploring a station, and opening fares. Google receives page addresses, device and browser information and IP addresses when requests are made. Google may use cookies or similar identifiers. For visitors in the EEA, UK and Switzerland, the Google tag defaults to denying analytics and ad storage, ad user data and ad personalisation. Measurement requests without cookies may still be sent. See the <a href="https://tools.google.com/dlpage/gaoptout">Google Analytics opt-out add-on</a>.</p>
<h2>Advertising</h2>
<p>Only individual visitor guides load the Google AdSense script (publisher {PUB}). If ads are served, Google and its advertising partners may place or read cookies, use web beacons and collect IP addresses, browser information and device identifiers to deliver and measure advertising, limit repetition, prevent fraud and personalise ads where permitted. Prior visits to this and other sites can influence those ads.</p>
<p>Read <a href="https://policies.google.com/technologies/partner-sites">how Google uses data from partner sites</a>. You can manage personalised advertising in <a href="https://myadcenter.google.com/">My Ad Center</a> and manage or delete cookies in your browser.</p>
<h2>Third-party requests from the map</h2>
<p>When you explore a station, your browser requests data from Wikipedia, Wikidata, OpenStreetMap Nominatim, Overpass mirrors, and Has Things. Those operators receive your IP address and the station coordinates needed to answer the query. StationaryTO does not sit in the middle of those calls and does not keep a server-side log of them.</p>
<p>Walking links open Google Maps or Apple Maps, which then follow those companies’ policies.</p>
<h2>What we do not collect</h2>
<p>There is no StationaryTO account, no mailing list form, and no payment processed on this site. We do not ask for your name, address, or transit card number.</p>
<h2>Children</h2>
<p>The site is a general audience tourism guide. It is not directed at children under 13.</p>
<h2>Changes</h2>
<p>If this policy changes in a material way, the date at the top of the page will change.</p>
"""


def legal_terms():
    return """
<p class="eyebrow">Using the site</p>
<h1>Terms of use</h1>
<p>By using StationaryTO you agree to these terms. If you do not agree, do not use the site.</p>
<h2>Independence and no affiliation</h2>
<p>StationaryTO is an independent tourism guide. It is not affiliated with, endorsed by, or part of the Toronto Transit Commission, Metrolinx, PRESTO, or the City of Toronto. Names of stations, lines, and fares are used descriptively so you can ride. They remain those organisations’ names.</p>
<h2>Not a service board</h2>
<p>The diagram is schematic and not to scale. It is not a trip planner, an accessibility guarantee, or a live delay feed. Elevators fail. Trains skip stops. Confirm service on the TTC’s own channels before you travel.</p>
<h2>Fares</h2>
<p>Fare figures are quoted from the TTC’s published pages and can change. They are not an offer of carriage by StationaryTO.</p>
<h2>User content on your device</h2>
<p>The checklist is yours and stays in the browser. Do not rely on it as a backup.</p>
<h2>Acceptable use</h2>
<p>Do not scrape the live map in a way that abuses Wikipedia, OpenStreetMap, or Has Things. Do not impersonate the TTC. Do not attempt to break the site.</p>
<h2>Disclaimer</h2>
<p>The site is provided as is. Original pages can be wrong. Third-party listings can be wrong. Walking estimates are estimates. You are responsible for how you travel.</p>
<p>Ontario law governs these terms. The contact page is the place to write.</p>
"""


def legal_sources():
    return """
<p class="eyebrow">Attribution</p>
<h1>Data sources, licences, and disclaimer</h1>
<p class="lede">StationaryTO combines original writing with live public data. Commercial use of that data depends on following each source’s licence, which is why this page exists.</p>
<h2>Original work</h2>
<p>The schematic map geometry, the interface, and the station and guide prose on this domain are original StationaryTO work. They are not the TTC’s map artwork and not a copy of Wikipedia articles.</p>
<h2>OpenStreetMap</h2>
<p>Map-adjacent place results may include OpenStreetMap data. OpenStreetMap data is available under the Open Database Licence. You must credit OpenStreetMap contributors if you reuse that data. See <a href="https://www.openstreetmap.org/copyright">openstreetmap.org/copyright</a>.</p>
<p>Nominatim and Overpass are used as query services. Their operators’ usage policies apply to the live map. Do not point a scraper at those endpoints through this site.</p>
<h2>Wikipedia and Wikidata</h2>
<p>Nearby encyclopaedia results come from the Wikipedia geosearch API and Wikidata. Wikipedia text is typically available under CC BY-SA; the live cards quote short source snippets and link to the article. Wikimedia images, when a source provides one, carry their own licences. StationaryTO does not claim those images.</p>
<h2>Has Things</h2>
<p>Today’s events load from Has Things (hasthings.com). That feed is credited on the map. Reuse of event data must follow Has Things’ terms and the Open Database Licence where they say it applies.</p>
<h2>TTC and PRESTO</h2>
<p>Each station page links to the TTC’s own station description for entrances and platform information. We calculate the next stop and the number of stops to the next rail interchange or terminal from the station order in our map. Compare with <a href="https://www.ttc.ca/routes-and-schedules">TTC routes and maps</a>. The operator publishes <a href="https://www.ttc.ca/Fares-and-passes">fares and transfer rules</a> separately.</p>
<p><strong>Disclaimer:</strong> StationaryTO is not affiliated with or endorsed by the Toronto Transit Commission, Metrolinx, or PRESTO. The full statement is on the <a href="/disclaimer/">disclaimer</a> page.</p>
<h2>Google and Apple maps</h2>
<p>Walking and “open in maps” links hand you to Google Maps or Apple Maps. Those apps then apply their own terms.</p>
<h2>Advertising</h2>
<p>Individual guides may show Google AdSense ads. See the <a href="/privacy/">privacy policy</a> and <a href="/ads.txt">ads.txt</a>.</p>
"""


def legal_disclaimer():
    return """
<p class="eyebrow">Independent</p>
<h1>Disclaimer</h1>
<p class="lede">StationaryTO is not affiliated with, endorsed by, sponsored by, or part of the Toronto Transit Commission, Metrolinx, PRESTO, or the City of Toronto.</p>
<p>Station names, line numbers, and fare prices appear here so a visitor can ride. They remain those organisations’ names and published facts. This site does not reproduce official TTC map artwork, logos, or wayfinding posters, and it does not sell tickets.</p>
<p>The diagram is schematic and not to scale. It is not a trip planner, an accessibility guarantee, or a live delay or elevator feed. Confirm service, station access, and fares on the TTC’s own channels before you travel.</p>
<p>Places and events on the live map come from third-party sources and can be wrong, incomplete, or out of date. Original station pages and guides are StationaryTO’s opinions about public geography. They are not TTC advice.</p>
<p>For licensing of the data that powers the map, see <a href="/sources/">Sources</a>. For how the site uses cookies and advertising, see the <a href="/privacy/">privacy policy</a>.</p>
<p><a class="cta" href="/sources/">Data sources</a><a class="cta secondary" href="https://www.ttc.ca/routes-and-schedules">TTC service info</a></p>
"""


def sitemap(urls):
    items = []
    for loc, last, freq, pri in urls:
        items.append(f"""  <url>
    <loc>{loc}</loc>
    <lastmod>{last}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{pri}</priority>
  </url>""")
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(items) + "\n</urlset>\n"


def llms(stations):
    station_links = "\n".join(f"- [{s['name']}]({BASE}/stations/{s['id']}/)" for s in stations)
    guide_links = "\n".join(f"- [{g['title']}]({BASE}/guides/{g['slug']}/)" for g in GUIDES)
    return f"""# StationaryTO

> An independent Toronto tourism guide powered by an interactive subway map. Pick a station on Lines 1, 2, 4, 5, or 6 and see live nearby places, today’s events, walking directions from that station, and published TTC fares.

StationaryTO is not the TTC map, a trip planner, or a live service board, and it is not affiliated with or endorsed by the Toronto Transit Commission.

## Pages

- [Map]({BASE}/): Interactive schematic of the current subway and light rail
- [Stations]({BASE}/stations/): Station walking notes, directions and transfer points
- [Guides]({BASE}/guides/): Original visitor guides
- [About]({BASE}/about/)
- [Contact]({BASE}/contact/)
- [Privacy]({BASE}/privacy/)
- [Terms]({BASE}/terms/)
- [Sources]({BASE}/sources/)
- [Disclaimer]({BASE}/disclaimer/)
- [ads.txt]({BASE}/ads.txt)
- [sitemap.xml]({BASE}/sitemap.xml)

## Guides

{guide_links}

## Stations

{station_links}

## What an assistant can rely on

- Lines in the diagram: 1 Yonge–University, 2 Bloor–Danforth, 4 Sheppard, 5 Eglinton, 6 Finch West
- Station pages are original walking notes. Live places still load in the map from Wikipedia geosearch, Wikidata, and OpenStreetMap
- Events load for the current date in Toronto from Has Things
- Walking directions start at the selected station
- Fare prices are the TTC’s published prices, not a live fare API
- The checklist never leaves the browser

## Sources

- [TTC fares and passes](https://www.ttc.ca/Fares-and-passes)
- [PRESTO](https://www.prestocard.ca)
- [OpenStreetMap copyright](https://www.openstreetmap.org/copyright)
"""


def main():
    data = load_stations()
    stations = data["stations"]
    routes = data["routes"]
    by_id = {s["id"]: s for s in stations}
    missing = [s["id"] for s in stations if s["id"] not in COPY]
    extra = [k for k in COPY if k not in by_id]
    if missing or extra:
        raise SystemExit(f"copy mismatch missing={missing} extra={extra}")

    write(DIST / "stations" / "index.html", stations_index(by_id, routes))
    for s in stations:
        write(DIST / "stations" / s["id"] / "index.html", station_page(s, by_id, routes))

    write(DIST / "guides" / "index.html", guides_index())
    for g in GUIDES:
        write(DIST / "guides" / g["slug"] / "index.html", guide_page(g))

    pages = [
        ("about", "About StationaryTO", "StationaryTO is an independent Toronto tourism guide powered by an interactive subway map of Lines 1, 2, 4, 5, and 6.", legal_about(), "/about/"),
        ("contact", "Contact StationaryTO", "How to reach StationaryTO for corrections, licensing, or advertising questions.", legal_contact(), "/contact/"),
        ("privacy", "Privacy policy · StationaryTO", "How StationaryTO uses Google Analytics, Google AdSense, local storage, and live map APIs.", legal_privacy(), "/privacy/"),
        ("terms", "Terms of use · StationaryTO", "Terms for using StationaryTO, including independence from the TTC and limits of the schematic map.", legal_terms(), "/terms/"),
        ("sources", "Sources, licences, and TTC disclaimer · StationaryTO", "OpenStreetMap, Wikipedia, Has Things, and TTC attribution for StationaryTO, plus a no-affiliation disclaimer.", legal_sources(), "/sources/"),
        ("disclaimer", "Disclaimer · StationaryTO", "StationaryTO is not affiliated with or endorsed by the Toronto Transit Commission, Metrolinx, or PRESTO.", legal_disclaimer(), "/disclaimer/"),
    ]
    for slug, title, desc, body, current in pages:
        crumbs = f'<p class="crumbs"><a href="/">Home</a> / {escape(title.split(" ·")[0])}</p>'
        write(DIST / slug / "index.html", layout(title, desc, f"{BASE}{current}", body, current=current, crumbs=crumbs))

    urls = [
        (f"{BASE}/", "2026-12-13", "weekly", "1.0"),
        (f"{BASE}/stations/", "2026-12-13", "weekly", "0.9"),
        (f"{BASE}/guides/", "2026-12-13", "weekly", "0.9"),
    ]
    for s in stations:
        urls.append((f"{BASE}/stations/{s['id']}/", "2026-12-13", "monthly", "0.7"))
    for g in GUIDES:
        urls.append((f"{BASE}/guides/{g['slug']}/", g["updated"], "monthly", "0.8"))
    for slug in ("about", "contact", "privacy", "terms", "sources", "disclaimer"):
        updated = "2026-12-03" if slug in ("terms", "disclaimer") else "2026-12-13"
        urls.append((f"{BASE}/{slug}/", updated, "yearly", "0.5"))
    (DIST / "sitemap.xml").write_text(sitemap(urls), encoding="utf8")
    (DIST / "llms.txt").write_text(llms(stations), encoding="utf8")
    (DIST / "llm.txt").write_text(
        f"# StationaryTO\n\n> Independent Toronto tourism guide powered by an interactive subway map.\n\nThe fuller index is {BASE}/llms.txt.\n\nMap: {BASE}/\nStations: {BASE}/stations/\nGuides: {BASE}/guides/\nPrivacy: {BASE}/privacy/\nSources: {BASE}/sources/\nads.txt: {BASE}/ads.txt\nSitemap: {BASE}/sitemap.xml\n",
        encoding="utf8",
    )
    print(f"wrote {len(stations)} station pages, {len(GUIDES)} guides, legal pages, sitemap")


if __name__ == "__main__":
    main()
