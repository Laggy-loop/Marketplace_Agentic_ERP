# Mall Market ERP — Product Requirements (PRD), Alpha 1.0

Audience: the owner, reviewers, and the coding agent. This file says WHAT and WHY.
HOW lives in `docs/SRS.md` (requirement IDs like `SM-03`, `CFG-02`).
If PRD and SRS disagree, stop and ask the owner. Do not guess.

## 1. Problem and vision
Iranian shopping malls have many independent shops but no shared online sales channel. A shopper who wants lipstick, a jacket and a laptop sleeve must visit three shop sites, pay three times, and wait for three deliveries.

Mall Market ERP is the commercial operating system of ONE mall: shared catalog, one multi-shop basket, one payment to the mall, one consolidated shipment, per-shop settlement, and an agent layer where AI agents propose and humans approve anything involving money.

The customer of this software is the mall operator, not an individual shop.

## 2. Users
| User | Goal |
|---|---|
| Mall operator | Run the mall: approve orders, supervise fulfillment, approve settlements, manage agents |
| Shopkeeper | Keep own price/stock current, prepare orders, see own settlement |
| Dispatch unit | Receive handovers, consolidate, ship once, track |
| Customer | Buy from several shops in one basket, one payment, one tracking code |
| Support | Follow up one order by its code |
| Technical lead | Maintain the system |
| CRM buying agent (AI) | Draft baskets for its human owner; never moves money |
| Price-update agent (AI) | Draft price/stock updates for one shop; shopkeeper applies |

## 3. Goals for Alpha 1.0
1. A fully working, demonstrable end-to-end flow on fictional bilingual sample data: basket from 3+ shops -> allocation -> simulated payment and stock reservation -> operator approval -> shop handovers -> consolidated free shipment -> two-approval settlement with a 3% deduction.
2. A safe agent connector: every agent has its own identity and named human owner; no direct financial tool; every call is audited; operator can kill any agent instantly.
3. Business policy lives in editable mall settings, not in code. The numbers in this project come from the owner's observations; the mall can change them by its own policy later without a code change.
4. A payment layer that is gateway-ready: a provider interface, a simulated provider and a safe callback flow, so a real gateway module can be added later without changing core. Payment is confirmed at order finalization, before any fulfillment.
5. A repository that can be made public: English README, tested install, zero real data, zero legacy brand/domain traces, zero secrets.

## 4. Non-goals (MUST NOT build in Alpha 1.0)
Live payments (real money), any real gateway connector implementation or credentials (the gateway CONNECTION capability is in scope, see SRS PGW); full accounting or official invoicing; dynamic pricing or demand forecasting; multi-mall tenancy; multi-currency (Toman only); mobile app or PWA install; in-store pickup; reviews/ratings; mall-site SEO; shop rent management; smart-device integration; MCP protocol (REST first, MCP wraps the same tools later); the CRM buying agent as a product (only its reference demo script exists); real SMS/email/courier connectors; any real customer, shop, price or legacy data.

## 5. Key user journeys
1. **Customer buys from three shops.** Searches the shared catalog, adds items from different shops to one basket, logs in with mobile + simulated one-time code, pays (simulated), receives one tracking code and one free shipment.
2. **Operator approves.** At order finalization every order waits in the operator approval queue inside Odoo; the operator approves the order and confirms its payment before any shop starts preparing. Silence is never approval.
3. **Shopkeeper fulfills.** Gets the order, prepares within the preparation deadline, hands goods to dispatch. If the shop is silent past the deadline, a replacement shop is proposed.
4. **Settlement.** The morning after, the system drafts one settlement per shop per day (gross, 3% deduction, net). Operator approves first, shopkeeper second.
5. **Agent assists.** A buying agent drafts a basket for its owner; the draft sits in the approval queue. A price agent drafts price changes for one shop; the shopkeeper applies them.

## 6. Scope summary
In scope: eight Odoo modules (`mall_market_core`, `_catalog`, `_order`, `_inventory`, `_fulfillment`, `_payment`, `_crm`, `_agent`); public catalog REST API; agent tool REST API; two reference agent demo scripts; React demo frontend; Persian RTL UI with bilingual labels and Jalali dates; Docker Compose environment; English README.
Details and IDs: SRS.

## 7. Definition of Done (Alpha 1.0)
1. All eight modules install cleanly on a fresh Odoo 20.0 Community database; install errors and fixes reported in writing.
2. The end-to-end demo runs on bilingual sample data with no manual mid-flow intervention.
3. Module tests run inside Odoo and pass.
4. English README: problem, architecture, tested install steps, demo walkthrough, explicit non-goals, AGPL-3.0 license.
5. Repository grep for legacy brand/domain terms and secrets is clean, including git history.
6. The owner runs the final demo, reviews the repository and marks the Alpha 1.0 release.

## 8. Success metrics
- A third party installs from the README alone in under 30 minutes.
- Demo flow completes without manual intervention, tests green.
- Every agent action is traceable to its agent, owner and approver.
- Zero financial actions without a recorded named human approval.
- Homepage, product page, shop page and basket respond in under 1 second on sample data and ordinary hardware.

## 9. Phases and release lines
1. Prove clean install of Alpha 0.3 (seven existing addons) on Odoo 20.0 Community.
2. End-to-end flow, settings-driven rules, in-Odoo tests.
3. Agent module `mall_market_agent`, reference agent demos.
4. Frontend demo and response-time report.
5. Public readiness: README, final cleanup grep, release notes.
Every phase and sub-phase: the owner states the sub-phase; the agent plans and asks questions first, stabilizes the previous phase (full regression, open bugs fixed, no new features), builds, verifies with real tests, merges through a pull request, tags a version, delivers a runnable demo and reports. Reported items are triaged as bug, not-yet (in scope, later phase) or out-of-scope. Prompts: `prompts/_common.md` and `prompts/phase-N.md`. The owner approves each phase before the next starts, using the demo.

Release lines: Alpha 1.0 is this scope. Afterwards the owner may release Alpha 1.1 and 1.2 (bug fixes and hardening only, no new scope), then Alpha 2 (new scope, new SRS revision). New ideas found along the way go to `docs/BACKLOG.md`, never into the current line. See SRS section 16.

## 10. Constraints and assumptions
- The repository is public (owner decision), so every push is public at once; hygiene gates run before every commit and push. The agent works through GitHub itself: branches, pull requests, merges, issues, tags, pre-releases. All versions stay restorable (merge commits, permanent tags and releases).
- Existing Alpha 0.3 code and logic are reused, not rewritten. Smallest possible diffs.
- Legacy reference material lives in `private-refs/` (git-ignored, never committed). It is a logic reference only.
- Alpha 1.0 is a demonstration/development tool and moves no real money. Real use needs a licensed payment gateway, trust symbol (نماد اعتماد), contracts with mall and shops, and tax handling. The README says so explicitly.
- Personal customer data is kept only for order and delivery; agents receive the minimum their tool and owner require.
- License: AGPL-3.0.
