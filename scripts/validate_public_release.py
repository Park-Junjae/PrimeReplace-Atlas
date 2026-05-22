#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urldefrag

ROOT = Path(__file__).resolve().parents[1]

RELEASE = "1.0.1"
ZENODO_RELEASE_DOI = "10.5281/zenodo.20338345"
ZENODO_CONCEPT_DOI = "10.5281/zenodo.20174921"
PREVIOUS_RELEASE_DOI = "10.5281/zenodo.20174922"

PUBLIC_LANGUAGE_AUDIT = f"public_language_audit_v{RELEASE}.tsv"
PUBLIC_RELEASE_JSON = f"public_release_checks_v{RELEASE}.json"
PUBLIC_RELEASE_TSV = f"public_release_checks_v{RELEASE}.tsv"
CHECKSUM_MANIFEST = f"checksum_manifest_v{RELEASE}.tsv"

BROWSER_URL = "https://best916116-crypto.github.io/PrimeReplace-Atlas/"
REPOSITORY_URL = "https://github.com/best916116-crypto/PrimeReplace-Atlas"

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
    "docs/DEPLOYED_AT.txt",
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
    "docs/DEPLOYED_AT.txt",
    "docs/downloads/*.tsv",
    "docs/data/*.json",
    "docs/data/*.tsv",
    "data/**/*.tsv",
    "docs/assets/browser.js",
    "reports/*.md",
    "reports/*.tsv",
    "figures/*.svg",
]

DOI_CHECK_FILES = [
    "README.md",
    "CITATION.cff",
    ".zenodo.json",
    "docs/VERSION.txt",
    "docs/citations.html",
    "docs/condition_facets.html",
    "reports/release_notes_v1.0.1.md",
]

EXPECTED_DOI_EXEMPTIONS = {
    ".zenodo.json",
}

STALE_DOI_EXEMPTIONS = {
    "reports/release_notes_v1.0.1.md",
}

STALE_DOIS = [
    PREVIOUS_RELEASE_DOI,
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
    r"best_downstream_CDS_implantation",
    r"downstream_CDS_implantation",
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
    r"best_downstream_CDS_implantation",
    r"downstream_CDS_implantation",
    r"example_candidates",
]

