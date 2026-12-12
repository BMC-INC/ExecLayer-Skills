# Grokbot work order for items 801–900

Build original ExecLayer worksheets for these 100 jobs. This wave covers customer service and business operations. Each worksheet interprets a supplied observation offline. Keep real tokens, accounts and customer data out of examples. Use the [authoring guide](../../README.md#add-a-skill-from-your-agent) for the package, SQLite policy and test command.

## Assign and review

Give each of four agents 25 consecutive IDs. Within a lane, open one PR per five-item topic, for 20 PRs in total. Use a smaller PR when a skill needs a different permission, release contract or unresolved product decision. Set that item aside with its ID and reason and move on. Each PR owns only `skills/<slug>/SKILL.md` and `tests/cases/<slug>.json` for its assigned items. The [source catalog](../../skills/) lists these directories automatically on merge. For items 801–900, leave the shared README table and this queue untouched. Before claiming an item, compare its decision and slug with current main, open PRs, the other [work orders](../../README.md#numbered-skill-queue) and the live [Atestiv catalog](https://atestiv.com/skills). If an equivalent check exists, report the conflicting link and skip the item.

For each row implement the named inputs and decision. Validate record identity, field types, units and ranges first. Use explicit states for meaningful absence and document them. Include at least one fixture per stated outcome plus a malformed case and a plausible counterexample. Test at, immediately below and immediately above numeric boundaries where meaningful. Test whitespace and embedded NUL for identifiers and enumerations. If a field is compound, corrupt one component while leaving the rest valid. Keep checks offline and narrowly describe what the observation proves. Document any bounded input or accepted format. Use fictitious examples and the smallest input that actually tests the finding.

Run `python3 -m unittest discover -s tests -v` and `git diff --check` locally before the finished push. In the PR list each queue ID, slug, fixture path, observed results and one case that would incorrectly pass a weaker implementation. Keep reviewer-controlled fixtures and signing credentials with Clawbrary. A source merge completes the author's work. The release operator records receipt, active export SHA and connector discovery/readback separately.

Use 0–10000 for shares in basis points (10000 = 100%) and 0–1439 for local minutes of day. Document rounding, sign conventions and allowed enum values. When a flag records an event, distinguish an explicit false value from a missing field. Each row starts with the record identifier. All other fields describe that same observation. Use bounded integers for counts, minor currency units, elapsed times and offsets. Use exact arithmetic and guard products against overflow. Use one clock and common units within a record. Treat ranges as inclusive unless specified, spans as start-inclusive and end-exclusive, and flags as booleans. Reject reversed spans and invalid denominators. Missing, inconsistent or malformed inputs return `Unverified` unless a row explicitly classifies the inconsistency. Keep each result a single deterministic text finding. Use the caller’s stated limits and labels. Never infer facts beyond the supplied record.

## 801–805 · Support intake

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 801 | `support-thread-reopen` | `ticket_id, closed_at, inbound_at, reopen_window` | Determine append, reopen or new case from elapsed time after closure. |
| 802 | `support-duplicate-candidate` | `ticket_id, account_a, account_b, issue_a, issue_b, open_a` | Flag identical open issue for same account. Distinguish closed predecessor. |
| 803 | `support-language-routing` | `ticket_id, preferred, agent_primary, agent_secondary` | Distinguish primary match, secondary match and language coverage gap. |
| 804 | `support-intake-classification` | `ticket_id, affected_users, blocked_users, workaround` | Separate partial impact, total blockage and declared workaround. Bound blocked count. |
| 805 | `support-contact-channel` | `ticket_id, requested, permitted_email, permitted_phone, permitted_chat` | Check requested channel against explicit channel-specific choices. |

## 806–810 · Response commitments

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 806 | `support-first-human-reply` | `case_id, opened_at, auto_reply_at, human_reply_at, due_at` | Test first human response against due time. Automated reply never satisfies deadline. |
| 807 | `support-paused-duration` | `case_id, total_minutes, customer_wait, excluded_minutes, counted_minutes` | Verify counted time subtracts only eligible waiting minutes. |
| 808 | `support-close-confirmation` | `case_id, resolved, customer_confirmed, auto_close_elapsed, closed` | Identify confirmed, timed and premature closure. |
| 809 | `support-escalation-path` | `case_id, initial_level, current_level, highest_level, transfers` | Bound observed level movement by transfers. Detect return after higher escalation. |
| 810 | `support-priority-matrix` | `case_id, impact, urgency, assigned` | Verify high if both high, medium if exactly one high, otherwise low for binary inputs. |

## 811–815 · Service desk capacity

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 811 | `desk-net-backlog` | `queue_id, opening, arrivals, reopened, resolved, closing` | Reconcile outstanding cases with reopenings. |
| 812 | `desk-oldest-case` | `queue_id, opened_a, opened_b, priority_a, priority_b, selected` | Verify highest numeric priority then earliest opening. Permit tie. |
| 813 | `desk-active-load` | `queue_id, assigned, waiting, capacity, incoming` | Determine whether active work excluding waiting cases fits after intake. |
| 814 | `desk-clearance-shifts` | `queue_id, cases, agents, cases_per_shift, shifts` | Check minimum whole shifts needed at constant per-agent throughput. |
| 815 | `desk-transfer-loss` | `queue_id, outgoing, incoming, returned, in_flight` | Balance routed tickets without counting returned items as delivered. |

## 816–820 · Customer feedback

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 816 | `survey-recommendation-index` | `response_id, promoters, passives, detractors, reported` | Verify signed percentage-point index truncated toward zero. |
| 817 | `survey-response-pooling` | `response_id, invited_a, responded_a, invited_b, responded_b, pooled_bp` | Verify reported pooled response rate using both invite counts, then identify any unrepresented invited group. |
| 818 | `survey-top-box` | `response_id, ratings, top, two_highest, threshold_bp` | Check whether adding second-highest ratings changes threshold result. Require nested positive sample. |
| 819 | `survey-scale-reversal` | `response_id, original, minimum, maximum, recoded` | Check reverse scoring on inclusive scale with nonzero minimum. |
| 820 | `survey-followup-permission` | `response_id, anonymous, opted_in, contact_present` | Separate permitted follow-up, missing contact and contradictory anonymity flags. |

## 821–825 · Customer onboarding

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 821 | `onboarding-milestone-order` | `account_id, invited_at, joined_at, activated_at` | Classify invited, joined or activated. Reject missing or reversed prerequisite. |
| 822 | `onboarding-seat-activation` | `account_id, purchased, invited, activated, target_bp` | Compare active share of purchased seats. Validate nested counts. |
| 823 | `onboarding-blocker-ownership` | `account_id, blocking, owner_present, due_present` | Identify missing owner, missing deadline or both for blocking item. |
| 824 | `onboarding-time-to-value` | `account_id, signup_day, value_day, as_of, target_days` | Distinguish pending within plan, overdue pending and observed time to value. |
| 825 | `onboarding-import-resolution` | `account_id, submitted, imported, duplicates, needs_review` | Balance onboarding records and identify unresolved imports. |

## 826–830 · Account engagement

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 826 | `workspace-active-member-overlap` | `workspace_id, current_active, prior_active, both` | Derive retained, newly active and lapsed counts. Bound intersection. |
| 827 | `workspace-feature-breadth` | `workspace_id, enabled_features, used_features, target_count` | Distinguish use shortfall from target exceeding enablement. |
| 828 | `workspace-inactivity-resume` | `workspace_id, previous_day, current_day, inactive_days, prior_events` | Detect return after inactivity versus first use with null previous day. |
| 829 | `workspace-champion-concentration` | `workspace_id, total_actions, top_member_actions, ceiling_bp` | Check single-member action share. Separate no activity. |
| 830 | `workspace-account-health` | `workspace_id, usage_decline, open_blocker, renewal_due` | Identify blocker, then renewal with declining engagement, then isolated signals or no flag. |

## 831–835 · Lead management

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 831 | `lead-account-association` | `lead_id, contact_domain, account_domain, verified_alias` | Identify exact domain, approved alias or unlinked domain under normalized inputs. |
| 832 | `lead-round-robin` | `lead_id, previous_slot, active_reps, assigned_slot` | Verify next one-based slot with last-to-first wrap. |
| 833 | `lead-touch-sequence` | `lead_id, touches, last_touch_day, next_due_day, step_days` | Check interval for an existing sequence. Require absent prior day for first touch. |
| 834 | `lead-response-ownership` | `lead_id, assigned_rep, responding_rep, backup_rep` | Separate owner, assigned backup or unassigned responder. |
| 835 | `lead-score-components` | `lead_id, fit, intent, penalty, reported` | Verify additive score clamped to 0–100 after penalty. |

## 836–840 · Sales pipeline

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 836 | `deal-stage-backslide` | `deal_id, previous_rank, current_rank, won, reopened` | Detect backward movement after close separately from ordinary regression. |
| 837 | `deal-weighted-value` | `deal_id, amount, probability_bp, weighted` | Check floor probability-weighted minor units including zero and certainty. |
| 838 | `deal-forecast-slippage` | `deal_id, original_close, revised_close, period_end` | Identify delay crossing period end versus within-period shift. |
| 839 | `deal-discount-approval` | `deal_id, list_amount, quote_amount, authority_bp, approved` | Check excess discount against delegated threshold before applying recorded approval. |
| 840 | `deal-mutual-plan` | `deal_id, buyer_tasks, seller_tasks, buyer_done, seller_done` | Identify which side has outstanding commitments. Bound completions. |

## 841–845 · Contract administration

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 841 | `contract-notice-date` | `contract_id, end_day, notice_days, notice_sent_day` | Compare notice to inclusive last permitted day. Explicit null means outstanding. |
| 842 | `contract-term-overlap` | `contract_id, prior_end, next_start, grace_days` | Compare gap after inclusive expiry to allowed lapse. Flag overlapping terms. |
| 843 | `contract-signature-set` | `contract_id, required_parties, signed_parties, declined_parties` | Determine outstanding signatories and separate recorded decline. |
| 844 | `contract-amendment-precedence` | `contract_id, original_value, amended_value, effective_day, as_of, applied` | Verify applied value before and at amendment boundary. |
| 845 | `contract-deliverable-acceptance` | `contract_id, submitted, accepted, returned, under_review` | Reconcile exclusive review states and separate outstanding rework. |

## 846–850 · Bid evaluation

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 846 | `bid-mandatory-criteria` | `bid_id, total_required, met, waived, failed` | Flag failed mandatory conditions before unresolved ones. Reconcile disjoint counts. |
| 847 | `bid-quality-shortlist` | `bid_id, price_a, price_b, quality_a, quality_b, quality_floor` | Disqualify below-floor quality before comparing eligible quotes. Break equal prices by higher quality, then tie. |
| 848 | `bid-envelope-completeness` | `bid_id, technical_present, commercial_present, separate_required, combined` | Check both submissions and required packaging separation. |
| 849 | `bid-response-deadline` | `bid_id, submitted_at, deadline_at, extension_until` | Evaluate response against later authorized deadline. Reject shortened extension. |
| 850 | `bid-question-lineage` | `bid_id, question_ref, answer_ref, addendum_ref` | Identify direct response, addendum-only reference or unresolved question. |

## 851–855 · Project delivery

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 851 | `project-milestone-slack` | `project_id, target_day, predecessor_end, remaining_days` | Compute slack after remaining work. Separate zero slack and negative float. |
| 852 | `project-scope-burn` | `project_id, opening_points, added, removed, completed, remaining` | Reconcile remaining scope after plan changes. |
| 853 | `project-dependency-block` | `project_id, predecessor_done, successor_started, exception_recorded` | Identify start before prerequisite and distinguish documented exception. |
| 854 | `project-deadline-bottleneck` | `project_id, path_a_days, path_b_days, shared_days, deadline_days` | Identify which parallel paths must shorten to meet deadline and when shared work alone exceeds it. |
| 855 | `project-buffer-consumption` | `project_id, original_buffer, used_buffer, work_done_bp` | Compare buffer consumed fraction with completed work. Flag exhausted reserve. |

## 856–860 · Iteration planning

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 856 | `sprint-capacity-absence` | `sprint_id, people, work_days, absence_days, meeting_days, planned_days` | Compare effort with available person-days after disjoint exclusions. |
| 857 | `sprint-carryover-share` | `sprint_id, committed, carry_in, new_points, limit_bp` | Balance committed mix then compare carried share. |
| 858 | `sprint-estimate-error` | `sprint_id, estimate, actual, tolerance_points` | Compare signed estimation error with absolute allowance. |
| 859 | `sprint-wip-limit` | `sprint_id, in_progress, reviewing, blocked, limit` | Count disjoint open states including blocked work against cap. |
| 860 | `sprint-velocity-median` | `sprint_id, first, second, third, planned` | Compare plan to middle of three nonnegative delivered totals. Include ties. |

## 861–865 · Workforce scheduling

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 861 | `shift-cross-midnight` | `shift_id, start_min, end_min, next_day, break_min, paid_min` | Verify paid duration within one day crossing at most one midnight. |
| 862 | `shift-minimum-rest` | `shift_id, prior_end, next_start, required_minutes` | Distinguish overlapping shifts, short rest and adequate gap. |
| 863 | `shift-skill-coverage` | `shift_id, required, qualified_present, qualified_on_break` | Compute active qualified headcount. Reject breaks exceeding present count. |
| 864 | `shift-swap-eligibility` | `shift_id, holder, replacement, replacement_available, qualification_matches` | Require distinct available replacement with matching qualification. |
| 865 | `shift-rotation-cycle` | `shift_id, first_slot, days_elapsed, rotation_days, team_count, scheduled` | Verify one-based team rotation after whole intervals. |

## 866–870 · Calendar coordination

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 866 | `meeting-quorum-proxy` | `meeting_id, present, valid_proxies, eligible, threshold` | Count eligible disjoint representation and reject excess proxies. |
| 867 | `meeting-room-seats` | `meeting_id, onsite, remote, room_capacity, reserved_seats` | Check onsite demand against usable seats excluding blocked seats. |
| 868 | `meeting-agenda-fit` | `meeting_id, duration_min, discussion_min, break_min, wrap_min` | Identify remaining time or overbooking including wrap-up. |
| 869 | `meeting-shared-hours` | `meeting_id, utc_min, offset_a, offset_b, start_min, end_min` | Determine whether both local start times fall within the same nonwrapping workday band after modulo 1440. |
| 870 | `meeting-recurring-exception` | `meeting_id, usual_room, exception_room, instance_number, exception_number, actual_room` | Verify room override applies only to matching occurrence. |

## 871–875 · Expense reports

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 871 | `expense-duplicate-reference` | `expense_id, vendor_a, vendor_b, receipt_a, receipt_b, amount_a, amount_b` | Detect repeated vendor receipt and distinguish changed amount. |
| 872 | `expense-mileage-calculation` | `expense_id, distance_tenths, rate_per_unit, claimed` | Verify nearest minor unit reimbursement with half rounded up. |
| 873 | `expense-per-person-limit` | `expense_id, total, attendees, limit_each` | Compare group cost to aggregate cap without rounded averages. |
| 874 | `expense-cash-advance` | `expense_id, advance, approved, returned, additional_paid` | Reconcile balance and reject simultaneous return and extra payout. |
| 875 | `expense-project-allocation` | `expense_id, total, project_a, project_b, unassigned` | Check allocations cover total and highlight unassigned amount. |

## 876–880 · Department budgets

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 876 | `budget-variance-sign` | `budget_id, planned, actual, kind, reported_favorable` | Check expense versus revenue direction with neutral equality. |
| 877 | `budget-rollover-cap` | `budget_id, unused, cap, forfeited, carried` | Verify carry limited by cap and balance forfeiture. |
| 878 | `budget-transfer-mirror` | `budget_id, debit, credit, from_department, to_department` | Require equal opposing magnitudes and distinct departments. |
| 879 | `budget-burn-projection` | `budget_id, spent, elapsed_days, period_days, budget` | Compare straight-line spend projection to budget. Require positive elapsed days. |
| 880 | `budget-reforecast-bridge` | `budget_id, original, approved_changes, pending_changes, current` | Identify inclusion of pending changes versus approved-only forecast. |

## 881–885 · Office assets

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 881 | `asset-checkout-custody` | `asset_id, assigned_to, checked_out_by, returned, inventory_state` | Require available status after return. Otherwise require issued status and matching holder. |
| 882 | `asset-depreciation-floor` | `asset_id, acquisition, salvage, period_charge, periods, book_value` | Check straight-line charge with residual floor. Reject salvage above cost. |
| 883 | `asset-location-reconciliation` | `asset_id, expected_site, observed_site, transfer_destination` | Distinguish recorded move from unexplained location mismatch. |
| 884 | `asset-warranty-days` | `asset_id, purchase_day, warranty_days, failure_day` | Classify failure inside exclusive coverage period or after expiry. |
| 885 | `asset-service-downtime` | `asset_id, unavailable_hours, scheduled_hours, loaner_hours` | Determine uncovered downtime after substitute service. Bound all intervals. |

## 886–890 · Knowledge base maintenance

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 886 | `article-supersession-link` | `record_id, article, replacement, replacement_live, archived` | Identify self-reference and archived content pointing to unavailable replacement. |
| 887 | `article-feedback-balance` | `record_id, helpful, unhelpful, minimum_votes` | Distinguish insufficient sample from positive, tied or negative balance. |
| 888 | `article-search-deflection` | `record_id, visits, case_visits, existing_case_visits, minimum_bp` | Test share of visits without a new case using disjoint visit labels. Bound existing-case visits by case visits. |
| 889 | `article-translation-lag` | `record_id, source_rev, localized_source_rev, review_pending` | Identify current, stale awaiting review or unexpected future translation. |
| 890 | `article-review-rotation` | `record_id, last_reviewer, current_reviewer, independent_required` | Detect repeated reviewer when fresh review required. |

## 891–895 · Event operations

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 891 | `event-waitlist-promotion` | `event_id, capacity, confirmed, cancellations, waiting, promoted` | Verify smaller of available seats after cancellations and waiting count. |
| 892 | `event-checkin-reentry` | `event_id, registrations, first_scans, repeat_scans, turnstile_count` | Reconcile entries with repeat visits and bound unique attendance. |
| 893 | `event-speaker-changeover` | `event_id, previous_end, next_start, setup_min, teardown_min` | Check gap accommodates sequential teardown and setup. |
| 894 | `event-catering-guarantee` | `event_id, attendees, staff, guaranteed, overage_bp` | Compare meal demand with guaranteed quantity plus floor overage. |
| 895 | `event-session-track-conflict` | `event_id, speaker_a, speaker_b, slot_a, slot_b, room_a, room_b` | Detect same-slot room conflict, speaker conflict or both. |

## 896–900 · Facilities

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 896 | `room-occupancy-reconciliation` | `location_id, entering, leaving, opening, reported` | Verify observed count after arrivals and departures. Reject negative result. |
| 897 | `room-turnaround-readiness` | `location_id, cleaning_done, equipment_checked, booking_active` | Distinguish occupied, awaiting preparation or ready under supplied flags. |
| 898 | `facility-maintenance-priority` | `location_id, service_down, backup_available, users_affected` | Prioritize unmitigated outage and separate redundancy loss from routine work. |
| 899 | `utility-meter-allocation` | `location_id, main_units, submeter_a, submeter_b, common_units` | Verify shared use equals residual after tenant readings. |
| 900 | `parking-permit-capacity` | `location_id, spaces, blocked, active_permits, visitor_reserve` | Compare active permits with allocable nonvisitor spaces. Reject impossible reservations. |
