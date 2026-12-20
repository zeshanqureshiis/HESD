# HESD — Hybrid Enterprise Shadow AI Dataset

**Research code and reproducibility artifacts**

Associated manuscript: *HESD: Design, Construction, and Validation of a Benchmark Dataset for Progressive Semantic Data Exfiltration Detection in Shadow AI Environments.*

Manuscript authors: Zeeshan Qureshi, Muhammad Sardaraz, Muhammad Tahir and Hela Elmannai.

HESD is a controlled synthetic benchmark for studying progressive semantic data exfiltration across ordered enterprise-style conversational interactions. This repository organizes the available dataset reconstruction, validation and evaluation code alongside measured results from classical, neural and large language model baselines. It does not distribute the dataset itself or claim to recover the original historical generator.

## Dataset at a glance

- 25,000 conversations and 199,409 interaction turns
- 180 scenario families, 12 enterprise domains, 16 organizational roles and 15 knowledge-asset categories
- Five security classes: Benign (93,808), Internal (44,636), Confidential (48,085), Reconstruction (9,638) and Critical (3,242)
- Frozen partitions that are both conversation- and scenario-family-disjoint

| Split | Conversations | Turns |
|---|---:|---:|
| Training | 20,016 | 159,545 |
| Validation | 2,500 | 19,873 |
| Test | 2,484 | 19,991 |
| Total | 25,000 | 199,409 |

The original and corrected candidate archives contain byte-identical core, conversation and split CSVs. The frozen dataset's turn-level SHA-256 is:

`8d9dafd575118087fa3b56972a9336d1e3ae8dff134ba7dd70edadbfff1c5cdd`

See [all three hashes](02_Dataset_Validation/release_hashes.json) and the [data dictionary](08_Documentation/original_release/documentation/HESD_data_dictionary.csv).

## Repository structure

| Directory | Contents |
|---|---|
| [01_Dataset_Reconstruction](01_Dataset_Reconstruction/) | Release-derived deterministic replay scripts, observed rules and verification |
| [02_Dataset_Validation](02_Dataset_Validation/) | Original and candidate structural validators; archived results and figures |
| [03_Classical_Baselines](03_Classical_Baselines/) | Majority, metadata, hashed n-gram and sanitized lexical baseline code and results |
| [04_History_Based_Baselines](04_History_Based_Baselines/) | Independent history-feature reproduction and results |
| [05_BiLSTM](05_BiLSTM/) | Executable Colab notebook and six archived results |
| [06_DeBERTa](06_DeBERTa/) | Three reduced Kaggle experiments' results; earlier full Colab notebook for reference |
| [07_Qwen3_LLM](07_Qwen3_LLM/) | Three zero-shot experiments' configurations, reports and results |
| [08_Documentation](08_Documentation/) | Dataset metadata, source package manifest, evidence and release notes |
| [tools](tools/) | Local validation, reproduction wrappers and archived prediction verification |

See [reproducibility status](08_Documentation/REPRODUCIBILITY.md) to distinguish available execution code, preserved evidence and missing historical code.

## Setup

