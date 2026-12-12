# Grokbot work order for items 301–400

Build original ExecLayer worksheets for these 100 jobs. This wave covers commerce and fulfillment. Each worksheet interprets a supplied observation offline. Keep real tokens, accounts and customer data out of examples. Use the [authoring guide](../../README.md#add-a-skill-from-your-agent) for the package, SQLite policy and test command.

## Assign and review

Give each of four agents 25 consecutive IDs. Within a lane, open one PR per five-item topic, for 20 PRs in total. Use a smaller PR when a skill needs a different permission, release contract or unresolved product decision. Set that item aside with its ID and reason and move on. Each PR owns only `skills/<slug>/SKILL.md` and `tests/cases/<slug>.json` for its assigned items. The [source catalog](../../skills/) lists these directories automatically on merge. For items 301–400, leave the shared README table and this queue untouched. Before claiming an item, compare its decision and slug with current main, open PRs, the other [work orders](../../README.md#numbered-skill-queue) and the live [Atestiv catalog](https://atestiv.com/skills). If an equivalent check exists, report the conflicting link and skip the item.

For each row implement the named inputs and decision. Validate record identity, field types, units and ranges first. Use explicit states for meaningful absence and document them. Include at least one fixture per stated outcome plus a malformed case and a plausible counterexample. Test at, immediately below and immediately above numeric boundaries where meaningful. Test whitespace and embedded NUL for identifiers and enumerations. If a field is compound, corrupt one component while leaving the rest valid. Keep checks offline and narrowly describe what the observation proves. Document any bounded input or accepted format. Use fictitious examples and the smallest input that actually tests the finding.

Run `python3 -m unittest discover -s tests -v` and `git diff --check` locally before the finished push. In the PR list each queue ID, slug, fixture path, observed results and one case that would incorrectly pass a weaker implementation. Keep reviewer-controlled fixtures and signing credentials with Clawbrary. A source merge completes the author's work. The release operator records receipt, active export SHA and connector discovery/readback separately.

Use 0–10000 for shares in basis points (10000 = 100%) and 0–1439 for local minutes of day. Document rounding, sign conventions and allowed enum values. When a flag records an event, distinguish an explicit false value from a missing field. Each row starts with the record identifier. All other fields describe that same observation. Use bounded integers for counts, minor currency units, elapsed times and offsets. Use exact arithmetic and guard products against overflow. Use one clock and common units within a record. Treat ranges as inclusive unless specified, spans as start-inclusive and end-exclusive, and flags as booleans. Reject reversed spans and invalid denominators. Missing, inconsistent or malformed inputs return `Unverified` unless a row explicitly classifies the inconsistency. Keep each result a single deterministic text finding. Use the caller’s stated limits and labels. Never infer facts beyond the supplied record.

## 301–305 · Product variants

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 301 | `variant-option-product` | `sku_id, sizes, colors, excluded, listed` | Reconcile listed combinations after exclusions. Reject excess exclusions. |
| 302 | `variant-family-link` | `sku_id, parent, child, parent_family, child_family` | Reject self-parenting, then separate same-family variants from cross-family links. |
| 303 | `unit-pack-equivalence` | `sku_id, packs, units_per_pack, loose, total` | Verify mixed pack quantity. Loose units must fit one partial pack. |
| 304 | `variant-swatch-link` | `sku_id, color_code, swatch_code, fallback_used` | Distinguish exact swatch, labeled fallback and wrong mapping. |
| 305 | `catalog-family-default` | `sku_id, active_variants, defaults` | Count missing or competing active defaults. Separate inactive families with zero defaults. |

## 306–310 · Storefront availability

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 306 | `sellable-stock-balance` | `listing_id, on_hand, reserved, damaged, listed` | Reconcile listed sellable stock after disjoint holds. |
| 307 | `preorder-release-state` | `listing_id, order_day, release_day, preorder_allowed` | Classify blocked early sale, preorder or released item. |
| 308 | `market-assortment-scope` | `listing_id, region_enabled, sku_enabled, local_hold` | Identify blocking scope. Local hold takes priority. |
| 309 | `backorder-promise` | `listing_id, open_units, incoming_units, arrival_day, promise_day` | Check quantity and timeliness separately against promised backlog. |
| 310 | `store-pickup-radius` | `listing_id, distance_m, radius_m, curbside_enabled` | Distinguish disabled service, in range and beyond range. |

## 311–315 · Cart composition

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 311 | `bundle-component-coverage` | `cart_id, bundles, per_bundle, available` | Compare units needed for complete bundles. Identify partial remainder. |
| 312 | `gift-threshold-exclusions` | `cart_id, subtotal, excluded, minimum, gift_added` | Reconcile gift eligibility after excluding ineligible spend. |
| 313 | `cart-line-coalescing` | `cart_id, sku_a, sku_b, custom_a, custom_b` | Mergeable only with identical SKU and personalization. Allow explicit blank customizations. |
| 314 | `purchase-increment-rule` | `cart_id, minimum, step, quantity` | Check quantity relative to minimum plus whole increments. |
| 315 | `mixed-cart-routing` | `cart_id, physical, digital, service` | Identify single delivery mode or split routing. Reject empty cart. |

## 316–320 · Price arithmetic

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 316 | `volume-tier-crossing` | `price_id, current_units, added_units, tier_start` | Distinguish crossing into tier from already qualifying. |
| 317 | `unit-price-display` | `price_id, price, grams, per_kg` | Check nearest whole minor units per kilogram with half rounded up. |
| 318 | `compare-at-discount` | `price_id, regular, sale, advertised_bp` | Check floor discount in basis points. Flag markup separately. |
| 319 | `price-break-continuity` | `price_id, lower_end, upper_start` | Compare inclusive consecutive quantity tiers. Detect gap or overlap. |
| 320 | `price-protection-credit` | `price_id, paid, new_price, units, credit` | Check positive price-drop credit only. Handle unchanged or higher prices. |

## 321–325 · Promotions

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 321 | `buy-get-cycle` | `offer_id, buy, get, basket_units, free_units` | Verify free units from complete buy-plus-get cycles. |
| 322 | `coupon-stack-conflict` | `offer_id, first_group, second_group, exclusive` | Flag matching exclusive groups. Distinguish unrestricted stacking. |
| 323 | `discount-order-effect` | `offer_id, subtotal, fixed_cut, percent_bp` | Compare fixed-first and percent-first totals with floor discounts and zero clamp. |
| 324 | `promo-pool-draw` | `offer_id, pool, used, requested, partial_allowed` | Classify full grant, partial grant or denial from remaining pool. |
| 325 | `referral-self-pair` | `offer_id, inviter, invitee, household_match` | Separate identical account, shared household and distinct pair. |

## 326–330 · Checkout reconciliation

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 326 | `order-total-bridge` | `order_id, merchandise, discount, shipping, tax, charged` | Reconcile final charge. Discount cannot exceed merchandise. |
| 327 | `tender-split-balance` | `order_id, due, card, gift_credit, cash` | Compare payment sum to due. Report excess separately. |
| 328 | `checkout-currency-chain` | `order_id, cart_currency, quote_currency, charge_currency` | Locate first change in currency codes. Infer no exchange rate. |
| 329 | `checkout-address-selection` | `order_id, billing, shipping, chosen, use_billing` | Verify selected address follows flag even when both references agree. |
| 330 | `checkout-quantity-race` | `order_id, seen_stock, held_by_others, requested` | Detect lost availability versus already insufficient displayed stock. |

## 331–335 · Reservations

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 331 | `reservation-release-clock` | `hold_id, held_at, ttl_s, paid_at` | Compare payment second to exclusive reservation expiry. Reject payment before hold. |
| 332 | `allocation-fair-share` | `hold_id, available, requests, position, assigned` | Verify even integer split among positive request count, with one extra unit per earliest rank until remainder runs out. |
| 333 | `reservation-overlap` | `hold_id, resource_a, resource_b, start_a, end_a, start_b, end_b` | Flag concurrent claims on one resource. Allow adjacent bookings. |
| 334 | `safety-stock-breach` | `hold_id, free_units, order_units, buffer` | Distinguish short shipment from consumption of protected buffer. |
| 335 | `lot-expiry-pick` | `hold_id, expiry_day, ship_day, minimum_days` | Separate expired lot from insufficient remaining shelf days. |

## 336–340 · Warehouse storage

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 336 | `bin-cube-utilization` | `bin_id, occupied_cm3, capacity_cm3, limit_bp` | Compare used volume to threshold. Report physical overfill. |
| 337 | `bin-weight-after-putaway` | `bin_id, current_g, unit_g, incoming, capacity_g` | Evaluate projected load and distinguish preexisting overload. |
| 338 | `case-layer-yield` | `bin_id, cases, per_layer, layers_per_pallet` | Classify complete pallet, complete layer or loose cases. |
| 339 | `slot-velocity-zone` | `bin_id, daily_picks, fast_floor, slow_ceiling, zone` | Verify fast, medium or slow placement. Require disjoint thresholds. |
| 340 | `bin-cycle-variance` | `bin_id, expected, counted, tolerance` | Identify excess or shortage outside symmetric tolerance. |

## 341–345 · Picking

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 341 | `pick-list-substitution` | `pick_id, ordered_sku, picked_sku, allowed_substitute` | Classify exact item, authorized alternative or unlisted substitution. |
| 342 | `pick-face-replenishment` | `pick_id, face_units, open_picks, backstock` | Check face-only feasibility, replenishment needed or warehouse shortfall. |
| 343 | `pick-wave-cutoff` | `pick_id, released_minute, cutoff_minute, packed_minute` | Distinguish late release from packing after cutoff. |
| 344 | `serial-pair-collision` | `pick_id, serial_a, serial_b, line_a, line_b` | Detect same serial assigned to different lines versus repeated scan. |
| 345 | `pick-path-backtrack` | `pick_id, start_aisle, via_aisle, end_aisle` | Compare two-leg distance with direct aisle distance. Handle return to origin. |

## 346–350 · Packing

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 346 | `carton-orientation-fit` | `parcel_id, item_w, item_h, box_w, box_h, rotate` | Test direct fit then quarter turn when permitted. Reject zero dimensions. |
| 347 | `dimensional-billable-weight` | `parcel_id, volume_cm3, divisor, actual_kg, billed_kg` | Verify larger of actual and rounded-up dimensional kilograms. |
| 348 | `packing-tare-balance` | `parcel_id, gross_g, tare_g, contents_g` | Reconcile packed weight and distinguish invalid tare. |
| 349 | `parcel-longest-side` | `parcel_id, a_mm, b_mm, c_mm, limit_mm` | Check all three edges and identify multiple excess dimensions. |
| 350 | `carton-fill-material` | `parcel_id, internal_ml, product_ml, padding_ml` | Check combined fill and identify product overflow before padding. |

## 351–355 · Dispatch

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 351 | `shipment-split-quantity` | `shipment_id, ordered, first, second, unshipped` | Balance split shipments and identify residual units. |
| 352 | `carrier-handoff-order` | `shipment_id, label_at, pickup_at, acceptance_at` | Locate first out-of-order milestone. Permit simultaneous scans. |
| 353 | `dispatch-business-days` | `shipment_id, full_weeks, extra_workdays, holidays, promised_days` | Compute five-day weeks less applicable holidays. Reject double-counted weeks. |
| 354 | `freight-minimum-charge` | `shipment_id, weight_kg, rate, minimum, quoted` | Verify greater of weight-based charge and minimum. |
| 355 | `label-void-after-scan` | `shipment_id, voided_at, first_scan_at` | Classify void before, at or after first scan. Explicit null scan means unused. |

## 356–360 · Delivery events

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 356 | `tracking-scan-regression` | `tracking_id, prior_stage, next_stage, return_started` | Compare ordered stages 1–5. Separate declared reverse logistics. |
| 357 | `delivery-attempt-spacing` | `tracking_id, previous_min, next_min, min_interval, attempt_number` | Check retry interval only after first attempt. Reject reversed attempts. |
| 358 | `proof-recipient-binding` | `tracking_id, intended, recorded, delegate` | Separate direct recipient, named delegate and other recipient. |
| 359 | `delivery-window-intersection` | `tracking_id, customer_start, customer_end, carrier_start, carrier_end` | Identify common delivery interval or disjoint windows. Touching has zero duration. |
| 360 | `lost-parcel-inactivity` | `tracking_id, last_scan_day, today, claim_after_days, delivered` | Delivered overrides inactivity. Otherwise classify whether waiting period elapsed. |

## 361–365 · Returns

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 361 | `returnable-unit-balance` | `request_id, delivered, already_returned, requested` | Prevent cumulative return above delivery. Flag exhausted entitlement. |
| 362 | `return-window-anchor` | `request_id, delivered_day, request_day, allowed_days` | Use delivery as day zero. Include final permitted day. |
| 363 | `return-condition-route` | `request_id, sealed, damaged, inspection_needed` | Prioritize damage review, then inspection, then sealed or opened handling. |
| 364 | `reverse-label-charge` | `request_id, fault_party, label_cost, deducted` | Check caller policy of customer-paid buyer error and free seller error. |
| 365 | `exchange-stock-delta` | `request_id, returned_size, requested_size, replacement_stock` | Distinguish same-size replacement, available exchange and unavailable request. |

## 366–370 · Refunds

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 366 | `refund-original-tender` | `refund_id, charged, prior_refunds, new_refund` | Flag excess refund. Distinguish full close from remaining balance. |
| 367 | `refund-proportional-line` | `refund_id, line_value, order_value, order_discount, line_discount` | Check floor pro-rata discount allocation excluding residual pennies. |
| 368 | `refund-fee-clamp` | `refund_id, gross, flat_fee, net` | Verify fee capped at refund amount. Handle zero payout. |
| 369 | `refund-restock-link` | `refund_id, refunded_units, restocked, disposed, quarantined` | Reconcile disjoint dispositions against refunded quantity. |
| 370 | `refund-settlement-lag` | `refund_id, issued_day, posted_day, expected_days` | Classify pending via explicit null, reversed chronology or observed lag. |

## 371–375 · Invoicing

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 371 | `invoice-number-sequence` | `invoice_id, previous, current, void_count` | Reconcile skipped numeric sequence with declared voids. Detect repeated numbers. |
| 372 | `invoice-line-extension` | `invoice_id, quantity, unit_price, allowance, extended` | Verify quantity extension after line allowance, rejecting negative net. |
| 373 | `invoice-installment-tail` | `invoice_id, total, installments, regular, last` | Check final installment absorbs integer division remainder. |
| 374 | `invoice-credit-link` | `invoice_id, original, credited_invoice, credit_amount, original_amount` | Reject wrong reference before testing partial or full credit. |
| 375 | `invoice-aging-bucket` | `invoice_id, due_day, as_of_day, open_amount` | Separate settled, current, 1–30, 31–60 and older balances. |

## 376–380 · Subscription changes

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 376 | `subscription-proration` | `plan_id, old_rate, new_rate, days_left, period_days, delta` | Verify signed remaining-period price difference truncated toward zero. |
| 377 | `seat-downgrade-fit` | `plan_id, active, invited, new_limit` | Identify excess active seats versus outstanding invitations alone. |
| 378 | `renewal-anchor-clamp` | `plan_id, anchor_day, month_days, billed_day` | Verify end-of-month clamp for short months. Validate day ranges. |
| 379 | `pause-cycle-skip` | `plan_id, pause_from, resume_at, billing_day` | Test whether billing falls in pause. Resume day bills normally. |
| 380 | `trial-conversion-path` | `plan_id, trial_end, first_charge, cancelled_before_end` | Classify conversion timing or charge after early cancellation. Allow no charge. |

## 381–385 · Loyalty

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 381 | `points-expiry-order` | `account_id, earlier_balance, later_balance, spent, earlier_left` | Verify spending consumes earlier-expiring points first. |
| 382 | `reward-threshold-crossing` | `account_id, before_points, earned, step, new_rewards` | Count newly crossed multiples including several in one event. |
| 383 | `loyalty-tier-demotion` | `account_id, prior_tier, qualified_tier, grace_active, shown_tier` | Check grace protects downgrades while permitting upgrades. |
| 384 | `points-clawback` | `account_id, refunded, original, points, removed` | Verify proportional points removal rounded down. Reject excess refund. |
| 385 | `store-credit-rollforward` | `account_id, opening, issued, redeemed, expired, closing` | Balance store credit with expiry counted separately. |

## 386–390 · Purchasing

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 386 | `purchase-three-way-match` | `vendor_id, ordered, received, invoiced` | Identify overdelivery, excess billing or matched received quantity. |
| 387 | `supplier-lead-variance` | `vendor_id, quoted_days, actual_days, grace_days` | Separate early delivery, tolerated delay and missed commitment. |
| 388 | `reorder-point-demand` | `vendor_id, daily_units, lead_days, safety_units, stock` | Compare stock with demand during lead time plus reserve. |
| 389 | `purchase-round-up` | `vendor_id, needed, pack, minimum, ordered` | Check smallest whole-pack order meeting positive demand and minimum. |
| 390 | `supplier-price-break` | `vendor_id, units, break_at, base_rate, bulk_rate, total` | Validate all-units pricing at inclusive quantity break. Show if only excess units got discount. |

## 391–395 · Settlement reports

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 391 | `payout-net-reconciliation` | `batch_id, gross, fees, refunds, withheld, net` | Reconcile signed payout including negative carry. |
| 392 | `settlement-batch-membership` | `batch_id, sale_at, open_at, close_at, assigned` | Verify sale membership in half-open processing period. |
| 393 | `chargeback-case-balance` | `batch_id, opened, won, lost, withdrawn, pending` | Balance distinct dispute outcomes and unresolved count. |
| 394 | `marketplace-fee-cap` | `batch_id, basis, rate_bp, cap, charged` | Apply floor commission then cap. Include exact cap. |
| 395 | `remittance-reference-match` | `batch_id, invoice_ref, payment_ref, remit_ref` | Locate reference disagreement across three settlement records. |

## 396–400 · Inventory rotation

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 396 | `lot-first-expiry-choice` | `lot_id, expiry_a, expiry_b, chosen_lot, eligible_a, eligible_b` | Verify earliest eligible lot by day. Accept either eligible tie and explicit none when blocked. |
| 397 | `lot-split-trace` | `lot_id, source_qty, child_a, child_b, waste` | Reconcile parent quantity across two positive splits and recorded waste. |
| 398 | `stock-transfer-in-transit` | `lot_id, sent, received, damaged, reported_open` | Check unresolved units after receipt and transit loss. |
| 399 | `inventory-days-cover` | `lot_id, usable, daily_use, minimum_days` | Compare projected days of cover. Zero use yields no depletion estimate. |
| 400 | `kitting-bottleneck` | `lot_id, units_a, units_b, need_a, need_b` | Compare whole kits possible from each part and identify limiting part or tie. |
