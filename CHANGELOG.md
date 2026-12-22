# Changelog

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
