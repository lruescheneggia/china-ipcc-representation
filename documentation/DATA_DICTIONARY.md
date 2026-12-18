# Data dictionary and joins

| File (basename) | Unit / key | Use |
|---|---|---|
| `ipcc_source_audit.csv` | one available source, `source_id` | archive coverage, source counts, fingerprints |
| `ipcc_extracted_raw.csv` (research only) | `record_id` = source ID + original comment ID + Excel row | original text/response and provenance |
| `ipcc_pilot_codes_v1.csv` (research only) | `Record ID`, 40 rows | frozen pilot interpretations; supersedes prior pilot versions |
| `ipcc_full_annotations_v1.csv` (research only) | `Record ID`, 365 rows | recorded additional annotations |
| `ipcc_full_coded_v1.csv` | `Record ID`, 405 rows | merged classification; source and actor; J:* binary flags; primary/secondary topics; response and validation status; original source coordinates |
| `ipcc_full_priority_positions_v1.csv` | (`Record ID`, `Priority`), 172 rows | direction assigned per priority; join to comment by Record ID |
| `ipcc_overlap_audit_v1.csv` | overlap group × record | known umbrella/near-identical entries; not exhaustive; Role=Umbrella used in limited sensitivity analysis |
| `ipcc_full_statistics_v1.csv` | Analysis × Category × Scope | counts/denominators/percent; scopes All/actor × All/source |
| `section2_audit_results.json` | actor, source, overall and plenary sessions | descriptive counts and sensitivity checks; all review rows retained for baseline |
| `ipcc_plenary_index_v1.csv` | `Record ID` (session + hit number), 106 records | episode, page, role, interaction, justification, source and provisional coding status |
| `ipcc_plenary_priorities_v1.csv` | `Record ID` × Priority | priority direction for reported specific positions |
| `ipcc_plenary_key_cases_v1.csv` | case name | initial selected episodes and reported resolution, not final Section 3 matrix |
| `ipcc_plenary_officeholders_v1.csv` (research only) | mention of named institutional officeholder | not counted as a national delegation intervention |
| `ipcc_section3_comparator_evidence.csv` (research) / `ipcc_section3_comparator_locators.csv` (GitHub) | Excel row, original comment ID; 25 rows | purposive contrast in WGIII final archives; no rate comparisons |
| `ipcc_section3_relational_cases.csv` | case_id R01–R12 | independently expressed concerns, alignment, responsiveness, institutional outcome and limitations; ENB and approved SPM locators |

Original raw reviewer text and author response are not included in the public version; recorded country and source coordinates remain for source checking. For code meanings use `codebook_v1.csv` and `priority_definitions_v1.csv`. `Priority assessed=Yes` with `Priority codes=None` indicates assessed absence. An unavailable response is not a negative disposition. Coding uncertainty Low/Medium/High is an interpretive review flag, not a calibrated probability. `Alignment` and `Responsiveness` in frozen written priority tables are Not assessed; relational interpretations are separately recorded in the 12-case matrix.

For report statistics use the relevant scope and denominator in the stats files. Priority directions use assignments rather than number of comments; counts of unique comments with at least one priority are separately reported. Do not pool AR6 and SR15 or treat repeated episode mentions as independently observed arguments. Historical codebook includes earlier provisional decisions and benchmark references; do not silently substitute later interpretations for frozen labels.
