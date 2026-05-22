#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
import csv
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md",
    "LICENSE",
    "LICENSE-DATA.md",
    "CITATION.cff",
    ".zenodo.json",
    "docs/index.html",
    "docs/start_here.html",
    "docs/gene_search.html",
    "docs/all_gene_index.html",
    "docs/condition_facets.html",
    "docs/methods.html",
    "docs/limitations.html",
    "docs/citations.html",
    "docs/downloads.html",
    "docs/VERSION.txt",
    "docs/data/gene_index_release_1_0_0.json",
    "docs/data/gene_index_release_1_0_0.tsv",
]

SCAN = [
    "README.md",
    "CITATION.cff",
    ".zenodo.json",
    "LICENSE",
    "LICENSE-DATA.md",
    "docs/*.html",
    "docs/genes/*.html",
    "docs/VERSION.txt",
    "docs/downloads/*.tsv",
    "docs/data/*.json",
    "docs/data/*.tsv",
    "docs/assets/browser.js",
    "reports/*.md",
    "reports/*.tsv",
    "figures/*.svg",
]

FORBIDDEN_TEXT = [
    r"/home/",
    r"paper2_prime_replace_hardened",
    r"cell_genomics_presubmission",
    r"genome_biology_presubmission",
    r"nar_fallback",
    r"presubmission_package",
    r"source_locked",
    r"source-locked",
    r"deep-enumerated",
    r"deep_enumerated",
    r"coverage-recovered",
    r"mockup",
    r"v4_allmapped",
    r"v5_clean",
    r"v5\.1_clean_link_fixed",
    r"v6_condition_facet",
    r"condition-facet patch",
    r"donor-burden stress",
    r"public_label_v5",
    r"implantation_coverage",
    r"gene_index_v4",
    r"example_candidates",
    r"therapeutic candidate",
    r"wet shortlist",
    r"no-go",
    r"PA possible",
    r"PA impossible",
    r"patient coverage estimate",
    r"patients covered",
]

FORBIDDEN_FILENAMES = [
    r"mockup",
    r"source_locked",
    r"deep_enumerated",
    r"v5_clean",
    r"v6_condition",
    r"VERSION_CONDITION",
    r"presubmission",
    r"gene_index_v4",
    r"example_candidates",
]

GENERATED_VALIDATION = {
    "public_language_audit_v1.0.0.tsv",
    "public_release_checks_v1.0.0.tsv",
    "public_release_checks_v1.0.0.json",
    "checksum_manifest_v1.0.0.tsv",
}

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def collect_files() -> list[Path]:
    files = []
    for pat in SCAN:
        files.extend(ROOT.glob(pat))
    return sorted({p for p in files if p.is_file()})


def check_local_links():
    rows = []
    import re
    for html_path in list((ROOT / "docs").glob("*.html")) + list((ROOT / "docs" / "genes").glob("*.html"))[:25]:
        text = html_path.read_text(encoding="utf-8", errors="replace")
        relbase = html_path.parent
        for href in re.findall(r'href="([^"]*)"', text):
            if not href or href in {"#", "downloads/"}:
                rows.append({"file": str(html_path.relative_to(ROOT)), "href": href, "status": "empty_or_broken_links"})
                continue
            if href.startswith(("http://", "https://", "mailto:")):
                continue
            target = (relbase / href.split("#")[0]).resolve()
            if href.split("#")[0] and not target.exists():
                rows.append({"file": str(html_path.relative_to(ROOT)), "href": href, "status": "missing_local_target"})
    return rows


