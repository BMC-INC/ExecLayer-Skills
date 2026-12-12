# Grokbot work order for items 501–600

Build original ExecLayer worksheets for these 100 jobs. This wave covers software delivery and service reliability. Each worksheet interprets a supplied observation offline. Keep real tokens, accounts and customer data out of examples. Use the [authoring guide](../../README.md#add-a-skill-from-your-agent) for the package, SQLite policy and test command.

## Assign and review

Give each of four agents 25 consecutive IDs. Within a lane, open one PR per five-item topic, for 20 PRs in total. Use a smaller PR when a skill needs a different permission, release contract or unresolved product decision. Set that item aside with its ID and reason and move on. Each PR owns only `skills/<slug>/SKILL.md` and `tests/cases/<slug>.json` for its assigned items. The [source catalog](../../skills/) lists these directories automatically on merge. For items 501–600, leave the shared README table and this queue untouched. Before claiming an item, compare its decision and slug with current main, open PRs, the other [work orders](../../README.md#numbered-skill-queue) and the live [Atestiv catalog](https://atestiv.com/skills). If an equivalent check exists, report the conflicting link and skip the item.

For each row implement the named inputs and decision. Validate record identity, field types, units and ranges first. Use explicit states for meaningful absence and document them. Include at least one fixture per stated outcome plus a malformed case and a plausible counterexample. Test at, immediately below and immediately above numeric boundaries where meaningful. Test whitespace and embedded NUL for identifiers and enumerations. If a field is compound, corrupt one component while leaving the rest valid. Keep checks offline and narrowly describe what the observation proves. Document any bounded input or accepted format. Use fictitious examples and the smallest input that actually tests the finding.

Run `python3 -m unittest discover -s tests -v` and `git diff --check` locally before the finished push. In the PR list each queue ID, slug, fixture path, observed results and one case that would incorrectly pass a weaker implementation. Keep reviewer-controlled fixtures and signing credentials with Clawbrary. A source merge completes the author's work. The release operator records receipt, active export SHA and connector discovery/readback separately.

Use 0–10000 for shares in basis points (10000 = 100%) and 0–1439 for local minutes of day. Document rounding, sign conventions and allowed enum values. When a flag records an event, distinguish an explicit false value from a missing field. Each row starts with the record identifier. All other fields describe that same observation. Use bounded integers for counts, minor currency units, elapsed times and offsets. Use exact arithmetic and guard products against overflow. Use one clock and common units within a record. Treat ranges as inclusive unless specified, spans as start-inclusive and end-exclusive, and flags as booleans. Reject reversed spans and invalid denominators. Missing, inconsistent or malformed inputs return `Unverified` unless a row explicitly classifies the inconsistency. Keep each result a single deterministic text finding. Use the caller’s stated limits and labels. Never infer facts beyond the supplied record.

## 501–505 · HTTP representation

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 501 | `http-content-range` | `request_id, start_byte, end_byte, total_bytes, body_bytes` | Verify inclusive byte count and reject last byte beyond resource. |
| 502 | `http-conditional-write` | `request_id, given_tag, current_tag, status` | Check exact strong tag match against success or precondition failure. Reject weak tags. |
| 503 | `http-language-preference` | `request_id, weight_a, weight_b, selected` | Choose higher positive weight, accept either positive tie or neither at zero. |
| 504 | `http-head-body` | `request_id, method, status, received_bytes` | Identify unexpected payload for HEAD, 204 or 304 independent of advertised size. |
| 505 | `http-vary-key` | `request_id, header_a, header_b, cache_key_a, cache_key_b` | Detect collapsed keys for distinct values of a declared varying header. |

## 506–510 · Cache behavior

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 506 | `cache-age-directives` | `cache_id, age_s, fresh_s, stale_s` | Classify fresh, stale within extension or expired. Equality starts next phase. |
| 507 | `cache-write-invalidation` | `cache_id, write_version, cached_version, served_version` | Identify stale served value after update or refreshed response. |
| 508 | `cache-coalescing-yield` | `cache_id, simultaneous_misses, origin_calls` | Count avoided origin calls during observed same-key misses. Flag excess calls. |
| 509 | `cache-eviction-pressure` | `cache_id, entries_before, added, evicted, capacity` | Verify final occupancy and minimum necessary evictions. |
| 510 | `cache-shard-move` | `cache_id, hash_value, old_shards, new_shards` | Compare zero-based modulo placement before and after resizing. |

## 511–515 · Transport lifecycle

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 511 | `connection-pool-wait` | `connection_id, active, idle, maximum, waiters` | Identify spare capacity despite waiting or saturated pool. |
| 512 | `socket-half-close` | `connection_id, local_fin, peer_fin, reset` | Determine open, half-closed, fully closed or reset state with reset priority. |
| 513 | `connection-reuse-eligibility` | `connection_id, idle_ms, idle_limit_ms, requests, max_requests` | Test both exclusive idle deadline and per-connection request cap. |
| 514 | `handshake-time-breakdown` | `connection_id, dns_ms, connect_ms, tls_ms, first_byte_ms` | Derive post-handshake wait from sequential durations and total time. |
| 515 | `stream-window-credit` | `connection_id, granted, consumed, returned, next_bytes` | Check whether available flow credit permits next chunk. Bound returned credit. |

## 516–520 · Streaming responses

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 516 | `event-stream-resume` | `stream_id, last_seen, first_received` | Classify replay, gap or continuation for consecutive integer IDs. |
| 517 | `stream-terminal-marker` | `stream_id, end_seen, bytes_after, error_seen` | Distinguish incomplete stream, clean end, explicit failure and trailing data. |
| 518 | `chunk-assembly-offset` | `stream_id, chunk_start, chunk_bytes, assembled_bytes` | Classify append, hole, full duplicate or partial overlap. |
| 519 | `stream-backpressure-state` | `stream_id, buffered, high_mark, low_mark, paused_before` | Verify hysteresis transition at both marks. Preserve state between them. |
| 520 | `heartbeat-miss-count` | `stream_id, elapsed_ms, period_ms, grace_ms, miss_limit` | Count overdue heartbeats after grace. Test exact scheduled instant. |

## 521–525 · Background queues

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 521 | `priority-aging-rank` | `job_id, base_rank, wait_minutes, minutes_per_step, top_rank` | Compute capped rank gain from complete intervals. Higher rank wins. |
| 522 | `retry-backoff-sequence` | `job_id, base_ms, attempt, cap_ms, observed_ms` | Verify doubling with cap for attempts one through eight. |
| 523 | `lease-owner-fencing` | `job_id, active_token, writer_token, accepted` | Check stale token refusal and flag ahead-of-issuer tokens. |
| 524 | `visibility-extension` | `job_id, original_until, extend_at, extension_s, new_until` | Check additive extension before exclusive expiry. Reject expired extension. |
| 525 | `poison-message-routing` | `job_id, deliveries, failure_kind, limit, destination` | Check permanent failure goes directly to review and transient failure respects attempt limit. |

## 526–530 · Queue consumers

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 526 | `consumer-lag-direction` | `consumer_id, prior_lag, produced, consumed, reported_lag` | Verify backlog change and distinguish draining from growing. |
| 527 | `consumer-partition-share` | `consumer_id, partitions, consumers, assigned` | Test floor or ceiling fair allocation. Allow idle consumers. |
| 528 | `consumer-rebalance-handoff` | `consumer_id, old_release_ms, new_acquire_ms` | Distinguish ownership overlap, gap and simultaneous transfer. |
| 529 | `queue-batch-ack` | `consumer_id, last_committed, batch_size, first_failed, acknowledged` | Check contiguous acknowledgments stop before first failed ordinal. Allow failure-free batch. |
| 530 | `queue-drain-estimate` | `consumer_id, backlog, arrival_rate, service_rate, deadline_s` | Determine whether net throughput drains backlog by deadline. Handle nonpositive net. |

## 531–535 · Traffic rollout

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 531 | `canary-weight-normalization` | `deploy_id, stable_bp, canary_bp, shadow_bp` | Check primary weights total 10000 while shadow is independent mirrored traffic. |
| 532 | `traffic-ramp-step` | `deploy_id, previous_bp, current_bp, max_increase_bp` | Separate rollback, unchanged traffic, valid ramp and excessive step. |
| 533 | `blue-green-target` | `deploy_id, live_pool, deploy_pool, verification_pool` | Detect deployment into live pool or verification against wrong pool. |
| 534 | `rollout-surge-count` | `deploy_id, desired, old_ready, new_ready, surge_limit` | Check ready population above desired plus allowed surge and below target. |
| 535 | `rollback-schema-compatibility` | `deploy_id, current_schema, old_min, old_max` | Check previous binary support interval against observed schema revision. |

## 536–540 · Service continuity

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 536 | `maintenance-overlap-minutes` | `service_id, outage_from, outage_until, planned_from, planned_until, excluded` | Verify excluded duration equals intersection with maintenance window. |
| 537 | `availability-downtime-allowance` | `service_id, period_s, excluded_s, downtime_s, target_bp` | Compare unexcluded downtime with allowed fraction of eligible period. |
| 538 | `incident-detection-delay` | `service_id, started_at, detected_at, reported_at` | Separate detection delay from reporting delay and identify slower leg. |
| 539 | `recovery-point-loss` | `service_id, last_saved, failure_time, allowed_loss` | Compare lost time since durable save to recovery point objective. |
| 540 | `failover-quorum` | `service_id, voters, unreachable, required_votes` | Check attainable majority against configured quorum. Reject unsafe minority threshold. |

## 541–545 · Observability traces

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 541 | `trace-parent-span` | `trace_id, parent_start, parent_end, child_start, child_end` | Flag child beginning before or ending after synchronous parent. |
| 542 | `trace-sampling-bucket` | `trace_id, bucket, rate_bp, recorded` | Verify deterministic sampling for zero-based buckets below basis-point cutoff. |
| 543 | `trace-exclusive-time` | `trace_id, inclusive_us, children_union_us, self_us` | Check exclusive time using union of child intervals. |
| 544 | `trace-context-fork` | `trace_id, incoming_trace, outgoing_trace, parent_present, new_root` | Classify linked continuation, deliberate new root or broken context. |
| 545 | `trace-critical-branch` | `trace_id, fork_ms, branch_a_ms, branch_b_ms, join_ms, total_ms` | Verify sequential overhead plus longer parallel branch. |

## 546–550 · Alert evaluation

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 546 | `alert-consecutive-breach` | `signal_id, prior_run, breach, required_run, fired` | Validate trigger after extending or resetting breach streak. |
| 547 | `alert-hysteresis-band` | `signal_id, reading, clear_below, fire_at, prior_state` | Derive active state using strict clear and inclusive trigger. |
| 548 | `alert-dedup-fingerprint` | `signal_id, service_a, service_b, code_a, code_b, grouped` | Verify grouping requires matching service and event code. |
| 549 | `alert-inhibition-scope` | `signal_id, parent_active, same_cluster, same_component, suppressed` | Check suppression only within active parent scope. |
| 550 | `alert-missing-data` | `signal_id, sample_count, expected_count, on_empty, observed_state` | Validate unknown, firing or clear policy for empty window. Separate partial data. |

## 551–555 · Database maintenance

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 551 | `migration-lock-window` | `change_id, lock_begin, lock_end, max_block_ms, wait_ms` | Compare hold and acquisition wait independently with block allowance. |
| 552 | `online-index-phase` | `change_id, started, built, validated, visible` | Classify sequential construction phase and reject skipped prerequisites. |
| 553 | `replica-read-fence` | `change_id, commit_position, replay_position, read_from_replica` | Determine whether replica reached required commit before read. |
| 554 | `transaction-savepoint-depth` | `change_id, before_depth, operation, after_depth` | Verify push, release or rollback-to semantics. Reject underflow. |
| 555 | `schema-dual-write` | `change_id, old_written, new_written, phase` | Check legacy, dual or new-only writes against migration phase. |

## 556–560 · Storage management

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 556 | `volume-free-after-reserve` | `volume_id, total, used, reserved, write_bytes` | Distinguish physical capacity exhaustion from protected reserve. |
| 557 | `multipart-number-continuity` | `volume_id, first_part, last_part, uploaded_parts, duplicate_parts` | Check one-based upload manifest numbering for contiguous distinct parts. Flag repeated ordinals even when total appears complete. |
| 558 | `object-version-restore` | `volume_id, version_requested, restored_from, new_version` | Verify copied version points to requested source with fresh identity. |
| 559 | `storage-compaction-yield` | `volume_id, before_bytes, live_bytes, after_bytes` | Compare reclaimed bytes with reclaimable space. Flag shrink below live data. |
| 560 | `backup-chain-parent` | `volume_id, base_seq, previous_seq, increment_seq, parent_seq` | Detect broken incremental parent reference and sequence gaps. |

## 561–565 · Dependency graph

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 561 | `dependency-cycle-triad` | `release_id, package_a, package_b, package_c, next_package` | Classify self, two-step, three-step return or distinct next package. |
| 562 | `dependency-optional-platform` | `release_id, target_os, dependency_os, optional, installed` | Verify omission permitted only for optional foreign-platform dependency. |
| 563 | `dependency-peer-intersection` | `release_id, min_a, max_a, min_b, max_b` | Locate empty, singleton or wider shared integer major range. |
| 564 | `dependency-resolution-depth` | `release_id, direct_count, transitive_count, deepest_level` | Reject impossible graph depth. Separate direct-only and transitive dependencies. |
| 565 | `dependency-license-choice` | `release_id, mode, allowed_a, allowed_b` | Check caller-provided acceptance flags under AND versus OR expression. |

## 566–570 · Compiler outputs

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 566 | `compiler-diagnostic-change` | `build_id, old_errors, new_errors, old_warnings, new_warnings` | Prioritize error trend then warning trend. Preserve mixed outcomes. |
| 567 | `source-map-segment` | `build_id, generated_column, previous_column, delta, original_column` | Verify generated position equals previous plus delta. Distinguish mapped source shift from unchanged column. |
| 568 | `symbol-table-retention` | `build_id, public_before, public_after, private_after` | Identify lost public symbols or retained private ones under strip policy. |
| 569 | `binary-section-alignment` | `build_id, offset, alignment, padding` | Verify minimal padding to next aligned offset including zero. |
| 570 | `linker-address-collision` | `build_id, first_base, first_size, second_base, second_size` | Test overlap between nonempty address spans. Permit adjacent sections. |

## 571–575 · Build orchestration

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 571 | `build-critical-path` | `pipeline_id, prepare_ms, compile_ms, test_ms, package_ms, reported_ms` | Check prepare then compile then parallel package and test duration. Detect summing parallel durations twice. |
| 572 | `build-matrix-exclusions` | `pipeline_id, os_count, runtime_count, excluded, added, actual` | Verify final matrix size after valid exclusions and distinct additions. |
| 573 | `build-artifact-freshness` | `pipeline_id, input_modified, output_modified, build_started` | Distinguish stale artifact from input changed during build. |
| 574 | `build-worker-occupancy` | `pipeline_id, workers, jobs, running, blocked` | Verify scheduled count against available runnable jobs and workers. |
| 575 | `build-step-skip` | `pipeline_id, upstream_result, always_run, executed` | Check success-only dependency versus unconditional cleanup after failure or cancellation. |

## 576–580 · Test design

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 576 | `test-pairwise-coverage` | `test_id, levels_a, levels_b, distinct_pairs, executions` | Check all factor pairs covered. Repeated executions cannot inflate distinct count. |
| 577 | `test-duration-outlier` | `test_id, baseline_ms, observed_ms, slowdown_bp` | Compare excess runtime with permitted relative increase using positive baseline. |
| 578 | `test-quarantine-expiry` | `test_id, quarantined_day, review_day, today, still_failing` | Separate review due, recovered early or active quarantine. |
| 579 | `test-order-dependence` | `test_id, fresh_result, after_other_result, reversed_result` | Detect order-sensitive disagreement across three controlled runs. |
| 580 | `test-snapshot-normalization` | `test_id, raw_equal, normalized_equal, ignored_fields` | Distinguish masked differences from substantive changes. Flag inconsistent normalization. |

## 581–585 · Runtime resources

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 581 | `cpu-quota-throttle` | `resource_id, periods, throttled_periods, threshold_bp` | Test throttled interval fraction. Require sampled periods. |
| 582 | `memory-limit-headroom` | `resource_id, resident_bytes, reclaimable_bytes, limit_bytes, next_allocation` | Determine fit before or after reclaiming declared memory. |
| 583 | `file-descriptor-leak` | `resource_id, opened, closed, baseline, remaining` | Reconcile live descriptor delta and identify net accumulation. |
| 584 | `thread-pool-starvation` | `resource_id, busy_threads, total_threads, blocked_threads, queued_jobs` | Identify all workers blocked with pending jobs versus busy utilization. |
| 585 | `gc-pause-share` | `resource_id, elapsed_ms, pause_union_ms, ceiling_bp` | Check stop-time fraction using nonoverlapping duration. Reject impossible pause time. |

## 586–590 · Feature flags

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 586 | `flag-prerequisite-resolution` | `flag_id, parent_on, child_on, served_on` | Verify effective AND state and explain disabled parent. |
| 587 | `flag-override-precedence` | `flag_id, global_value, team_value, user_value, served` | Check user then team then global precedence. Null means inherit. |
| 588 | `flag-cohort-expansion` | `flag_id, bucket, previous_cutoff, next_cutoff` | Classify entrant, exit, retained or excluded under fixed hash bucket. |
| 589 | `flag-retirement-readiness` | `flag_id, code_refs, config_refs, retired` | Identify retired flags with lingering code or configuration references. |
| 590 | `flag-environment-drift` | `flag_id, intended_prod, observed_prod, observed_stage` | Detect unexpected staging value reaching production versus other drift. |

## 591–595 · Release numbering

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 591 | `version-bump-class` | `package_id, old_major, old_minor, old_patch, new_major, new_minor, new_patch` | Compare integer components in major, minor, patch order and classify the first change. Detect downgrade or equality. |
| 592 | `release-candidate-sequence` | `package_id, series_a, series_b, rc_a, rc_b` | Check increment within series and restart at one for new series. |
| 593 | `release-freeze-exemption` | `package_id, in_freeze, emergency, exception_ref` | Require named exception plus emergency flag during freeze. Allow explicit absent reference. |
| 594 | `release-train-cutoff` | `package_id, merged_tick, cutoff_tick, train_interval, train_index` | Verify first eligible zero-based train including exact cutoff. |
| 595 | `deprecation-overlap-days` | `package_id, replacement_day, withdrawal_day, required_days` | Detect service gap or insufficient coexistence before withdrawal. |

## 596–600 · Incident follow-up

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 596 | `incident-reopen-chain` | `incident_id, opened, resolved, reopened, last_closed` | Validate reopening after resolution. Null last closure means active again. |
| 597 | `incident-impact-union` | `incident_id, affected_a, affected_b, shared, total_users` | Check unique affected users and distinguish full from partial impact. |
| 598 | `escalation-ack-race` | `incident_id, acknowledged_at, escalated_at, deadline_at` | Determine first response and whether either met deadline. Allow missing events. |
| 599 | `postmortem-action-aging` | `incident_id, created_day, due_day, completed_day, today` | Classify open or closed action against deadline. Reject future completion. |
| 600 | `incident-recurrence-signature` | `incident_id, cause_a, cause_b, service_a, service_b, fix_between` | Separate repeat after fix, continuing incident pattern and unrelated pair. |
