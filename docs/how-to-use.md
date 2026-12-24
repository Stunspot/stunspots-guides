---
layout: default
title: How to Use These Guides
description: Step-by-step workflow for downloading, loading, verifying, pairing, and troubleshooting Stunspot’s Guides in AI Projects, RAG pipelines, and long-context workspaces.
permalink: /how-to-use/
---

# How to Use These Guides

The **Stunspot’s Guide to…** repositories are Advanced Knowledge Bases: human-readable, but primarily designed as model-facing knowledge substrates.

Use them as:

- AI project knowledge (Claude Projects, ChatGPT Projects / Custom GPTs, Gemini Gems)
- RAG corpus material
- NotebookLM and long-context research workspaces
- agent memory substrates and domain doctrine for assistants
- human field manuals and citation-bearing public artifacts

## A Reliable First-Run Loop

Before uploading, check your platform's current file-size, file-count, privacy, and context limits. The guides themselves are public `CC BY 4.0` material, but your surrounding project files and prompts may not be public.

1. **Pick the right canon.** Start from the [Catalog](./catalog.md) and choose the guide whose domain matches your task.
2. **Download the smallest useful pack.**
   - **No Git required:** open the guide's **Latest Release** page on GitHub and download the release source ZIP, or browse `knowledge-packs/compiled-packs/` (`knowledge-packs/by-part/` in **AI Systems**) and download the `.md` files directly.
   - **Git / OKF v0.3 agents / RAG developers:** clone the guide repository and point your OKF consumer (`okf-consume` / `scan.py`) or RAG indexer at `knowledge-packs/by-report/` (`docs/` in **AI Systems**). Every guide's canonical directory is an OKF v0.3 bundle (`index.md`, `log.md`, YAML 1.2 frontmatter typed `Reference` / `Playbook`).
3. **Upload and confirm acceptance.** Verify that your workspace accepted the full file without silently rejecting or truncating it. (Note that **AI Systems** totals `2.98 MB`, **Legal Mastery** totals `1.48 MB` with a `798 KB` Volume 2 pack, and **Sales Prospecting** totals `1.39 MB`; the remaining 8 guides total `261–839 KB` each.)
4. **Frame the workspace.** Add a brief project instruction naming the guide and telling the model to apply only the lenses relevant to the user's question rather than summarizing the entire corpus.
5. **Run a 1-prompt smoke test.** Ask one real task question from your domain and inspect the answer: look for specific concepts, distinctions, or report codes from the loaded guide rather than generic advice or parroted prompt wording.
6. **Verify consequential claims.** Current primary sources, executable system behavior, local law, and qualified domain experts outrank any guide.

## Choose the Right Pack Format

The 10 standard domain guide repositories organize ingestion files as:

```text
knowledge-packs/
├── by-report/        # Canonical reports + OKF v0.3 bundle root (index.md, log.md)
├── compiled-packs/   # Recommended default (3–5 grouped volume files)
└── omnibus/          # Whole-corpus single file (archive / NotebookLM / large context)
```

The flagship **AI Systems** repository (37 reports across 12 volumes) stores canonical source reports under `docs/volume-01/` through `docs/volume-12/` and packages them as:

```text
knowledge-packs/
├── by-part/      # Recommended default (5 multi-volume packs, 452 KB–1.06 MB)
├── by-volume/    # 12 single-volume packs (200–371 KB)
└── omnibus/      # Full 37-report omnibus (2.97 MB)
```

- **Start with `compiled-packs/` (`by-part/` in AI Systems)** for Claude Projects, ChatGPT Projects / Custom GPTs, Gemini Gems, and most hosted workspaces.
- **Use `by-report/` (`docs/volume-XX/` in AI Systems)** when building a custom RAG pipeline, working under tight file-size caps, or tracing citations down to an exact report. Never index both individual reports and compiled packs into the same retrieval store without deduplicating.
- **Use `omnibus/`** for local search, archival simplicity, or platforms such as NotebookLM that handle large single files cleanly.
- **Canonical source rule:** Individual source reports (`by-report/`, or `docs/volume-XX/` in AI Systems) are canonical; compiled packs and omnibuses are derived packaging copies. If a derived pack and source report ever disagree, the source report wins.

