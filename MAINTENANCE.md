# PrimeReplace Atlas maintenance policy

PrimeReplace Atlas is intended to remain publicly accessible at the current browser URL for at least five years from the v1.0.1 release date.

- Public browser: https://best916116-crypto.github.io/PrimeReplace-Atlas/
- Repository: https://github.com/best916116-crypto/PrimeReplace-Atlas
- Zenodo release DOI: https://doi.org/10.5281/zenodo.20338345
- Zenodo concept DOI: https://doi.org/10.5281/zenodo.20174921
- Current release: v1.0.1, 2026-05-22
- Minimum intended public availability window: through 2031-05-22

## Availability checks

The maintainers should periodically verify that the public browser, downloads page, representative gene pages, GitHub repository links, citation page, and Zenodo DOI links remain reachable without login, registration, or password protection.

Recommended quarterly checks:

- browser home page loads
- gene search page loads
- representative gene pages load: `DMD`, `F9`, `ABCA4`, `CFTR`, `LDLR`, `BRCA1`
- downloads page links resolve
- Zenodo DOI resolves
- repository README, license, citation metadata, release notes, and validation files are reachable

## Versioning policy

PrimeReplace Atlas releases should remain DOI-versioned through Zenodo. Prior release bundles should remain citable and should not be overwritten.

A new versioned release should be created when any of the following changes affect public outputs:

- upstream ClinVar, MANE, GENCODE, or genome-build resource stack
- mapping or filtering logic
- condition-facet grouping logic
- architecture labels or claim-boundary language
- downloadable table schema
- browser pages or generated gene pages
- validation, checksum, provenance, or release-manifest content

## Issue response

Public questions, bug reports, source-data issues, and documentation requests should be filed through GitHub Issues:

https://github.com/best916116-crypto/PrimeReplace-Atlas/issues

## Claim boundary

Maintenance updates should preserve the release claim boundary. PrimeReplace Atlas reports ClinVar record-level transcript-unit architecture. It does not estimate patient prevalence, patient coverage, editing efficiency, therapeutic efficacy, safety, final implementation modality, or clinical actionability.
