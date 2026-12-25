# Changelog

## 1.2.0 — 2026-12-24

### Changed
- Synchronized the gateway (`README.md`, `manifest.json`, `docs/index.md`, `docs/catalog.md`, `docs/how-to-use.md`, `STATUS.md`, `MANIFEST.md`, `CITATION.cff`, and `NEWGUIDE.md`) with the `v1.2` **Open Knowledge Format (OKF) v0.3** rollout across all 11 public canons (`171` canonical reports / `174` total OKF concepts: `142` `Reference`, `32` `Playbook`).
- Recorded persistent Zenodo Concept DOIs for the gateway (`10.5281/zenodo.25620057`) and flagship `Stunspot's Guide to AI Systems` (`10.5281/zenodo.25620055`) across `CITATION.cff`, `manifest.json`, `README.md`, and Schema.org JSON-LD (all 11 canons + gateway now carry Zenodo DOIs).
- Added AI/web discovery and CI automation standards: `docs/llms.txt` (`llmstxt.org`), root `AGENTS.md`, `context7.json`, `.zenodo.json`, Schema.org `DataCatalog` JSON-LD + `jekyll-sitemap` + `docs/robots.txt`, `.github/ISSUE_TEMPLATE/` issue chooser, `scripts/verify_hub.py`, and `.github/workflows/verify-canon.yml`.
- Updated every guide's verified compiled-pack size range, compiled total, and omnibus size in `manifest.json`, `README.md`, `docs/index.md`, `docs/catalog.md`, and `docs/how-to-use.md` after deterministic v1.2 pack rebuilds.
- Documented OKF v0.3 bundle roots (`knowledge-packs/by-report/` for the 10 standard guides; `docs/` for `stunspots-guide-to-ai-systems`) and `Reference`/`Playbook` concept typing.

## 1.1.0 — 2026-12-22

### Changed
- Synchronized `README.md`, `manifest.json`, `docs/index.md`, `docs/catalog.md`, `docs/how-to-use.md`, and `STATUS.md` with the complete 11-canon, 171-report library (including per-guide report counts, pack counts, canon versions, DOIs where issued, and explicit documentation of `Stunspot’s Guide to AI Systems`’ `docs/volume-01..12` and `by-part`/`by-volume` layout).
- Reconciled `CITATION.cff` license from obsolete `CC-BY-NC-SA-4.0` to `CC-BY-4.0` (matching `LICENSE.md`, `README.md`, and `manifest.json`) and updated version/date metadata to `1.1.0` (`2026-12-22`).
- Replaced dead `PLACEHOLDERS.md` links in `STATUS.md`, `docs/catalog.md`, and `docs/_config.yml` with `NEWGUIDE.md`, and updated `docs/how-to-use.md` catalog link to portable `./catalog.md`.
- Added Open Graph `og:image` and Twitter `summary_large_image` tags pointing to `assets/brand/social-preview.png` in `docs/_layouts/default.html`.
- Normalized all text files to pure LF (`\n`) line endings.

### Added
- Added [`MANIFEST.md`](./MANIFEST.md) with complete tracked-file inventory for the gateway repository.
- Added [`SECURITY.md`](./SECURITY.md) with gateway-scoped private reporting policy.

## 0.1.0 — 2026-06-29

### Added

- Built the first-pass gateway README for the public Stunspot’s Guide library.
- Added a machine-readable `manifest.json` cataloging 11 public guide repositories.
- Added GitHub Pages-ready documentation under `/docs`:
  - `docs/index.md`
  - `docs/catalog.md`
  - `docs/how-to-use.md`
  - `docs/_config.yml`
  - `docs/_layouts/default.html`
  - `docs/assets/css/style.css`
- Added `STATUS.md` and catalog maintenance tracking (`NEWGUIDE.md`, originally drafted as `PLACEHOLDERS.md`).

### Notes

This repo is a gateway/index, not a source-report corpus. The individual guide repositories remain the citation targets for their respective canons.
