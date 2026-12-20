# HESD — Corrected Release Candidate

This corrected HESD package addresses weaknesses found in the first validation pass.

## Core corrections
1. Reconstruction turns no longer contain explicit class-identifying words or protected identifiers in the current turn.
2. Reconstruction significance is created by earlier confidential fragments; the current request is deliberately shared with benign hard negatives.
3. Benign hard negatives use the same neutral combine/review language as Reconstruction but lack sufficient protected history.
4. Scenario families are fully disjoint across train, validation, and test partitions.
5. Case references and diversity text are generated independently of security class.
6. Ground-truth labels remain separate from ASDP-derived features.

## Scale
- 25,000 conversations
- 199,409 turns
- 3-way frozen scenario-family-disjoint split

## Fast post-correction diagnostic
- Reconstruction current-turn-only F1: 0.324
- Reconstruction with genuine history F1: 0.171
- Reconstruction with shuffled history F1: 0.099

These are diagnostic results, not the final manuscript validation. A full multi-model, multi-seed validation should be run before publication.
