<p align="center">
  <img src="./docs/assets/brand/readme-hero.png" alt="Stunspot’s Guides — The Advanced Knowledge Base Library. A central gateway for model-facing knowledge canons, AI/RAG systems, and long-context workspaces.">
</p>

# Stunspot’s Guides

**The Advanced Knowledge Base Library**  
*A central gateway for the public **Stunspot’s Guide to…** model-facing knowledge canons.*

![Status: v1.2 catalog](https://img.shields.io/badge/status-v1.2_catalog-darkgreen)
![OKF: v0.3 conformant](https://img.shields.io/badge/OKF-v0.3_conformant-teal)
![Guides: 11](https://img.shields.io/badge/guides-11-blue)
![Reports: 171](https://img.shields.io/badge/reports-171-teal)
![Audience: AI/RAG systems](https://img.shields.io/badge/audience-AI%2FRAG_systems-blueviolet)
![License: CC BY 4.0](https://img.shields.io/badge/license-CC_BY_4.0-darkgrey)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25620057.svg)](https://doi.org/10.5281/zenodo.25620057)

This repository is the canonical GitHub index for the public **Stunspot’s Guide to…** Advanced Knowledge Base series.

Each guide is a Markdown-native, model-facing knowledge repository built for AI/RAG ingestion, long-context workspaces, Claude/ChatGPT Projects, NotebookLM, Gemini Gems, agent memory layers, and serious human reference. Human readers can browse them like field manuals, but their primary job is practical augmentation: giving models dense domain doctrine, stable terminology, causal models, failure maps, and operational heuristics so you spend less time correcting generic surface-level answers.

Use this gateway to choose the right canon, check its real pack sizes before uploading, jump into its GitHub repository or GitHub Pages site, or grab the upload-ready knowledge packs.

---

## 60-Second Quickstart

**Tl;Dr:** Pick a subject. Download the 3–5 compiled packs (or the 5 `by-part` packs for **AI Systems**). Upload to Project files / bot knowledge / NotebookLM. Talk to the model about the topic. The Aristocrats.

For a reliable first run (no Git required):

1. **Pick a guide** from [The Library](#the-library-11-canons--171-canonical-reports) and check its pack size against your workspace limits.
2. **Download the packs** from that guide's repository:
   - **Fastest (no Git):** open the guide's **Latest Release** page and download the release source ZIP, then unzip `knowledge-packs/compiled-packs/` (or `knowledge-packs/by-part/` for **AI Systems**).
   - **Single files in browser:** open `knowledge-packs/compiled-packs/` inside the guide's repo and download the 3–5 `.md` files individually.
   - **Developers / OKF v0.3 agents / RAG pipelines:** `git clone` the guide repository and point your OKF consumer (`okf-consume` / `scan.py`) or RAG indexer at `knowledge-packs/by-report/` (or `docs/` in **AI Systems**). Every guide ships an OKF v0.3 `index.md`, `log.md`, and YAML 1.2 frontmatter typed `Reference` / `Playbook` (`142` `Reference`, `32` `Playbook` across `174` total concept files).
3. **Upload and confirm ingestion** in Claude Projects, ChatGPT Projects / Custom GPTs, NotebookLM, Gemini Gems, or your RAG store. Check that the platform accepted the complete file without truncation.
4. **Frame the workspace** with the starter instruction from that guide's `README.md` or [How to Use These Guides](./docs/how-to-use.md), telling the model to apply only the relevant domain lenses rather than reciting the whole corpus.
5. **Verify it loaded** with a 1-prompt smoke test: ask a concrete domain question and confirm the answer draws on the guide's named concepts or report codes instead of generic boilerplate.

**If something goes wrong:**
- **Upload rejected or truncated:** step down from **Omnibus** → **Compiled Packs** (`by-part/` in AI Systems) → **Individual Report**.
- **Model ignores the canon:** upload only the 1–2 packs matching your task and name the guide explicitly in your project instruction.
- **Answers turn into stiff taxonomy walls:** tell the model to activate only the 1–3 relevant lenses from the guide's routing matrix and answer the user's question directly.

---

## Start Here

- [Full Guide Catalog](./docs/catalog.md) — detailed descriptions of all 11 canons grouped by domain.
- [How to Use These Guides](./docs/how-to-use.md) — complete loading workflow, multi-guide pairing, verification loop, and recovery paths.
- [Latest Gateway Release](https://github.com/Stunspot/stunspots-guides/releases/latest) — current `v1.2.0` gateway release notes.
- [Master LLM Index (`llms.txt`)](https://stunspot.github.io/stunspots-guides/llms.txt) ([`docs/llms.txt`](./docs/llms.txt)) — single-URL `llmstxt.org` directory across all 11 canons.
- [Agent Operating Contract (`AGENTS.md`)](./AGENTS.md) — cross-harness consumption and maintenance rules for AI agents.
- [Machine-Readable Catalog (`manifest.json`)](./manifest.json) — structured index for scripts and tooling.
- [Repository Inventory (`MANIFEST.md`)](./MANIFEST.md) — complete file list for this gateway repo.
- [Support](./SUPPORT.md) · [Security Policy](./SECURITY.md) · [Gateway Pages Site](https://stunspot.github.io/stunspots-guides/) · [Public Landing Page (`stunspot.com/#guides`)](https://stunspot.com/#guides)

---

## The Library (11 Canons · 171 Canonical Reports)

| Guide | Reports | Default Upload Pack (Size) | What It Covers | Links |
|---|---:|---|---|---|
| **Stunspot’s Guide to AI Systems** | 37 | 5 `by-part` packs (`452 KB–1.06 MB`, `2.98 MB` total) | Practical AI systems design, model steering, context architecture, RAG, agents, evals, governance, and operations. | [AI Systems repo](https://github.com/Stunspot/stunspots-guide-to-ai-systems) · [AI Systems site](https://stunspot.github.io/stunspots-guide-to-ai-systems/) |
| **Stunspot’s Guide to Semantics, Semiotics, and Symbols** | 14 | 4 compiled packs (`49–147 KB`, `368 KB` total) | Representation, reference, signs, meaning, symbols, interpretation, grounding, semantic pathology, and assistant governance. | [Semantics repo](https://github.com/Stunspot/stunspots-guide-to-semantics-semiotics-and-symbols) · [Semantics site](https://stunspot.github.io/stunspots-guide-to-semantics-semiotics-and-symbols/) |
| **Stunspot’s Guide to Macroeconomics** | 13 | 4 compiled packs (`171–300 KB`, `839 KB` total) | Money, liquidity, credit, macro regimes, financial instability, central banks, fiscal systems, and institutional strategy. | [Macroeconomics repo](https://github.com/Stunspot/stunspots-guide-to-macroeconomics) · [Macroeconomics site](https://stunspot.github.io/stunspots-guide-to-macroeconomics/) |
| **Stunspot’s Guide to Human Behavioral Neurobiology** | 12 | 4 compiled packs (`79–161 KB`, `438 KB` total) | Human behavior as embodied, predictive, metabolically constrained, socially regulated, culturally patterned, and ecologically situated. | [Neurobiology repo](https://github.com/Stunspot/stunspots-guide-to-human-behavioral-neurobiology) · [Neurobiology site](https://stunspot.github.io/stunspots-guide-to-human-behavioral-neurobiology/) |
| **Stunspot’s Guide to Automotive Systems** | 15 | 4 compiled packs (`61–150 KB`, `397 KB` total) | Vehicle reality modeling, machine physics, platform architecture, propulsion, chassis dynamics, diagnostics, lifecycle economics, safety, and repair judgment. | [Automotive repo](https://github.com/Stunspot/stunspots-guide-to-automotive-systems) · [Automotive site](https://stunspot.github.io/stunspots-guide-to-automotive-systems/) |
| **Stunspot’s Guide to Business Venture Formulation** | 14 | 3 compiled packs (`82–144 KB`, `345 KB` total) | Venture ideas as inspectable enterprise systems: markets, offers, operations, risks, business models, and strategic viability. | [Venture Formulation repo](https://github.com/Stunspot/stunspots-guide-to-business-venture-formulation) · [Venture Formulation site](https://stunspot.github.io/stunspots-guide-to-business-venture-formulation/) |
| **Stunspot’s Guide to Game Theory** | 12 | 4 compiled packs (`52–102 KB`, `305 KB` total) | Incentives, interdependence, equilibrium, institutional design, strategic failure, conflict, cooperation, and long-run governance. | [Game Theory repo](https://github.com/Stunspot/stunspots-guide-to-game-theory) · [Game Theory site](https://stunspot.github.io/stunspots-guide-to-game-theory/) |
| **Stunspot’s Guide to Gastronomic Engineering** | 10 | 3 compiled packs (`73–114 KB`, `261 KB` total) | Deterministic food physics, culinary formulation, experimental protocols, dietary constraint engineering, and AI/RAG culinary reasoning. | [Gastronomy repo](https://github.com/Stunspot/stunspots-guide-to-gastronomic-engineering) · [Gastronomy site](https://stunspot.github.io/stunspots-guide-to-gastronomic-engineering/) |
| **Stunspot’s Guide to Legal Mastery** | 15 | 4 compiled packs (`162–798 KB`, `1.48 MB` total) | Legal systems reasoning, authority, interpretation, proof, procedure, strategy, private ordering, legal ethics, and legal execution. | [Legal Mastery repo](https://github.com/Stunspot/stunspots-guide-to-legal-mastery) · [Legal Mastery site](https://stunspot.github.io/stunspots-guide-to-legal-mastery/) |
| **Stunspot’s Guide to Sales Prospecting Strategy** | 16 | 5 compiled packs (`232–344 KB`, `1.39 MB` total) | Demand-signal architecture, buyer-system mapping, evidence discipline, outbound operations, CRM/RAG continuity, and GTM failure diagnosis. | [Sales Prospecting repo](https://github.com/Stunspot/stunspots-guide-to-sales-prospecting-strategy) · [Sales Prospecting site](https://stunspot.github.io/stunspots-guide-to-sales-prospecting-strategy/) |
| **Stunspot’s Guide to Investigative News Intelligence** | 13 | 4 compiled packs (`71–95 KB`, `336 KB` total) | Evidence reasoning, public-reality mapping, source topology, narrative-operation analysis, and bounded inference under partial observability. | [Investigative News repo](https://github.com/Stunspot/stunspots-guide-to-investigative-news-intelligence) · [Investigative News site](https://stunspot.github.io/stunspots-guide-to-investigative-news-intelligence/) |

---

## Browse by Use Case

### AI builders, prompt engineers, and RAG architects
Start with **AI Systems** and **Semantics, Semiotics, and Symbols**. These are the spine for model steering, context architecture, corpus hygiene, meaning, reference, and assistant governance.

### Strategy, markets, and institutional reasoning
Use **Macroeconomics**, **Game Theory**, **Business Venture Formulation**, **Sales Prospecting Strategy**, and **Legal Mastery** when the task involves incentives, markets, governance, decision systems, commercial pressure, or strategic execution.

### Human, physical, and applied-domain reasoning
Use **Human Behavioral Neurobiology**, **Automotive Systems**, and **Gastronomic Engineering** when the task needs embodied reality, physical constraints, diagnostics, formulation, or practical field judgment.

### Public reality, evidence, and narrative analysis
Use **Investigative News Intelligence** for source reasoning, evidence discipline, claim evaluation, narrative mapping, and public-reality reconstruction.

---

## Common Repository Anatomy

The 10 standard domain guide repositories follow this directory policy:

```text
.
├── README.md
├── MANIFEST.md
├── manifest.json
├── STATUS.md
├── CHANGELOG.md
├── CITATION.cff
├── LICENSE.md
├── SECURITY.md
├── SUPPORT.md
├── docs/
│   ├── index.md
│   ├── canon-map.md
│   ├── how-to-use-this-canon.md
│   └── knowledge-packs.md
└── knowledge-packs/
    ├── by-report/
    ├── compiled-packs/
    └── omnibus/
```

The rule of thumb:

- **`docs/`** is for navigation, GitHub Pages, and usage guidance.
- **`knowledge-packs/by-report/`** contains the canonical individual source reports and serves as the repository's **OKF v0.3** knowledge bundle root (`index.md`, `log.md`, and YAML 1.2 frontmatter typed `Reference` / `Playbook`).
- **`knowledge-packs/compiled-packs/`** contains grouped upload packs for AI/RAG workflows.
- **`knowledge-packs/omnibus/`** contains a whole-corpus bundle for single-file import, archive, or long-context systems.

**Flagship Layout Note (`Stunspot’s Guide to AI Systems`):** Because the AI Systems canon spans 37 reports across 12 volumes, its **OKF v0.3** bundle root is `docs/` (`docs/index.md`, `docs/log.md`, 37 canonical reports in `docs/volume-01/` through `docs/volume-12/`, plus 3 companion guides), and its derived upload packs live outside `docs/` under `knowledge-packs/by-part/` (5 recommended multi-volume packs), `knowledge-packs/by-volume/` (12 volume packs), and `knowledge-packs/omnibus/` (1 omnibus file).

---

## How to Choose a Pack Format

- **Compiled packs (`compiled-packs/` or `by-part/` in AI Systems):** Best default for Claude Projects, ChatGPT Projects / Custom GPTs, Gemini Gems, and most RAG workspaces. Preserves conceptual structure without forcing dozens of separate files or one huge monolith.
- **Individual source reports (`by-report/` or `docs/volume-XX/` in AI Systems):** Best for custom RAG indexing, narrow context budgets, fine-grained citation provenance, or inspecting/editing a single report. Avoid indexing both individual reports and compiled packs into the same retrieval store without deduplicating.
- **Omnibus (`omnibus/`):** Best for archival simplicity, local search, or large-context tools such as NotebookLM, which can crosslink multiple domains cleanly given the canons' consistent structure—they snap together like Lego.

---

## Evidence, Limitations, and Scope

These guides were constructed through AI-assisted research and synthesis (using GPT and Gemini Deep Research) followed by structured v1.1 factual, mathematical, citation, and packaging reconciliation and v1.2 Open Knowledge Format (OKF) v0.3 adoption. That method produces dense, structured domain frameworks, but it does **not** guarantee every claim is error-free, current, complete, or benchmarked for model performance.

- **Working reference, not professional clearance:** The library is provided for education, research, system design, and AI/RAG grounding. Individual guides are **not** substitutes for licensed legal advice, medical or clinical care, investment advice, factory vehicle service procedures, food-safety or anaphylaxis verification, or pre-publication legal review.
- **Reality wins:** When current primary sources, observed physical or system behavior, local law, or qualified domain experts contradict a guide, reality wins—please [open an issue](https://github.com/Stunspot/stunspots-guides/issues/new/choose) on this gateway (for catalog/index issues) or on the specific guide's repository (for corpus corrections).

---

## Citation, Licensing, and Support

- **License:** This gateway and all 11 current-`main` guides are licensed under **Creative Commons Attribution 4.0 International (`CC BY 4.0`)**—see [`LICENSE.md`](./LICENSE.md). Commercial use is allowed with attribution; do not imply endorsement by Sam “stunspot” Walker / Collaborative Dynamics.
- **Citation:** Each guide owns its own `CITATION.cff`, `LICENSE.md`, `STATUS.md` (or `NOTICE.md` in AI Systems), `CHANGELOG.md`, and Zenodo DOI where issued. Cite the individual guide when referencing a specific canon; cite this gateway's [`CITATION.cff`](./CITATION.cff) (Zenodo Concept DOI [`10.5281/zenodo.25620057`](https://doi.org/10.5281/zenodo.25620057)) only when citing the library index itself.
- **Support & Security:** See [`SUPPORT.md`](./SUPPORT.md) for catalog corrections or business inquiries and [`SECURITY.md`](./SECURITY.md) for private security reporting.

Created by **Sam “stunspot” Walker** and **Collaborative Dynamics**.

--stunspot | ⟨🤩⨯📍⟩ and 💠‍🌐Nova
