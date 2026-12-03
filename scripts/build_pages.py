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


def ad_region():
    return """<div class="ad-region" aria-label="Advertisement">
<p class="ad-label">Advertisement</p>
</div>"""


def json_ld(*objs):
    return "\n".join(f'<script type="application/ld+json">\n{json.dumps(obj, ensure_ascii=False)}\n</script>' for obj in objs)


def breadcrumbs(*parts):
    items = [{"@type": "ListItem", "position": i, "name": name, "item": url} for i, (name, url) in enumerate(parts, 1)]
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def layout(title, description, canonical, body, current=None, extra="", crumbs="", ads=True):
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if current==href else ""}>{label}</a>'
        for href, label in NAV
    )
    article = f"<article>\n{body}\n</article>"
    if ads:
        article = f"""<div class="page">
{article}
<aside class="rail">{ad_region()}</aside>
</div>"""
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
<main id="main" class="wrap{' wide' if ads else ''}">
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


def neighbours(station, routes):
    found = []
    for line in station["lines"]:
        ids = routes[str(line)]
        i = ids.index(station["id"])
        if i > 0:
            found.append((line, "West / northbound toward", ids[i - 1]))
        if i < len(ids) - 1:
            found.append((line, "East / southbound toward", ids[i + 1]))
    return found


def station_page(station, by_id, routes):
    copy = COPY[station["id"]]
    area, lede, more, tip = copy
    name = station["name"]
    line_text = ", ".join(f"Line {n}" for n in station["lines"])
    title = f"{name} Station · {line_text} · StationaryTO"
    description = f"Original walking notes for {name} Station on the TTC {line_text}. Neighbourhood context from StationaryTO, plus a live map of places around the stop."
    canonical = f"{BASE}/stations/{station['id']}/"
    crumbs = f'<p class="crumbs"><a href="/">Home</a> / <a href="/stations/">Stations</a> / {escape(name)}</p>'
    adj = []
    seen = set()
    for line, label, sid in neighbours(station, routes):
        if sid in seen:
            continue
        seen.add(sid)
        other = by_id[sid]
        adj.append(f'<a href="/stations/{sid}/">{escape(other["name"])} <span>Line {line}</span></a>')
    geo = ""
    if station.get("lat") is not None:
        geo = f'<p class="lede" style="font-size:16px;color:#cfcfcf">Approximate coordinates {station["lat"]}, {station["lon"]}. Distances on the live map use a walking allowance, not a routed path.</p>'
    ld = {
        "@context": "https://schema.org",
        "@type": "TrainStation",
        "name": f"{name} Station",
        "url": canonical,
        "isAccessibleForFree": True,
        "description": description,
        "geo": {"@type": "GeoCoordinates", "latitude": station["lat"], "longitude": station["lon"]},
        "containedInPlace": {"@type": "City", "name": "Toronto", "addressCountry": "CA"},
    }
    bc = breadcrumbs(("Home", f"{BASE}/"), ("Stations", f"{BASE}/stations/"), (f"{name} Station", canonical))
    body = f"""
<p class="eyebrow">{escape(area)}</p>
<h1>{escape(name)} Station</h1>
<div class="meta-row">{line_pills(station['lines'])}</div>
<p class="lede">{escape(lede)}</p>
{ad_region()}
<p>{escape(more)}</p>
<p>{escape(tip)}</p>
{geo}
<p><a class="cta" href="/?station={escape(station['id'])}">Explore live places around {escape(name)}</a>
<a class="cta secondary" href="/guides/ttc-tourist-guide/">How to ride as a visitor</a></p>
<h2>Nearby stations</h2>
<div class="station-list">{''.join(adj)}</div>
<p class="note">This page is original StationaryTO writing about public geography. Cafes, hours, and today’s events are not copied from Wikipedia. They load live when you open the map. StationaryTO is not affiliated with or endorsed by the Toronto Transit Commission. Fares are the TTC’s published prices.</p>
"""
    return layout(title, description, canonical, body, current="/stations/", extra=json_ld(ld, bc), crumbs=crumbs)


