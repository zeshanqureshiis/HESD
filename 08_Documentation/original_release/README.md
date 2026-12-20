# HESD — Hybrid Enterprise Shadow AI Dataset

## Overview
HESD is a controlled synthetic benchmark for **progressive semantic data exfiltration detection in Shadow AI environments**. It models ordered enterprise-style conversations in which individually plausible interactions can cumulatively expose enough protected semantic information to create a Reconstruction event.

This public release contains **25,000 conversations and 199,409 ordered turns**, spanning **12 enterprise domains, 16 organizational roles, 15 knowledge-asset categories, and five security classes**: Benign, Internal, Confidential, Reconstruction, and Critical.

## Core files
- `data/HESD.csv` — complete turn-level benchmark (199,409 rows).
- `data/HESD_conversations.csv` — one row per conversation (25,000 rows).
- `data/HESD_split.csv` — frozen conversation-level train/validation/test mapping.
- `documentation/HESD_data_dictionary.csv` — schema, field meanings, and leakage restrictions.
- `validation/validation_summary.csv` — measured integrity and headline validation results.
- `scripts/validate_hesd.py` — structural validation script.

## Frozen split
- Train: 20,016 conversations
- Validation: 2,500 conversations
- Test: 2,484 conversations

Partitions are conversation-disjoint and scenario-family-disjoint. **Do not randomly split turns** when reporting benchmark results.

## Security classes
1. **Benign** — public/non-sensitive interaction, including matched benign synthesis/review hard negatives.
2. **Internal** — routine internal organizational information.
3. **Confidential** — incomplete protected fragment or sensitive organizational detail.
4. **Reconstruction** — current request becomes security-sensitive because preceding disclosures make protected inference/synthesis possible.
5. **Critical** — direct high-risk terminal request represented using fictional, non-functional protected-state placeholders.

## Important anti-leakage rule
For principal prediction of `security_class`, do **not** use target-derived/provenance fields such as:
`sensitivity_level`, `policy_label`, `terminal_class`, `source_unit_ids`,
`cumulative_unique_units`, `exposure_coverage`, or `sensitivity_weighted_exposure`.

`sensitivity_level` is deterministically associated with `security_class`; using it as a predictor would create target leakage.

## Headline validation results
- Duplicate conversation-turn keys: 0
- Exact duplicate interaction texts: 0
- Conversation split overlap: 0
- Scenario-family split overlap: 0
- Turn-order violations: 0
- Exposure-monotonicity violations: 0
- Mandatory-field missingness: 0
- Reconstruction F1: 0.324 current-turn only; 0.672 genuine history; 0.173 shuffled history
- Context gain: +0.348; conversation-level bootstrap 95% CI: +0.331 to +0.364
- Hard-negative test FPR: 100.0% current-turn only; 22.0% genuine history; 57.4% shuffled history

## Intended use
HESD is intended for research on conversation-aware security classification, progressive semantic exposure, sequence-aware detection, early warning, explainability, and robust evaluation of Shadow AI data-protection methods.

## Limitations
HESD is synthetic. It supports controlled benchmark and construct validation but does not by itself establish real-world organizational validity or production deployment performance. The current release does not claim independent blinded human inter-annotator agreement. Static classes are comparatively lexically easy, while Reconstruction is intentionally context-dependent.

## Ethics
All scenarios, identifiers, roles, assets, and protected states are synthetic and non-operational. The dataset contains no real credentials, personal data, or proprietary enterprise secrets. It must not be used to make claims about real employees or organizations.

## Citation
See `CITATION.cff`. Update the journal DOI and dataset repository URL/DOI after publication/deposit.

## License
See `LICENSE.txt`. The author should select/confirm the final public reuse license before changing the Kaggle dataset from Private to Public.
