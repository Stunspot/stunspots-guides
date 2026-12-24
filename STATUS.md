# Status

**Repository:** `Stunspot/stunspots-guides`  
**Status:** v1.2 catalog synchronization — OKF v0.3 conformant (11 public guide canons, 171 canonical reports / 174 OKF concepts)  
**Updated:** 2026-12-24  
**Maintainer:** Sam “stunspot” Walker / Collaborative Dynamics

## Current Function

This repository is the canonical GitHub gateway for the public **Stunspot’s Guide to…** Advanced Knowledge Base library.

It provides:

- a public README catalog with per-guide report counts, pack layouts, and use-case routing
- a machine-readable `manifest.json` indexing all 11 public guide repositories (171 canonical reports total)
- a complete structural inventory in [`MANIFEST.md`](./MANIFEST.md)
- a GitHub Pages-ready `/docs` site (`index.md`, `catalog.md`, `how-to-use.md`)
- a new-guide maintenance checklist in [`NEWGUIDE.md`](./NEWGUIDE.md)
- a gateway security policy in [`SECURITY.md`](./SECURITY.md)

## Current Catalog Count

- **11** public guide repositories indexed (**171** canonical source reports across the library):
  - **1** multi-part flagship canon (`stunspots-guide-to-ai-systems`, 37 reports across 12 volumes + 3 companions, OKF v0.3 rooted at `docs/`, packaged by part, by volume, and omnibus, `v1.2`).
  - **10** domain canons (`10` to `16` source reports each, packaged by report, compiled volume packs, and omnibus, harmonized to `v1.2` / `OKF v0.3` / `CC BY 4.0`).

## Ongoing Maintenance

See [`NEWGUIDE.md`](./NEWGUIDE.md) for the catalog update checklist when adding or revising public guide repositories.

Settled gateway decisions:

- Public website landing page: `https://stunspot.com/#guides`
- GitHub Pages site: `https://stunspot.github.io/stunspots-guides/`
- Gateway brand assets committed under `docs/assets/brand/` (`readme-hero.png`, `pages-hero.png`, `social-preview.png`, `social-preview.jpg`, `coldwire-bg.jpg`)
- Citation custody stays with each individual guide repository (`CITATION.cff` and per-guide Zenodo DOIs where issued); cite this gateway only when referencing the library index itself.

## Release Notes

This is not a source-report corpus. It is a routing, discovery, and public-orientation layer for the guide library.
