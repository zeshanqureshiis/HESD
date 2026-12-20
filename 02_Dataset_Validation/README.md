# Structural validation and archived results

Use the root command `python tools/validate_release.py local_only/original.zip local_only/candidate.zip` to validate the two source releases. This runs the unchanged validators with their expected data layouts in a temporary directory. The archived_results/ and fresh_results/ directories contain the available measured aggregate evidence; fresh figures are retained. The validation report document and original dataset are retained separately in the original packages.
