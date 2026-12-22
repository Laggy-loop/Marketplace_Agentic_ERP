---
name: repo-hygiene
description: Check the repository for legacy brand or domain traces, secrets, and forbidden files before reporting a phase or committing a release.
---
- Run `bash scripts/hygiene_check.sh` from the repo root. It reads `private-refs/denylist.txt` (git-ignored) and scans tracked files and, with `--history`, the whole git history; it also scans for secret patterns and forbidden tracked paths (`private-refs/`, `.env`).
- If it reports a hit, remove it and rerun. Never add legacy terms to any tracked file, including tests, comments, commit messages and docs.
- Include the full script output in the phase report.
- If `private-refs/denylist.txt` is missing, say so in the report; the legacy-term check was NOT performed.
