# Consolidation checks

Checked on 20 December 2026, without creating or changing the HESD dataset and without model retraining.

| Check | Outcome |
|---|---|
| Original/candidate core, conversation and split CSV SHA-256 and byte equality | PASS (all three tables) |
| Embedded replay source archives match supplied source ZIPs | PASS |
| Original release structural validator | PASS |
| Corrected candidate structural validator | PASS |
| Release-derived extraction and replay | PASS (all three tables byte-identical) |
| Classical archived result sets | PASS (4) |
| Independent history reproduction archived result sets | PASS (3) |
| BiLSTM, DeBERTa, Qwen3 archived prediction/result correspondence | PASS (12 runs) |
| Matched 2,000-turn test subset identity and labels | PASS |
| Python and notebook code syntax, JSON parsing | PASS |
| Obvious credential token patterns and large-file scan | PASS (basic scan, not a guarantee) |

Verification environment: Python 3.12.16, pandas 2.2.3, numpy 2.3.5, scikit-learn 1.8.0. The original model execution environments are recorded separately in the supplied experiment configs and results. The original notebooks' GPU training was not re-executed.

For numerical output see [release hashes](../02_Dataset_Validation/release_hashes.json), [replay verification](../01_Dataset_Reconstruction/reports/verification.json), [classical/history verification](classical_history_verification.json) and [neural/LLM verification](prediction_verification.json). These provide aggregate evidence, not a guarantee of exact retraining reproducibility. The original historical generation and final reduced Kaggle execution notebooks remain outstanding as described in the reproducibility status.
