---
name: mall-market-rules
description: Index of Mall Market business rules and where they live. Use before implementing basket, allocation, shipping, settlement, deduction, deadlines, penalties, coupons, or shop pages.
---
SRS is the source of truth. This is an index; if it ever disagrees with the SRS, the SRS wins and you report the difference.

| Topic | Read | Setting key (SRS section 2) |
|---|---|---|
| Service deduction | BR-06, DM-03 | `service_fee_bp`, `fee_rounding` |
| Free shipping, shipping fee | BR-07 | `free_shipping_min_shops`, `shipping_fee_toman` |
| Preparation deadline, replacement shop | SM-22, CFG-03 | `prep_deadline_hours`, `weekend_days`, `holidays` |
| Settlement, two approvals | BR-08, DM-03 | `settlement_*` |
| Penalty scoring | BR-10 | `penalty_*` |
| Order states and transitions | SM-01..SM-25 | — |
| Price/discount/stock ownership | BR-01, BR-02 | not a setting |
| Campaign and coupon cost | BR-12 | `campaign_budget_cap_toman` |

Always true: partial shipping only with customer consent; free cancellation until shipment; every order needs named operator approval; silence is never approval; no paid visibility; suggestions come only from other shops; money is integer Toman; dates stored UTC, shown Jalali; read policy values through the policy service, never as literals.
