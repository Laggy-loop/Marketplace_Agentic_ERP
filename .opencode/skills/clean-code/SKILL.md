---
name: clean-code
description: Clean-code rules and static checks for Python/Odoo and the TypeScript frontend. Use while writing or reviewing any code, before committing.
---
- One purpose per function; short functions; names say what and why in English; no abbreviations that need a glossary.
- No dead code, no commented-out code, no debug prints, no TODO without an issue number.
- No magic numbers: policy values come from settings (SRS section 2); other constants get a named constant.
- Errors are explicit: raise Odoo `UserError`/`ValidationError` with a clear message; never a bare or silent `except`.
- Money is integer Toman; never float. Dates UTC in storage.
- Public methods get a short docstring; comments explain why, not what.
- Reuse existing helpers before adding new ones; smallest possible diff; do not reformat untouched code.
- Run on touched files and report versions and results: `ruff check` and `ruff format --check`; `pylint-odoo` if it installs with Odoo 20 / Python 3.12 (say so if it does not). Frontend: `tsc --noEmit` (strict) and ESLint.
- Before finishing: re-read your own diff once as a reviewer and remove anything not required by the plan.
