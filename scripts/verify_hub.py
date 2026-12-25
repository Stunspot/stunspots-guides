#!/usr/bin/env python3
"""Verify gateway metadata, structured data, agent standards, local links, and pure LF for Stunspot's Guides."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TEXT_EXTS = {".md", ".json", ".yml", ".yaml", ".cff", ".py", ".css", ".html", ".txt"}
TEXT_NAMES = {".editorconfig", ".gitattributes", ".gitignore"}


def strip_code(md_text: str) -> str:
    # Remove fenced code blocks and inline code spans before scanning Markdown links
    no_fences = re.sub(r"(?ms)^[ ]{0,3}```.*?^[ ]{0,3}```[ \t]*$", "", md_text)
    return re.sub(r"`[^`\n]+`", "", no_fences)


def main() -> int:
    errors: list[str] = []

    # 1. Pure LF check
    for p in sorted(REPO_ROOT.rglob("*")):
        if ".git" in p.parts or not p.is_file():
            continue
        if p.suffix.lower() in TEXT_EXTS or p.name in TEXT_NAMES:
            if b"\r\n" in p.read_bytes():
                errors.append(f"CRLF detected: {p.relative_to(REPO_ROOT).as_posix()}")

    # 2. manifest.json validation
    mf_path = REPO_ROOT / "manifest.json"
    mf = None
    if not mf_path.is_file():
        errors.append("Missing manifest.json")
    else:
        try:
            mf = json.loads(mf_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid manifest.json: {exc}")

    ver = ""
    compiled_date = ""
    guides: list[dict] = []
    if isinstance(mf, dict):
        ver = mf.get("library", {}).get("version", "")
        compiled_date = mf.get("library", {}).get("date_compiled", "")
        guides = mf.get("guides", [])
        if len(guides) != mf.get("counts", {}).get("guides"):
            errors.append("manifest.json guides array length != counts.guides")
        if sum(g.get("source_reports", 0) for g in guides) != mf.get("counts", {}).get("total_source_reports"):
            errors.append("manifest.json total_source_reports sum mismatch")
        if sum(g.get("okf_concepts", 0) for g in guides) != mf.get("counts", {}).get("total_okf_concepts"):
            errors.append("manifest.json total_okf_concepts sum mismatch")
        if sum(g.get("reference_concepts", 0) for g in guides) != mf.get("counts", {}).get("total_reference_concepts"):
            errors.append("manifest.json total_reference_concepts sum mismatch")
        if sum(g.get("playbook_concepts", 0) for g in guides) != mf.get("counts", {}).get("total_playbook_concepts"):
            errors.append("manifest.json total_playbook_concepts sum mismatch")

    # 3. CITATION.cff parity
    cff_path = REPO_ROOT / "CITATION.cff"
    if not cff_path.is_file():
        errors.append("Missing CITATION.cff")
    elif ver and compiled_date:
        cff = cff_path.read_text(encoding="utf-8")
        if f'version: "{ver}"' not in cff or f'date-released: "{compiled_date}"' not in cff:
            errors.append(f"CITATION.cff version/date mismatch (expected {ver} / {compiled_date})")

    # 4. Professional standards artifacts (guarded against missing/corrupt files)
    for req in ("AGENTS.md", "context7.json", ".zenodo.json", "docs/llms.txt", "docs/robots.txt", ".github/workflows/verify-canon.yml"):
        if not (REPO_ROOT / req).is_file():
            errors.append(f"Missing standard artifact: {req}")

    if (REPO_ROOT / "context7.json").is_file():
        try:
            c7 = json.loads((REPO_ROOT / "context7.json").read_text(encoding="utf-8"))
            if c7.get("$schema") != "https://context7.com/schema/context7.json":
                errors.append("context7.json missing official $schema")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid context7.json: {exc}")

    if (REPO_ROOT / ".zenodo.json").is_file():
        try:
            zen = json.loads((REPO_ROOT / ".zenodo.json").read_text(encoding="utf-8"))
            if zen.get("license") != "cc-by-4.0" or zen.get("upload_type") != "dataset":
                errors.append(".zenodo.json license/upload_type mismatch")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid .zenodo.json: {exc}")

    if (REPO_ROOT / "docs/llms.txt").is_file():
        llms_txt = (REPO_ROOT / "docs/llms.txt").read_text(encoding="utf-8")
        if ver and (ver not in llms_txt or compiled_date not in llms_txt):
            errors.append("docs/llms.txt missing current gateway version/date")
        for g in guides:
            rname = g["repository_full_name"].split("/")[1]
            if f"https://stunspot.github.io/{rname}/llms.txt" not in llms_txt:
                errors.append(f"docs/llms.txt missing link to {rname}/llms.txt")

    if (REPO_ROOT / "docs/robots.txt").is_file():
        robots = (REPO_ROOT / "docs/robots.txt").read_text(encoding="utf-8")
        if "Sitemap: https://stunspot.github.io/stunspots-guides/sitemap.xml" not in robots:
            errors.append("docs/robots.txt missing Sitemap directive")

    if (REPO_ROOT / "docs/_config.yml").is_file():
        cfg = (REPO_ROOT / "docs/_config.yml").read_text(encoding="utf-8")
        if "jekyll-sitemap" not in cfg:
            errors.append("docs/_config.yml missing jekyll-sitemap plugin")

    if (REPO_ROOT / "docs/_layouts/default.html").is_file():
        lay = (REPO_ROOT / "docs/_layouts/default.html").read_text(encoding="utf-8")
        m_ld = re.search(r'<script type="application/ld\+json">\s*([\s\S]*?)\s*</script>', lay)
        if not m_ld:
            errors.append("docs/_layouts/default.html missing application/ld+json block")
        else:
            try:
                ld = json.loads(m_ld.group(1))
                if ld.get("@type") != "DataCatalog" or ld.get("version") != ver or ld.get("dateModified") != compiled_date:
                    errors.append("JSON-LD @type/version/dateModified mismatch")
                ds = ld.get("dataset", [])
                if len(ds) != len(guides):
                    errors.append("JSON-LD dataset array length != guides count")
                for item in ds:
                    if not isinstance(item.get("description"), str) or len(item["description"]) < 50:
                        errors.append(f"JSON-LD nested Dataset missing valid description: {item.get('name')}")
            except json.JSONDecodeError as exc:
                errors.append(f"Invalid JSON-LD in docs/_layouts/default.html: {exc}")

    # 5. Stale date guard (outside CHANGELOG.md)
    for md in sorted(REPO_ROOT.rglob("*.md")):
        if ".git" in md.parts or md.name == "CHANGELOG.md":
            continue
        for ln_no, ln in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            if "2026-12-22" in ln:
                errors.append(f"{md.relative_to(REPO_ROOT).as_posix()}:{ln_no} stale date 2026-12-22")

    # 6. Local markdown link check (skipping fenced & inline code)
    link_rx = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
    for md in sorted(REPO_ROOT.rglob("*.md")):
        if ".git" in md.parts:
            continue
        for m in link_rx.finditer(strip_code(md.read_text(encoding="utf-8"))):
            tgt = m.group(1)
            if tgt.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = tgt.split("#", 1)[0].split("?", 1)[0]
            if clean and not (md.parent / clean).resolve().exists():
                errors.append(f"Broken local link in {md.relative_to(REPO_ROOT).as_posix()}: {tgt}")

    # 7. MANIFEST.md tracked-file count parity (when inside git repo)
    if (REPO_ROOT / "MANIFEST.md").is_file():
        manifest_md = (REPO_ROOT / "MANIFEST.md").read_text(encoding="utf-8")
        if ver and (f"`{ver}`" not in manifest_md or f"`{compiled_date}`" not in manifest_md):
            errors.append("MANIFEST.md missing current version or date")
        git_ls = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=REPO_ROOT, capture_output=True, text=True)
        if git_ls.returncode == 0:
            n_files = len([l for l in git_ls.stdout.splitlines() if l.strip()])
            if f"**Total Tracked Files:** `{n_files}`" not in manifest_md:
                errors.append(f"MANIFEST.md Total Tracked Files mismatch (actual repository files={n_files})")

    if errors:
        print(f"GATEWAY VERIFICATION FAILED ({len(errors)} error(s)):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"GATEWAY VERIFICATION PASSED: {len(guides)} guides ({mf['counts']['total_okf_concepts']} OKF concepts), v{ver} ({compiled_date}), JSON-LD + llms.txt + AGENTS.md + context7 + zenodo OK, 0 CRLF.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