GENERATED_VALIDATION = {
    PUBLIC_LANGUAGE_AUDIT,
    PUBLIC_RELEASE_TSV,
    PUBLIC_RELEASE_JSON,
    CHECKSUM_MANIFEST,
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
    for pattern in SCAN:
        files.extend(ROOT.glob(pattern))
    return sorted({p for p in files if p.is_file()})


def add_doi_audit_rows() -> list[dict[str, str]]:
    rows = []

    for rel in DOI_CHECK_FILES:
        path = ROOT / rel
        if not path.exists():
            continue

        text = path.read_text(encoding="utf-8", errors="replace")

        if rel not in EXPECTED_DOI_EXEMPTIONS and ZENODO_RELEASE_DOI not in text:
            rows.append({
                "file": rel,
                "pattern": "missing_expected_zenodo_release_doi",
                "status": "REVIEW",
                "context": ZENODO_RELEASE_DOI,
            })

        for old in STALE_DOIS:
            if rel not in STALE_DOI_EXEMPTIONS and old in text:
                rows.append({
                    "file": rel,
                    "pattern": "stale_zenodo_doi",
                    "status": "REVIEW",
                    "context": old,
                })

    return rows


def check_local_links() -> list[dict[str, str]]:
    rows = []
    html_files = sorted(
        list((ROOT / "docs").glob("*.html")) +
        list((ROOT / "docs" / "genes").glob("*.html"))
    )

    href_pattern = re.compile(
        r'<a\s+[^>]*href=["\']([^"\']*)["\'][^>]*>(.*?)</a>',
        re.I | re.S,
    )

    for html_path in html_files:
        text = html_path.read_text(encoding="utf-8", errors="replace")

        for href, label in href_pattern.findall(text):
            href = href.strip()
            label_text = re.sub(r"<.*?>", "", label).strip()

            if not href:
                rows.append({
                    "file": str(html_path.relative_to(ROOT)),
                    "pattern": "empty_href",
                    "status": "REVIEW",
                    "context": href,
                })
                continue

            if not label_text and not href.startswith(("mailto:", "http://", "https://")):
                rows.append({
                    "file": str(html_path.relative_to(ROOT)),
                    "pattern": "empty_link_text",
                    "status": "REVIEW",
                    "context": href,
                })

            if href.startswith(("http://", "https://", "mailto:")):
                continue

            href_no_fragment, _ = urldefrag(href)
            if not href_no_fragment:
                continue

            target = (html_path.parent / href_no_fragment).resolve()
            if not target.exists():
                rows.append({
                    "file": str(html_path.relative_to(ROOT)),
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
        path = ROOT / rel
        checks.append({
            "check": "required_file",
            "item": rel,
            "status": "PASS" if path.exists() else "FAIL",
            "detail": rel,
        })

    audit_rows = []

    for path in collect_files():
        if path.name in GENERATED_VALIDATION:
            continue

        rel = str(path.relative_to(ROOT))

        for pattern in FORBIDDEN_FILENAMES:
            if re.search(pattern, rel, flags=re.I):
                audit_rows.append({
                    "file": rel,
                    "pattern": f"filename::{pattern}",
                    "status": "REVIEW",
                    "context": rel,
                })

        text = path.read_text(encoding="utf-8", errors="replace")
        for pattern in FORBIDDEN_TEXT:
            match = re.search(pattern, text, flags=re.I)
            if match:
                audit_rows.append({
                    "file": rel,
                    "pattern": pattern,
                    "status": "REVIEW",
                    "context": text[max(0, match.start() - 80):match.end() + 160].replace("\n", " "),
                })

    audit_rows.extend(add_doi_audit_rows())
    audit_rows.extend(check_local_links())

    with (validation / PUBLIC_LANGUAGE_AUDIT).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["file", "pattern", "status", "context"],
            delimiter="\t",
        )
        writer.writeheader()
        for row in audit_rows:
            writer.writerow(row)

    checksum_rows = []
    for path in collect_files():
        checksum_rows.append({
            "path": str(path.relative_to(ROOT)),
            "bytes": path.stat().st_size,
            "sha256": sha256(path),
        })

    with (validation / CHECKSUM_MANIFEST).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["path", "bytes", "sha256"], delimiter="\t")
        writer.writeheader()
        for row in checksum_rows:
            writer.writerow(row)

    checks.append({
        "check": "public_release_audit",
        "item": "forbidden_terms_filenames_local_links_and_doi_lock",
        "status": "PASS" if not audit_rows else "FAIL",
        "detail": f"review_hits={len(audit_rows)}",
    })

    summary = {
        "release": RELEASE,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "passed": all(row["status"] == "PASS" for row in checks),
        "counts": {
            "PASS": sum(row["status"] == "PASS" for row in checks),
            "FAIL": sum(row["status"] == "FAIL" for row in checks),
        },
        "browser_url": BROWSER_URL,
        "repository_url": REPOSITORY_URL,
        "zenodo_doi": ZENODO_RELEASE_DOI,
        "zenodo_concept_doi": ZENODO_CONCEPT_DOI,
        "previous_release_doi": PREVIOUS_RELEASE_DOI,
        "public_language_review_hits": len(audit_rows),
    }

    (validation / PUBLIC_RELEASE_JSON).write_text(
        json.dumps(summary, indent=2) + "\n",
        encoding="utf-8",
    )

    with (validation / PUBLIC_RELEASE_TSV).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["check", "item", "status", "detail"], delimiter="\t")
        writer.writeheader()
        for row in checks:
            writer.writerow(row)

    print(json.dumps(summary, indent=2))
    return 0 if summary["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
