#!/usr/bin/env bash
# One-time GitHub repository bootstrap (labels + protection rules). Needs a token with
# Administration read/write on this repository. Dry-run by default; pass --apply to execute.
# The owner approves the run in the app. Rules created: no force push or deletion on the default
# branch; version tags v* cannot be deleted, moved or re-pointed (rollback points stay permanent).
# Pull-request approvals are deliberately NOT required, so the agent can merge its own PRs.
set -eu
APPLY=0; [ "${1:-}" = "--apply" ] && APPLY=1
REPO="${REPO:-$(gh repo view --json nameWithOwner -q .nameWithOwner)}"
echo "repository: $REPO   mode: $([ $APPLY = 1 ] && echo APPLY || echo DRY-RUN)"

MAIN_RULESET='{"name":"mm-default-branch-protection","target":"branch","enforcement":"active","conditions":{"ref_name":{"include":["~DEFAULT_BRANCH"],"exclude":[]}},"rules":[{"type":"deletion"},{"type":"non_fast_forward"}]}'
TAG_RULESET='{"name":"mm-release-tags-immutable","target":"tag","enforcement":"active","conditions":{"ref_name":{"include":["refs/tags/v*"],"exclude":[]}},"rules":[{"type":"deletion"},{"type":"non_fast_forward"},{"type":"update"}]}'
LABELS="bug scope-request phase-1 phase-2 phase-3 phase-4 phase-5"

if [ $APPLY = 0 ]; then
  echo "--- would create rulesets:"; echo "$MAIN_RULESET"; echo "$TAG_RULESET"
  echo "--- would create labels: $LABELS"
  echo "Run again with --apply to execute."; exit 0
fi

existing=$(gh api "repos/$REPO/rulesets" --jq '.[].name' 2>/dev/null || true)
for spec in "mm-default-branch-protection|$MAIN_RULESET" "mm-release-tags-immutable|$TAG_RULESET"; do
  name="${spec%%|*}"; body="${spec#*|}"
  if printf '%s\n' "$existing" | grep -qx "$name"; then echo "ruleset exists: $name"
  else printf '%s' "$body" | gh api -X POST "repos/$REPO/rulesets" --input - >/dev/null && echo "ruleset created: $name"; fi
done
for l in $LABELS; do gh label create "$l" --force >/dev/null 2>&1 && echo "label ok: $l"; done
echo "--- verification:"
gh api "repos/$REPO/rulesets" --jq '.[] | "\(.name) target=\(.target) enforcement=\(.enforcement)"'
