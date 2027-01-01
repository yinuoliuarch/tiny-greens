# Tiny Greens

See how much sun each corner of a community garden gets, and what to plant there. A hand-drawn web map of 38 gardens in New York's East Village.

- Pick a garden, tap the soil, and see the plants that suit that spot in the chosen month.
- Drag the sun to watch the shadows move through the day.
- Keep plants in a plan and save it as a planting calendar.

Sunlight is worked out in the browser from building heights. Shade from trees is not included.

## Files
- `index.html` the page, built from `src/`. Run `python3 src/build.py` after a change.
- `src/page.html` the page without its data, `src/data.json` gardens, blocks and building heights
- `src/worker.js` a Cloudflare Worker that passes questions to Gemini and keeps the key private
- `heat/` **Gardens & Heat**, the earlier map of community gardens and heat vulnerability across the city

## Run locally
```
python3 -m http.server
```
then open http://localhost:8000

## Gardens & Heat
Built with MapLibre GL JS. Static, no build step.
- Community gardens: archived GreenThumb, July 2026
- Heat Vulnerability Index: NYC Health, 2020 NTA geography
- Open space: NYC Planimetric Database
- Basemap: Esri World Dark Gray Canvas (© Esri, HERE, Garmin, © OpenStreetMap contributors)

`heat/prepare_data.py` and `heat/prepare_open_space.mjs` generate the files in `heat/data/`.

## Tree shade

Trees come from the USGS laser scan of New York City (`usgs-lidar-public/NY_NewYorkCity`, flown in March and April 2014 over these gardens).

    pip install numpy laspy lazrs scipy scikit-image matplotlib
    python3 src/fetch_laser_scan.py        # points within 50 m of each garden, into laser/
    python3 src/trees_from_laser_scan.py   # one circle and height per tree, into src/data.json
    python3 src/build.py

- A tree is anything above 3 m, outside the building outlines, where one laser pulse often comes back more than once.
- Light passes under the lowest quarter of a tree. Crowns let 3% of direct sun through in leaf (the SOLWEIG default). April (40%) and May (10%) are assumptions, not measurements.
- Trees planted, grown or cut since 2014 are not in the data.
