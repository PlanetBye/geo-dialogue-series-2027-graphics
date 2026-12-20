# GEO Dialogue Series 2027 – GitHub repository

**Status:** ✅ decided
**Last updated:** 2026-12-20
**Applies to:** Where the series graphics are stored and versioned

## Summary
All graphics from the 2027 Dialogue Series work are now in the **public** GitHub repository [PlanetBye/geo-dialogue-series-2027-graphics](https://github.com/PlanetBye/geo-dialogue-series-2027-graphics), on branch `main`. This covers the slides, key visuals, the D&K logo without the head, the three icon sets, the scripts, the design pages and these notes. New work happens in this repository. Canva remains the place where the deck is edited.

## Decisions
- **2026-12-19:** All work is stored in the GitHub repository (the user created it). *Why:* to have a durable, versioned home for the files, since the cloud session's working folders are temporary.
- **2026-12-19:** The repository is pushed straight to `main`, with no pull request. *Why:* it was a new repository with only a README (the user's instruction).
- **2026-12-19:** These were left out of the repository:
  - zip packages and the duplicate archive folder, because they are only packaged copies
  - the user's uploaded source files: the GEO 2026 template, the brand SVG/PNG zips and the dialogue planner spreadsheet

  *Why:* the zips are build output, and the uploaded files are source material, not the session's own work. The repository is public, so these files are added only if the user asks.
- **2026-12-19:** `.gitignore` excludes `.env`, `node_modules/`, `__pycache__/` and `*.zip`. *Why:* to keep secrets, installed packages and build output out of the repository.

## Open questions / next steps
- [ ] Decide whether any of the uploaded source files (template, brand assets, planner) should go into the repository. Note that it is public.
- [ ] The scripts in `scripts/` contain absolute paths from the design session. Make them relative if the graphics are to be regenerated.
- [ ] Note: because the repository is public, the dialogue descriptions in the slides and the D&K WG logo are visible to anyone.

## Details
**Layout of the repository:**

| Folder | Contents |
|---|---|
| `slides/` | Option B deck as PPTX and PDF |
| `graphics/` | `optb-*.svg` key visuals, the GEO wordmark and `motif-*.svg` (archived Option A) |
| `logo/dk-wg-no-head/` | D&K WG logo without the head, in four variants plus a preview |
| `icons/dialogue-style/` | 16 icons |
| `icons/dmp-style-ring/` | 10 DMP-style icons with ring |
| `icons/dmp-style-no-ring/` | 10 DMP-style icons without ring |
| `icons/previews/` | Argo and vessel previews |
| `design-canvas/` | HTML design pages (brand sheet, key visuals, social square) |
| `scripts/` | Generator scripts (Python, Node + Playwright) |
| `notes/` | This archive: `00-INDEX.md`, `00-MAL.md`, topic documents |

- **First commit:** `7ea2a5f` (133 files, about 9.7 MB).
- **Security check before the push:** no keys, passwords, `.env` files or personal email addresses were found.

## Related artifacts
- [GitHub: PlanetBye/geo-dialogue-series-2027-graphics](https://github.com/PlanetBye/geo-dialogue-series-2027-graphics): all files
- [Canva: GEO Data and Knowledge Dialogue Series 2027](https://www.canva.com/d/hXnc5sGU7DnhTYm): the editable deck and icon pages
- `notes/GEO-Dialogue-Series-2027/icons.md`: decisions about the icons

## Log
- **2026-12-20:** Created. Archived the move of the work to GitHub: the repository's layout, what was left out and why, and open items.
