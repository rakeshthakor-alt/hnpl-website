# Hinduja National Power — website concept

Static four-page site: `index.html`, `project.html`, `investors.html`, `contact.html`.
The pages are plain HTML: serve the repository root with any static server
(for example `python3 -m http.server`) or host it on GitHub Pages as is.

- `css/main.css`: the whole design system and page styles
- `js/main.js`: motion and interaction (page modules picked by `<body data-page>`)
- `js/vendor/`: GSAP 3.15 + ScrollTrigger and Lenis, bundled locally (no CDN)
- `assets/img/`: photos, 1600 px and 900 px WebP per photo spot
- `tools/`: the page builder, page bodies and photo pipeline (see "Editing" below)
- Fonts: Archivo, Newsreader, Hanken Grotesk and IBM Plex Mono, via Google Fonts

## Editing
The four pages are generated: edit the sources, then rebuild.
- Page content: `tools/src/home.html`, `project.html`, `investors.html`, `contact.html`
- Shared header, menu, footer and `<head>`: `tools/build.py`
- Styles and motion: `css/main.css` and `js/main.js` (edited directly)

```
python3 tools/build.py
```

Photos: copy a new photo into `tools/photos/`, point its spot at the file in
`tools/manifest.json`, then run `python3 tools/imgproc.py && python3 tools/build.py`.
Needs Python 3 with Pillow (`pip install Pillow`).

## Brand colours
Taken from the HNPCL logo (`assets/brand/hnpcl-logo.png`; the header and footer use the
transparent mark `assets/brand/hnp-mark.png`):
- Navy `#1b3260`: primary colour; deep navy `#0b1a36` for dark sections and text
- Sun yellow `#f7d100`: accent on navy backgrounds
- Bolt red `#b5302f`: accent on light backgrounds, where yellow would be too faint to read
The logo file is small (about 86 px across); replace it with a vector (SVG) or large PNG for sharper rendering.

## Motion
Two modes. **Full** is the complete experience. **Calm** is chosen automatically when the
device asks for reduced motion (Windows: Settings > Accessibility > Visual effects >
Animation effects off; macOS: Accessibility > Display > Reduce motion). Calm still plays
reveals, counters, the menu and page transitions, but drops smooth-scroll, parallax, the
pinned sideways story, cursor effects and endless loops.
Visitors can switch with the "Motion" toggle in the menu and footer, or add `?motion=full`
or `?motion=calm` to the address. The browser console logs the active mode on load.
If the bundled libraries in `js/vendor/` are missing, the site loads the same versions from jsDelivr.

## Content to confirm before launch
The live site could not be read while this was built, so these need checking against company records:
- Unit 1 and Unit 2 commissioning years (timeline, marked with a dotted underline)
- Registered office address and investor-relations email (marked "To be confirmed")
- Investor document titles and PDF links (all `href="#"` placeholders)
- Environmental and CSR descriptions: written as general commitments, not measured figures
- The contact form has no backend yet; it validates and shows a success state only
- Photography: the current photos are free-licensed stand-ins (credited in the footer). Replace them with HNPCL's own photos using the shot list below

## Photo shot list
Each spot has a fixed name. Send a photo for each name (landscape, at least 2000 px wide unless noted);
it is graded, resized to 1600 and 900 px WebP and saved as `assets/img/<name>-1600.webp` and `-900.webp`.

| Name | Where it appears | Ideal subject |
|---|---|---|
| plant-dusk | Home hero; office card on Contact | The whole plant at dusk or night, chimney lit |
| plant-rajpura | Project hero | Wide view of the plant from the coast |
| heritage | Home, Hinduja Group section | People at work: control room or site leadership |
| ship-harbour | Home stage 1; plant explorer "intake" | Coal vessel at berth / unloading |
| plant-raikheda | Home stage 2; explorer "coal yard" | Coal stockyard or conveyors |
| plant-barh | Home stage 3; explorer "boilers" | Boiler house and chimney |
| turbine-hall | Home stage 4; explorer "turbines" | Turbine hall floor |
| pylons | Home stage 5 | Transmission lines leaving the switchyard |
| coast-sunrise | Home photo band; Contact background | The coast at Palavalasa |
| community | Home commitments preview | CSR: health camp, school or village programme |
| control-room, transformers, pumps, substation | Plant explorer | The named equipment |
| gallery-1 … gallery-5 | Project "Inside the station" gallery | Five plant interiors and details |
| port-vizag | Investors photo band | Aerial or wide plant/port view |
| coast-rocks | Project environment section | Shoreline, green belt or sea-water intake |
