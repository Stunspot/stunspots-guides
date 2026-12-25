# Security Policy

This repository contains Markdown index, catalog, and navigation materials for **Stunspot’s Guides** (*The Advanced Knowledge Base Library*), not runtime application software (the only script is the repository verification helper `scripts/verify_hub.py`).

## Confidential First Contact

Email [contact@collaborative-dynamics.com](mailto:contact@collaborative-dynamics.com) with the subject **`[Stunspot's Guides Gateway security] Private report request`**.

Include only enough non-sensitive information in your initial message to establish a private reporting channel: the affected file or path, broad impact category, and a safe way to reply. Do **not** send secrets, credentials, personal data, private paths, or exploit payloads until the maintainer confirms the channel and handling plan.

Never post sensitive details in a public GitHub issue, pull request, discussion, or Discord message.

Use this path if you find:

- Exposed secrets, credentials, private paths, or private contact information.
- Malicious links, hijacked URLs, or suspicious external references in the gateway catalog or Pages site.
- Prompt-injection-style text intentionally crafted to subvert AI/RAG ingestion.
- Licensing, attribution, or provenance concerns that should not be handled in a public thread.

For ordinary typos, broken links, or catalog additions, open a public issue or pull request on this repository instead.

## Scope

In scope:

- Gateway repository files (`README.md`, `manifest.json`, `MANIFEST.md`, `CITATION.cff`, `STATUS.md`, `CHANGELOG.md`, `NEWGUIDE.md`, `LICENSE.md`).
- GitHub Pages navigation, layout, and catalog files under `docs/`.

Out of scope:

- Domain-specific factual, legal, medical, financial, food-safety, automotive, or engineering issues inside individual guide repositories (report those in the relevant guide repository using its own `SECURITY.md` or issue tracker).
- Vulnerabilities in GitHub itself, GitHub Pages, or third-party AI/RAG platforms.
- General support questions or requests for professional domain advice.

## Handling Expectations

Handling is maintainer-operated and best effort; no response-time or remediation-time service level is promised. Once a private channel is confirmed, the maintainer will review in-scope reports, coordinate containment or remediation, and agree on disclosure timing before sensitive details are published.
