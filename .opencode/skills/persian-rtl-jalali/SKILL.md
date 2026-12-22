---
name: persian-rtl-jalali
description: Persian text, RTL layout, Jalali dates and number display rules. Use for search normalization, UI labels, date display, deadline calendars, and the frontend.
---
- Search normalization (apply to both query and index): Arabic yeh ي -> Persian ی, Arabic kaf ك -> Persian ک, Arabic-Indic and Persian digits -> ASCII, strip tatweel and diacritics, treat zero-width non-joiner as a space.
- Storage is Gregorian/UTC. Convert to Jalali only for display. Deadline math always runs on UTC datetimes.
- Mall local timezone `Asia/Tehran`. Default weekend Friday; holidays come from settings.
- Display numbers with thousand separators and the Toman unit; Persian digits for display, ASCII in storage and API.
- Frontend: set `dir="rtl"` and `lang="fa"` on the root; use CSS logical properties (`margin-inline-start`, `inset-inline-end`), not left/right; test that English labels still render correctly.
- Jalali in the browser: `Intl.DateTimeFormat('fa-IR-u-ca-persian')`. No date library.
- Labels are bilingual: Persian default, English available.
