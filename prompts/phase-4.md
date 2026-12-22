Phase 4 — Frontend demo (start only after the owner approved the Phase 3 report).
Follow `prompts/_common.md`; stabilize Phases 1-3 first. The owner sends the sub-phases one at a time; the scope below is the whole phase. The owner pins and enables the Playwright MCP if you need it.

Read: `AGENTS.md`, `docs/SRS.md` sections 0, 7 (API), 11, 12 (OPS-04), 16-20 and the phase-3 report. Skills: `persian-rtl-jalali`, `clean-code`, `real-testing`, `payment-gateway`.

Build the React 18 + Vite + TypeScript demo in `frontend/`: homepage catalog, product page with offers, shop page with the three theming levels, global basket, simulated checkout through the payment provider interface with simulated OTP login and the callback return page. Persian RTL, Jalali dates, bilingual labels, mobile-fast. Verify with DOM/accessibility-text assertions, not screenshots (API-08).
Measure response times (homepage, product page, shop page, basket) on sample data; report method and numbers (OPS-04). Do not optimize before measuring.
Final: `docs/reports/phase-4.md`. Stop.
