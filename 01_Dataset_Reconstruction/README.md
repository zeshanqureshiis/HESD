# Release-derived reconstruction

The two supplied scripts are retained unmodified. They replay released conversations, rather than generating new ones or recreating the historical generator. Source ZIPs and full conversation blueprints are intentionally absent.

From the repository root use `python tools/validate_release.py local_only/original.zip local_only/candidate.zip --replay` to run the preserved scripts safely in a temporary directory. It checks the archived data hashes, runs both structural validators, extracts release-derived blueprints and reconstructs all three tables to assert byte identity with both original and candidate. Temporary data is removed after execution.

The recorded rules and aggregate audit describe observations from the release, not operational threshold calibration. See the reproducibility notes for limitations.
