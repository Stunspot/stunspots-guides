# New Guide Additions & Catalog Maintenance

When a new public guide repo is added (or an existing guide changes report/pack counts or layout), update:

1. `README.md` (The Library table, use-case routing, and layout notes if needed)
2. `docs/index.md` (Library Map table)
3. `docs/catalog.md` (Detailed catalog entry with report/pack counts)
4. `manifest.json` (Machine-readable guide record and library totals)
5. `MANIFEST.md` (If gateway repository files were added or removed)
6. `STATUS.md` and `CHANGELOG.md`
7. This file, if the new guide has unresolved Pages, DOI, license, or asset questions

## Current Public Guide Repos in Catalog (11 Canons, 171 Reports)

- `Stunspot/stunspots-guide-to-ai-systems` (37 reports · 12 volumes · 5 by-part / 12 by-volume / 1 omnibus)
- `Stunspot/stunspots-guide-to-semantics-semiotics-and-symbols` (14 reports · 4 compiled packs · 1 omnibus)
- `Stunspot/stunspots-guide-to-macroeconomics` (13 reports · 4 compiled packs · 1 omnibus)
- `Stunspot/stunspots-guide-to-human-behavioral-neurobiology` (12 reports · 4 compiled packs · 1 omnibus)
- `Stunspot/stunspots-guide-to-automotive-systems` (15 reports · 4 compiled packs · 1 omnibus)
- `Stunspot/stunspots-guide-to-business-venture-formulation` (14 reports · 3 compiled packs · 1 omnibus)
- `Stunspot/stunspots-guide-to-game-theory` (12 reports · 4 compiled packs · 1 omnibus)
- `Stunspot/stunspots-guide-to-gastronomic-engineering` (10 reports · 3 compiled packs · 1 omnibus)
- `Stunspot/stunspots-guide-to-legal-mastery` (15 reports · 4 compiled packs · 1 omnibus)
- `Stunspot/stunspots-guide-to-sales-prospecting-strategy` (16 reports · 5 compiled packs · 1 omnibus)
- `Stunspot/stunspots-guide-to-investigative-news-intelligence` (13 reports · 4 compiled packs · 1 omnibus)

## Notes

The guide descriptions, counts, OKF v0.3 bundle roots (`knowledge-packs/by-report/` for standard guides; `docs/` for AI Systems), pack sizes, layouts, and Pages URLs are synchronized directly against each repository’s own `manifest.json`, `CITATION.cff`, and `README.md`.

The gateway deliberately avoids duplicating full corpus content. Its job is discovery, routing, positioning, and catalog maintenance.