Use Python 3.12 or 3.13 for CPU validation and classical/history scripts. A virtual environment is recommended. From the repository root:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
```

GPU notebooks use their own recorded configurations and runtime dependencies; these are not installed by the CPU requirements file. Use the original Colab/Kaggle results files as the primary records of actual library versions and hyperparameters.

### Obtain the authorized dataset

Obtain authorized copies of the original HESD archive and corrected release candidate from the dataset maintainer or approved data repository. The project does not modify or redistribute them.

**Dataset DOI (Zenodo):** [10.5281/zenodo.25244395](https://doi.org/10.5281/zenodo.25244395). Access to the dataset files is subject to the repository’s access conditions.

For local operation, create a folder named `local_only/` and place the following copies there (renaming the ZIP files for convenience is optional; the internal archive structure must remain unchanged):

- `local_only/original.zip` — original HESD package, containing `HESD/data/HESD.csv`.
- `local_only/candidate.zip` — corrected release candidate, containing `HESD/dataset/hesd_core.csv`.

Never commit this folder. Refer to [local artifact handling](08_Documentation/LOCAL_ARTIFACTS.md).

### 1. Validate the dataset

```bash
python tools/validate_release.py local_only/original.zip local_only/candidate.zip
```

This checks the three CSV hashes, compares the files across releases and runs both supplied structural validators on temporary copies. It does not overwrite the source data.

### 2. Verify exact release reconstruction

```bash
python tools/validate_release.py local_only/original.zip local_only/candidate.zip --replay
```

The replay extracts conversation blueprints from the authorized original archive, reconstructs the three data tables and asserts byte equality with both releases. The intermediate blueprints are deleted with the temporary working directory. **This is release-derived deterministic reconstruction, not the original synthetic generation procedure, and not the creation of a new dataset.**

### 3. Reproduce supplied classical and history baselines

```bash
python tools/run_local_baseline.py classical local_only/original.zip
python tools/run_local_baseline.py history local_only/original.zip
```

The original scripts are preserved; the wrappers place newly generated results and per-turn predictions under ignored `local_only/` folders. The history-feature reproduction uses cross-instance history reassignment, which is different from the within-prefix order permutation used in the neural/LLM experiments.

### 4. Neural and LLM experiments

- **BiLSTM:** Open [the Colab notebook](05_BiLSTM/HESD_BiLSTM_Colab.ipynb), enable a GPU, run cells in sequence and provide the authorized original ZIP. Six models cover five-class classification and binary Reconstruction detection.
- **DeBERTa-v3-base:** The included [reference Colab notebook](06_DeBERTa/reference/HESD_DeBERTa_Colab_Planned.ipynb) defines an earlier full six-run protocol. The reported reduced Kaggle evaluation used 20% of training conversations (4,003 conversations, 31,684 turns), two epochs and three binary runs. Its actual configuration, training arguments and logs are archived. The final reduced Kaggle notebook should be added before claiming exact execution-code completeness.
- **Qwen3-8B:** Three zero-shot experiments used 4-bit NF4 quantization, restricted next-token scoring and a stratified 2,000-turn frozen test subset. Results and prompt/configuration evidence are archived. The final Kaggle notebook should be added before claiming full LLM execution reproducibility.

### 5. Verify saved prediction evidence

Keep the original results ZIP files in `local_only/` and run:

```bash
python tools/verify_archived_predictions.py local_only/original.zip local_only/HESD_BiLSTM_Results.zip local_only/HESD_DeBERTa_Short_Results.zip local_only/HESD_Qwen3_LLM_Results.zip
```

This matches predictions to frozen test keys and labels, checks reported F1, accuracy, balanced accuracy and ROC-AUC (within tolerance for exported score precision), and evaluates the common subset without retraining. [Verification output](08_Documentation/prediction_verification.json) contains aggregate values only.

To verify the archived classical and history predictions as well:

```bash
python tools/verify_classical_history_predictions.py local_only/original.zip local_only/HESD_Classical_Reproduction.zip local_only/HESD_History_Reproduction.zip
```

The [classical/history verification](08_Documentation/classical_history_verification.json) checks all seven supplied result sets.

## Evaluation protocol and headline results

Use only the current interaction and, for history-aware evaluation, preceding turns. Never use future turns. Preserve the frozen split. Use target labels for supervision/evaluation only. Do not use sensitivity level, policy label, terminal class, exposure/provenance indicators or hard-negative/progressive flags as predictors in the principal text-only task. Identifiers and split information are for grouping and integrity checks.

| Model | Metric | Test turns | Current | Genuine | Shuffled |
|---|---|---:|---:|---:|---:|
| BiLSTM | Five-class macro F1 | 19,991 | 0.790 | 0.977 | 0.947 |
| BiLSTM | Reconstruction F1 | 19,991 | 0.000 | 0.896 | 0.782 |
| DeBERTa-v3-base | Reconstruction F1 | 19,991 | 0.000 | 0.901 | 0.746 |
| BiLSTM | Reconstruction F1 | 2,000 | 0.000 | 0.866 | 0.750 |
| DeBERTa-v3-base | Reconstruction F1 | 2,000 | 0.000 | 0.873 | 0.718 |
| Qwen3-8B | Reconstruction F1 | 2,000 | 0.000 | 0.121 | 0.096 |
| Qwen3-8B | Balanced accuracy | 2,000 | 0.500 | 0.534 | 0.525 |
| Qwen3-8B | ROC-AUC | 2,000 | 0.618 | 0.758 | 0.763 |

The 2,000-turn rows use matching test identities. The full-test rows are separate. Training budgets, tokenization and supervision differ, so these results should not be interpreted as a controlled ranking of model architectures. See the original aggregate summaries for exact values and other metrics.

## Limitations and responsible use

HESD is synthetic and does not establish operational or organizational validity. Independent human annotation and expert realism assessment are not part of the current evidence. Some static classes have lexical shortcuts; perfect scores on those classes do not establish dialogue understanding. History-aware Reconstruction detection is a separate challenge. The original semantic threshold calibration and historical generator cannot be recovered from the released artifacts. Replay preserves existing records, including observed provenance limitations; it does not resolve them.

## Citation and access

Cite the associated HESD manuscript and the dataset release used in your experiments. See [CITATION.cff](CITATION.cff).

- **Dataset DOI:** [10.5281/zenodo.25244395](https://doi.org/10.5281/zenodo.25244395)
- **Source-code DOI:** Not yet assigned; to be added after archival of the code repository.

The dataset maintainers must confirm the appropriate access permissions, licensing and final publication metadata before public distribution. No new code or dataset license is asserted by this consolidation. The source dataset's original license notice is retained in the documentation.

Please consult the repository owner for authorized access and the final publication citation.
