# Next Stop Toronto

A buildless, responsive tourism web app with a black TTC-style full-screen schematic, transparent header, station hover/focus/tap previews with an Explore action, animated station zoom, and a sliding nearby-places panel. On mobile the panel slides up as a sheet.

Includes 109 stations, 47 curated places, 250 m–3 km distance control, multiple interest filters, free-place filtering, walking directions, station search, zoom/pan, and a browser-local checklist with visited state and text export.

Serve `dist/` using a static HTTP server. No dependencies or build step.

Data lives in `dist/data.js`. Coordinates and walking estimates are approximate. Official attraction and TTC source links are available in the app's About dialog. Checklist data stays in localStorage on the visitor's device.
