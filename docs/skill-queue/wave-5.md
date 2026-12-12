# Grokbot work order for items 401–500

Build original ExecLayer worksheets for these 100 jobs. This wave covers data quality and analytics. Each worksheet interprets a supplied observation offline. Keep real tokens, accounts and customer data out of examples. Use the [authoring guide](../../README.md#add-a-skill-from-your-agent) for the package, SQLite policy and test command.

## Assign and review

Give each of four agents 25 consecutive IDs. Within a lane, open one PR per five-item topic, for 20 PRs in total. Use a smaller PR when a skill needs a different permission, release contract or unresolved product decision. Set that item aside with its ID and reason and move on. Each PR owns only `skills/<slug>/SKILL.md` and `tests/cases/<slug>.json` for its assigned items. The [source catalog](../../skills/) lists these directories automatically on merge. For items 401–500, leave the shared README table and this queue untouched. Before claiming an item, compare its decision and slug with current main, open PRs, the other [work orders](../../README.md#numbered-skill-queue) and the live [Atestiv catalog](https://atestiv.com/skills). If an equivalent check exists, report the conflicting link and skip the item.

For each row implement the named inputs and decision. Validate record identity, field types, units and ranges first. Use explicit states for meaningful absence and document them. Include at least one fixture per stated outcome plus a malformed case and a plausible counterexample. Test at, immediately below and immediately above numeric boundaries where meaningful. Test whitespace and embedded NUL for identifiers and enumerations. If a field is compound, corrupt one component while leaving the rest valid. Keep checks offline and narrowly describe what the observation proves. Document any bounded input or accepted format. Use fictitious examples and the smallest input that actually tests the finding.

Run `python3 -m unittest discover -s tests -v` and `git diff --check` locally before the finished push. In the PR list each queue ID, slug, fixture path, observed results and one case that would incorrectly pass a weaker implementation. Keep reviewer-controlled fixtures and signing credentials with Clawbrary. A source merge completes the author's work. The release operator records receipt, active export SHA and connector discovery/readback separately.

Use 0–10000 for shares in basis points (10000 = 100%) and 0–1439 for local minutes of day. Document rounding, sign conventions and allowed enum values. When a flag records an event, distinguish an explicit false value from a missing field. Each row starts with the record identifier. All other fields describe that same observation. Use bounded integers for counts, minor currency units, elapsed times and offsets. Use exact arithmetic and guard products against overflow. Use one clock and common units within a record. Treat ranges as inclusive unless specified, spans as start-inclusive and end-exclusive, and flags as booleans. Reject reversed spans and invalid denominators. Missing, inconsistent or malformed inputs return `Unverified` unless a row explicitly classifies the inconsistency. Keep each result a single deterministic text finding. Use the caller’s stated limits and labels. Never infer facts beyond the supplied record.

## 401–405 · Column profiling

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 401 | `column-nullability-drift` | `column_id, rows, nulls, nullable` | Distinguish forbidden nulls, permitted nulls and empty sample. |
| 402 | `column-cardinality-class` | `column_id, rows, nulls, distinct_nonnull` | Classify constant, unique or repeated values. Handle all-null column. |
| 403 | `column-trim-collapse` | `column_id, distinct_raw, distinct_trimmed` | Quantify lost distinctions after trimming. Reject increased cardinality. |
| 404 | `column-type-mixture` | `column_id, integers, reals, texts, blobs` | Separate homogeneous storage, numeric mixture and incompatible classes. |
| 405 | `column-sentinel-frequency` | `column_id, sentinel_count, nonnull_count, limit_bp` | Test sentinel share among nonnull values. Reject impossible counts. |

## 406–410 · Relational keys

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 406 | `compound-key-necessity` | `key_id, rows, distinct_a, distinct_b, distinct_pairs` | Identify redundant key part versus unique pair only. Check cardinality bounds. |
| 407 | `foreign-key-orphans` | `key_id, nonnull_children, matched_children, distinct_orphans` | Reconcile orphan rows with distinct missing parents. |
| 408 | `join-fanout-product` | `key_id, left_matches, right_matches, observed` | Verify inner join multiplicity for one key, including absent side. |
| 409 | `outer-join-padding` | `key_id, left_rows, matched_left, matched_pairs, output_rows` | Check expected left join output including unmatched rows. |
| 410 | `bridge-key-direction` | `key_id, sources, targets, pairs` | Classify observed one-to-one, one-to-many or many-to-many mapping. Bound pair count. |

## 411–415 · Schema evolution

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 411 | `schema-default-backfill` | `table_id, added_required, has_default, existing_rows` | Identify rows requiring explicit backfill when adding a field. |
| 412 | `decimal-type-widening` | `table_id, old_precision, old_scale, new_precision, new_scale` | Test preservation of integer and fractional capacity independently. |
| 413 | `enum-domain-delta` | `table_id, old_count, new_count, shared` | Distinguish additions, removals and replacements from set overlap. |
| 414 | `column-ordinal-shift` | `table_id, previous_index, insert_at, observed_index` | Verify one-based position after a single column insertion. |
| 415 | `schema-rename-ambiguity` | `table_id, removed, added, confirmed_pairs` | Report confirmed renames separately from unmatched changes. |

## 416–420 · Delimited records

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 416 | `csv-quote-parity` | `file_id, quotes, escaped_pairs, quoted_fields` | Verify two delimiters per quoted field after escaped quote pairs. |
| 417 | `csv-record-width` | `file_id, expected_fields, separators, quoted_separators` | Infer unquoted delimiters plus one. Include trailing empty field. |
| 418 | `csv-embedded-newlines` | `file_id, physical_lines, embedded_breaks, header_rows, data_records` | Reconcile logical records with multiline values. |
| 419 | `csv-decimal-separator` | `file_id, delimiter, decimal_mark, quoted` | Flag ambiguous unquoted numerics only when separators coincide. |
| 420 | `csv-header-repeat` | `file_id, header_signature, row_signature, row_number` | Distinguish first header, repeated header within data and ordinary record. |

## 421–425 · Incremental ingestion

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 421 | `cursor-tie-order` | `stream_id, previous_time, previous_key, next_time, next_key` | Check strict lexicographic progress using integer tie-breaker. |
| 422 | `incremental-watermark-lag` | `stream_id, max_event, watermark, allowed_lag` | Compare event-time lag to allowance. Identify watermark ahead. |
| 423 | `late-event-route` | `stream_id, event_time, watermark, grace` | Determine on-time, recoverably late and beyond-grace events. |
| 424 | `offset-commit-gap` | `stream_id, committed_next, processed_last, partition_start` | Detect replay range or skipped offsets using next-to-read semantics. |
| 425 | `ingest-dedup-yield` | `stream_id, read_rows, duplicates, rejected, written` | Reconcile output after disjoint duplicate and invalid rows. |

## 426–430 · Partition operations

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 426 | `partition-boundary-route` | `partition_id, value, lower, upper, selected` | Check integer membership and actual routing. Include upper boundary counterexample. |
| 427 | `partition-key-skew` | `partition_id, largest, smallest, ratio_limit` | Test largest-to-smallest size ratio. Separate empty partitions. |
| 428 | `partition-prune-effect` | `partition_id, scanned, total, eligible, eligible_scanned` | Detect omitted eligible partitions and unnecessary scans independently. Bound intersection by set sizes. |
| 429 | `partition-file-target` | `partition_id, bytes, target_bytes, files` | Compare observed files to minimum needed under target size. |
| 430 | `partition-rewrite-amplification` | `partition_id, changed_bytes, rewritten_bytes, limit` | Compare rewritten volume per changed byte. Handle no changes. |

## 431–435 · Transform conservation

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 431 | `filter-selectivity` | `run_id, input_rows, matched, unknown, output_rows` | Check true-only output with explicit unknown predicate count. |
| 432 | `explode-array-count` | `run_id, parents, empty_arrays, elements, outer_mode, output_rows` | Account for preserved empty arrays in outer mode. |
| 433 | `pivot-cell-occupancy` | `run_id, row_keys, column_keys, filled, source_rows` | Distinguish sparse grid and multiple inputs per cell. Reject excess filled cells. |
| 434 | `union-overlap-loss` | `run_id, distinct_a, distinct_b, distinct_union` | Infer shared keys and classify containment versus partial overlap. |
| 435 | `dedupe-survivor-rank` | `run_id, group_size, kept_rank, keep_policy` | Verify first or last survivor under caller-provided ascending order. |

## 436–440 · Window calculations

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 436 | `rolling-window-warmup` | `window_id, observations, width, min_periods, reported` | Check whether a partial or full window can emit a result. |
| 437 | `rank-tie-policy` | `window_id, greater_rows, greater_values, rank, mode` | Verify competition or dense ranking. Require distinct values within row count. |
| 438 | `lag-partition-reset` | `window_id, row_in_group, lag_distance, previous_present` | Test availability without crossing group boundary. |
| 439 | `cumulative-reset-boundary` | `window_id, prior_total, current_value, new_group, reported` | Verify running sum restarts on first group row. |
| 440 | `moving-average-denominator` | `window_id, total, window_rows, nulls, mean_scaled` | Check hundredths truncated toward zero using nonnull count. All-null yields no mean. |

## 441–445 · Time series integrity

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 441 | `sample-cadence-gap` | `series_id, prior_ms, next_ms, step_ms` | Classify regular step, missing whole samples, duplicate or off-grid interval. |
| 442 | `counter-rollover` | `series_id, prior, current, modulus, wrapped, delta` | Verify signed increment under at most one declared wrap. |
| 443 | `time-bucket-origin` | `series_id, timestamp_s, origin_s, width_s, bucket_start` | Check floor bucket aligned to custom origin including earlier timestamps. |
| 444 | `interpolation-bracket` | `series_id, left_time, target_time, right_time` | Classify interpolation, endpoint or extrapolation. Reject coincident anchors. |
| 445 | `seasonal-pair-distance` | `series_id, index_a, index_b, period` | Detect same phase across distinct periods versus phase drift. |

## 446–450 · Aggregation integrity

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 446 | `weighted-mean-pair` | `metric_id, mean_a, count_a, mean_b, count_b, reported` | Verify truncated weighted mean. Allow one empty group. |
| 447 | `ratio-of-sums` | `metric_id, hits_a, total_a, hits_b, total_b, combined_bp` | Check pooled rate with floor basis points. Reject averaging percentages. |
| 448 | `median-even-pair` | `metric_id, lower_middle, upper_middle, twice_median` | Validate doubled median without losing half units. |
| 449 | `quantile-nearest-rank` | `metric_id, sample_size, percentile_bp, rank` | Verify ceiling nearest rank for percentile above zero through 100%. |
| 450 | `range-midpoint-claim` | `metric_id, minimum, maximum, stated_midpoint_x2` | Verify doubled midrange including negative values and equal endpoints. |

## 451–455 · Sampling design

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 451 | `stratum-allocation` | `sample_id, stratum_size, population, sample_size, assigned` | Check floor proportional allocation before redistribution. |
| 452 | `sample-replacement-bound` | `sample_id, draws, distinct, population, replacement` | Flag repeats when drawing without replacement and impossible distinct totals. |
| 453 | `systematic-sample-index` | `sample_id, start, interval, ordinal, reported` | Check zero-based population index for one-based draw. |
| 454 | `sample-frame-coverage` | `sample_id, frame_size, eligible, in_frame` | Distinguish omitted eligible units from excess frame entries using overlap. |
| 455 | `paired-sample-attrition` | `sample_id, enrolled, baseline_only, followup_only, paired` | Count participants with neither measure. Reject overlapping totals. |

## 456–460 · Evaluation datasets

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 456 | `dataset-split-conservation` | `experiment_id, source, train, validation, test, excluded` | Check disjoint split accounting and flag empty evaluation partitions. |
| 457 | `dataset-group-leakage` | `experiment_id, train_groups, test_groups, shared_groups` | Identify shared group identities. Reject intersection beyond either side. |
| 458 | `temporal-split-embargo` | `experiment_id, train_end, test_start, required_gap` | Compare inclusive train and test observations with required intervening ticks. |
| 459 | `label-balance-minority` | `experiment_id, class_a, class_b, floor_bp` | Test minority share in binary sample, including absent class. |
| 460 | `annotation-agreement-pair` | `experiment_id, label_a, label_b, adjudicated_label` | Classify consensus, resolved dispute or novel adjudication. Allow pending. |

## 461–465 · Classification summaries

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 461 | `precision-denominator` | `matrix_id, true_positive, false_positive, precision_bp` | Verify floored precision. Explicitly handle no predicted positives. |
| 462 | `balanced-accuracy-check` | `matrix_id, tp, fn, tn, fp, score_bp` | Validate average of unrounded class recalls. Require both classes. |
| 463 | `confusion-matrix-margin` | `matrix_id, tp, fn, fp, tn, actual_positive, predicted_positive` | Locate mistaken actual or predicted margins. |
| 464 | `threshold-tie-policy` | `matrix_id, score_bp, cutoff_bp, inclusive, predicted` | Check positive classification at inclusive or exclusive threshold. |
| 465 | `multiclass-abstention` | `matrix_id, samples, classified, correct, abstained` | Verify coverage and identify errors among classified samples. |

## 466–470 · Query execution

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 466 | `query-estimate-factor` | `query_id, estimated_rows, actual_rows, factor` | Detect material overestimate or underestimate including zero estimates. |
| 467 | `index-prefix-coverage` | `query_id, leading_equalities, range_position, index_columns` | Determine usable consecutive prefix ending at first range. Zero denotes no range. |
| 468 | `query-spill-volume` | `query_id, memory_bytes, spilled_bytes, passes` | Distinguish in-memory, single-pass and repeated spills. Require consistent counters. |
| 469 | `query-plan-node-loop` | `query_id, rows_per_loop, loops, total_rows` | Check exact aggregate rows when each iteration has equal size. |
| 470 | `query-cache-benefit` | `query_id, hits, misses, hit_ms, miss_ms` | Compare observed cost to all-miss baseline. Flag negative savings. |

## 471–475 · Dashboard refresh

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 471 | `dashboard-source-skew` | `refresh_id, earliest_source, latest_source, max_skew` | Compare timestamp spread across contributing datasets. |
| 472 | `refresh-publish-order` | `refresh_id, extraction_end, refresh_end, published_at` | Detect publication before processing completes or extraction after refresh. |
| 473 | `dashboard-filter-default` | `refresh_id, requested_range, visible_range, saved_override` | Separate applied default, saved override and unexplained deviation. |
| 474 | `dashboard-grand-total` | `refresh_id, visible_sum, hidden_sum, shown_total` | Distinguish visible-only and all-row totals. Handle equal candidates. |
| 475 | `dashboard-rounding-residual` | `refresh_id, categories, displayed_bp, total_bp` | Compare discrepancy with worst-case half-unit rounding per category. |

## 476–480 · Historical records

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 476 | `history-effective-pair` | `snapshot_id, prior_from, prior_until, next_from` | Detect gap, overlap or contiguous effective versions. Open end overlaps. |
| 477 | `snapshot-asof-selection` | `snapshot_id, as_of, chosen_at, next_at` | Verify latest available snapshot at cutoff. Permit absent successor. |
| 478 | `deletion-tombstone-order` | `snapshot_id, upsert_version, delete_version, visible` | Verify highest version determines visibility. Equal versions conflict. |
| 479 | `history-current-flag` | `snapshot_id, valid_until, as_of, is_current, valid_from` | Check active membership in a half-open interval. Null upper bound means open-ended. Include future start. |
| 480 | `record-change-mask` | `snapshot_id, before_a, before_b, after_a, after_b, mask` | Verify two-bit change mask with explicit null-safe comparisons. |

## 481–485 · Reconciliation

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 481 | `source-target-control-total` | `feed_id, source_sum, rejected_sum, adjustment, target_sum` | Check signed control sum after exclusions and adjustments. |
| 482 | `duplicate-amount-impact` | `feed_id, raw_total, duplicate_value, extra_copies, clean_total` | Verify removal of extra copies while keeping one original. |
| 483 | `reconciliation-tolerance` | `feed_id, expected, actual, absolute_limit, relative_bp` | Check either absolute or relative allowance with absolute-only zero baseline. |
| 484 | `batch-sequence-hole` | `feed_id, first, last, distinct_batches` | Count missing IDs in inclusive range. Reject cardinality above range. |
| 485 | `delta-delete-balance` | `feed_id, before_rows, inserts, updates, deletes, after_rows` | Confirm updates preserve count. Bound disjoint changes to original rows. |

## 486–490 · Data interchange

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 486 | `fixed-width-field-span` | `export_id, start, width, record_bytes, next_start` | Check zero-based field containment and overlap with following field. |
| 487 | `utf8-byte-envelope` | `export_id, ascii, two_byte, three_byte, four_byte, reported_bytes` | Reconcile encoded length by scalar width excluding any header. |
| 488 | `epoch-unit-conversion` | `export_id, seconds, milliseconds, remainder_ms` | Verify exact epoch decomposition using remainder 0–999. |
| 489 | `nullable-boolean-export` | `export_id, source_kind, serialized` | Check true, false and explicit null against declared 1, 0 and blank encoding. |
| 490 | `columnar-row-group-tail` | `export_id, rows, group_capacity, groups, last_rows` | Validate final group fill for exact and partial multiples. |

## 491–495 · Data documentation

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 491 | `lineage-hop-direction` | `dataset_id, parent_level, child_level, declared_hops` | Check positive downstream level difference in a layered graph. |
| 492 | `catalog-owner-continuity` | `dataset_id, departing_owner, primary, backup` | Identify uncovered ownership versus available distinct backup. |
| 493 | `dataset-unit-annotation` | `dataset_id, source_unit, display_unit, conversion_applied` | Flag changed units lacking conversion or unchanged units converted. |
| 494 | `dictionary-field-coverage` | `dataset_id, active_fields, documented, stale_docs` | Match current documentation count after removing stale entries. |
| 495 | `lineage-source-closure` | `dataset_id, direct_sources, traced_sources, unresolved` | Verify all direct inputs are accounted for and identify unresolved origins. |

## 496–500 · Data publication

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 496 | `suppression-small-cell` | `release_id, observed_count, minimum_display, displayed` | Check caller-defined small-cell display rule including zero count. |
| 497 | `aggregation-grain-shift` | `release_id, source_grain, target_grain, operation` | Verify day, month or year direction for rollup, expansion or identity. |
| 498 | `publication-version-chain` | `release_id, predecessor, revision, correction_of` | Classify direct successor, correction to earlier edition or invalid future citation. |
| 499 | `export-row-pagination` | `release_id, total_rows, page_size, page, returned` | Compute expected last-page size. Separate empty out-of-range page. |
| 500 | `dataset-embargo-exception` | `release_id, release_day, request_day, exception_until, exception_granted` | Recognize active early exception, expired override or ordinary release. |
