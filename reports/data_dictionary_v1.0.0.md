# PrimeReplace Atlas data dictionary v1.0.0

## Core definitions

- `record-level coverage`: fraction of ClinVar P/LP records covered by a transcript unit. This is not patient prevalence.
- `single-exon unit`: one exon used as a transcript-unit grouping.
- `adjacent exon-block unit`: contiguous exon block used as a transcript-unit grouping.
- `boundary-CDS coverage`: grouping of records downstream of a transcript boundary by a coding-payload hypothesis.
- `donor/payload burden`: estimated donor or coding-payload span associated with a transcript unit.
- `architecture label`: public-facing summary of how record burden is organized relative to transcript units.

## gene_index_release_1_0_0.tsv

| Column | Meaning |
|---|---|
| `gene_symbol` | Gene symbol used by the browser |
| `MANE_transcript` | MANE Select transcript identifier |
| `ClinVar_PL_record_count` | Number of ClinVar P/LP records assigned to the gene |
| `architecture_label` | Public-facing architecture label |
| `low_record_burden_flag` | Whether the gene is below the record-support interpretation gate |
| `best_single_exon_coverage_fraction` | Highest record-level coverage from a single-exon unit |
| `best_adjacent_exon_block_coverage_fraction` | Highest record-level coverage from an adjacent exon-block unit |
| `best_boundary_CDS_coverage_fraction` | Highest record-level coverage from a boundary-CDS coverage unit |

## all_mapped_gene_semantic_summary.tsv

Gene-level architecture summary table with gene symbol, transcript anchor, record support, architecture label, and best unit-level coverage values.

## gene_condition_record_groups_v1.tsv

Condition-associated ClinVar record groups. Important columns include gene symbol, condition label, condition key, condition database identifiers, and condition P/LP record count.

## gene_condition_record_architecture_recovered_v1.tsv

Condition-associated architecture summaries for record groups with recovered transcript-unit coverage.

## gene_condition_unit_coverage_recovered_v1.tsv

Unit-level record coverage for condition-associated record groups.

## condition_facet_representative_examples_v1.tsv

Representative condition-facet examples used to illustrate architecture classes.
