# geo-dialogue-series-2027-graphics

This repository holds the graphics and branding for the **GEO Data and Knowledge Dialogue Series 2027**: *Advancing Data and Knowledge Management for Earth Intelligence*. The subtitle is *From principles and strategies to future-ready practices*.

The design follows the GEO brand guidelines. The palette is:
- Pantone 5493 C `#71ACB2`
- Pantone 286 C `#0060A9`
- Pantone 562 C `#008B7B`

plus their 30 % tints. The active direction is **Option B (Earth and data sources)**. Option A is archived.

## Contents

| Folder | What it holds |
|---|---|
| `slides/` | Option B slide deck as PPTX (editable) and PDF, with Raleway embedded |
| `graphics/` | Option B key visuals: `optb-*.svg` (generic, wide, square, one per dialogue D1–D4) and the GEO wordmark. `motif-*.svg` is the **archived Option A** |
| `logo/dk-wg-no-head/` | D&K Working Group logo without the head: horizontal and stacked, colour and white |
| `icons/dialogue-style/` | 16 line icons in the series palette (SVG and PNG at 1200 px), with an overview sheet |
| `icons/dmp-style-ring/` | 10 icons in the GEO DMP icon style with a blue ring (SVG and 600 px PNG), with a comparison sheet |
| `icons/dmp-style-no-ring/` | The same 10 DMP-style icons without the ring (SVG and PNG), with an overview sheet |
| `icons/previews/` | Preview images of the Argo float and research vessel icons |
| `design-canvas/` | HTML design pages: brand sheet, the key visual for each dialogue, social square |
| `scripts/` | Python and Node scripts that generated the SVGs, the PNGs and the PPTX |
| `notes/` | Archive notes: index, template, and `GEO-Dialogue-Series-2027/icons.md` with decisions, open items and Canva media IDs |

## Canva

The editable deck is in Canva as "GEO Data and Knowledge Dialogue Series 2027":
- pages 1–6: slides
- page 8: icon set
- pages 9–10: current icons next to their DMP-style versions
- page 12: DMP-style icons with and without the ring

## Regenerating

The scripts in `scripts/` were run in a working folder during the design session. They contain absolute paths from that setup, so adjust the paths before running them.

- `icons.py`, `argo.py`, `vessel.py` and `dmp_icons.py` write raw SVGs.
- `icons_fin.js` crops the SVGs and exports SVG and PNG (`node icons_fin.js <rawdir> <outdir>`).
- `render_png.js` renders square PNGs (`node render_png.js <svgdir> <pngdir> 600`).
- `build_pptx.py` builds the deck with `python-pptx`.

The JS scripts need Node with Playwright (Chromium).
