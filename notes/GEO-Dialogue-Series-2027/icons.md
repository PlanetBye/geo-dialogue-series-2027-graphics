# GEO Dialogue Series 2027 – icon sets

**Status:** 🟢 active (icon sets ready; DMP style not yet chosen)
**Last updated:** 2026-12-20
**Applies to:** Icons for the GEO Data and Knowledge Dialogue Series 2027 (Option B, Earth and data sources), plus DMP-style variants

## Summary
There are three icon sets, all as SVG and transparent PNG:
1. **Dialogue style:** 16 line icons in the Option B palette.
2. **GEO DMP style with ring:** 10 icons.
3. **GEO DMP style without ring:** the same 10 icons.

All of them are in the Canva deck "GEO Data and Knowledge Dialogue Series 2027". The files are in `GEO_Icons_Archive_2026-12-19.zip`. Open question: which style to use where (the deck or the DMP context).

## Decisions
- **2026-12:** Icons follow the Option B palette:
  - Pantone 5493 C #71ACB2 (teal)
  - Pantone 286 C #0060A9 (blue)
  - Pantone 562 C #008B7B (green)
  - 30 % tints of each: #D4E6E8, #B2CFE5, #B2DCD7
  - Line weight 2.4 with round ends. *Why:* to follow GEO brand guidelines and the colour scheme the user preferred.
- **2026-12:** Added an Argo float and a research vessel in the same style as the satellite and drone, each with and without water/profile. *Why:* to balance the in-situ sources.
- **2026-12-18:** Explored a GEO DMP style:
  - white disc with a blue ring (#005EA9)
  - blue lines with a sage fill (#B3D3CD)
  - only two colours and minimal detail

  The current icons were kept side by side with the new ones. *Why:* so the series can match the GEO DMP icon family.
- **2026-12-18:** In the DMP style, the core node became a hub with 6 spokes, and the node dots and "plain" variants were left out. *Why:* a single dot or a duplicate doesn't read well inside a ring.
- **2026-12-18:** Made no-ring DMP versions and **kept both** the ring and no-ring sets (user's request).

## Open questions / next steps
- [ ] Choose the DMP style (with or without ring) for the deck, or a rule for when to use each.
- [ ] Possible refinement: slightly thicker lines and larger glyphs in the DMP set, to match the reference icons more closely.
- [ ] Possible refinement: round off the straight cut on the left end of the sage band in the no-ring data-stream icon.
- [ ] Optional: delete the old PDF upload in Canva (file oAHeE1njmjE).

## Details
**Set 1: Dialogue style (16 icons)**
- core-node, data-layers, data-stream, drone, globe, globe-with-orbits, in-situ-station, network
- node-blue, node-green, node-teal, satellite
- argo-float, argo-float-plain, research-vessel, research-vessel-plain
- PNG files are 1200 px on the longest side.

**Set 2 and 3: DMP style (10 icons)**
- satellite, drone, in-situ-station, research-vessel, argo-float, data-layers, globe, network, data-stream, core-node (hub)
- With ring: a square 600 px PNG; the SVG viewBox is −104 −104 208 208.
- Without ring: tightly cropped, at a common scale (8 px per SVG unit), so relative sizes stay consistent.

**Canva** (design DAHeEwFAo28):
- page 8: icon set (Dialogue style)
- pages 9–10: current icon vs. DMP style
- page 11: created by the user (DMP strip with our icons). Do not edit.
- page 12: DMP style with ring above, without ring below.

All icons are also in Canva Uploads.

**Canva media IDs:**
- DMP with ring:
  - satellite MAHeFpKssfo, drone MAHeFgKKkFE, in-situ-station MAHeFldC-zc, research-vessel MAHeFpbWPoY, argo-float MAHeFvbQnDc
  - data-layers MAHeFuJ-fDY, globe MAHeFsiPRYI, network MAHeFstabj0, data-stream MAHeFsYNpyc, core-node MAHeFkGPaj4
- DMP without ring:
  - satellite MAHeF9xEOxc, drone MAHeF77eSfg, in-situ-station MAHeF2_AqSQ, research-vessel MAHeF8uLNkE, argo-float MAHeFxQVMtU
  - data-layers MAHeF4ERQNY, globe MAHeFxj2Edo, network MAHeF0i-hSY, data-stream MAHeF5uU5ZM, core-node MAHeFzekAvs
- Dialogue style:
  - core-node MAHeFiwOMNY, data-layers MAHeFjJRqiQ, data-stream MAHeFjv7pjI, drone MAHeFqmCbos
  - globe MAHeFjcpqrc, globe-with-orbits MAHeFuOJpPQ, in-situ-station MAHeFo97r2U, network MAHeFjlhUoo
  - node-blue MAHeFgwf4YM, node-green MAHeFqNeAYU, node-teal MAHeFki8668, satellite MAHeFj95gOI
  - argo-float MAHeFvuP6DY, argo-float-plain MAHeFvU_JSw, research-vessel MAHeFiWi3Wk, research-vessel-plain MAHeFrFWsxc

**Source scripts** (in the zip under `source-scripts/`):
- `icons.py`, `argo.py`, `vessel.py`, `optb.py`: the Dialogue style set
- `dmp_icons.py`: the DMP set
- `icons_fin.js`: tight crop plus SVG/PNG export, run as `node icons_fin.js <rawdir> <outdir>`
- `render_png.js`: square PNGs, run as `node render_png.js <svgdir> <pngdir> 600`

## Related artifacts
- [Canva: GEO Data and Knowledge Dialogue Series 2027](https://www.canva.com/d/hXnc5sGU7DnhTYm): slides and icon pages (8–12)
- `GEO_Icons_Archive_2026-12-19.zip`: all three icon sets, overview sheets and source scripts (outside the repository)
- GitHub: `icons/dialogue-style/`, `icons/dmp-style-ring/`, `icons/dmp-style-no-ring/`, scripts in `scripts/`. See `repository.md`

## Log
- **2026-12-19:** Created. Archived the three icon sets from the session (Dialogue style, DMP with ring, DMP without ring), with Canva pages and media IDs.
- **2026-12-20:** Added where the icons are in the GitHub repository.
