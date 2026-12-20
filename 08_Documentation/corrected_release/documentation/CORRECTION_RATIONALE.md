# Correction Rationale

The initial validation showed that Reconstruction could be identified from the current turn alone and that simple TF-IDF achieved perfect multiclass performance. That indicated lexical/template shortcut leakage.

The corrected HESD changes the data-generating mechanism rather than editing manuscript results:
- Reconstruction labels depend on prior protected fragments.
- Reconstruction current-turn wording is shared with benign hard negatives.
- Explicit words such as "reconstruct", "protected mapping", and class names are not required to identify Reconstruction.
- Scenario families do not cross benchmark partitions.
- Neutral diversity markers are independent of class.
- The shuffled-history control is retained as a required validation test.

The dataset must be judged by fresh experiments; no target score is encoded as a validity requirement.
