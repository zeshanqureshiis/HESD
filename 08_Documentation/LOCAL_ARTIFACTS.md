# Local artifacts: do not commit

The clean repository contains code, documentation, configuration and aggregate evidence. The authorized dataset archives are deliberately not embedded, nor are derived blueprints, full observed text patterns, row-level predictions/labels, selected instance and training conversation lists, vocabulary or trained checkpoints. The original packages remain the authoritative copies of these artifacts.

Keep the following existing files locally (not in Git history). The names shown below follow the supplied packages; the first two may be renamed as described in the root README.

| Package | Local use |
|---|---|
| HESD(1).zip | Original frozen dataset; validation, model input |
| HESD_Corrected_Release_Candidate V2(1).zip | Candidate dataset consistency check |
| HESD_Reverse_Engineered_Generation_Project.zip | Original release replay archive including full blueprints |
| HESD_Classical_Reproduction.zip | Full classical predictions and original source/results |
| HESD_History_Reproduction.zip | Full history predictions and original source/results |
| HESD_BiLSTM_Results.zip | Full predictions, training logs, vocabulary and checkpoints |
| HESD_DeBERTa_Short_Results.zip | Full predictions, training conversation list and configuration |
| HESD_Qwen3_LLM_Results.zip | Full predictions and selected test keys |
| HESD_Fresh_Full_Validation_Results.zip | Original full report, figures and aggregate metrics |

For exact original file identities, see [source_packages.json](source_packages.json). A repository archive does not grant dataset access rights. The two original notebooks are copied without modification and the three DeBERTa training argument files omit only the credential field. Do not upload restricted raw archives or derived data, even when using the GitHub browser uploader (which does not enforce your local .gitignore).
