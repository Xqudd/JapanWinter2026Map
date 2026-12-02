# JapanMap — Winter 2026–27

Interactive 31-calendar-day itinerary map inspired by [ItalyMap](https://github.com/EmperorRaccoonthe1st/ProvenaseToRenaissance2026Map), independently implemented with MapLibre GL JS and OpenFreeMap. Includes 90 places and 135 schematic connections.

## Open
- GitHub Pages: https://xqudd.github.io/JapanWinter2026Map/ (once enabled and deployed).
- Local: `python3 -m http.server 8765 --directory Src/web`, then visit http://localhost:8765/.
- iPhone: Safari → Share → Add to Home Screen. Load online first. Cached app data and schematic map can work offline; full street maps are not guaranteed.

## Deploy
Settings → Pages → Build and deployment → GitHub Actions. Run the Deploy JapanMap to GitHub Pages workflow if needed. Alternatively select Deploy from a branch → main → /(root); the root entry point redirects to Src/web/.

## Edit
Edit `Src/web/data/itinerary.json`, `locations.json`, and `optional_spots.json`. Run `python3 Src/scripts/build_data.py` to regenerate schematic route connections, then `python3 Src/scripts/validate_data.py`. No API key or backend required.

Dates Dec 11, 2026–Jan 10, 2027 inclusive. Times are local to events; planned and flexible activities are not confirmed reservations. Pins are approximate; lines are straight schematic links, not navigation routes. Use named-place navigation links. Public travel dates and lodging names are visible; do not add booking codes or personal identifiers.

## December 2 update
Updated printed itinerary and Tokyo hotel sequence; Jan 2 tourist information at Busta Shinjuku (TMG holiday closure). Jan 3–7 movable groups: choose a Fuji date in a daily panel, saved locally. Click timeline/day controls, then arrow keys step days; elsewhere arrow keys step through visible itinerary items. Overnight flight arcs appear on both calendar dates, with International Date Line-safe geometry. Coordinates and travel lines remain approximate; do not publish private reservation numbers.