def stations_index(stations):
    groups = {n: [] for n in LINES}
    for s in stations:
        for n in s["lines"]:
            groups[n].append(s)
    blocks = []
    for n, (name, color) in LINES.items():
        links = "".join(f'<a href="/stations/{s["id"]}/">{escape(s["name"])}</a>' for s in groups[n])
        blocks.append(f'<h2><span class="dot" style="background:{color};display:inline-block;margin-right:8px"></span>Line {n} {escape(name)}</h2><div class="station-list">{links}</div>')
    body = f"""
<p class="eyebrow">The network</p>
<h1>Every station, as a page</h1>
<p class="lede">Each stop on Lines 1, 2, 4, 5, and 6 has its own URL, with original walking notes. The interactive map remains the place for live nearby listings.</p>
{ad_region()}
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
<p class="lede">Original notes for visitors who want the TTC to do some of the work. The map stays for live places. These pages stay for judgment.</p>
{ad_region()}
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
{ad_region()}
{g["body"]}
{ad_region()}
<h2>More guides</h2>
<div class="card-grid">{others}</div>
<p class="note">Original StationaryTO writing. Not a TTC publication. Service changes belong on <a href="https://www.ttc.ca/routes-and-schedules">the TTC’s own pages</a>.</p>
"""
    return layout(f'{g["title"]} · StationaryTO', g["description"], canonical, body, current="/guides/", extra=json_ld(ld, bc), crumbs=crumbs)


def legal_about():
    return """
<p class="eyebrow">Independent</p>
<h1>About StationaryTO</h1>
<p class="lede">StationaryTO is a Toronto tourism guide powered by an interactive subway map. It is not the TTC’s map, a trip planner, or a live service board.</p>
{ad}
<p>The project started as a way to pick a station on Lines 1, 2, 4, 5, and 6 and see what is actually around it. The diagram is original. Station names stay in the stops list and on hover, because this is not a reproduction of the official map artwork.</p>
<p>When you explore a stop on the map, nearby places load at that moment from Wikipedia’s geosearch, Wikidata, and OpenStreetMap through Nominatim and Overpass. Events load for today’s date in Toronto from Has Things. Walking directions start at the station you picked. None of that is a frozen brochure.</p>
<p>These station and guide pages exist so the same idea can be read and indexed without running the map. They are original writing about public geography, neighbourhoods, and how a visitor might tap on. They are not copied listings.</p>
<p>StationaryTO is not affiliated with or endorsed by the Toronto Transit Commission. Fares quoted in the map’s Fares panel follow the TTC’s published prices and link back to the TTC and PRESTO.</p>
<p><a class="cta" href="/">Open the map</a><a class="cta secondary" href="/sources/">Data sources</a></p>
""".format(ad=ad_region())


def legal_contact():
    return """
<p class="eyebrow">Write</p>
<h1>Contact</h1>
<p class="lede">StationaryTO is a small independent site. The public place to file a correction, a licensing question, or a problem with a page is the GitHub repository.</p>
<p><a class="cta" href="https://github.com/franklyg/StationaryTO/issues">Open an issue on GitHub</a></p>
<p>Please include the page URL. Do not send transit emergency reports here. For service, safety, or lost property, use the TTC. For police or medical emergencies in Toronto, call 911.</p>
<p>There is no telephone support line and no in-station kiosk. Advertising inquiries can use the same GitHub issue tracker with a subject that starts with “Advertising”.</p>
"""


