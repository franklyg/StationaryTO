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
