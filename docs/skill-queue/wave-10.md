# Grokbot work order for items 901–1000

Build original ExecLayer worksheets for these 100 jobs. This wave covers research, learning and knowledge collections. Each worksheet interprets a supplied observation offline. Keep real tokens, accounts and customer data out of examples. Use the [authoring guide](../../README.md#add-a-skill-from-your-agent) for the package, SQLite policy and test command.

## Assign and review

Give each of four agents 25 consecutive IDs. Within a lane, open one PR per five-item topic, for 20 PRs in total. Use a smaller PR when a skill needs a different permission, release contract or unresolved product decision. Set that item aside with its ID and reason and move on. Each PR owns only `skills/<slug>/SKILL.md` and `tests/cases/<slug>.json` for its assigned items. The [source catalog](../../skills/) lists these directories automatically on merge. For items 901–1000, leave the shared README table and this queue untouched. Before claiming an item, compare its decision and slug with current main, open PRs, the other [work orders](../../README.md#numbered-skill-queue) and the live [Atestiv catalog](https://atestiv.com/skills). If an equivalent check exists, report the conflicting link and skip the item.

For each row implement the named inputs and decision. Validate record identity, field types, units and ranges first. Use explicit states for meaningful absence and document them. Include at least one fixture per stated outcome plus a malformed case and a plausible counterexample. Test at, immediately below and immediately above numeric boundaries where meaningful. Test whitespace and embedded NUL for identifiers and enumerations. If a field is compound, corrupt one component while leaving the rest valid. Keep checks offline and narrowly describe what the observation proves. Document any bounded input or accepted format. Use fictitious examples and the smallest input that actually tests the finding.

Run `python3 -m unittest discover -s tests -v` and `git diff --check` locally before the finished push. In the PR list each queue ID, slug, fixture path, observed results and one case that would incorrectly pass a weaker implementation. Keep reviewer-controlled fixtures and signing credentials with Clawbrary. A source merge completes the author's work. The release operator records receipt, active export SHA and connector discovery/readback separately.

Use 0–10000 for shares in basis points (10000 = 100%) and 0–1439 for local minutes of day. Document rounding, sign conventions and allowed enum values. When a flag records an event, distinguish an explicit false value from a missing field. Each row starts with the record identifier. All other fields describe that same observation. Use bounded integers for counts, minor currency units, elapsed times and offsets. Use exact arithmetic and guard products against overflow. Use one clock and common units within a record. Treat ranges as inclusive unless specified, spans as start-inclusive and end-exclusive, and flags as booleans. Reject reversed spans and invalid denominators. Missing, inconsistent or malformed inputs return `Unverified` unless a row explicitly classifies the inconsistency. Keep each result a single deterministic text finding. Use the caller’s stated limits and labels. Never infer facts beyond the supplied record.

## 901–905 · Literature discovery

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 901 | `search-query-incremental-precision` | `study_id, first_hits, second_hits, overlap, new_relevant, minimum_bp` | Check relevance share among hits unique to the second query. Distinguish zero incremental hits. |
| 902 | `search-database-yield` | `study_id, retrieved, already_seen, eligible_new` | Distinguish no new hits, new ineligible hits and eligible additions. |
| 903 | `search-year-filter` | `study_id, start_year, end_year, online_year, print_year` | Check online and print eligibility independently. Explicit null permits online-only source. |
| 904 | `search-language-inclusion` | `study_id, abstract_language, text_language, required_language` | Separate abstract-only language match from full-text match. |
| 905 | `search-update-gap` | `study_id, prior_through, new_from, new_through` | Identify calendar days missed or rescanned between inclusive search periods. |

## 906–910 · Screening workflow

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 906 | `screening-reviewer-pair` | `paper_id, first_vote, second_vote, override_vote` | Resolve include or exclude consensus, tie needing adjudication and documented override. |
| 907 | `screening-exclusion-hierarchy` | `paper_id, population_ok, method_ok, outcome_ok, reason` | Verify first failed criterion in population, method, outcome order. |
| 908 | `screening-fulltext-access` | `paper_id, requested, obtained, assessed, unavailable` | Balance obtained and unavailable papers and flag pending assessment. |
| 909 | `screening-duplicate-editions` | `paper_id, preprint_ref, journal_ref, study_ref_a, study_ref_b` | Detect distinct editions of same study versus repeated record. |
| 910 | `screening-flow-accounting` | `paper_id, identified, deduplicated_out, screened_out, fulltext_out, included` | Check disjoint exclusions against final included count. |

## 911–915 · Bibliographic metadata

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 911 | `bibliography-author-order` | `source_id, submitted_first, indexed_first, group_author` | Distinguish first-author mismatch from declared group authorship. |
| 912 | `bibliography-volume-issue` | `source_id, journal, volume, issue, continuous` | Validate issue presence under issue-based numbering and explicit absence under continuous publication. |
| 913 | `bibliography-page-span` | `source_id, first_page, last_page, reported_pages` | Verify inclusive page count including one-page entry. |
| 914 | `bibliography-edition-link` | `source_id, cited_edition, consulted_edition, translation_of` | Identify direct edition, translation lineage or unrelated edition. |
| 915 | `bibliography-correction-status` | `source_id, original_rev, corrected_rev, cited_rev, retracted` | Retraction takes precedence over correction currency. |

## 916–920 · Reference management

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 916 | `reference-label-collision` | `reference_id, label_a, label_b, source_a, source_b` | Identify ambiguous label reuse or duplicate source under different labels. |
| 917 | `reference-number-order` | `reference_id, previous_highest, current_number, first_appearance` | Require previous highest plus one on first appearance and prior positive number otherwise. |
| 918 | `reference-crosswalk` | `reference_id, local_key, export_key, reimported_key` | Classify preserved key, reversible remap and lost identity. |
| 919 | `reference-orphan-count` | `reference_id, bibliography_entries, cited_entries, unresolved_mentions` | Identify uncited bibliography entries independently of unresolved citations. |
| 920 | `reference-access-date` | `reference_id, published_day, accessed_day, submitted_day` | Test chronological order of publication, access and submission. Permit same day. |

## 921–925 · Research notes

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 921 | `note-excerpt-boundary` | `note_id, source_words, excerpt_first, excerpt_last, transcribed_words, editor_insertions` | Check transcription count after excluding explicitly inserted editorial words. Bound one-based source span. |
| 922 | `note-translation-credit` | `note_id, source_language, note_language, translator_present` | Identify cross-language note lacking translator attribution. |
| 923 | `note-observation-vs-inference` | `note_id, direct_observation, inference_marked, claim_kind` | Distinguish recorded observation, labeled interpretation or unsupported direct claim. |
| 924 | `note-page-version` | `note_id, initial_page, revised_page, anchor_preserved` | Identify page drift with stable anchor versus lost locator. |
| 925 | `note-source-diversity` | `note_id, primary_sources, secondary_sources, unclassified` | Separate mixed evidence from one source class and unresolved classification. |

## 926–930 · Questionnaire design

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 926 | `questionnaire-skip-path` | `survey_id, answer, skip_on, followup_shown` | Validate conditional visibility including answer matching skip value. |
| 927 | `questionnaire-checkbox-limit` | `survey_id, available, selected, minimum, maximum` | Check minimum and maximum choices with bounds on available options. |
| 928 | `questionnaire-exclusive-none` | `survey_id, none_selected, other_choices, required` | Flag mutually exclusive none plus another choice, or missing required response. |
| 929 | `questionnaire-ranking-ties` | `survey_id, choices, distinct_ranks, ranked, allow_ties` | Identify incomplete ranking and forbidden ties independently. Bound ranks by answered choices. |
| 930 | `questionnaire-randomization-balance` | `survey_id, first_count, second_count, max_difference` | Compare order assignment imbalance. Separate no assignments. |

## 931–935 · Interview records

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 931 | `interview-recording-consent` | `session_id, consent_at, start_at, withdrawn_at, end_at` | Identify capture before grant or beyond withdrawal. Treat null withdrawal as ongoing grant. |
| 932 | `interview-turn-balance` | `session_id, interviewer_s, participant_s, overlap_s, elapsed_s` | Reconcile speaking union and silent time. Bound overlap by both speakers. |
| 933 | `interview-question-coverage` | `session_id, planned, asked_planned, followups, skipped` | Ensure extra questions never satisfy omitted planned questions. |
| 934 | `interview-transcript-review` | `session_id, transcribed_segments, reviewed, disputed, resolved` | Check nested counts and separate unreviewed from unresolved disputes. |
| 935 | `interview-anonymization-map` | `session_id, participants, aliases, collisions, unmapped` | Test declared one-alias-per-mapped-person relation accounting for shared aliases. |

## 936–940 · Qualitative coding

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 936 | `codebook-category-split` | `code_id, original_count, child_a, child_b, both` | Verify two child categories cover original after intersection adjustment. |
| 937 | `codebook-retired-label` | `code_id, assigned_code, retired_code, replacement_code` | Detect retired assignment, recorded replacement or unrelated label. |
| 938 | `coding-double-review` | `code_id, total_units, single_coded, double_coded, uncoded` | Verify disjoint coding coverage and identify remaining single reviews. |
| 939 | `coding-saturation-run` | `code_id, last_new_code_session, current_session, required_quiet_sessions` | Check completed sessions since last new code against stopping rule. |
| 940 | `coding-dispute-resolution` | `code_id, disputed, consensus, adjudicated, open` | Reconcile separate resolution routes and open cases. |

## 941–945 · Collection curation

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 941 | `collection-accession-range` | `collection_id, first_number, last_number, reserved, assigned` | Reconcile reserved and occupied positions inside accession interval. |
| 942 | `collection-edition-holdings` | `collection_id, editions, physical_copies, digital_only_editions` | Check minimum physical holdings after excluding digital-only editions. |
| 943 | `collection-loan-renewal` | `collection_id, prior_renewals, maximum, hold_pending, overdue` | Check renewal eligibility with pending holds and overdue status overriding quota. |
| 944 | `collection-copy-location` | `collection_id, shelf_expected, shelf_seen, on_loan, in_transit` | Separate loan or transit from shelving discrepancy. Reject simultaneous states. |
| 945 | `collection-recall-deadline` | `collection_id, due_day, recall_day, grace_days, new_due` | Verify earlier of original deadline and recall plus grace. |

## 946–950 · Digital preservation

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 946 | `preservation-replica-spread` | `item_id, copies, sites, independent_regions, minimum_regions` | Check distinct region requirement while bounding sites and copies. |
| 947 | `preservation-fixity-history` | `item_id, checks, mismatches, repaired, rechecked` | Identify unresolved mismatch or repair awaiting confirmation. |
| 948 | `preservation-format-migration` | `item_id, originals, converted, validated, failed` | Account for attempts and highlight unvalidated conversions. |
| 949 | `preservation-access-copy` | `item_id, master_ref, access_ref, served_ref` | Detect served master versus intended distinct derivative. |
| 950 | `preservation-page-sequence` | `item_id, physical_pages, foldouts, extra_scans, digital_images` | Verify one extra scan per foldout plus declared additional images. |

## 951–955 · Curriculum mapping

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 951 | `curriculum-prerequisite-term` | `course_id, required_term, course_term, concurrent_allowed` | Check earlier or permitted same-term prerequisite enrollment. |
| 952 | `curriculum-credit-load` | `course_id, core_credits, elective_credits, overlap, required_total` | Test distinct credit total after dual-counted units. |
| 953 | `curriculum-outcome-map` | `course_id, required_outcomes, introduced, practiced, assessed` | Check nested outcome coverage and first unfinished stage. |
| 954 | `curriculum-level-progression` | `course_id, entry_level, exit_level, next_entry` | Identify readiness gap or repeated content between consecutive courses. |
| 955 | `curriculum-elective-basket` | `course_id, choices_needed, eligible, selected, ineligible_selected` | Assess valid selections after excluding ineligible ones. Flag impossible offering. |

## 956–960 · Lesson sequencing

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 956 | `lesson-objective-coverage` | `lesson_id, objectives, worked_examples, distinct_covered` | Detect objectives without examples despite repeated coverage. Assume one objective per example. |
| 957 | `lesson-practice-ratio` | `lesson_id, guided_min, independent_min, lecture_min, min_practice_bp` | Compare combined practice time with total instructional time. |
| 958 | `lesson-spaced-review` | `lesson_id, taught_day, last_review_day, next_review_day, factor` | Check next interval against multiple of first interval. Require positive intervals. |
| 959 | `lesson-hint-progression` | `lesson_id, attempt, hints_shown, hint_every, max_hints` | Verify one hint per completed attempt interval capped at available hints. |
| 960 | `lesson-branch-mastery` | `lesson_id, score, possible, threshold_bp, chosen_branch` | Check remediation versus advance on exact score ratio. |

## 961–965 · Learner progress

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 961 | `learner-module-unlock` | `learner_id, prerequisites, completed, waivers, unlocked` | Verify completed and separately waived requirements cover prerequisite set. |
| 962 | `learner-streak-grace` | `learner_id, last_day, current_day, available_freezes, claimed_continuation` | Check whether missed intervening days can be covered by freezes. |
| 963 | `learner-completion-credit` | `learner_id, required_items, optional_done, required_done, claimed_complete` | Ignore optional work when testing completion. |
| 964 | `learner-retry-improvement` | `learner_id, first_score, best_score, latest_score` | Identify improvement retained or lost from personal best. Reject impossible best. |
| 965 | `learner-pace-projection` | `learner_id, completed_units, elapsed_days, remaining_units, days_left` | Compare required future pace with observed pace using products. |

## 966–970 · Assessment design

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 966 | `assessment-point-total` | `assessment_id, fixed_points, choice_points, choices_required, advertised` | Verify total when exactly the required number of equal-value options count. |
| 967 | `assessment-time-allocation` | `assessment_id, duration_min, reading_min, items, min_per_item` | Test available working time after reading allowance. |
| 968 | `assessment-answer-key` | `assessment_id, option_count, correct_index, shuffled_index, selected_index` | Check one-based response against shuffled key and identify stale-key match. |
| 969 | `assessment-partial-credit` | `assessment_id, correct, incorrect, reward, penalty, reported` | Verify additive score floored at zero after wrong-answer deductions. |
| 970 | `assessment-section-minimum` | `assessment_id, overall_bp, section_bp, overall_floor, section_floor` | Separate aggregate pass from mandatory section failure. |

## 971–975 · Grading rules

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 971 | `grade-drop-lowest` | `grade_id, score_a, score_b, score_c, retained_total` | Check two highest scores retained including ties. |
| 972 | `grade-extra-credit` | `grade_id, base, bonus, maximum, capped, reported` | Verify optional ceiling after adding bonus. Reject base above maximum. |
| 973 | `grade-late-penalty` | `grade_id, minutes_late, block_minutes, penalty_per_block, maximum, charged` | Check each started late block up to cap. On-time costs zero. |
| 974 | `grade-boundary-rounding` | `grade_id, earned, possible, cutoff_bp` | Compare exact threshold result to nearest-basis-point rounding with ties up. |
| 975 | `grade-incomplete-weight` | `grade_id, completed_weight_bp, earned_weighted_bp, pass_bp` | Determine guaranteed pass, still reachable or impossible with remaining weight. |

## 976–980 · Item analysis

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 976 | `item-difficulty-band` | `item_id, correct, responses, easy_bp, hard_bp` | Classify by correct fraction using strict outer boundaries. Require ordered thresholds. |
| 977 | `item-discrimination-pair` | `item_id, high_correct, high_total, low_correct, low_total` | Compare high and low group success fractions. Flag reversal or tie. |
| 978 | `item-distractor-attraction` | `item_id, wrong_answers, distractor_hits, minimum_bp` | Compare chosen distractor share among errors. Separate no errors. |
| 979 | `item-omission-profile` | `item_id, presented, answered, not_reached` | Distinguish skipped after reaching item from never reached. |
| 980 | `item-key-change-impact` | `item_id, old_correct, new_correct, both_correct, attempts` | Derive gains and losses after regrading the same attempts. |

## 981–985 · Class participation

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 981 | `attendance-excused-share` | `class_id, scheduled, attended, excused, minimum_bp` | Compare attendance after removing excused absences. Handle fully excused schedule. |
| 982 | `attendance-session-overlap` | `class_id, join_min, leave_min, class_start, class_end, credited` | Verify credited minutes equal intersection with scheduled lesson. |
| 983 | `attendance-late-tally` | `class_id, late_count, late_per_absence, full_absences, charged_absences` | Verify complete late groups convert to additional absences. |
| 984 | `attendance-rotation-groups` | `class_id, students, group_limit, group_count, largest_group` | Check minimum number of balanced groups and expected largest size. |
| 985 | `attendance-participation-spread` | `class_id, participants, contributions, top_contributor` | Verify feasible largest contribution count given every participant contributes at least once. |

## 986–990 · Learning events

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 986 | `workshop-station-rotation` | `event_id, stations, rounds, start_station, observed_station` | Check next clockwise station after completed rotations with one-based numbering. |
| 987 | `workshop-kit-sharing` | `event_id, learners, kits, learners_per_kit, solo_required` | Check kit coverage under shared or individual use. |
| 988 | `workshop-facilitator-ratio` | `event_id, learners, facilitators, max_per_facilitator, assistants` | Test staffing under stated facilitator-only rule. Exclude assistants. |
| 989 | `workshop-breakout-return` | `event_id, assigned, joined, returned, excused` | Check nested counts and identify unaccounted attendees after breakout. |
| 990 | `workshop-preread-completion` | `event_id, invited, opened, finished, attending_finishers, attendees` | Bound reader overlap with attendance among invitees and identify missing prereads. |

## 991–995 · Peer learning

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 991 | `peer-review-self-assignment` | `submission_id, author, reviewer, anonymous` | Detect same-person pairing even with anonymous display. |
| 992 | `peer-review-load-balance` | `submission_id, submissions, reviews_each, reviewers, minimum_load, maximum_load` | Verify reported extrema for evenly distributed integer reviews. |
| 993 | `peer-review-reciprocity` | `submission_id, author_a, reviewer_a, author_b, reviewer_b` | Detect two distinct authors reviewing one another. |
| 994 | `peer-feedback-adoption` | `submission_id, suggestions, accepted, declined, pending, implemented` | Verify disjoint decisions and count accepted changes awaiting implementation. |
| 995 | `peer-revision-attribution` | `submission_id, feedback_round, applied_round, submitted_round` | Check feedback precedes revision and revision appears by submission. |

## 996–1000 · Completion records

| ID | Slug | Input fields | Decision and edge cases |
| --- | --- | --- | --- |
| 996 | `credential-hours-conversion` | `credential_id, contact_minutes, minutes_per_credit, credits, remainder` | Verify whole credits plus unused minutes from teaching time. |
| 997 | `credential-requirement-pair` | `credential_id, theory_passed, practical_passed, issued` | Check recorded issuance requires both independently recorded outcomes. |
| 998 | `credential-renewal-window` | `credential_id, expiry_day, lead_days, submission_day, extension_days` | Separate premature, normal window, grace extension and late. Include expiry and final grace days. |
| 999 | `credential-name-change` | `credential_id, enrollment_name, approved_name, printed_name` | Distinguish approved update, obsolete enrollment name and unexpected printed name. |
| 1000 | `credential-stack-completion` | `credential_id, core_badges, elective_badges, core_required, elective_required, awarded` | Verify separate badge minima with no substitution across categories. |
