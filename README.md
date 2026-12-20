# China's Rising Scientific Authority in the IPCC: Opportunities for Global South Representation

Replication materials for the AR6 written-review and plenary analyses (manuscript Sections 4.2–4.3). Version 1.0, December 2026; supplementary documentation updated December 20, 2026. Working term-paper research materials; not a peer-reviewed release.

Working manuscript authors: Aurore Jousseaume de la Bretesche and Leo Ruesche Neggia (order in the shared manuscript). This is a private working repository; no public release or license is implied.

## Scope and design

This exploratory case study examines how China-attributed scientific and governmental actors exercise authority within IPCC assessment processes and whether interventions align with or respond to concerns independently expressed by other developing countries. The SPM is selected because it undergoes expert and governmental review and intergovernmental line-by-line approval in conjunction with scientific authors. The primary written unit is an archived review-comment record (not an independent argument). Plenary records are mention-linked evidence records, not speaking turns, and purposive cases are not a statistical sample.

| Source | All archive records | Government of China | Individuals recorded under China |
|---|---:|---:|---:|
| WGI first review | 5,634 | 0 | 97 |
| WGI final government review | 3,158 | 47 | 0 |
| WGII second-order review | 6,670 | 16 | 80 |
| WGIII second-order review | 4,645 | 11 | 46 |
| WGIII final government review | 4,954 | 108 | 0 |
| Total | 25,061 | 182 | 223 |

- 405 unique written records; 40 frozen researcher-reviewed pilot records and 365 additional LLM-assisted classifications awaiting researcher verification.
- 123 priority-bearing comments, 172 comment × priority assignments (107 Advances, 65 Qualifies). A priority assignment is not a representation finding.
- 98 uppercase CHINA mentions in three AR6 ENB PDFs (23 WGI, 23 WGII, 52 WGIII), plus eight separately located SR15 passages excluded from AR6 aggregate figures. Context-only and process-only rows remain identified. Multiple mentions can belong to one episode.
- 12 purposively selected relational cases and 25 WGIII final-review comparator source records (4 China, 21 other developing-country governments). These are qualitative documentary comparators, not an all-country census.

## Coding and interpretation

`documentation/codebook_v1.csv` and `documentation/priority_definitions_v1.csv` preserve the frozen definitions and exclusion rules. The five theory-informed thematic areas map to P01–P12: distributional equity (P01,P02,P03), means of implementation (P04,P05,P06), climate impacts (P07,P08,P10), mitigation and transition (P09,P12), knowledge inclusion (P11). These identify recurring concerns, not a unified set of preferred policies. The earlier G77/LDC/AOSIS benchmark list is provisional and is not an independent systematically coded constituency benchmark. Manuscript Section 4.3 relies on separately articulated positions in the documented cases.

The 13 primary-topic labels are single-label. The 8 justification labels are multi-label; percentages need not sum to 100. Priority directions concern the particular proposition; P09 includes technical threshold and pathway framing, not just advocacy for mitigation ambition. The audit includes a P09-excluded sensitivity check and a known-umbrella-excluded check; neither alters the frozen corpus. Government status is explicit official attribution; the individual category uses the recorded country field and does not establish nationality, affiliation or authorship. Stable source IDs and row numbers locate public records; they are linkable and do not anonymize the reviewers.

LLM-assisted contextual reading produced the saved annotations. Python performs extraction, joins, validation, counting and export, not semantic coding. The frozen 40-comment pilot was reviewed by the researcher; independent double coding and intercoder reliability were not performed. The other classifications and qualitative case annotations are provisional. Exact model build, complete prompt/session log, and sampling settings were not retained in the available files. Regenerating counts from recorded decisions does not establish independent agreement with those decisions; re-running an LLM is not guaranteed to reproduce them. No model calls, API credentials or network access are required for the supplied reproduction scripts.

## Evidentiary limits

