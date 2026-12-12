# Grokbot work order for items 701–800

Build original ExecLayer worksheets for these 100 jobs. This wave covers robotics observation and workshop records. Each worksheet interprets a supplied observation offline. Keep real tokens, accounts and customer data out of examples. Use the [authoring guide](../../README.md#add-a-skill-from-your-agent) for the package, SQLite policy and test command.

## Assign and review

Give each of four agents 25 consecutive IDs. Within a lane, open one PR per five-item topic, for 20 PRs in total. Use a smaller PR when a skill needs a different permission, release contract or unresolved product decision. Set that item aside with its ID and reason and move on. Each PR owns only `skills/<slug>/SKILL.md` and `tests/cases/<slug>.json` for its assigned items. The [source catalog](../../skills/) lists these directories automatically on merge. For items 701–800, leave the shared README table and this queue untouched. Before claiming an item, compare its decision and slug with current main, open PRs, the other [work orders](../../README.md#numbered-skill-queue) and the live [Atestiv catalog](https://atestiv.com/skills). If an equivalent check exists, report the conflicting link and skip the item.

For each row implement the named inputs and decision. Validate record identity, field types, units and ranges first. Use explicit states for meaningful absence and document them. Include at least one fixture per stated outcome plus a malformed case and a plausible counterexample. Test at, immediately below and immediately above numeric boundaries where meaningful. Test whitespace and embedded NUL for identifiers and enumerations. If a field is compound, corrupt one component while leaving the rest valid. Keep checks offline and narrowly describe what the observation proves. Document any bounded input or accepted format. Use fictitious examples and the smallest input that actually tests the finding.

Run `python3 -m unittest discover -s tests -v` and `git diff --check` locally before the finished push. In the PR list each queue ID, slug, fixture path, observed results and one case that would incorrectly pass a weaker implementation. Keep reviewer-controlled fixtures and signing credentials with Clawbrary. A source merge completes the author's work. The release operator records receipt, active export SHA and connector discovery/readback separately.

Use 0–10000 for shares in basis points (10000 = 100%) and 0–1439 for local minutes of day. Document rounding, sign conventions and allowed enum values. When a flag records an event, distinguish an explicit false value from a missing field. Each row starts with the record identifier. All other fields describe that same observation. Use bounded integers for counts, minor currency units, elapsed times and offsets. Use exact arithmetic and guard products against overflow. Use one clock and common units within a record. Treat ranges as inclusive unless specified, spans as start-inclusive and end-exclusive, and flags as booleans. Reject reversed spans and invalid denominators. Missing, inconsistent or malformed inputs return `Unverified` unless a row explicitly classifies the inconsistency. Keep each result a single deterministic text finding. Use the caller’s stated limits and labels. Never infer facts beyond the supplied record.

Use recorded measurements and clearly labeled synthetic test cases. These worksheets have no device, actuator or network access. Report only the supplied observations. Hardware commissioning, motion authorization and release review remain separate requirements.

## 701–705 · Camera observations

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 701 | `camera-frame-sequence` | `frame_id, previous, current, modulus` | Compare modulo step with one. Zero means duplicate. Assume fewer than one full counter cycle between observations. |
| 702 | `camera-exposure-fraction` | `frame_id, exposure_us, frame_interval_us, ceiling_bp` | Compare exposure share to configured bound. Flag exposure longer than frame interval. |
| 703 | `camera-binning-output` | `frame_id, sensor_width, sensor_height, bin_x, bin_y, width, height` | Verify full-frame integer binning in both dimensions. Reject fractional bins. |
| 704 | `camera-dark-pixel-share` | `frame_id, dark_pixels, valid_pixels, masked_pixels, total_pixels, limit_bp` | Reconcile mask before comparing dark fraction among valid pixels. |
| 705 | `camera-saturation-balance` | `frame_id, clipped_low, clipped_high, pixels` | Identify dominant clipping end or tie. Require disjoint tails. |

## 706–710 · Multi-camera observations

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 706 | `stereo-capture-skew` | `pair_id, left_us, right_us, limit_us` | Compare absolute capture skew and identify leading side. |
| 707 | `stereo-baseline-record` | `pair_id, left_x_mm, right_x_mm, reported_mm` | Verify positive camera separation from signed coordinates on one axis. |
| 708 | `stereo-disparity-sign` | `pair_id, left_x, right_x, expected_sign` | Compare horizontal disparity sign with supplied convention. Separate zero disparity. |
| 709 | `stereo-pair-completeness` | `pair_id, left_frames, right_frames, pairs` | Classify missing mates on either side under one-to-one pairing. |
| 710 | `stereo-rectification-residual` | `pair_id, left_y_px, right_y_px, max_vertical_px` | Check corresponding vertical pixel difference against supplied tolerance. |

## 711–715 · Calibration records

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 711 | `calibration-board-corners` | `target_id, squares_x, squares_y, detected` | Verify expected internal corner count excluding outer edges. |
| 712 | `calibration-residual-envelope` | `target_id, dx_um, dy_um, max_um` | Compare squared planar residual with squared tolerance using bounded integers. |
| 713 | `calibration-reference-chain` | `target_id, instrument_ref, certificate_ref, session_ref` | Check matching reference identifiers across three records. Make no certification claim. |
| 714 | `calibration-temperature-range` | `target_id, performed_c10, observed_c10, max_delta_c10` | Compare signed temperature change against recorded calibration allowance. |
| 715 | `calibration-fit-retention` | `target_id, captured, rejected, used, minimum_views` | Reconcile retained views and compare with caller minimum. |

## 716–720 · Depth observations

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 716 | `depth-invalid-return` | `scan_id, zero_returns, out_of_range, valid, samples` | Reconcile mutually exclusive depth classifications and separate total dropout. |
| 717 | `depth-plane-error` | `scan_id, near_mm, far_mm, reference_mm, tolerance_mm` | Check both observed extrema against reference plane. Reject reversed depth bounds. |
| 718 | `depth-quantization-step` | `scan_id, raw_count, scale_um, reported_mm` | Verify nearest millimeter conversion with half rounded up. |
| 719 | `depth-neighbor-jump` | `scan_id, left_mm, center_mm, right_mm, threshold_mm` | Identify discontinuity on either side of a valid sample. |
| 720 | `depth-range-overlap` | `scan_id, sensor_min, sensor_max, object_near, object_far` | Distinguish full, partial or absent depth coverage. Include touching point. |

## 721–725 · Point cloud quality

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 721 | `cloud-voxel-reduction` | `cloud_id, input_points, occupied_voxels, output_points` | Check one representative per occupied voxel and detect empty input. |
| 722 | `cloud-axis-extents` | `cloud_id, min_x, max_x, min_y, max_y, min_z, max_z` | Identify longest observed axis including ties. Reject inverted extent. |
| 723 | `cloud-outlier-removal` | `cloud_id, prior_points, removed, remaining, min_retained_bp` | Verify filtering count and retained share. |
| 724 | `cloud-normal-magnitude` | `cloud_id, nx_milli, ny_milli, nz_milli, tolerance_sq` | Compare sum of squares with 1000000 within supplied squared tolerance. |
| 725 | `cloud-registration-inliers` | `cloud_id, correspondences, inliers, minimum_inliers, minimum_bp` | Require absolute and relative support. Reject impossible inliers. |

## 726–730 · Sensor observations

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 726 | `sensor-zero-bias` | `sample_id, raw, reference, bias, corrected` | Verify subtractive correction and report residual direction. |
| 727 | `sensor-step-response` | `sample_id, baseline, stimulus_value, measured_value` | Detect no response, wrong direction, undershoot, match or overshoot. |
| 728 | `sensor-deadband-crossing` | `sample_id, previous, current, center, half_width` | Classify entry, exit, stay or full crossing of inclusive deadband. |
| 729 | `sensor-flatline-duration` | `sample_id, equal_samples, period_ms, threshold_ms` | Evaluate unchanged time over sample intervals. One sample spans zero time. |
| 730 | `sensor-hysteresis-gap` | `sample_id, rising_value, falling_value, same_input, maximum_gap` | Compare only at identical reference input. Flag excessive separation. |

## 731–735 · Environmental measurements

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 731 | `humidity-range-observation` | `sensor_id, relative_bp, low_bp, high_bp` | Compare reading with requested band bounded to 0–10000. |
| 732 | `thermal-gradient-pair` | `sensor_id, hot_c10, cold_c10, distance_mm, max_delta_per_m` | Test temperature gradient by cross multiplication. Reject reversed sensor labels. |
| 733 | `dewpoint-margin` | `sensor_id, surface_c10, dewpoint_c10, minimum_gap_c10` | Distinguish below dewpoint, narrow margin and adequate recorded separation. |
| 734 | `ambient-light-uniformity` | `sensor_id, minimum_lux, average_lux, threshold_bp` | Compare minimum-to-average illumination. Separate dark scene. |
| 735 | `vibration-crest-ratio` | `sensor_id, peak_mg, rms_mg, limit` | Test peak to RMS ratio. Handle zero signal and impossible RMS. |

## 736–740 · Electrical measurement records

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 736 | `meter-range-selection` | `meter_id, measured_mv, range_mv, overrange` | Check absolute reading against selected symmetric range and overrange flag. |
| 737 | `power-sample-product` | `meter_id, mv, ma, reported_uw` | Verify signed DC power product including reverse flow. |
| 738 | `energy-register-delta` | `meter_id, start_wh, end_wh, reported_wh` | Reconcile monotone energy counter. Flag reset before comparison. |
| 739 | `battery-cell-spread` | `meter_id, minimum_mv, maximum_mv, limit_mv` | Compare cell extrema difference with supplied spread limit. |
| 740 | `battery-charge-accounting` | `meter_id, opening_mah, in_mah, out_mah, closing_mah, capacity_mah` | Reconcile recorded charge movement and bound endpoints by capacity. |

## 741–745 · Position readback

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 741 | `encoder-turn-decomposition` | `encoder_id, total_ticks, ticks_per_turn, turns, remainder` | Verify Euclidean decomposition including reverse turns and nonnegative remainder. |
| 742 | `encoder-index-spacing` | `encoder_id, previous_index, current_index, ticks_per_turn, tolerance` | Check measured forward interval between successive index observations. |
| 743 | `encoder-quadrature-pair` | `encoder_id, prior_state, current_state` | Classify adjacent Gray transitions, repeated state and two-bit jump under 00–01–11–10 order. |
| 744 | `encoder-scale-observation` | `encoder_id, ticks, travel_um, pitch_um, ticks_per_rev` | Compare recorded travel with signed tick conversion using exact products. |
| 745 | `encoder-redundant-pair` | `encoder_id, primary_ticks, secondary_ticks, ratio_num, ratio_den` | Compare normalized readings from two encoders with explicit scale. |

## 746–750 · Joint telemetry quality

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 746 | `joint-reference-repeat` | `joint_id, first_mdeg, second_mdeg, repeat_limit_mdeg` | Check repeated references using shortest circular gap for readings 0–359999 millidegrees. |
| 747 | `joint-sensor-polarity` | `joint_id, delta_a, delta_b, opposed_expected` | Compare observed sign relationship. A zero delta leaves direction unresolved. |
| 748 | `joint-sample-bracket` | `joint_id, before_ms, after_ms, event_ms, max_span_ms` | Check event is bracketed and sample gap meets limit. |
| 749 | `joint-tracking-summary` | `joint_id, mean_abs_error, max_abs_error, samples, total_abs_error` | Verify absolute error total against truncated mean and maximum bounds. |
| 750 | `joint-channel-coverage` | `joint_id, expected_axes, reported_axes, duplicate_axes, unknown_axes` | Derive distinct recognized axes after disjoint extras. |

## 751–755 · Coordinate frames

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 751 | `frame-translation-composition` | `fixture_id, origin_x, origin_y, local_x, local_y, world_x, world_y` | Verify additive offsets under explicitly parallel axes. |
| 752 | `frame-quarter-turn` | `fixture_id, x, y, quarter_turns, rotated_x, rotated_y` | Check counterclockwise rotations 0–3 about origin. Include negative coordinates. |
| 753 | `frame-axis-orthogonality` | `fixture_id, ax, ay, bx, by` | Test zero dot product for two nonzero planar basis vectors. Distinguish orthogonal from orthonormal. |
| 754 | `frame-handedness-2d` | `fixture_id, ax, ay, bx, by` | Determine orientation by signed determinant. Flag degenerate basis. |
| 755 | `frame-inverse-pair` | `fixture_id, forward_dx, forward_dy, reverse_dx, reverse_dy` | Check opposite translation vectors in same units. Identify residual axis. |

## 756–760 · Part inspection

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 756 | `part-dimensional-tolerance` | `part_id, nominal_um, minus_um, plus_um, measured_um` | Apply asymmetric dimensional bounds. Flag undersize or oversize independently. |
| 757 | `part-hole-pitch` | `part_id, first_center_um, last_center_um, hole_count, nominal_pitch_um` | Compare total span over intervening gaps with nominal pitch. |
| 758 | `part-circular-runout` | `part_id, minimum_um, maximum_um, allowed_um` | Compare indicator swing with allowance using signed extrema. |
| 759 | `part-mass-density` | `part_id, mass_mg, volume_mm3, min_density_milli, max_density_milli` | Compare scaled mass per volume with stated band without division. |
| 760 | `part-defect-zones` | `part_id, edge_defects, interior_defects, edge_limit, interior_limit` | Check zones independently even when total count is small. |

## 761–765 · Tray and bin observations

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 761 | `tray-occupancy-conflict` | `tray_id, occupied, empty, ambiguous, rows, columns` | Reconcile exclusive cell states and report unresolved locations. |
| 762 | `tray-pocket-clearance` | `tray_id, pocket_diameter_um, part_diameter_um, min_radial_um` | Compare diametral difference with twice radial requirement. Identify interference. |
| 763 | `tray-center-offset` | `tray_id, measured_center, first_center, pitch, index, limit` | Check one-based pocket location against regular axis grid. |
| 764 | `tray-label-transposition` | `tray_id, expected_a, expected_b, observed_a, observed_b` | Detect swapped distinct labels versus duplicate, correct or other pair. |
| 765 | `tray-count-change` | `tray_id, before_count, observed_added, observed_removed, after_count` | Reconcile two inventories with observed intervening movements. |

## 766–770 · Bench simulation records

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 766 | `simulation-step-clock` | `run_id, steps, step_us, elapsed_us, paused_us` | Check fixed-step simulated time after excluding declared pause time. |
| 767 | `simulation-event-time-parity` | `run_id, step_a_us, step_b_us, model_a, model_b, event_tick_a, event_tick_b` | Compare simulated event times as step × tick under identical model digests. Distinguish same tick from same elapsed time. |
| 768 | `simulation-contact-pair` | `run_id, body_a, body_b, reported_a, reported_b` | Verify unordered pair identity. Reject self-contact in distinct-body report. |
| 769 | `simulation-scenario-coverage` | `run_id, required, passed, failed, skipped, unrun` | Balance mutually exclusive outcomes and distinguish partial coverage from failure. |
| 770 | `simulation-evidence-label` | `run_id, source_kind, physical_trial_ref, display_label` | Flag simulation reported as measured hardware or missing physical reference. |

## 771–775 · CAD model records

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 771 | `cad-sheet-bend-count` | `model_id, flanges, bends, closed_loop` | Check expected bend count for a chain of panels or closed loop. |
| 772 | `cad-hole-edge-distance` | `model_id, center_to_edge_um, diameter_um, minimum_web_um` | Compare residual web without rounding odd diameters. |
| 773 | `cad-pattern-span` | `model_id, count, spacing_um, feature_width_um, available_um` | Check linear feature envelope includes only intervening pitches. |
| 774 | `cad-unit-scale` | `model_id, original_mm, export_um, scale_num, scale_den` | Verify rational export scale and millimeter-to-micrometer conversion. |
| 775 | `cad-solid-topology` | `model_id, vertices, edges, faces, genus` | Test Euler relation for one closed orientable surface. State count-only limits. |

## 776–780 · Robot model imports

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 776 | `urdf-root-inventory` | `model_id, links, distinct_children, declared_roots` | Reconcile root count from child set. A single root alone cannot establish connectivity. |
| 777 | `urdf-joint-endpoints` | `model_id, parent_link, child_link, parent_known, child_known` | Identify self-edge and missing endpoints independently. |
| 778 | `urdf-mimic-reference` | `model_id, joint, mimics, reference_exists, mimic_returns` | Check missing target, self-reference or two-node mimic cycle. |
| 779 | `urdf-mesh-instance-scale` | `model_id, x_milli, y_milli, z_milli` | Identify unit, uniform or anisotropic positive mesh scaling. |
| 780 | `urdf-inertia-triangle` | `model_id, ixx, iyy, izz` | Check principal moments satisfy each triangle inequality. Flag zero or negative terms. |

## 781–785 · Additive fabrication records

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 781 | `print-layer-stack` | `job_id, first_um, regular_um, layers, height_um` | Verify build height with distinct first layer and single-layer case. |
| 782 | `print-filament-yield` | `job_id, spool_g, used_g, purge_g, remaining_g` | Balance usable material with separate purge waste. |
| 783 | `print-infill-line-count` | `job_id, span_um, pitch_um, edge_margin_um, lines` | Count equally spaced lines beginning at first margin including far boundary. |
| 784 | `print-support-fraction` | `job_id, support_g, model_g, maximum_bp` | Compare support fraction of total printed mass. |
| 785 | `print-bed-footprint` | `job_id, origin_x, origin_y, width, depth, bed_w, bed_d` | Check rectangular placement on positive bed coordinates with exact edge fit. |

## 786–790 · Workshop traceability

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 786 | `tool-serial-checkout` | `session_id, logged_serial, returned_serial, substitution_ref` | Distinguish returned original from documented or unexplained exchange. |
| 787 | `gauge-service-interval` | `session_id, cycles_at_service, current_cycles, service_every` | Check remaining cycle interval and flag counter reset. |
| 788 | `fixture-clamp-inventory` | `session_id, required_positions, confirmed_positions, unobserved, empty` | Verify observed station coverage. Explicitly label unresolved positions. |
| 789 | `work-order-lot-lineage` | `session_id, order_lot, inspection_lot, retained_lot` | Identify sample or archive mismatch against work order. |
| 790 | `bench-operator-handoff` | `session_id, prior_operator, next_operator, prior_signed, next_signed` | Distinguish operator change with both acknowledgments from incomplete transfer. |

## 791–795 · Observation provenance

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 791 | `adapter-source-selection` | `record_id, configured_source, observed_source, declared_fallback` | Classify configured, named fallback or unexpected source identity. |
| 792 | `observation-age-uncertainty` | `record_id, captured_ms, received_ms, clock_error_ms, max_age_ms` | Classify entire possible age interval as fresh, stale, future or indeterminate across boundaries. |
| 793 | `observation-sequence-reset` | `record_id, prior_session, current_session, prior_sequence, current_sequence` | Distinguish session restart from in-session rollback or duplicate. |
| 794 | `observation-unit-compatibility` | `record_id, quantity, unit, scale_num, scale_den` | Verify exact conversion to meters, seconds or grams using mm, ms or mg respectively. Reject wrong dimension even with equal factors. |
| 795 | `observation-quality-precedence` | `record_id, disconnected, stale, invalid, reading_present` | Prioritize disconnected, missing, invalid then stale before usable reading. |

## 796–800 · Inspection reporting

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 796 | `inspection-sampling-plan` | `run_id, lot_size, required_sample, examined, failed` | Compare examined sample with plan. Bound failures and avoid extrapolation. |
| 797 | `inspection-retest-disposition` | `run_id, initial, retest, waiver_recorded` | Separate confirmed failure, reversal, waived finding and unresolved retest. |
| 798 | `inspection-defect-rate` | `run_id, inspected, defective, total_defects, limit_bp` | Test defective-unit share separately from multiple defects per unit. |
| 799 | `inspection-repeatability-span` | `run_id, minimum, maximum, nominal, tolerance` | Check observed range within symmetric band and identify one-sided shift. |
| 800 | `inspection-report-completeness` | `run_id, required_views, accepted_views, blurred_views, missing_views` | Balance mutually exclusive view outcomes and flag retakes. |
