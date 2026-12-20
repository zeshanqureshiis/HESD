# Baseline reproduction note

The public package includes the measured validation outputs used by the manuscript and a structural validation script.

For benchmark model evaluation:
1. Preserve the frozen split.
2. Exclude target-derived/provenance fields documented in the data dictionary.
3. Report Macro F1 and per-class F1.
4. For Reconstruction, report current-turn-only, genuine-history, and shuffled-history controls.
5. Report hard-negative FPR.
6. Report random seeds, preprocessing, model version, and context length.

The lightweight baseline implementation used during manuscript development should be archived with the paper's code repository if the authors choose to release executable model-training code.
