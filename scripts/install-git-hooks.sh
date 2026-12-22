#!/usr/bin/env bash
# One-time: installs a pre-commit hook that blocks legacy terms, secrets and forbidden files.
set -eu
cd "$(git rev-parse --show-toplevel)"
cat > .git/hooks/pre-commit <<'HOOK'
#!/usr/bin/env bash
bash scripts/hygiene_check.sh --staged
rc=$?
if [ "$rc" = 1 ]; then echo "Commit blocked by hygiene check."; exit 1; fi
exit 0
HOOK
chmod +x .git/hooks/pre-commit
cat > .git/hooks/pre-push <<'HOOK'
#!/usr/bin/env bash
# The repository is public: block any push that would expose legacy terms, secrets or forbidden files.
bash scripts/hygiene_check.sh --history
rc=$?
if [ "$rc" = 1 ]; then echo "Push blocked by hygiene check."; exit 1; fi
if [ "$rc" = 2 ]; then echo "Push blocked: legacy check could not run (denylist missing)."; exit 1; fi
exit 0
HOOK
chmod +x .git/hooks/pre-push
echo "pre-commit and pre-push hooks installed"
