---
name: legacy-reference
description: How to use the private legacy logic references safely. Use before reading anything under private-refs/ in Phase 2 or 3.
---
- `private-refs/` is git-ignored reference material from an earlier project. It is for LOGIC only.
- Start with `private-refs/legacy-logic-reference.md` (behavior summary) and `private-refs/legacy/INDEX.md` (which file maps to which phase and module). Open only the one file you need; the whole set is large. Reading it is a permission prompt; say why you need it.
- Reimplement the behavior from scratch inside the `mall_market` namespace with fictional mall data. Never copy code, names, field names, model names, comments, taxonomy, master data or domain details.
- Words from the old domain do not belong in this repo. If one appears in your diff, remove it.
- Semantic change: legacy was request-for-quotation. Mall Market orders are definite after payment and approval.
- Rewrite equivalent tests with fictional data; never import legacy fixtures.
- After using a legacy file, run the `repo-hygiene` check before you report.
