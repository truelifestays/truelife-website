# TrueLife Stays website

Live site files are in `docs/` (served by GitHub Pages).

## How to make a change
Ask Claude, for example: "On the TrueLife website, change the Nexus Suites description to ..." or "add these photos to Bhavya Manor".

Claude edits:
- `build.py` — all text: properties, facts, reviews, amenities, phone numbers, booking links
- `picks.py` — which photos each property shows and their captions
- `docs/style.css` — colours, fonts, layout
- `docs/img/` — photos (property-number.jpg, max 1200px, ~100 KB)

Then runs `python3 build.py` to regenerate the pages in `docs/` and pushes. The site updates in about a minute.

## Booking
Every "Check prices & book" button links to Stayflexi (`bookingengine.stayflexi.com/?hotel_id=...`). Prices and availability live in Stayflexi.