## Combine Guides Deliberately

Avoid dumping all 11 guides into one workspace without a reason. Pick 2–3 complementary canons and assign each a clear role:

- **AI product strategy:** **AI Systems** + **Business Venture Formulation** + **Game Theory**
- **RAG meaning and citation discipline:** **AI Systems** + **Semantics, Semiotics, and Symbols**
- **Investigative market analysis:** **Investigative News Intelligence** + **Macroeconomics** + **Sales Prospecting Strategy**
- **Human-centered product or organizational reasoning:** **Human Behavioral Neurobiology** + **Business Venture Formulation** + **Game Theory**

Example multi-guide setup instruction:

```text
Use Stunspot’s Guide to AI Systems as the primary doctrine for AI architecture, RAG design, agent boundaries, evals, and model operations.

Use Stunspot’s Guide to Semantics, Semiotics, and Symbols as the semantic hygiene layer for meaning, reference, ambiguity, symbols, interpretation, and citation discipline.

When the two guides overlap, treat AI Systems as the engineering layer and Semantics/Semiotics as the meaning-governance layer. Activate only the lenses needed for the current question.
```

## Troubleshooting and Recovery

| Symptom | Likely Condition | Recovery Step |
|---|---|---|
| Platform rejects upload or silently truncates long files | File exceeds workspace upload or context cap (common with **Omnibus**, **AI Systems** `by-part/`, or **Legal Mastery** Vol. 2 at `798 KB`) | Step down one granularity tier: **Omnibus** → **Compiled Packs** (`by-part/` → `by-volume/` in AI Systems) → **Individual Reports** for the specific topic. |
| Model answers with generic advice and ignores the canon | Too many unrelated files loaded, or no project instruction telling the model to consult the files | Trim uploads to only the 1–2 packs covering your problem, add a short instruction naming the guide, and ask the model to cite the report code it drew from. |
| Model dumps rigid frameworks or bloated checklists on simple questions | Instruction tells the model to apply the whole canon unconditionally | Tell the model to hold foundational framing quietly and activate only the 1–3 relevant lenses from the guide's routing matrix. |
| Retrieval returns duplicate snippets across multiple chunks | Both individual reports and compiled packs (or omnibus) were indexed into the same RAG store | Keep exactly one pack tier per index (prefer individual source reports for custom RAG) and preserve heading hierarchy and file paths as metadata. |

## Cite the Specific Guide, Not This Gateway

This repository is the library index. Each guide owns its own `CITATION.cff`, `LICENSE.md`, `STATUS.md` (or `NOTICE.md` in AI Systems), `CHANGELOG.md`, and `manifest.json`. Cite the individual guide when referencing a specific canon; cite this gateway only when citing the catalog itself.

## Standard Repository Map

| Area | Purpose |
|---|---|
| `README.md` | Public orientation, 60-second quickstart, pack sizes, and scope boundaries. |
| `MANIFEST.md` | Human-readable file inventory and source-to-output map. |
| `manifest.json` | Machine-readable corpus metadata. |
| `STATUS.md` | Release maturity and corpus boundaries. |
| `CITATION.cff` | Citation metadata (including Zenodo DOI where issued). |
| `LICENSE.md` | License terms (`CC BY 4.0`). |
| `SUPPORT.md` | Corrections, issue routing, and business contact. |
| `SECURITY.md` | Private security reporting policy. |
| `docs/` | Navigation, GitHub Pages site, and usage guidance. |
| `knowledge-packs/` | Upload-ready corpus formats (`by-report/`, `compiled-packs/`, `omnibus/`). |

A public website landing page also lives at [stunspot.com/#guides](https://stunspot.com/#guides).
