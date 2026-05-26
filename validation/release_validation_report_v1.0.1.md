# PrimeReplace Atlas release validation report v1.0.1

Generated for NAR Database readiness review on 2026-05-26.

## Scope

This report summarizes reviewer-facing checks for the public v1.0.1 release surface: downloadable TSV tables, archive checksums, example gene pages, and claim-boundary metadata. It supplements the machine-readable public release checks in `validation/public_release_checks_v1.0.1.json` and `validation/public_release_checks_v1.0.1.tsv`.

The checks are release-surface checks, not biological revalidation of every ClinVar record. Record support and record-level coverage remain ClinVar record denominators, not patient, prevalence, allele-frequency, or therapeutic-coverage denominators.

## Summary

| Check area | Result | Evidence |
|---|---:|---|
| Public release validator | PASS | `validation/public_release_checks_v1.0.1.json`: 19 PASS, 0 FAIL |
| Public-language audit | PASS | `public_language_review_hits = 0` in v1.0.1 validator |
| Downloadable TSV tables checked | 10 | `validation/release_table_checks_v1.0.1.tsv` |
| Total downloadable table rows checked | 239,660 | Sum of data rows across the 10 public TSV tables |
| Example gene pages checked | 6/6 present | DMD, F9, ABCA4, CFTR, LDLR, BRCA1 |
| Zenodo archive file SHA256 values recorded | 6 | `reports/release_manifest_v1.0.1.tsv` |

## Downloadable table checks

| Table | Rows | Columns | SHA256 |
|---|---:|---:|---|
| `all_mapped_gene_semantic_summary.tsv` | 5,738 | 25 | `0a00744e800458d1e69ff7844fad6f12cb2b97b48461c7215a217df421c48150` |
| `all_mapped_low_burden_interpretation_flags.tsv` | 3,459 | 4 | `b2ee0b51d91dbf88993fda220909084e94c2948d11eaf1e6f69a998d37cee670` |
| `all_mapped_semantic_class_summary.tsv` | 9 | 5 | `55fba9ce02c83f4cf1951ea42f38c382ba3a9132a88d600418c1bf0dfa4b45f5` |
| `all_mapped_unit_type_summary.tsv` | 3 | 5 | `a0b502dafcefacd80360f96a99c7a33e2c55c8370775f27c5e5e220d46f4bb8f` |
| `allmapped_unique_variant_coordinate_sensitivity.tsv` | 5,738 | 10 | `04e5824c6aa5deca9fea040695c2000c6369086eccb3d1644fd0c3684e8c540e` |
| `condition_architecture_class_summary_recovered_v1.tsv` | 9 | 2 | `ac05fa870d8b57924efbe3c2f051cdbeec0a6ababe00b14cd787831f58635d1e` |
| `condition_facet_representative_examples_v1.tsv` | 42 | 12 | `4d7bf07a76cadbf6bdb4e741fd0fc048ac5a208b3228221146b110e24c1b0057` |
| `gene_condition_record_architecture_recovered_v1.tsv` | 32,273 | 23 | `c77b5ef4cd49eae5d879d6dd60b71b0d0383c5eecbcc72388513a8dc292ba851` |
| `gene_condition_record_groups_v1.tsv` | 32,273 | 18 | `7b2ae89699481dd231c7d1e96000204c2ab4946ea54ebf430335cfbaa9f28a25` |
| `gene_condition_unit_coverage_recovered_v1.tsv` | 160,125 | 12 | `f7d703ab11caa065d8864cf556abfc0d1f560efccfd66e66a499ea3047fe215d` |

## Example gene-page smoke tests

| Gene | Page | Result | Bytes | SHA256 |
|---|---|---|---:|---|
| DMD | `docs/genes/DMD.html` | present | 4,142 | `e3d55c8c62231fa2155854bdd355ea4081c3866b69e88dc19eb0d2943d6f30a9` |
| F9 | `docs/genes/F9.html` | present | 3,335 | `aa82006f3ea3f2ea4ae8ed51c33a9ad663d8bfbc4532fef045b8d2ee6bbab49d` |
| ABCA4 | `docs/genes/ABCA4.html` | present | 4,037 | `5298aafcc09ffbc5c278087ed082f543dd6c256a2fcbfd2b0c3b08fc96dd19e1` |
| CFTR | `docs/genes/CFTR.html` | present | 4,022 | `ba53a757160d7add68b93a096efb0b75a4f1465dc38acdf71fd0afd50c76923c` |
| LDLR | `docs/genes/LDLR.html` | present | 3,958 | `7e21736bce473ae1c613095efef5fc1aed3ff0f2ab93c601d735203e25a32371` |
| BRCA1 | `docs/genes/BRCA1.html` | present | 4,083 | `d757153e42ac1a86098760ae74d1885a6fa21ea3b45c723549429a90e2d0ee40` |

## Known release-hygiene limitations

- The current repository has a `v1.0.0` tag, but no `v1.0.1` GitHub tag or GitHub Release was observed during the 2026-05-26 review.
- The v1.0.1 Zenodo DOI is the current release DOI, but the archived repository/browser payloads preserve some v1.0.0 filenames and browser cache markers because v1.0.1 was a citation and archival-metadata alignment release over the prior biological table baseline.
- Exact upstream source URLs, source-file checksums, and a raw-input-to-browser regeneration workflow should be added before manuscript submission or in a subsequent v1.0.2 release.

## Recommended acceptance gate before manuscript submission

Before NAR Database full submission, create an immutable GitHub tag/release for the exact DOI-bearing source state, publish a top-level release manifest and provenance lock in Zenodo, and extend this report with upstream source checksums and schema-level required-column validation.
