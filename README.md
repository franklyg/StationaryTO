# StationaryTO

A static guide to Toronto’s subway and light rail. Pick a station on Lines 1, 2, 4, 5, or 6, then see live nearby places, today’s events, walking directions from that station, and the TTC’s published fares.

Serve `dist/` with any static host. There is no install step and no build step.

```bash
python3 -m http.server 8765 --directory dist
```

Open http://127.0.0.1:8765/

## Fares

Fare prices and where to buy them are in the Fares panel on the map. The figures follow the [TTC fares and passes](https://www.ttc.ca/Fares-and-passes) page. The TTC does not publish a fare API the browser can call, so the panel quotes the published prices and links back to the TTC and [PRESTO](https://www.prestocard.ca) for anything that changes.

## Deploy on Vercel

`vercel.json` is the project configuration Vercel’s Git integration reads on import:

| Setting | Value |
| --- | --- |
| Framework preset | Other |
| Install command | none |
| Build command | none |
| Output directory | `dist` |
| Environment variables | none |

Places, events, and walking directions are requested in the browser from public APIs, so the deployment does not need secrets.

1. Import this GitHub repository in [Vercel](https://vercel.com/new).
2. Leave the settings above as Vercel fills them in from `vercel.json`.
3. Deploy. Pushes to `main` become production. Every other branch gets a preview URL.

The same project deploys from the command line after `vercel link`:

```bash
npm i -g vercel
vercel link
vercel deploy
vercel deploy --prod
```

Do not commit `.vercel/` or a Vercel token. Details: [Vercel for GitHub](https://vercel.com/docs/deployments/git/vercel-for-github).

## Sources

- Places: Wikipedia geosearch, Wikidata, and OpenStreetMap through Nominatim and Overpass
- Events: Has Things
- Walking directions: Google Maps, starting at the selected station
- Fares: Toronto Transit Commission

StationaryTO is not affiliated with or endorsed by the Toronto Transit Commission. Checklist data stays in the visitor’s browser.

## Maintaining the station pages and guides

The deployed files are already in `dist/`. Edit the station notes in `scripts/station_copy.py`, visitor articles in `scripts/guides.py` and templates in `scripts/build_pages.py`. Python 3 and Node are needed only to regenerate and check the files.

```sh
python3 scripts/build_pages.py
python3 scripts/check_pages.py
```

Check the affected TTC station pages and venue links after a service change or a correction. Verify street directions and platform choices separately from stop counts. Update the article date and the relevant sitemap dates only when the content changes. Record significant corrections on About. Include generated files when committing the changes.

The offline checker tests local links, sitemap coverage, reachability from the map, canonical URLs, route order, neighbouring stops and AdSense script placement. It cannot verify current street conditions, external content or account settings.

## AdSense review

Only the eight individual guides load Auto ads. Keep the map, station notes, directories and informational pages free of ad scripts. The publisher meta tag and ads.txt remain available for verification.

Before requesting a review, check the published [station directory](https://www.stationaryto.com/stations/), [transfer example](https://www.stationaryto.com/guides/ttc-tourist-guide/) and [Line 2 walks](https://www.stationaryto.com/guides/line-2-hidden-gems/) on a phone. Confirm AdSense placement settings and the [certified consent management setup](https://support.google.com/adsense/answer/13554116?hl=en) for the EEA, UK and Switzerland. Google tag defaults alone do not collect consent.

Use Search Console to check indexing and relevant search queries. Compare returning visitors, guide engagement and map exploration events in GA4 over time. Use recurring questions to choose the next correction or field check. Report only observed traffic.

If the review offers a text field, this summary applies after publication.

> StationaryTO helps visitors explore Toronto by transit. We revised 109 station pages with individual wayfinding tips, train directions, stop counts and links to official TTC station details. We corrected fare and route advice and rewrote eight guides around practical trips, including a timed transfer example and four walks between stations. AdSense now loads only on the individual guides. Our About page explains the sources and recent corrections.
