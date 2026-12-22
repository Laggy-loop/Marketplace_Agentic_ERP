#!/usr/bin/env bash
# Repo hygiene gate. Usage: bash scripts/hygiene_check.sh [--history] [--staged]
# Exit 0 = clean, 1 = findings, 2 = legacy check could not run (denylist missing).
set -u
cd "$(git rev-parse --show-toplevel)" || exit 2
DENY="private-refs/denylist.txt"
HISTORY=0; STAGED=0
for a in "$@"; do case "$a" in --history) HISTORY=1;; --staged) STAGED=1;; esac; done
status=0

echo "== 1. Forbidden tracked paths"
if [ "$STAGED" = 1 ]; then LIST=$(git diff --cached --name-only); else LIST=$(git ls-files); fi
bad=$(printf '%s\n' "$LIST" | grep -E '^(private-refs/|\.env$|.*/\.env$)|\.pem$|\.key$' || true)
if [ -n "$bad" ]; then echo "FOUND:"; echo "$bad"; status=1; else echo "clean"; fi

echo "== 2. Secret patterns"
SECRET='(sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(api[_-]?key|secret|token|passwd|password)["'"'"' ]*[:=]["'"'"' ]*[A-Za-z0-9/+_.-]{16,})'
if [ "$STAGED" = 1 ]; then
  hits=$(git diff --cached -U0 -- . ':!*.env.example' | grep -E '^\+' | grep -E -i "$SECRET" || true)
else
  hits=$(git grep -n -I -E -i "$SECRET" -- . ':!*.env.example' ':!scripts/hygiene_check.sh' || true)
fi
if [ -n "$hits" ]; then echo "FOUND:"; echo "$hits" | head -50; status=1; else echo "clean"; fi

echo "== 3. Legacy brand/domain terms (denylist)"
if [ ! -f "$DENY" ]; then
  echo "LEGACY CHECK NOT PERFORMED: $DENY is missing"; [ "$status" = 0 ] && status=2
else
  PAT=$(mktemp); grep -v -E '^\s*(#|$)' "$DENY" > "$PAT"
  if [ "$STAGED" = 1 ]; then
    hits=$(git diff --cached -U0 | grep -E '^\+' | grep -i -w -F -f "$PAT" || true)
  else
    hits=$(git grep -n -I -i -w -F -f "$PAT" --untracked --exclude-standard -- . ':!private-refs' || true)
  fi
  if [ -n "$hits" ]; then echo "FOUND:"; echo "$hits" | head -50; status=1; else echo "clean (working tree)"; fi
  if [ "$HISTORY" = 1 ]; then
    echo "-- history (all commits, all branches)"
    h=$(git log --all -p --format='commit %H %s' 2>/dev/null | grep -i -w -F -n -f "$PAT" | head -50 || true)
    if [ -n "$h" ]; then echo "FOUND in history:"; echo "$h"; status=1; else echo "clean (history)"; fi
  fi
  rm -f "$PAT"
fi
echo "== result: exit $status"
exit $status
