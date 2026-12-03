# Grokbot work order for items 101–200

Build original ExecLayer worksheets for these 100 jobs. The tool names identify the workflows in the supplied popularity report that inspired each group. Each worksheet interprets a supplied observation offline. Keep real tokens, accounts and customer data out of examples. Use the [authoring guide](../../README.md#add-a-skill-from-your-agent) for the package, SQLite policy and test command.

## Assign and review

Give each of four agents 25 consecutive IDs. Within a lane, open one PR per five-item topic, for 20 PRs in total. Use a smaller PR when a skill needs a different permission, release contract or unresolved product decision. Set that item aside with its ID and reason and move on. Each PR owns its skill files, its five individual fixture files and its catalog rows. Insert catalog rows in slug order within the new group using a unique existing neighbor as an anchor for each lane. The integrator reconciles the catalog against the actual skill directories after merging. Start from current main and check open PRs by item and slug before starting.

For each row implement the named inputs and decision. Validate record identity, field types, units and ranges first. Use explicit states for meaningful absence and document them. Include at least one fixture per stated outcome plus a malformed case and a plausible counterexample. Test at, immediately below and immediately above numeric boundaries where meaningful. Test whitespace and embedded NUL for identifiers and enumerations. If a field is compound, corrupt one component while leaving the rest valid. Keep checks offline and narrowly describe what the observation proves. Document any bounded input or accepted format. Use fictitious examples and the smallest input that actually tests the finding.

Run the repo test command and git diff --check locally before the finished push. In the PR list each queue ID, slug, fixture path, observed results and one case that would incorrectly pass a weaker implementation. Keep reviewer-controlled fixtures and signing credentials with Clawbrary. A source merge completes the author's work. The release operator records receipt, active export SHA and connector discovery/readback separately.


## 101–105 · Playwright and Chrome DevTools — browser interaction

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 101 | `locator-match-cardinality` | `expected_role, selector_id, match_count` | 0 missing, 1 unique, 2 ambiguous |
| 102 | `dialog-dismiss-result` | `dialog_id, expected_action, observed_action` | accept versus dismiss, absent observation unknown |
| 103 | `tab-opener-lineage` | `popup_id, expected_opener, actual_opener` | match identifies expected opener, reject a popup naming itself |
| 104 | `download-suggested-filename` | `download_id, expected_basename, suggested_basename` | exact case-sensitive name, reject separators |
| 105 | `browser-history-restore` | `entry_id, target_index, restored_index, entry_count` | equal in-range indices restored, distinct valid indices differ |

## 106–110 · Playwright and Chrome DevTools — performance

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 106 | `largest-paint-budget` | `page_id, lcp_ms, limit_ms` | equal is within budget, greater exceeds |
| 107 | `interaction-latency-budget` | `interaction_id, duration_ms, budget_ms` | single interaction only, inclusive budget |
| 108 | `critical-request-queue` | `request_id, queued_ms, transfer_ms` | classify whether queuing dominates transfer or ties |
| 109 | `cache-revalidation-response` | `request_id, conditional_sent, status` | conditional 304 revalidated, conditional 200 representation returned |
| 110 | `long-task-blocking-time` | `trace_id, task_duration_ms` | above 50 ms report excess in ms, at or below 50 report zero |

## 111–115 · Context7 and Firecrawl — documentation

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 111 | `docs-locale-resolution` | `page_id, requested_locale, served_locale, fallback_locale` | exact, explicit fallback, unexpected locale |
| 112 | `docs-anchor-resolution` | `page_id, fragment_id, match_count` | absent, unique, duplicate anchor |
| 113 | `docs-deprecation-deadline` | `symbol_id, evaluation_day, removal_day` | integer UTC epoch days, on or after removal due |
| 114 | `docs-response-media-type` | `page_id, expected_type, served_type` | compare normalized enumerated HTML, JSON or plain-text media types |
| 115 | `docs-snippet-line-range` | `snippet_id, first_line, last_line, source_lines` | inclusive positive range, reversed invalid, end beyond source out of bounds |

## 116–120 · GitHub and Superpowers — code review

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 116 | `review-thread-resolution` | `thread_id, resolved, outdated` | report both flags independently, outdated alone does not resolve |
| 117 | `pr-base-retarget` | `pr_id, prior_base, current_base` | identical branch retained, different branch retargeted |
| 118 | `merge-queue-position` | `entry_id, position, queue_size` | one-based head or waiting, position beyond queue invalid |
| 119 | `issue-linked-milestone` | `issue_id, expected_milestone_id, assigned_milestone_id` | positive IDs match or differ, explicit unassigned state separately |
| 120 | `review-file-coverage` | `revision_id, changed_files, reviewed_changed_files` | complete or partial, excessive count invalid, empty change separate |

## 121–125 · HyperFrames and Resolve — picture

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 121 | `video-letterbox-insets` | `frame_id, height_px, top_px, bottom_px` | no bars, symmetric bars, asymmetric bars, bars consuming height invalid |
| 122 | `pixel-aspect-shape` | `track_id, par_num, par_den` | equal square, wider or taller samples from positive integers |
| 123 | `video-field-order` | `track_id, expected_scan, observed_scan` | classify progressive, top-first and bottom-first match or mismatch |
| 124 | `video-bit-depth-delivery` | `track_id, bit_depth, required_min_bits` | 8, 10 and 12-bit observed values, inclusive floor |
| 125 | `video-alpha-delivery` | `render_id, requires_alpha, exported_alpha` | missing required alpha or meets stated delivery requirement |

## 126–130 · HyperFrames and FFmpeg — sound

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 126 | `audio-sample-rate-delivery` | `track_id, expected_hz, observed_hz` | integer Hz equality, reject nonpositive |
| 127 | `audio-peak-headroom` | `mix_id, peak_mdbfs, ceiling_mdbfs` | integer milli-dBFS, above ceiling exceeds, equality meets |
| 128 | `audio-silence-head` | `track_id, initial_silent_samples, max_silent_samples, total_samples` | inclusive allowance, silence longer than track invalid |
| 129 | `audio-fade-overlap` | `clip_id, fade_in_samples, fade_out_samples, clip_samples` | sum greater than clip overlaps, equal meets at boundary |
| 130 | `audio-default-track` | `container_id, audio_tracks, default_audio_tracks` | zero, one or multiple defaults, impossible counts invalid |

## 131–135 · Resolve and Remotion — timeline

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 131 | `timeline-gap-at-cut` | `edit_id, outgoing_end_frame, incoming_start_frame` | half-open frame ranges, classify gap, butt cut, overlap |
| 132 | `transition-handle-allocation` | `transition_id, duration_frames, outgoing_allocated, incoming_allocated` | explicit split must add to duration, distinguish short and excess |
| 133 | `proxy-relink-timebase` | `clip_id, original_ticks_per_sec, proxy_ticks_per_sec` | positive integer timebases match or differ |
| 134 | `edit-marker-within-selection` | `marker_id, frame, selection_in, selection_out` | half-open selection, end frame outside |
| 135 | `render-tile-remainder` | `render_id, width_px, tile_width_px` | modulo distinguishes exact tiling from required partial tile |

## 136–140 · Figma and frontend-design — components

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 136 | `component-variant-axis` | `component_id, expected_axis, observed_axis` | exact authored axis identity, case-only difference visible |
| 137 | `design-token-alias-depth` | `token_id, observed_hops, max_hops, resolved` | unresolved distinct from over-budget resolved chain |
| 138 | `button-state-contrast` | `component_id, contrast_milli, required_milli` | inclusive supplied threshold, no whole-page accessibility conclusion |
| 139 | `spacing-grid-alignment` | `node_id, offset_px, grid_px` | integer remainder, allow negative offsets, grid positive |
| 140 | `icon-viewbox-containment` | `icon_id, view_width, view_height, left, top, right, bottom` | valid ordered box inside or clipped, edge contact inside |

## 141–145 · Taste Skill and frontend-design — typography

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 141 | `text-line-clamp-overflow` | `node_id, natural_lines, visible_line_cap` | above cap clipped, equality fully fits |
| 142 | `font-axis-range` | `axis_id, minimum, maximum, requested` | within inclusive declared axis bounds or outside |
| 143 | `font-synthesis-observation` | `run_id, requested_style, synthetic_style` | observed none, bold, italic or both with declared requested style |
| 144 | `type-scale-step-order` | `scale_id, smaller_milli_px, larger_milli_px` | increasing, equal or inverted adjacent steps |
| 145 | `paragraph-measure-window` | `block_id, characters_on_line, min_chars, max_chars` | classify one measured line below, within or above supplied bounds |

## 146–150 · Vercel React and Chrome DevTools — delivery

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 146 | `hydration-warning-count` | `route_id, hydrated, warning_count` | completed with zero or positive warnings, incomplete unverified |
| 147 | `bundle-compression-savings` | `asset_id, encoded_bytes, raw_bytes` | smaller, equal or larger transfer representation |
| 148 | `route-prefetch-consumption` | `navigation_id, prefetched_asset_id, used_asset_id` | same asset reused versus differing asset |
| 149 | `image-decoded-dimensions` | `asset_id, natural_width, natural_height, expected_width, expected_height` | exact two-axis match, swapped axes differ |
| 150 | `redirect-hop-budget` | `navigation_id, hop_count, hop_limit, completed` | completed within or over, unfinished unverified |

## 151–155 · Postiz and Buffer — editorial delivery

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 151 | `post-text-length-budget` | `draft_id, counted_units, platform_limit, unit` | inclusive cap, require explicit codepoints or UTF16 units for both counts |
| 152 | `post-attachment-limit` | `draft_id, attachment_count, platform_max` | within or over platform count, zero allowed |
| 153 | `post-link-preview-origin` | `draft_id, expected_host, preview_host` | exact canonical lowercase host, reject URLs and suffix lookalikes |
| 154 | `post-thread-reply-link` | `post_id, expected_parent_id, observed_parent_id` | exact textual parent, self-parent invalid |
| 155 | `post-embargo-boundary` | `draft_id, planned_epoch_s, embargo_end_epoch_s` | before embargo end or clear at boundary |

## 156–160 · Typefully and marketing skills — editorial quality

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 156 | `email-subject-budget` | `campaign_id, subject_units, target_max, unit` | within supplied maximum or over in explicitly declared units |
| 157 | `email-preheader-presence` | `message_id, preheader_state, visible_chars` | explicit absent or populated, inconsistent state and count unverified |
| 158 | `cta-destination-variant` | `experiment_id, assigned_variant, expected_destination_id, served_destination_id` | for assigned variant compare opaque destination identifiers |
| 159 | `campaign-spend-pacing` | `campaign_id, spent_cents, elapsed_budget_cents` | ahead, level or below planned spend to date |
| 160 | `coupon-redemption-cap` | `coupon_id, redemption_count, maximum` | remaining, exhausted or exceeded, max positive |

## 161–165 · Marketing skills and Firecrawl — search

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 161 | `canonical-page-selection` | `page_id, declared_canonical_id, indexed_canonical_id` | matching selection or divergent selection |
| 162 | `sitemap-lastmod-order` | `page_id, content_changed_epoch_s, sitemap_lastmod_epoch_s` | sitemap timestamp earlier, equal or later |
| 163 | `robots-index-observation` | `page_id, robots_index_directive, observed_index_state` | classify noindex still indexed, noindex absent, or index permitted with observed state |
| 164 | `search-result-rank-change` | `query_id, previous_position, current_position` | positive lower position improved, higher fell, equal stable |
| 165 | `crawl-response-retry-delay` | `fetch_id, retry_after_s, elapsed_s` | relative seconds from same response, boundary eligible |

## 166–170 · GitHub and mattpocock skills — testing

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 166 | `mutation-survivor-count` | `suite_id, killed, survived, timed_out` | report surviving, all killed or inconclusive, zero mutations distinct |
| 167 | `shard-workload-spread` | `run_id, lightest_tests, heaviest_tests, allowed_spread` | valid ordered counts and absolute spread within or beyond budget |
| 168 | `test-seed-reproduction` | `case_id, original_seed, replay_seed, replay_outcome` | same seed reproduced failure or passed, different seed inconclusive |
| 169 | `benchmark-warmup-coverage` | `benchmark_id, required_warmups, completed_warmups` | enough warmups at inclusive floor, below under-warmed |
| 170 | `snapshot-baseline-presence` | `case_id, expected_baseline_id, loaded_baseline_id, load_state` | missing explicitly, matched or different loaded baseline |

## 171–175 · n8n and workflow automation — routing

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 171 | `workflow-branch-fanout` | `execution_id, matched_branches, mode` | exclusive requires one, broadcast permits multiple, zero unmatched |
| 172 | `workflow-loop-iteration-cap` | `execution_id, iterations, cap, finished` | finished within cap, still running at cap, exceeded |
| 173 | `workflow-join-arrivals` | `join_id, expected_unique_inputs, arrived_unique_inputs` | waiting, complete or impossible excess, inputs already deduplicated |
| 174 | `workflow-batch-tail` | `batch_id, items, chunk_size` | empty input, exact chunks or final partial chunk |
| 175 | `workflow-timeout-reserve` | `step_id, remaining_ms, required_ms` | sufficient time at equality, insufficient below |

## 176–180 · Filesystem and MarkItDown — files

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 176 | `archive-expanded-size-budget` | `archive_id, expanded_bytes, allowed_bytes` | reported expanded size within or beyond limit |
| 177 | `file-encoding-mark` | `file_id, encoding, bom_state` | compare explicit encoding against recorded UTF8 or UTF16 LE/BE mark, distinguish absent |
| 178 | `file-line-ending-mix` | `file_id, lf_count, crlf_count, cr_count` | no terminators, uniform kind or mixed, counts exclude overlaps |
| 179 | `file-trailing-newline` | `file_id, byte_count, last_byte` | classify empty file, LF terminator or other final byte, explicit empty sentinel |
| 180 | `file-extension-media-pair` | `file_id, extension, detected_media_type` | bounded PNG, JPEG and PDF pairs, unknown type unverified |

## 181–185 · MCP and Context7 — protocol observations

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 181 | `mcp-response-id-binding` | `exchange_id, request_id, response_id` | type-preserving integer or text IDs match or differ, reject null |
| 182 | `mcp-notification-id-presence` | `message_id, method, has_id` | for a declared notification report observed unexpected ID |
| 183 | `mcp-content-kind-agreement` | `tool_id, expected_kind, observed_kind` | enumerate text, image, audio, resource and resource_link and compare |
| 184 | `mcp-session-header-continuity` | `exchange_id, expected_session_label, observed_session_label` | compare synthetic session labels only, missing evidence unverified |
| 185 | `mcp-request-deadline` | `request_label, sent_ms, deadline_ms, response_ms` | same monotonic clock, receipt at boundary on time, earlier than send invalid |

## 186–190 · Skill creator and find-skills — package quality

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 186 | `skill-description-budget` | `package_id, measured_chars, allowed_chars` | positive declared limit and nonempty measured description, inclusive cap |
| 187 | `package-license-notice-inventory` | `package_id, expected_notices, included_expected_notices` | compare audited counts, excess inconsistent, zero expected separate |
| 188 | `package-entry-case-match` | `package_id, declared_entry, archived_entry` | exact entry spelling or mismatch, bounded single basename |
| 189 | `package-example-output-presence` | `package_id, public_examples, examples_with_expected_output` | all covered, partial, none provided, impossible counts invalid |
| 190 | `package-uncompressed-file-cap` | `package_id, largest_file_bytes, maximum_file_bytes` | single largest measured file within or above supplied cap |

## 191–195 · GitHub MCP and Superpowers — build reproducibility

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 191 | `build-toolchain-version` | `build_id, required_version, observed_version` | compare exact recorded version strings, no semver range inference |
| 192 | `build-source-dirty-state` | `build_id, tracked_changes, untracked_inputs` | report clean recorded counts or dirty source categories |
| 193 | `build-cache-input-match` | `build_id, expected_cache_key, restored_cache_key, restore_kind` | exact hit, explicit prefix restore or miss, reject inconsistent metadata |
| 194 | `build-output-mode` | `artifact_id, expected_mode, observed_mode` | exact four octal digits, reject malformed but matching modes |
| 195 | `rebuild-size-drift` | `artifact_id, first_size, second_size` | equal byte lengths or changed length, no content identity inference |

## 196–200 · MarkItDown and document skills — conversion

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 196 | `document-table-cell-coverage` | `table_id, source_cells, converted_cells` | loss, equal count or gain, no content fidelity inference |
| 197 | `document-footnote-linkage` | `doc_id, reference_count, resolved_reference_count` | all resolved, partial or no references, impossible counts invalid |
| 198 | `document-reading-order-pair` | `block_pair_id, source_first_id, converted_first_id, other_id` | preserved or reversed for exactly those two distinct blocks |
| 199 | `document-list-depth-drift` | `list_id, source_depth, converted_depth` | flattened, preserved or deepened, positive integer depths |
| 200 | `document-code-fence-balance` | `doc_id, open_fences, paired_closures` | balanced, unclosed or inconsistent excess, measured by caller's parser |
