# Repository scanner validation

Copy the entire scanner-validation/ folder into a branch of your GitHub repository.
For a blank repository you can also place these files at the repository root.
Commit and push the extracted files. Keep the ZIP outside the repository.

## Aikido

Connect the GitHub repository in Aikido and confirm its first repository scan
finishes. For an existing integration, use the branch or pull request covered
by your workspace's scan settings. Review the SAST results for
static_canary.py. A scanner with a generic MD5 rule may report the sample.
Context-aware rules may skip it because it hashes a fixed label for a
non-security purpose. A zero-finding result is possible.

This sample uses only the Python standard library, so it has no third-party
dependency manifest to exercise SCA. Confirm SCA separately using the real
application's manifests and lockfiles.

## Independent check

If Bandit is installed, run from the repository root:

    bandit scanner-validation/static_canary.py

Check for B324 on the MD5 call. This check is independent of Aikido.

## Optional HTTP smoke test

    python3 scanner-validation/app.py
    curl -i http://127.0.0.1:8000/health
    curl -i http://127.0.0.1:8000/missing

Expected status codes are 200 and 404 respectively. Repository scanning
requires only the committed source files.
