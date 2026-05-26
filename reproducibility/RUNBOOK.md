# PrimeReplace Atlas reproducibility runbook

This runbook documents the expected release-reconstruction workflow for reviewer and maintainer use. The current repository contains public release tables, browser pages, validation outputs, and release documentation. A complete raw-input-to-browser regeneration workflow should be locked before NAR Database full submission or a v1.0.2 release.

## Current status

- Public browser and downloadable tables are available without login.
- v1.0.1 release-surface checks are recorded in `validation/release_validation_report_v1.0.1.md` and `validation/release_table_checks_v1.0.1.tsv`.
- Upstream official source candidates and current lock status are recorded in `reproducibility/inputs.lock.tsv`.
- Some upstream inputs are official-current observations rather than confirmed original v1.0.1 build inputs.

## Intended reconstruction workflow

1. Create a clean environment.
2. Download exact upstream files listed in `reproducibility/inputs.lock.tsv`.
3. Verify provider checksums or locally recorded SHA256 checksums.
4. Parse ClinVar GRCh38 VCF records and filter pathogenic/likely pathogenic records according to the documented public release rules.
5. Map records to MANE/GENCODE transcript structures.
6. Enumerate transcript units: single exon, adjacent exon block, and boundary-CDS/coding-payload units.
7. Generate gene-level summaries, condition-associated record groups, condition-unit coverage tables, architecture labels, and caveat flags.
8. Build static browser pages and downloadable TSV tables.
9. Run validation checks and public-language audit.
10. Package public tables, static browser, validation reports, repository snapshot, checksums, and README for Zenodo.
11. Create an immutable GitHub tag and GitHub Release for the exact Zenodo source state.
12. Publish a Zenodo DOI-versioned archive and update `CITATION.cff`, `.zenodo.json`, README, and browser citation page.

## Required release commands to formalize

The current repository should add or document commands equivalent to:

```bash
python scripts/build_atlas_from_inputs.py --inputs reproducibility/inputs.lock.tsv --out build/release_1.0.2
python scripts/build_browser.py --release build/release_1.0.2 --docs docs
python scripts/validate_public_release.py --release 1.0.2
python scripts/write_release_manifest.py --release 1.0.2
```

If the full raw-input-to-browser pipeline is not distributed, the manuscript and README should state that the repository provides an archived derived-data snapshot and reviewer-facing validation artifacts, while upstream source resources are public but not mirrored in the repository.

## Acceptance gates before NAR full submission

- `inputs.lock.tsv` contains exact file URLs, observed file dates, sizes, and checksums for ClinVar, MANE, GENCODE, and genome build files.
- A GitHub tag/release exists for the exact Zenodo source state.
- Zenodo archive contains top-level `README_ZENODO.md`, `MANIFEST.tsv`, `SHA256SUMS.tsv`, `DATA_DICTIONARY_v*.md`, `TABLE_INVENTORY_v*.tsv`, `PROVENANCE_LOCK_v*.tsv`, and `VALIDATION_SUMMARY_v*.md`.
- Public browser downloads page links to release metadata, validation, data dictionary, table inventory, DOI, license manifest, and maintenance policy.
- Example gene pages and public TSV files pass smoke tests.
- Claim-boundary audit confirms no unsupported claims of patient coverage, therapeutic suitability, editing efficiency, safety, efficacy, or clinical actionability.
