# Reproducibility status and provenance

| Component | Evidence included | Status |
|---|---|---|
| Original and corrected release | Exact hashes and both original validators; archived aggregate results | Byte equality and structural checks verified using the supplied archives |
| Historical generation | Release-derived extraction/replay scripts, recorded mapping, aggregate audit | Exact replay verified; historical generator and independent semantic annotation rules not recovered |
| Classical baseline | Original executable run.py and measured aggregate results | Runnable with authorized original ZIP; saved results preserved |
| History baseline | Original executable run.py and measured aggregate results | Independent history-feature reimplementation; not the exact historical baseline |
| BiLSTM | Original six-run Colab notebook, configuration, training logs and aggregate results | Actual saved predictions verified; no new GPU training in consolidation |
| DeBERTa-v3-base | Earlier planned Colab notebook, actual reduced-run configs/logs and aggregate results | Actual saved predictions verified; final reduced Kaggle notebook absent |
| Qwen3-8B | Actual configuration incl. prompt, history stats, aggregate results | Actual saved predictions verified; final Kaggle notebook absent |
| Full validation report | Original JSON/CSV and eight figures | Aggregate files archived; original full-report generator not recovered |

## Detailed notes

- Original archived history evaluation reports Reconstruction F1 0.324/0.672/0.173 for current/genuine/shuffled. The separately supplied feature-based reproduction reports 0.316/0.557/0.316 for current/genuine/reassigned. These are distinct protocols and are not substituted for one another.
- In the supplied release, 353 Reconstruction turns have no preceding recorded source IDs and zero cumulative recorded units. The union of source IDs reproduces cumulative counts for all rows. Observed sensitivity-weighted exposure offsets relative to 0.16 times cumulative unique units are 0 for Benign/Internal/Confidential, 0.12 for Reconstruction and 0.20 for Critical. These are descriptive observations, not an independently authenticated generation formula.
- The original dataset files and their archived scores are unchanged. No paraphrastic dataset modifications, relabeling, new benchmark, or fabricated human annotation has been introduced.
- The data dictionary's identifier allowance is for grouping/split integrity only, not a model input for principal text-based classification.
- The common 2,000-turn evaluation has 97 positive instances, 1,903 negatives and 1,368 conversations. The common-subset comparison was recalculated directly from archived per-turn predictions using conversation/turn identifiers.
- The stored training argument JSONs are preserved except for removal of the credential field; this does not change the experimental settings. Raw checkpoints and prediction files can be accessed from the original locally retained result archives when authorized.
- The archived release README contains historical wording about public release; that wording is retained for provenance and is not a grant of access or a statement of current publication status.
- Exact pretrained model revisions are not recorded in the supplied final DeBERTa and Qwen3 configurations. The final run notebooks and model revisions should be documented if recoverable.

## Before publication

1. Export the actual final reduced DeBERTa Kaggle notebook and Qwen3 Kaggle notebook and add them to their respective folders.
2. Confirm code/data licensing and maintainer access permissions. Do not add a license without author approval.
3. Confirm full citation author list, article publication metadata, and any code/dataset DOI. Do not confuse the code DOI with the dataset DOI.
4. Verify the uploaded repository contains only authorized files and that ignored data artifacts are absent.
