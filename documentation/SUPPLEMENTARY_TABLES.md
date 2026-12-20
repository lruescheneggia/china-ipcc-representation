# Supplementary tables accompanying the term paper

**Working manuscript:** *China's Rising Scientific Authority in the IPCC: Implications for Global South Representation*  
**Scope:** AR6 written-review and plenary analysis (manuscript Sections 4.2–4.3).

## Table A1. Coding framework and operational definitions for the analysis of IPCC interventions

| Coding dimension | Categories and decision rules |
|---|---|
| Unit of analysis | One archived written comment record; separately, one mention-linked plenary evidence record, not necessarily a distinct speaking turn. |
| Actor | Explicitly attributed Chinese government submission or individual reviewer recorded under China; country designation does not establish nationality, affiliation or authorship. Plenary actor roles are separately identified. |
| Primary topic | Physical climate science; scientific methodology; vulnerability and impacts; adaptation; mitigation; equity; development; finance; technology; knowledge inclusion; institutional procedure; editorial; other / insufficient context. One primary topic per comment. |
| Justification | Scientific; methodological; epistemic uncertainty; procedural; developmental; political or normative; communicative; unspecified. Multiple codes may be assigned; unspecified is exclusive. |
| Developing-country concerns | Twelve priority categories grouped into five thematic areas (see Table 2 in the manuscript and priority_definitions_v1.csv). Multiple priority codes may apply. |
| Direction of intervention | Advances; qualifies; opposes; neutral / unclear. Applied to specific priority-related propositions, not presumed political preferences. |
| Representative claim | Explicit; absent; unclear. Explicit requires evidence of a claim to speak on behalf of a wider constituency. |
| Institutional response | Accepted; partially accepted; rejected; clarified; acknowledged; generic revision; cross-reference; not applicable; unavailable; indeterminate. |
| Textual outcome | Confirmed; partially confirmed; not confirmed; unobservable. Requires independent comparison of relevant document versions. |
| Coding uncertainty | Low; medium; high. Interpretive ambiguity flag, not a probability or intercoder reliability measure. |

Source: Authors' coding framework. See [frozen codebook](codebook_v1.csv) and [priority definitions](priority_definitions_v1.csv) for operational definitions, inclusion and exclusion rules. The written coding unit is the original archived comment, not each argument. The 40-comment researcher-reviewed pilot and 365 additional LLM-classified records are preserved in the replication data; independent double coding was not conducted. This table summarizes the documented frame, rather than recoding any record.

## Table A2. Analytical criteria for assessing substantive representation within the IPCC

| Analytical concept | Evidence required | Insufficient evidence |
|---|---|---|
| Alignment | Convergence with a concern independently expressed by another developing country. | Shared developing-country identity. |
| Responsiveness | Observable engagement with or support for an independently expressed concern. | Parallel articulation of similar positions. |
| Bridging | Mobilization of authority to amplify concerns expressed by other developing countries. | The expression of a broadly shared priority alone. |
| Substitution | Advancement of particular interests as collective interests without adequate responsiveness to the wider constituency. | Disagreement with another developing country. |
| Crowding out | Evidence of displacement, exclusion or restricted opportunities attributable to China's involvement. | Unequal geographical distribution of authorship alone. |

Source: Authors' analytical framework informed by Pitkin's *The Concept of Representation* (1972 edition, 209–12). See the [12-case relational matrix](../data/ipcc_section3_relational_cases.csv), [comparator locators](../data/ipcc_section3_comparator_locators.csv) and [data dictionary](DATA_DICTIONARY.md). A finding of alignment, responsiveness or institutional accommodation is not by itself proof of a formal representative mandate or an exclusive causal effect.

## Data availability and replication

The electronic supplementary materials contain the derived coded dataset of 405 written records, priority assignments, plenary mention index, twelve purposively selected relational cases, comparator locators, full coding definitions, source documentation and Python reproduction scripts. Original source documents remain available through the IPCC review archives and Earth Negotiations Bulletin; see the [source manifest](source_manifest.csv). Stable comment identifiers, document references and source locations are retained for independent checking. The scripts reproduce the descriptive statistics from saved coding decisions, not the independent semantic classification of comments or the qualitative adjudication of cases. The package does not independently reproduce authorship, network, modelling or funding data in Section 4.1.
