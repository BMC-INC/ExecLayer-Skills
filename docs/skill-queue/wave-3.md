# Grokbot work order for items 201–300

Build original ExecLayer worksheets for these 100 jobs. This wave covers creator workflows and media production. Each worksheet interprets a supplied observation offline. Keep real tokens, accounts and customer data out of examples. Use the [authoring guide](../../README.md#add-a-skill-from-your-agent) for the package, SQLite policy and test command.

## Assign and review

Give each of four agents 25 consecutive IDs. Within a lane, open one PR per five-item topic, for 20 PRs in total. Use a smaller PR when a skill needs a different permission, release contract or unresolved product decision. Set that item aside with its ID and reason and move on. Each PR owns only `skills/<slug>/SKILL.md` and `tests/cases/<slug>.json` for its assigned items. The [source catalog](../../skills/) lists these directories automatically on merge. For items 201–300, leave the shared README table and this queue untouched. Before claiming an item, compare its decision and slug with current main, open PRs, the other [work orders](../../README.md#numbered-skill-queue) and the live [Atestiv catalog](https://atestiv.com/skills). If an equivalent check exists, report the conflicting link and skip the item.

For each row implement the named inputs and decision. Validate record identity, field types, units and ranges first. Use explicit states for meaningful absence and document them. Include at least one fixture per stated outcome plus a malformed case and a plausible counterexample. Test at, immediately below and immediately above numeric boundaries where meaningful. Test whitespace and embedded NUL for identifiers and enumerations. If a field is compound, corrupt one component while leaving the rest valid. Keep checks offline and narrowly describe what the observation proves. Document any bounded input or accepted format. Use fictitious examples and the smallest input that actually tests the finding.

Run `python3 -m unittest discover -s tests -v` and `git diff --check` locally before the finished push. In the PR list each queue ID, slug, fixture path, observed results and one case that would incorrectly pass a weaker implementation. Keep reviewer-controlled fixtures and signing credentials with Clawbrary. A source merge completes the author's work. The release operator records receipt, active export SHA and connector discovery/readback separately.

Use 0–10000 for shares in basis points (10000 = 100%) and 0–1439 for local minutes of day. Document rounding, sign conventions and allowed enum values. When a flag records an event, distinguish an explicit false value from a missing field. Each row starts with the record identifier. All other fields describe that same observation. Use bounded integers for counts, minor currency units, elapsed times and offsets. Use exact arithmetic and guard products against overflow. Use one clock and common units within a record. Treat ranges as inclusive unless specified, spans as start-inclusive and end-exclusive, and flags as booleans. Reject reversed spans and invalid denominators. Missing, inconsistent or malformed inputs return `Unverified` unless a row explicitly classifies the inconsistency. Keep each result a single deterministic text finding. Use the caller’s stated limits and labels. Never infer facts beyond the supplied record.

The [Blotato directory](https://www.skillsdirectory.com/authors/blotato) suggested workflows such as brand briefs, content reuse and video review. Author the decisions and fixtures independently. Each worksheet evaluates supplied records offline, with publishing and account access outside its scope.

## 201–205 · Brand briefs — audience and offer

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 201 | `brief-audience-priority` | `brief_id, primary, secondary` | Distinguish a single audience, two distinct segments and repeated labels. Allow explicit null secondary. |
| 202 | `offer-trial-terms` | `brief_id, trial_days, renewal_mode` | Classify no trial, opt-in or automatic renewal. Zero days requires mode none. |
| 203 | `brand-voice-prohibition` | `brief_id, requested_trait, excluded_trait` | Flag a direct conflict between normalized trait codes. Reject unspecified traits. |
| 204 | `brief-action-dependency` | `brief_id, goal, booking_enabled, checkout_enabled` | For book or buy require the corresponding capability. Distinguish informational goals. |
| 205 | `offer-geography-scope` | `brief_id, territory, included_territory, excluded_territory` | Compare exact region codes. Exclusion overrides inclusion. Null exclusion means none. |

## 206–210 · Story bank — sourcing

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 206 | `story-firsthand-status` | `story_id, narrator, observer, attributed` | Separate firsthand, attributed secondhand and unattributed accounts by identity. |
| 207 | `quote-edit-disclosure` | `story_id, original, rendered, edit_label` | Compare exact short excerpts. Flag changed wording presented as verbatim. |
| 208 | `story-chronology` | `story_id, event_day, discovery_day, draft_day` | Detect event after draft, discovery before event or draft before discovery. Allow same-day records. |
| 209 | `testimonial-channel-rights` | `story_id, consent_channel, target_channel, withdrawn` | Withdrawal overrides an exact channel grant. Null consent channel means missing scope. |
| 210 | `anecdote-reuse-spacing` | `story_id, last_issue, current_issue, minimum_gap` | Count intervening editions. Reject self-reuse and reversed issue order. |

## 211–215 · Idea selection — editorial mix

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 211 | `topic-rotation-streak` | `idea_id, recent_topic, next_topic, streak, maximum` | Forecast whether the next idea extends a run beyond the limit or resets it. |
| 212 | `pillar-share-after-post` | `idea_id, pillar_posts, total_posts, in_pillar, target_bp` | Compare projected pillar share after one post against target. Allow an empty history. |
| 213 | `angle-audience-novelty` | `idea_id, prior_angle, angle, prior_segment, segment` | Distinguish repeated pairing, new angle, new segment and both changed. |
| 214 | `seasonal-lead-window` | `idea_id, event_day, draft_day, lead_min, lead_max` | Separate missed event, short lead, usable lead and premature draft. |
| 215 | `series-prerequisite` | `idea_id, episode, required_episode, last_published` | Detect missing prerequisite or forward reference. Zero denotes no dependency. |

## 216–220 · Hooks and opening copy

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 216 | `hook-payoff-placement` | `draft_id, promised_step, delivered_step, total_steps` | Compare one-based payoff with promise. Explicit null delivery means absent. Bound both steps. |
| 217 | `opening-question-answer` | `draft_id, question_block, answer_block, block_count` | Detect unanswered, premature and subsequent answers. Use one-based positions. |
| 218 | `hook-preview-split` | `draft_id, hook_start, hook_end, fold_offset` | Distinguish fully visible, split and hidden hook at the collapsed preview boundary. |
| 219 | `headline-list-promise` | `draft_id, promised, distinct_entries, duplicates` | Compare distinct entries to promised count. Report duplicate padding separately. |
| 220 | `opening-repeat-phrase` | `draft_id, first_phrase, previous_phrase, series_tag` | Distinguish repeated series opener, unmarked repeat and changed opener. |

## 221–225 · Post review — evidence and framing

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 221 | `comparison-base-direction` | `draft_id, baseline, current, claimed_direction` | Test increase, decrease or flat against signed observations, including zero crossings. |
| 222 | `percentage-point-wording` | `draft_id, before_bp, after_bp, stated_points` | Check a whole percentage-point claim using signed basis-point differences. |
| 223 | `excerpt-context-cut` | `draft_id, excerpt_start, excerpt_end, qualifier_start, qualifier_end` | Classify retained, partially clipped or omitted qualifier. |
| 224 | `sponsor-label-position` | `draft_id, disclosure_offset, first_promo_offset` | Compare disclosure with first promotion. Explicit null disclosure means absent. |
| 225 | `draft-question-density` | `draft_id, questions, sentences, limit_bp` | Compare question share with the supplied ceiling. Reject more questions than sentences. |

## 226–230 · Repurposing — source mapping

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 226 | `clip-transcript-anchors` | `asset_id, first_word, last_word, source_words` | Validate inclusive word indices. Distinguish full transcript, single word and excerpt. |
| 227 | `thread-source-partition` | `asset_id, prior_end, next_start, source_end` | Detect omitted or repeated source units between adjacent parts. Reject out-of-source offsets. |
| 228 | `pullquote-speaker-boundary` | `asset_id, start_speaker, end_speaker, speaker_changes` | Identify mixed attribution even if the first and last speakers match. |
| 229 | `summary-compression-ratio` | `asset_id, source_words, summary_words, min_factor` | Test requested reduction factor by multiplication. Distinguish expansion. |
| 230 | `derivative-credit-chain` | `asset_id, original_creator, credited_creator, remixer` | Check whether credit names original, remixer only or another party. Handle self-remix. |

## 231–235 · Cross-channel planning

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 231 | `channel-format-support` | `batch_id, asset_kind, allowed_first, allowed_second` | Test image, video or text against two distinct allowed kinds. Permit one null slot. |
| 232 | `syndication-delay` | `batch_id, origin_minute, copy_minute, hold_minutes` | Detect publication before original, during hold or after hold. |
| 233 | `crosspost-audience-overlap` | `batch_id, shared, first_size, second_size, limit_bp` | Compare intersection over union against limit. Reject impossible intersections and empty union. |
| 234 | `campaign-slot-collision` | `batch_id, account_a, account_b, slot_a, slot_b` | Flag a double booking only when both account and slot match. |
| 235 | `series-slot-parity` | `batch_id, issue, planned_week, first_week, cadence_weeks` | Derive expected week for one-based issue. Separate early and late placement. |

## 236–240 · Generation budgets — local estimates

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 236 | `generation-ledger-reserve` | `job_id, cap, spent, committed, quote` | Distinguish existing overcommitment from a new quote exceeding free balance. |
| 237 | `render-credit-rounding` | `job_id, duration_ms, block_ms, credits_per_block, charged` | Verify credits by started blocks. Include zero runtime and exact multiples. |
| 238 | `draft-model-break-even` | `job_id, setup_a, unit_a, setup_b, unit_b, outputs` | Compare total quoted costs for the same output count. Include ties. |
| 239 | `generation-retry-cost` | `job_id, paid_attempts, free_retries, attempts, unit_cost, total` | Check paid plus free counts before reconciling billed cost. |
| 240 | `storyboard-variant-cap` | `job_id, scenes, variants, locked_scenes, limit` | Count new renders only for unlocked scenes. Reject excess locks. |

## 241–245 · Still review — composition

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 241 | `portrait-eye-line` | `frame_id, eye_y, height, min_bp, max_bp` | Locate eye line within a relative height band. Reject off-canvas coordinates. |
| 242 | `focal-point-crop` | `frame_id, point_x, point_y, left, top, right, bottom` | Test point membership in the proposed crop. Exclude right and bottom edges. |
| 243 | `horizon-tilt-offset` | `frame_id, angle_tenths, tolerance_tenths` | Compare deviation from nearest horizontal orientation modulo 180 degrees. |
| 244 | `subject-edge-clearance` | `frame_id, left_gap, right_gap, required_gap` | Identify deficient side or both. Negative gap denotes clipping. |
| 245 | `collage-gutter-fit` | `frame_id, columns, tile_width, gutter, canvas_width` | Include only internal gutters. Distinguish slack, exact fit and overflow. |

## 246–250 · Collage and storyboard layout

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 246 | `collage-cell-address` | `board_id, row, column, columns, rows, slot` | Verify one-based row-major slot mapping. Reject out-of-grid inputs. |
| 247 | `collage-span-collision` | `board_id, row_a, row_b, start_a, end_a, start_b, end_b` | Check same-row column intersection. Touching spans are adjacent. |
| 248 | `panel-weight-split` | `board_id, left_weight, right_weight, width, left_pixels` | Check floor allocation to left panel with remainder assigned right. |
| 249 | `storyboard-beat-duration` | `board_id, beat_frames, hold_in, hold_out, action_frames` | Reconcile beat duration with action plus both holds. Flag empty action. |
| 250 | `storyboard-branch-rejoin` | `board_id, choice_scene, path_end, return_scene` | Detect a loop into the alternate path versus a forward continuation. |

## 251–255 · Recording continuity

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 251 | `slate-take-progression` | `take_id, scene_a, scene_b, take_a, take_b` | Distinguish consecutive take, retake number reuse, gap and new scene reset. |
| 252 | `continuity-prop-hand` | `take_id, before_hand, after_hand, switch_shown` | Compare left, right or absent state. Separate explained switch from unexplained appearance. |
| 253 | `eyeline-reverse-pair` | `take_id, gaze_a, gaze_b, camera_side_changed` | Check opposing left/right gazes. Classify axis change separately. |
| 254 | `shot-scale-jump` | `take_id, from_rank, to_rank, cutaway` | Compare absolute rank step on a supplied 1–6 scale. Flag unbridged jumps above two. |
| 255 | `take-sync-offset` | `take_id, slate_frame, clap_frame, offset_frames` | Verify signed correction needed to move clap onto slate. Include displaced sign. |

## 256–260 · Spoken captions

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 256 | `caption-reading-speed` | `cue_id, characters, duration_ms, max_cps` | Compare characters per second without truncating subsecond cues. |
| 257 | `caption-speaker-tag` | `cue_id, speaker_changed, label_present, first_cue` | Require a label on first cue or speaker change. Identify redundant label. |
| 258 | `caption-line-break` | `cue_id, word_start, word_end, break_at` | Distinguish a break inside a word from either word edge or outside. |
| 259 | `caption-minimum-gap` | `cue_id, previous_out, next_in, min_gap_ms` | Separate overlap, insufficient breathing room and adequate gap in milliseconds. |
| 260 | `caption-shot-straddle` | `cue_id, in_frame, out_frame, cut_frame, grace_frames` | Classify crossing by the shorter side of a cut. Exclude endpoint cuts. |

## 261–265 · Narration and music

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 261 | `voice-ducking-depth` | `mix_id, normal_db10, under_voice_db10, min_drop_db10` | Identify amplification, weak reduction and adequate attenuation using signed readings. |
| 262 | `music-loop-seam` | `mix_id, start_sample, end_sample, loop_length` | Test seam phase alignment by sample span modulo loop length. |
| 263 | `dialogue-coverage` | `mix_id, spoken_ms, muted_spoken_ms, total_ms` | Compute audible speech duration and distinguish partial silence from total loss. |
| 264 | `narration-slot-fit` | `mix_id, words, wpm, slot_ms` | Compare nominal speaking time to slot without rounding. Handle zero words. |
| 265 | `music-license-runtime` | `mix_id, used_seconds, licensed_seconds, loop_count` | Compare aggregate use including repeated plays. Define loop count as extra plays. |

## 266–270 · Vertical video editing

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 266 | `punch-in-resolution` | `edit_id, source_width, crop_percent, output_width` | Compare retained width after integer percentage crop with delivery width. |
| 267 | `overlay-face-intersection` | `edit_id, face_top, face_bottom, bar_top, bar_bottom` | Classify vertical overlap as none, partial or full face coverage. |
| 268 | `speed-ramp-span` | `edit_id, source_frames, rate_num, rate_den, output_frames` | Check ceiling output duration at a constant rational playback rate. |
| 269 | `freeze-frame-extension` | `edit_id, still_frames, original_frames, final_frames` | Verify extra hold frames exclude the original frame. |
| 270 | `endcard-visible-hold` | `edit_id, endcard_frames, fade_frames, required_clear_frames` | Compare fully visible hold after fade. Flag entirely faded cards. |

## 271–275 · Review notes and approvals

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 271 | `review-mark-retime` | `review_id, original_frame, removed_before, inserted_before, reported_frame` | Validate mapped annotation offset after edits before the mark. |
| 272 | `review-note-supersession` | `review_id, note_revision, closed_revision, current_revision` | Flag a closure on an earlier revision or a note from the future. |
| 273 | `review-region-selection` | `review_id, mark_x, mark_y, canvas_width, canvas_height, quadrant` | Derive quadrant using midpoint ties right and down. Reject outside marks. |
| 274 | `revision-change-scope` | `review_id, approved_section, edited_section, global_edit` | Identify scoped edits, unrelated changes and global changes requiring broader review. |
| 275 | `review-vote-quorum` | `review_id, eligible, approve, reject, required` | Distinguish quorum met, still possible and impossible. Count outstanding votes. |

## 276–280 · Scheduling — calendar behavior

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 276 | `local-day-rollover` | `send_id, utc_minute, offset_min, declared_day_shift` | Verify previous, same or next local day from minute of day and signed offset. |
| 277 | `recurring-weekday-slot` | `send_id, first_weekday, interval_days, occurrence, planned_weekday` | Compute weekday modulo seven for one-based occurrence. |
| 278 | `quiet-hours-wrap` | `send_id, start_min, end_min, local_min` | Test same-day and overnight quiet intervals. Equal endpoints are ambiguous. |
| 279 | `duplicate-dispatch-key` | `send_id, first_key, retry_key, first_body, retry_body` | Separate safe retry, key reuse with changed content and independent dispatch. |
| 280 | `schedule-replacement-order` | `send_id, booked_revision, cancelled_revision, live_revision` | Distinguish cancelled booking, superseding booking and stale live revision. |

## 281–285 · Distribution readback

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 281 | `post-publication-state` | `post_id, accepted, published, removed` | Classify unaccepted, queued, live and removed. Reject impossible state sequences. |
| 282 | `pinned-reply-ownership` | `post_id, post_author, reply_author, pinned_author` | Verify a pinned reply belongs to the post author or attributed guest. |
| 283 | `share-link-target` | `post_id, requested_post, resolved_post, original_post` | Distinguish direct target, source fallback and unrelated destination. |
| 284 | `distribution-partial-success` | `post_id, targets, sent, failed, pending` | Reconcile mutually exclusive target counts. Distinguish all sent, mixed and still pending. |
| 285 | `post-edit-propagation` | `post_id, source_revision, mirror_revision, mirror_locked` | Separate current mirror, frozen stale copy, lag and unexpected future copy. |

## 286–290 · Audience reporting

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 286 | `viewer-repeat-share` | `audience_id, unique_viewers, repeat_viewers, threshold_bp` | Compare repeat viewers to unique audience. Empty audience yields no rate. |
| 287 | `watch-completion-funnel` | `audience_id, starts, halfway, finishes` | Identify larger absolute loss before or after midpoint. Enforce nested counts. |
| 288 | `engagement-save-share` | `audience_id, saves, likes, replies, floor_bp` | Test save fraction of recorded interactions. Separate no interactions. |
| 289 | `impression-frequency-band` | `audience_id, impressions, reach, min_times, max_times` | Compare average exposures using whole-number limits. Reject reach above impressions. |
| 290 | `follower-net-bridge` | `audience_id, opening, gained, lost, closing` | Reconcile closing followers and classify net direction. Reject losses beyond available total. |

## 291–295 · Creative experiments

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 291 | `holdout-contamination` | `experiment_id, control_size, exposed_controls, excluded_controls` | Count remaining clean controls for disjoint exclusions. Flag any exposure. |
| 292 | `creative-pair-isolation` | `experiment_id, hook_changed, visual_changed, caption_changed` | Identify unchanged, single-variable and confounded pairs. |
| 293 | `variant-winner-by-rate` | `experiment_id, views_a, actions_a, views_b, actions_b` | Compare unique action rates by cross products. Require nonempty arms and no excess actions. |
| 294 | `sample-stop-rule` | `experiment_id, observed, planned, stopped` | Flag early stop, target reached and collection beyond plan. |
| 295 | `attribution-window-edge` | `experiment_id, click_second, action_second, window_seconds` | Classify prior, attributed or late event. Include exact deadline. |

## 296–300 · Media reuse and archiving

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 296 | `asset-export-overwrite` | `asset_id, original_asset, remix_asset, export_asset` | Report overwrite of original, reuse of intermediate or fresh export. Require distinct original and remix IDs. |
| 297 | `stock-seat-allocation` | `asset_id, licensed_seats, assigned_seats, new_editors, departures` | Compare post-transfer use with license count after departures. Bound departures by previously assigned seats. |
| 298 | `thumbnail-selection-score` | `asset_id, clarity, contrast, clarity_weight_bp, reported_score` | Check floor weighted average of 0–100 scores using complementary basis-point weights. |
| 299 | `media-proxy-orphan` | `asset_id, proxy_present, source_present, source_offline` | Separate orphan, offline source, paired media and source-only inventory. |
| 300 | `archive-retrieval-tier` | `asset_id, requested_minutes, standard_minutes, expedited_minutes` | Pick standard if timely, then expedited or neither. Require expedited time no longer than standard. |
