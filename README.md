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
