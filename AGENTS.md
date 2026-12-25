# AGENTS.md — Stunspot's Guides (Library Gateway)

This repository is the central catalog gateway for **11** public **Stunspot's Guide to…** model-facing knowledge canons (`171` canonical reports / `174` OKF v0.3 concepts: `142` `Reference`, `32` `Playbook`; `CC BY 4.0`). It indexes the library without duplicating full guide corpora.

## Consuming the Library
- **Web / HTTP agents:** Fetch [`docs/llms.txt`](./docs/llms.txt) (published at `https://stunspot.github.io/stunspots-guides/llms.txt`) for direct links to every guide's `llms.txt` and OKF v0.3 `index.md`.
- **Structured discovery:** Read [`manifest.json`](./manifest.json) for per-guide repositories, OKF v0.3 bundle roots, concept counts, verified pack sizes, and Zenodo DOIs.
- **One-tier rule:** When loading any indexed guide into a workspace or RAG store, load **one** tier only (`by-report/` or `docs/`, `compiled-packs/` or `by-part/`, or `omnibus/`) to prevent duplicate chunks.

## Editing & Verification Rules
1. Keep [`README.md`](./README.md), [`docs/index.md`](./docs/index.md), [`docs/catalog.md`](./docs/catalog.md), [`docs/how-to-use.md`](./docs/how-to-use.md), [`docs/llms.txt`](./docs/llms.txt), [`manifest.json`](./manifest.json), [`MANIFEST.md`](./MANIFEST.md), [`STATUS.md`](./STATUS.md), [`CITATION.cff`](./CITATION.cff), and [`.zenodo.json`](./.zenodo.json) synchronized.
2. Preserve **pure UTF-8 LF (`\n`)** line endings across all text files (enforced by `.gitattributes` and CI).
3. Do **not** alter [`LICENSE.md`](./LICENSE.md) terms without maintainer authorization.
4. Run the gateway verifier before committing or opening a PR:
   ```bash
   python3 -B scripts/verify_hub.py
   ```

## Automated CI Gates
- [`.github/workflows/line-ending-policy.yml`](./.github/workflows/line-ending-policy.yml) — enforces pure LF line endings on every push and PR.
- [`.github/workflows/verify-canon.yml`](./.github/workflows/verify-canon.yml) — executes `scripts/verify_hub.py` on every push and PR.
