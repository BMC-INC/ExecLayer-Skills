# Grokbot work order for items 601–700

Build original ExecLayer worksheets for these 100 jobs. This wave covers agent governance and evaluation. Each worksheet interprets a supplied observation offline. Keep real tokens, accounts and customer data out of examples. Use the [authoring guide](../../README.md#add-a-skill-from-your-agent) for the package, SQLite policy and test command.

## Assign and review

Give each of four agents 25 consecutive IDs. Within a lane, open one PR per five-item topic, for 20 PRs in total. Use a smaller PR when a skill needs a different permission, release contract or unresolved product decision. Set that item aside with its ID and reason and move on. Each PR owns only `skills/<slug>/SKILL.md` and `tests/cases/<slug>.json` for its assigned items. The [source catalog](../../skills/) lists these directories automatically on merge. For items 601–700, leave the shared README table and this queue untouched. Before claiming an item, compare its decision and slug with current main, open PRs, the other [work orders](../../README.md#numbered-skill-queue) and the live [Atestiv catalog](https://atestiv.com/skills). If an equivalent check exists, report the conflicting link and skip the item.

For each row implement the named inputs and decision. Validate record identity, field types, units and ranges first. Use explicit states for meaningful absence and document them. Include at least one fixture per stated outcome plus a malformed case and a plausible counterexample. Test at, immediately below and immediately above numeric boundaries where meaningful. Test whitespace and embedded NUL for identifiers and enumerations. If a field is compound, corrupt one component while leaving the rest valid. Keep checks offline and narrowly describe what the observation proves. Document any bounded input or accepted format. Use fictitious examples and the smallest input that actually tests the finding.

Run `python3 -m unittest discover -s tests -v` and `git diff --check` locally before the finished push. In the PR list each queue ID, slug, fixture path, observed results and one case that would incorrectly pass a weaker implementation. Keep reviewer-controlled fixtures and signing credentials with Clawbrary. A source merge completes the author's work. The release operator records receipt, active export SHA and connector discovery/readback separately.

Use 0–10000 for shares in basis points (10000 = 100%) and 0–1439 for local minutes of day. Document rounding, sign conventions and allowed enum values. When a flag records an event, distinguish an explicit false value from a missing field. Each row starts with the record identifier. All other fields describe that same observation. Use bounded integers for counts, minor currency units, elapsed times and offsets. Use exact arithmetic and guard products against overflow. Use one clock and common units within a record. Treat ranges as inclusive unless specified, spans as start-inclusive and end-exclusive, and flags as booleans. Reject reversed spans and invalid denominators. Missing, inconsistent or malformed inputs return `Unverified` unless a row explicitly classifies the inconsistency. Keep each result a single deterministic text finding. Use the caller’s stated limits and labels. Never infer facts beyond the supplied record.

## 601–605 · Delegation scope

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 601 | `delegation-depth-remaining` | `grant_id, parent_remaining, child_remaining` | Check child consumes at least one delegation level. Zero parent forbids delegation. |
| 602 | `delegation-scope-subset` | `grant_id, parent_read, parent_write, child_read, child_write` | Identify permission expansion by capability. Empty child scope is allowed. |
| 603 | `delegation-time-containment` | `grant_id, parent_from, parent_to, child_from, child_to` | Test both child validity boundaries against parent. |
| 604 | `delegation-principal-loop` | `grant_id, owner, delegate, subdelegate` | Detect direct self-delegation or return to original owner. |
| 605 | `delegation-budget-split` | `grant_id, parent_units, allocated_a, allocated_b, retained` | Reconcile exclusive child allowances with retained authority. |

## 606–610 · Authority records

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 606 | `authority-resource-tuple` | `request_id, allowed_tenant, allowed_resource, tenant, resource` | Check resource name within tenant. A wildcard resource covers only its own tenant. |
| 607 | `authority-purpose-binding` | `request_id, declared_use, allowed_use, alternative_use` | Classify primary purpose, named alternative or unlisted use. Null alternative means absent. |
| 608 | `authority-usage-counter` | `request_id, granted, consumed, requested, unlimited` | Distinguish explicit unlimited grant from exhausted zero balance. Require null unlimited cap. |
| 609 | `authority-revocation-order` | `request_id, issued_at, revoked_at, used_at` | Detect use before issue or at and after revocation. Null means unrevoked. |
| 610 | `authority-decision-precedence` | `request_id, explicit_deny, explicit_allow, inherited_allow` | Verify deny precedence then direct, inherited or absent authorization. |

## 611–615 · Approval records

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 611 | `approval-distinct-signers` | `review_id, required, submissions, unique_signers, eligible_signers` | Count only distinct eligible signers toward threshold. Validate nested counts. |
| 612 | `approval-conflict-of-interest` | `review_id, requester, approver, beneficiary` | Identify self-approval and approval by beneficiary, including both. |
| 613 | `approval-payload-revision` | `review_id, approved_revision, requested_revision, material_change` | Separate exact approval, material revision and editorial drift. |
| 614 | `approval-ordered-stages` | `review_id, owner_at, reviewer_at, executor_at` | Require owner then reviewer strictly before execution. Reject timestamp ties. |
| 615 | `approval-retraction-race` | `review_id, approved_at, retracted_at, committed_at` | Identify retraction before commit, same instant or later retraction. |

## 616–620 · Execution evidence

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 616 | `proposal-effect-binding` | `action_id, proposed_kind, observed_kind, observed_count` | Separate absent effect, duplicate, wrong kind and one matching observation. |
| 617 | `execution-idempotency-result` | `action_id, attempts, distinct_keys, effects` | Identify repeated effects under a single key versus multiple logical operations. |
| 618 | `execution-compensation-net` | `action_id, initial_delta, compensation_delta, final_delta` | Check signed net effect. Distinguish undercorrection and overshoot. |
| 619 | `execution-observation-order` | `action_id, requested_at, accepted_at, observed_at, outcome` | Distinguish missing observation from observed completion or refusal. Validate event order. |
| 620 | `execution-stop-priority` | `action_id, stop_tick, start_tick, finish_tick` | Classify stop by start, during execution or after finish. A stop wins both endpoint ties. |

## 621–625 · Audit chains

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 621 | `audit-link-continuity` | `record_id, prior_digest, claimed_parent, sequence, prior_sequence` | Require both adjacent sequence and exact predecessor digest. |
| 622 | `audit-genesis-shape` | `record_id, sequence, parent_present, genesis_flag` | Validate one-based genesis without parent versus linked later entry. |
| 623 | `audit-event-causality` | `record_id, cause_sequence, effect_sequence, same_stream` | Check strict causal order only within the same stream. |
| 624 | `audit-clock-divergence` | `record_id, local_ms, reference_ms, uncertainty_ms, tolerance_ms` | Compare entire signed offset interval to tolerance. Separate ambiguous overlap. |
| 625 | `audit-redaction-preservation` | `record_id, original_fields, retained, masked, removed` | Partition field dispositions and flag removal where masking was required. |

## 626–630 · Evidence binding

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 626 | `receipt-subject-version` | `receipt_id, receipt_subject, package_subject, receipt_version, package_version` | Identify wrong subject independently of stale version. |
| 627 | `receipt-evidence-fanout` | `receipt_id, expected_checks, distinct_evidence, duplicates, entries` | Reconcile reference counts and check for fewer distinct references than required checks. Count alone cannot establish independence. |
| 628 | `receipt-verdict-consistency` | `receipt_id, passed, failed, unrun, verdict` | Compare declared verdict to failure-first, incomplete-second decision. Reject empty suite. |
| 629 | `receipt-issuer-role` | `receipt_id, required_role, declared_role, registered_role` | Compare registered, asserted and required role. No signature inference. |
| 630 | `receipt-replacement-link` | `receipt_id, old_receipt, new_receipt, supersedes` | Verify distinct successor names exact prior receipt. Handle absent link. |

## 631–635 · Artifact provenance

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 631 | `provenance-repository-transfer` | `export_id, original_owner, current_owner, transfer_recorded` | Separate documented transfer, unexplained ownership change and same owner. |
| 632 | `provenance-build-inputs` | `export_id, pinned_inputs, floating_inputs, unresolved_inputs` | Identify presence of floating or unresolved inputs. Empty inventory is unverified. |
| 633 | `provenance-output-binding` | `export_id, recorded_artifact, served_artifact, recorded_digest, served_digest` | Distinguish renamed identical bytes from changed bytes using supplied digests. Require lowercase SHA-256 hex. |
| 634 | `provenance-builder-separation` | `export_id, author, builder, reviewer` | Identify which declared roles share an identity, including all three. |
| 635 | `provenance-rebuild-quorum` | `export_id, rebuilds, matching, independent_matches, minimum` | Count matching independent rebuilds only. Validate monotone counts. |

## 636–640 · Tool discovery

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 636 | `tool-name-shadowing` | `tool_id, name_a, name_b, server_a, server_b` | Distinguish cross-server name collision from repeated same-server declaration. |
| 637 | `tool-description-staleness` | `tool_id, behavior_revision, description_revision, reviewed_revision` | Identify behavior changes absent from description or review. |
| 638 | `tool-required-argument-gap` | `tool_id, required, provided_required, provided_optional` | Report missing required arguments even with surplus optional ones. |
| 639 | `tool-default-side-effect` | `tool_id, documented_readonly, observed_writes, observed_sends` | Flag external sends and writes inconsistent with read-only declaration. |
| 640 | `tool-capability-advertisement` | `tool_id, declared, discoverable, invocable` | Detect hidden invocable tool or listed unavailable capability. |

## 641–645 · Tool results

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 641 | `tool-result-correlation` | `call_id, request_key, response_key, tool_requested, tool_reported` | Distinguish correct call ID returning another tool’s output from incorrect call ID. Require both matches. |
| 642 | `tool-error-envelope` | `call_id, transport_ok, tool_error, output_present` | Separate transport failure, tool-reported failure, empty success and output. Transport failure takes precedence. |
| 643 | `tool-pagination-cycle` | `call_id, current_cursor, next_cursor, previous_cursor` | Identify self-loop or two-page return using prior cursor history. Null next cursor ends cycle analysis. |
| 644 | `tool-progress-monotonicity` | `call_id, last_done, done, last_total, total` | Flag regressions and changed denominator independently. Bound progress. |
| 645 | `tool-result-truncation` | `call_id, original_bytes, returned_bytes, truncated, continuation_present` | Check truncation label against byte loss and distinguish recoverable truncation from absent continuation. |

## 646–650 · Context assembly

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 646 | `context-priority-eviction` | `session_id, system_kept, user_kept, optional_kept` | Detect lower-priority retention after required segments were dropped. |
| 647 | `context-reserved-output` | `session_id, window_tokens, input_tokens, output_reserve, requested_output` | Test output request against reserve and total remaining capacity. |
| 648 | `context-summary-coverage` | `session_id, first_turn, last_turn, covered_turns, omitted_turns` | Reconcile inclusive summarized range with omissions. |
| 649 | `context-anchor-retention` | `session_id, required_refs, retained_refs, ambiguous_refs` | Check unique retained anchors after excluding unresolved references. |
| 650 | `context-role-boundary` | `session_id, source_role, rendered_role, is_quoted` | Identify unquoted external content promoted to instruction role. |

## 651–655 · Memory provenance

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 651 | `memory-namespace-binding` | `memory_id, stored_user, active_user, stored_space, active_space, shared_space` | Require matching space. Permit different users only in a shared space. |
| 652 | `memory-correction-order` | `memory_id, original_rev, correction_rev, recalled_rev` | Flag superseded recall, applied correction or later unknown revision. |
| 653 | `memory-retention-hold` | `memory_id, created_day, ttl_days, as_of, hold_active` | Separate expired but held from eligible for expiry and active. |
| 654 | `memory-source-distance` | `memory_id, direct_source, summary_depth, source_count` | Distinguish first-hand record from multi-hop summary or unsupported attribution. |
| 655 | `memory-erasure-readback` | `memory_id, requested_count, deleted_count, still_visible, unresolved` | Check disjoint erasure outcomes and surface visible remnants. |

## 656–660 · Retrieval relevance

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 656 | `retrieval-top-k-hit` | `query_id, requested_k, returned, first_relevant_rank` | Detect hit inside requested cutoff, miss or empty retrieval. Null rank denotes no hit. |
| 657 | `retrieval-duplicate-pressure` | `query_id, results, distinct_documents, distinct_chunks` | Distinguish repeated chunks from several chunks of one document. |
| 658 | `retrieval-score-margin` | `query_id, top_score, runner_up, minimum_margin` | Check signed integer score separation. Flag tie before applying margin. |
| 659 | `retrieval-chunk-overlap` | `query_id, previous_start, previous_end, current_start, current_end, target_overlap` | Verify expected shared length for forward windows. Separate gaps. |
| 660 | `retrieval-filter-leak` | `query_id, returned, matching_tenant, matching_both` | Identity filter failure takes precedence over secondary metadata mismatch. |

## 661–665 · Citation grounding

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 661 | `citation-line-inclusion` | `citation_id, claim_line, cited_first, cited_last, source_lines` | Verify one-based claim line is inside valid inclusive citation range. |
| 662 | `citation-revision-identity` | `citation_id, cited_revision, retrieved_revision, quoted_text_equal` | Separate stale identical excerpt from changed source revision. |
| 663 | `citation-span-distortion` | `citation_id, quoted_words, omitted_words, source_span, ellipsis` | Check word accounting and disclosure of omissions. |
| 664 | `citation-independent-origins` | `citation_id, citations, domains, original_sources` | Distinguish a single original source syndicated across domains from multiple independent originals. Bound counts by citations. |
| 665 | `citation-support-balance` | `citation_id, supports, contradicts, neutral` | Classify one-sided, mixed or entirely neutral supplied labels. |

## 666–670 · Model routing

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 666 | `model-context-fit` | `run_id, prompt_tokens, required_output, small_window, large_window` | Select smallest fitting model by combined input and output, including exact fit and neither. |
| 667 | `model-fallback-trigger` | `run_id, primary_result, retryable, fallback_used` | Verify fallback reserved for retryable failure. Distinguish success from refusal. |
| 668 | `model-region-constraint` | `run_id, required_region, actual_region, exception_region` | Classify exact processing region, named exception or unmatched region. |
| 669 | `model-modality-routing` | `run_id, needs_image, needs_audio, image_supported, audio_supported` | Identify missing modalities including both. |
| 670 | `model-version-routing` | `run_id, requested_revision, alias_revision, served_revision` | Distinguish alias movement from wrong served revision. |

## 671–675 · Inference accounting

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 671 | `token-cache-billing` | `usage_id, input_tokens, cached_tokens, full_rate, cached_rate, reported` | Check exact integer input charge with cached subset priced separately. |
| 672 | `token-output-partition` | `usage_id, generated, visible, reasoning, discarded` | Verify disjoint output token accounting. Reject hidden excess. |
| 673 | `prompt-batch-discount` | `usage_id, normal_cost, discount_bp, batch_cost` | Verify discounted batch total with floor savings. |
| 674 | `inference-throughput` | `usage_id, output_tokens, first_token_ms, last_token_ms, target_per_s` | Compare intervals after first token against target. Require two tokens. |
| 675 | `inference-queue-fraction` | `usage_id, queued_ms, compute_ms, other_ms, limit_bp` | Test wait share of nonzero total latency. |

## 676–680 · Agent benchmarks

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 676 | `benchmark-task-intersection` | `evaluation_id, tasks_a, tasks_b, shared, minimum` | Compare common task count with pairing requirement. Reject impossible overlap. |
| 677 | `benchmark-pass-at-one` | `evaluation_id, trials, first_passes, eventual_passes` | Distinguish immediate success, retry gains and persistent failures. |
| 678 | `benchmark-regression-pairs` | `evaluation_id, both_pass, both_fail, new_pass, new_fail` | Compare gained and lost cases. Flag churn even when net is zero. |
| 679 | `benchmark-reference-blinding` | `evaluation_id, reference_visible, identity_visible, score_recorded` | Classify exposure before recorded score and separate unscored case. |
| 680 | `benchmark-timeout-treatment` | `evaluation_id, successes, failures, timeouts, denominator` | Check whether timeouts were included or dropped. Handle zero timeout ambiguity. |

## 681–685 · Reviewer calibration

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 681 | `judge-order-swap` | `judge_id, first_winner, swapped_winner` | Compare position-coded A, B or tie results after reversing candidate order. |
| 682 | `judge-anchor-distance` | `judge_id, score, lower_anchor, upper_anchor, selected_anchor` | Verify nearest of two ordered rubric anchors on a 0–10 scale. Report equal distance explicitly. |
| 683 | `judge-disagreement-distance` | `judge_id, rating_a, rating_b, allowed_gap` | Compare absolute distance on bounded ordinal scale with escalation threshold. |
| 684 | `judge-reference-inversion` | `judge_id, reference_preference, judge_preference, confidence_bp, confidence_floor` | Separate agreement, abstention and reversal above or below the inclusive confidence floor. |
| 685 | `judge-tie-resolution` | `judge_id, votes_a, votes_b, abstentions, declared` | Verify plurality among nonabstentions. Require separate no-vote result. |

## 686–690 · Planning graphs

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 686 | `plan-dependency-readiness` | `plan_id, dependencies, finished, failed, skipped` | Check all required predecessors completed. Failure takes priority over pending. |
| 687 | `plan-self-dependency` | `plan_id, node, predecessor, successor` | Identify direct self-edge or two-node feedback around current step. |
| 688 | `plan-branch-exclusivity` | `plan_id, condition, then_ran, else_ran` | Detect both paths executed, neither or incorrect selection. |
| 689 | `plan-parallel-write-set` | `plan_id, target_a, target_b, writes_a, writes_b` | Flag concurrent access to same target with at least one writer. |
| 690 | `plan-checkpoint-resume` | `plan_id, saved_step, resume_step, checkpoint_complete` | Verify interrupted step retries versus advancing completed checkpoint. |

## 691–695 · Agent handoffs

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 691 | `handover-ownership-gap` | `handover_id, prior_release, next_accept, deadline` | Compare unowned interval with allowed handoff lag. Identify overlap separately. |
| 692 | `handover-open-questions` | `handover_id, raised, resolved, transferred, discarded` | Reconcile outstanding questions and surface dropped items. |
| 693 | `handover-artifact-references` | `handover_id, sent_refs, received_refs, confirmed_refs` | Check acknowledged subset and distinguish transport loss from pending confirmation. |
| 694 | `handover-instruction-priority` | `handover_id, owner_instruction, inherited_instruction, chosen_instruction` | Check explicit owner instruction precedence when inherited directions conflict. |
| 695 | `handover-terminal-state` | `handover_id, sent, accepted, returned, closed` | Distinguish pending, accepted, returned or closed handoff. Reject contradictory terminal flags. |

## 696–700 · Replay evaluation

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 696 | `replay-environment-parity` | `trace_id, model_same, tools_same, settings_same` | Identify changed replay inputs across model, toolset and sampling settings. |
| 697 | `replay-first-divergence` | `trace_id, original_steps, replayed_steps, matching_prefix` | Distinguish early exit, extra steps, identical trace or internal divergence. |
| 698 | `replay-side-effect-count` | `trace_id, proposed, intercepted, executed` | Flag executed effects and unaccounted proposals in a dry run. |
| 699 | `replay-fixture-coverage` | `trace_id, calls, matched, unmatched, unused_fixtures` | Verify all calls accounted for. Separate missing mocks and stale fixture inventory. |
| 700 | `replay-output-equivalence` | `trace_id, bytes_equal, fields_equal, decision_equal` | Classify byte match, structural match, decision-only match or changed outcome. |
