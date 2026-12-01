# Next Stop Toronto

A buildless, responsive tourism web app with a TTC-inspired schematic, 250 m–3 km distance control, category/free filters, nearby place cards, walking directions, station search, zoom/pan, and a browser-local checklist with visited state and text export.

Serve `dist/` using a static HTTP server. There is no dependency installation or build step.

Data lives in `dist/data.js`. The curated place collection is a starting set, strongest in central Toronto. Coordinates and walking estimates are approximate. Official attraction and TTC source links are available in the app's About dialog. Checklist data stays in localStorage on the visitor's device; no account or backend is required.