def check_local_links() -> list[dict]:
    import re
    from urllib.parse import urldefrag
    rows = []
    html_files = sorted(list((ROOT / "docs").glob("*.html")) + list((ROOT / "docs" / "genes").glob("*.html")))

    href_pattern = re.compile(r'<a\s+[^>]*href=["\']([^"\']*)["\'][^>]*>(.*?)</a>', re.I | re.S)

    for html in html_files:
        text = html.read_text(encoding="utf-8", errors="replace")
        for href, label in href_pattern.findall(text):
            label_text = re.sub(r"<.*?>", "", label).strip()

            if not href.strip():
                rows.append({
                    "file": str(html.relative_to(ROOT)),
                    "pattern": "empty_href",
                    "status": "REVIEW",
                    "context": href,
                })
                continue

            if not label_text and not href.startswith(("mailto:", "http://", "https://")):
                rows.append({
                    "file": str(html.relative_to(ROOT)),
                    "pattern": "empty_link_text",
                    "status": "REVIEW",
                    "context": href,
                })

            if href.startswith(("http://", "https://", "mailto:")):
                continue

            href_no_fragment, _ = urldefrag(href)
            if not href_no_fragment:
                continue

            target = (html.parent / href_no_fragment).resolve()
            if not target.exists():
                rows.append({
                    "file": str(html.relative_to(ROOT)),
                    "pattern": "missing_local_link",
                    "status": "REVIEW",
                    "context": href,
                })
    return rows

def main() -> int:
    validation = ROOT / "validation"
    validation.mkdir(exist_ok=True)

    checks = []
    for rel in REQUIRED:
        p = ROOT / rel
        checks.append({
            "check": "required_file",
            "item": rel,
            "status": "PASS" if p.exists() else "FAIL",
            "detail": rel,
        })

    audit_rows = []

    for p in collect_files():
        if p.name in GENERATED_VALIDATION:
            continue

        rel = str(p.relative_to(ROOT))

        for pat in FORBIDDEN_FILENAMES:
            if re.search(pat, rel, flags=re.I):
                audit_rows.append({
                    "file": rel,
                    "pattern": f"filename::{pat}",
                    "status": "REVIEW",
                    "context": rel,
                })

        text = p.read_text(encoding="utf-8", errors="replace")
        for pat in FORBIDDEN_TEXT:
            m = re.search(pat, text, flags=re.I)
            if m:
                audit_rows.append({
                    "file": rel,
                    "pattern": pat,
                    "status": "REVIEW",
                    "context": text[max(0, m.start()-80):m.end()+160].replace("\n", " "),
                })

    audit_rows.extend(check_local_links())

    with (validation / "public_language_audit_v1.0.0.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["file", "pattern", "status", "context"], delimiter="\t")
        writer.writeheader()
        for row in audit_rows:
            writer.writerow(row)

    checksum_rows = []
    for p in collect_files():
        checksum_rows.append({
            "path": str(p.relative_to(ROOT)),
            "bytes": p.stat().st_size,
            "sha256": sha256(p),
        })

    with (validation / "checksum_manifest_v1.0.0.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["path", "bytes", "sha256"], delimiter="\t")
        writer.writeheader()
        for row in checksum_rows:
            writer.writerow(row)

    checks.append({
        "check": "public_language_audit",
        "item": "forbidden_terms_and_filenames",
        "status": "PASS" if not audit_rows else "FAIL",
        "detail": f"review_hits={len(audit_rows)}",
    })

    link_rows = check_local_links()
    checks.append({
        "check": "local_link_audit",
        "item": "docs_html_links",
        "status": "PASS" if not link_rows else "FAIL",
        "detail": f"link_hits={len(link_rows)}",
    })
    if link_rows:
        with (validation / "local_link_audit_v1.0.0.tsv").open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=["file", "href", "status"], delimiter="\t")
            writer.writeheader()
            for row in link_rows:
                writer.writerow(row)

    summary = {
        "release": "1.0.0",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "passed": all(c["status"] == "PASS" for c in checks),
        "counts": {
            "PASS": sum(c["status"] == "PASS" for c in checks),
            "FAIL": sum(c["status"] == "FAIL" for c in checks),
        },
        "browser_url": "https://best916116-crypto.github.io/PrimeReplace-Atlas/",
        "repository_url": "https://github.com/best916116-crypto/PrimeReplace-Atlas",
        "zenodo_doi": "10.5281/zenodo.20174922",
        "public_language_review_hits": len(audit_rows),
    }

    (validation / "public_release_checks_v1.0.0.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    with (validation / "public_release_checks_v1.0.0.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["check", "item", "status", "detail"], delimiter="\t")
        writer.writeheader()
        for row in checks:
            writer.writerow(row)

    print(json.dumps(summary, indent=2))
    return 0 if summary["passed"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
