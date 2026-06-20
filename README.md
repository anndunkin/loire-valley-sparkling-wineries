# Loire Valley Sparkling Wineries & Travel Brief

A small travel-research project covering nine sparkling-wine producers, twenty-five highly rated nearby restaurants, and one featured hotel across the Saumur, Amboise, Vouvray, Rochecorbon, Chançay and Tours area of the Loire Valley.

## Contents

| Path | What it is |
| --- | --- |
| `winery_map/index.html` | Self-contained interactive Leaflet map. Nine winery pins (round dots, colored by AOC), twenty-five restaurant pins (square fork icons, colored by Michelin tier), and one hotel pin (gold diamond). Layer toggle in the top-right turns each category on or off. |
| `loire_winery_restaurant_brief.pdf` | Ten-page travel brief: cover and stats, geographic overview, full winery cards (visit hours, tasting prices, flagship cuvées, food pairings), restaurant tables grouped by region, planning notes, and the featured hotel. |
| `build_pdf.py` | The ReportLab script that regenerates the PDF from scratch. Downloads DM Sans (headings) and Inter (body) from Google Fonts at runtime and embeds them. Letter page size, 0.7" margins. |
| `wineries.json` | Source list of the nine wineries with coordinates, AOC region, and website. |
| `restaurants_to_geocode.py` | Helper script that takes the restaurant markdown notes and produces `restaurants_geocoded.json` via Nominatim. |
| `restaurants_geocoded.json` | Geocoded coordinates for the 25 restaurants used by the map. |
| `saumur_restaurants.md`, `amboise_restaurants.md`, `vouvray_restaurants.md` | Per-region research notes: Michelin / Gault & Millau / TripAdvisor ratings, addresses, signature dishes, and source URLs. |
| `winery_restaurants.md` | On-site dining and tasting notes at each winery (rooftop tastings, troglodyte lunches, summer events, etc.). |

## Wineries covered

- **Saumur:** Bouvet-Ladubay, Ackerman, Langlois-Château
- **Amboise:** Caves Ambacia
- **Chançay:** Caves Cathelineau
- **Vouvray:** Domaine Huet, Domaine Freslier
- **Rochecorbon:** Marc Brédif, Bourillon Dorléans

## Hotel

- **Château Louise de La Vallière** — 37380 Reugny. Five-star Relais & Châteaux, twenty rooms, 16-ha park, restaurant L'Amphitryon (chef Jeffrey Pestana), champagne bar Le Saint-Évremond, Spa La Rosée. From ~€340/night. <https://www.chateaulouise.com/en/>

## Regenerating the PDF

```bash
python build_pdf.py
```

The script writes `loire_winery_restaurant_brief.pdf` next to itself. It needs network access on first run to fetch the Google Fonts TTFs into `/tmp/fonts/`.

## Opening the map

The map is a single self-contained HTML file — no build step. Open `winery_map/index.html` in any modern browser. Tiles are pulled from OpenStreetMap at runtime, so you need an internet connection.

## Sources

Ratings verified against the Michelin Guide (guide.michelin.com), Gault & Millau (fr.gaultmillau.com), TripAdvisor, and the Anjou-Loire-Valley and Touraine Val de Loire tourism boards in June 2026. Each winery's hours, tasting prices and dining offerings are taken from the producer's own website. Confirm directly before traveling — seasonal hours and Michelin status change annually.

---

Compiled by Perplexity Computer · June 2026