- Missing WGII final government review is unobserved, not zero; the WGII and WGIII final SPM drafts were not retrieved. The WGII second-order SPM draft was not inspected. Author replies are unavailable for 155 final review records. Do not equate missing or generic responses with rejection or acceptance.
- ENB reporting is selective, not a complete transcript. An absent recorded intervention is not evidence that an actor did not advocate an issue. The SR15 locations are historical web section/line references, not PDF page numbers.
- Parallel alignment is not sufficient evidence of Pitkin-style responsiveness. Bridging requires observable amplification of separately voiced concerns; substitution requires an inadequately responsive representative claim; crowding out requires actual restriction or displacement attributable to China. No direct or exclusive causal effect follows from a change in text. The 12-case matrix preserves interpretive evidence; it is not computationally adjudicated.
- The complete paper also contains Section 4.1 on China's scientific and institutional presence. This package does not independently reproduce authorship, citation-network, modeling or financing data from that section. It does not contain Aurore's underlying working files; see `documentation/SECTION1_CHECKLIST.md` before representing this as replication for the entire paper.

## Supplementary tables

[Table A1 (coding framework) and Table A2 (analytical criteria for substantive representation)](documentation/SUPPLEMENTARY_TABLES.md) summarize the manuscript annexes, with links to the frozen operational definitions and case-level evidence. They are documentation only and do not alter the original coding or the 40/365 validation split.

## Source citations and location

`documentation/source_manifest.csv` lists the original filenames, archive/meeting landing pages, retrieval gaps, and SHA-256 hashes of collected source files where available. URLs are retained from the research records; they are not guaranteed permanent download links. `documentation/DATA_DICTIONARY.md` explains file grain and keys. Primary source copyrights and conditions remain separate from any license that the authors may choose for their original research material. Do not infer publication permission from availability of a file.

Data are in UTF-8 (some CSVs carry a BOM); Excel is not required for public reproduction. The supplied scripts recreate artifacts into `reproduced/`, leaving the archived/reference data untouched.

## Run the GitHub candidate

This edition contains derived coding variables, source locators, researcher-authored analytic summaries, code and numerical reference outputs. It omits the original review comment and author-reply strings, individual reviewer names/affiliations, ENB text windows, source PDFs/workbooks and private interpretive notes. It is a candidate for release, not a statement that all permissions or privacy questions have been resolved. Review derived tables and source terms before making a repository public. Keep the research archive private until publication/redistribution rights and coauthor approval are settled.

Requires only Python 3.10+ (tested with 3.12.16). Run from the repository root:

```sh
python reproduce.py
```

Expected: `PASS: all saved descriptive statistics and Section 2 audit match; 12 cases and 25 comparator locators verified structurally.`

The runner verifies corpus and priority counts, reconstructs the frozen statistical table (all source and actor scopes), recomputes the Section 2 audit including both sensitivity checks, compares the results with the reference outputs, and checks the case/comparator counts. This public runner does **not** regenerate the codes from raw text or independently validate the case interpretations. The raw extraction (`code/01_ipcc_extract_audit.py`, `code/07_section3_extract.py`) is provided for readers who separately obtain the original Excel archives from the IPCC source manifest: run the former with the directory containing the five workbooks; the latter also requires installing `openpyxl==3.1.5` and taking an output CSV path (the output will include raw text, so keep it out of public Git history). The historic full-coding script is included for its reusable statistics implementation; standalone assembly requires the full private annotations/raw inputs, which are not distributed in this candidate. No automatic download is attempted.

- `data/`: derived written coding, priority positions, mention index and priority positions, overlap audit, source coverage, selected plenary cases, relational case matrix and comparator locators.
- `code/`: historical source extraction and statistics scripts, and Section 2 audit.
- `results/`: frozen reference results for regression comparison.
- `documentation/`: codebook, definitions, source manifest, limitations, data dictionary, test log and release checklist.

## Citation and release

Before publishing, confirm the final author order, title and release/version citation (see `documentation/CITATION_TEMPLATE.md`). Obtain both coauthors' approval and decide on a license for the original code/data only; the candidate deliberately contains no license grant. Do not attach the full research archive to a public release. The checksums in `SHA256SUMS.txt` identify the exact distributed files.