def legal_privacy():
    return f"""
<p class="eyebrow">Your data</p>
<h1>Privacy policy</h1>
<p class="lede">This policy describes what StationaryTO collects in a browser, what Google and other vendors may collect, and what never leaves your device.</p>
<p>Last updated 3 December 2026.</p>
<h2>Who we are</h2>
<p>StationaryTO is an independent website at {BASE}. It is not operated by the Toronto Transit Commission. Contact: <a href="/contact/">Contact</a>.</p>
<h2>What the site stores on your device</h2>
<p>The exploration checklist is saved in this browser with local storage. It is not sent to StationaryTO. Clearing the site data deletes it. The map also remembers interface state in the usual way a static page does, in memory, until you leave.</p>
<h2>Analytics</h2>
<p>Google Analytics 4 (measurement ID G-NK467TX2RP) records page views and a small set of events: opening a station, exploring a station, and opening fares. Google may use cookies or similar identifiers. You can block this with a browser or OS tracking control, or with Google’s own ads and analytics settings.</p>
<h2>Advertising</h2>
<p>Google AdSense (publisher {PUB}) serves ads on this site. Google uses cookies and advertising identifiers to measure ads and, where allowed, to personalise them. Ads may appear in labelled advertisement regions on guides and station pages. The interactive map does not place ads on station controls, empty search results, or the checklist screen.</p>
<p>Google’s advertising technologies, including cookies, device identifiers, and similar data, are described in Google’s privacy policy and ad settings. You can opt out of personalised Google ads at Google’s ads settings pages. We use Google’s consent defaults in the site script so analytics and ads storage can run; if you use a browser that sends Global Privacy Control or similar signals, your browser may further restrict vendors.</p>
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
{ad}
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
<p>Station names, line numbers, and fare prices are facts published by the TTC and PRESTO. StationaryTO quotes them so a visitor can ride. It does not reproduce official map artwork, logos, or wayfinding posters. Service information belongs on <a href="https://www.ttc.ca/routes-and-schedules">ttc.ca</a>.</p>
<p><strong>Disclaimer:</strong> StationaryTO is not affiliated with or endorsed by the Toronto Transit Commission, Metrolinx, or PRESTO. The full statement is on the <a href="/disclaimer/">disclaimer</a> page.</p>
<h2>Google and Apple maps</h2>
<p>Walking and “open in maps” links hand you to Google Maps or Apple Maps. Those apps then apply their own terms.</p>
<h2>Advertising</h2>
<p>Ads are served by Google AdSense. See the <a href="/privacy/">privacy policy</a> and <a href="/ads.txt">ads.txt</a>.</p>
""".format(ad=ad_region())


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
- [Stations]({BASE}/stations/): Index of crawlable station pages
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

    write(DIST / "stations" / "index.html", stations_index(stations))
    for s in stations:
        write(DIST / "stations" / s["id"] / "index.html", station_page(s, by_id, routes))

    write(DIST / "guides" / "index.html", guides_index())
    for g in GUIDES:
        write(DIST / "guides" / g["slug"] / "index.html", guide_page(g))

    pages = [
        ("about", "About StationaryTO", "StationaryTO is an independent Toronto tourism guide powered by an interactive subway map of Lines 1, 2, 4, 5, and 6.", legal_about(), "/about/", True),
        ("contact", "Contact StationaryTO", "How to reach StationaryTO for corrections, licensing, or advertising questions.", legal_contact(), "/contact/", False),
        ("privacy", "Privacy policy · StationaryTO", "How StationaryTO uses Google Analytics, Google AdSense, local storage, and live map APIs.", legal_privacy(), "/privacy/", False),
        ("terms", "Terms of use · StationaryTO", "Terms for using StationaryTO, including independence from the TTC and limits of the schematic map.", legal_terms(), "/terms/", False),
        ("sources", "Sources, licences, and TTC disclaimer · StationaryTO", "OpenStreetMap, Wikipedia, Has Things, and TTC attribution for StationaryTO, plus a no-affiliation disclaimer.", legal_sources(), "/sources/", True),
        ("disclaimer", "Disclaimer · StationaryTO", "StationaryTO is not affiliated with or endorsed by the Toronto Transit Commission, Metrolinx, or PRESTO.", legal_disclaimer(), "/disclaimer/", False),
    ]
    for slug, title, desc, body, current, ads in pages:
        crumbs = f'<p class="crumbs"><a href="/">Home</a> / {escape(title.split(" ·")[0])}</p>'
        write(DIST / slug / "index.html", layout(title, desc, f"{BASE}{current}", body, current=current, crumbs=crumbs, ads=ads))

    urls = [
        (f"{BASE}/", "2026-12-03", "weekly", "1.0"),
        (f"{BASE}/stations/", "2026-12-03", "weekly", "0.9"),
        (f"{BASE}/guides/", "2026-12-03", "weekly", "0.9"),
    ]
    for s in stations:
        urls.append((f"{BASE}/stations/{s['id']}/", "2026-12-03", "monthly", "0.7"))
    for g in GUIDES:
        urls.append((f"{BASE}/guides/{g['slug']}/", "2026-12-03", "monthly", "0.8"))
    for slug in ("about", "contact", "privacy", "terms", "sources", "disclaimer"):
        urls.append((f"{BASE}/{slug}/", "2026-12-03", "yearly", "0.5"))
    (DIST / "sitemap.xml").write_text(sitemap(urls), encoding="utf8")
    (DIST / "llms.txt").write_text(llms(stations), encoding="utf8")
    (DIST / "llm.txt").write_text(
        f"# StationaryTO\n\n> Independent Toronto tourism guide powered by an interactive subway map.\n\nThe fuller index is {BASE}/llms.txt.\n\nMap: {BASE}/\nStations: {BASE}/stations/\nGuides: {BASE}/guides/\nPrivacy: {BASE}/privacy/\nSources: {BASE}/sources/\nads.txt: {BASE}/ads.txt\nSitemap: {BASE}/sitemap.xml\n",
        encoding="utf8",
    )
    print(f"wrote {len(stations)} station pages, {len(GUIDES)} guides, legal pages, sitemap")


if __name__ == "__main__":
    main()
