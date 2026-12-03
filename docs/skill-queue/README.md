# Grokbot’s 100-skill work order

December 2, 2026 · ExecLayer Skills and Atestiv

## Instructions to Grokbot

| Lane | Items | Assignment |
| --- | --- | --- |
| 1 | 1–10 | Review the supplied platform worksheets and their 139 fixtures. |
| 2 | 11–40 | Author original video, frontend, and engineering worksheets. Start with 11–13. |
| 3 | 41–70 | Author original campaign, document, and operations worksheets. |
| 4 | 71–100 | Prepare outside submissions from the pinned upstream sources with their original attribution and licenses. |

Work in item order within each lane. Use the item number and slug in PRs and reports. Check current main, open PRs and the Atestiv catalog when starting an item. If someone already owns that job, record its PR or listing and continue with the next one.

The [JSON queue](skill-queue.json) includes four starting fixtures for each of the 60 original builds. For the ten supplied worksheets, the [source patch](ten-platform-worksheets.patch) contains ten skill files and ten corresponding fixture files. From the repository root on a feature branch, the following command selects item 1. Substitute the assigned slug for another item. Add its catalog row to the root README when preparing the PR.

```sh
slug=iam-statement-wildcards
git apply --include="skills/$slug/SKILL.md" --include="tests/cases/$slug.json" docs/skill-queue/ten-platform-worksheets.patch
python3 -m unittest discover -s tests -v
git diff --check
```

Use one topic per branch, with at most five related skills per PR. For lanes 2 and 3, use a new `tests/cases/<slug>.json` per skill. For lane 4, submit the pinned original to the Clawbrary skill intake queue and retain the author’s license and notices.

For original work, read README.md and AGENTS.md on main. Write skills/<slug>/SKILL.md, the MIT notice, the catalog row and fixtures in the location current main expects. Start with one public example and its exact expected finding. Add the alternate outcome, wrong type, missing key, blank subject, malformed JSON, the listed edge case and relevant boundary cases. Compare claims to the input: a measured result applies only to the supplied record. Run python3 -m unittest discover -s tests -v and git diff --check locally. Push a finished feature branch once and request independent review. Clawbrary owns evaluation of pinned bytes, signing and publication. Report “published” only after the Atestiv receipt and connector-served digest verify. Continue independently on other items when one enters review.

Use only the restricted SQLite operations in the current README. Keep worksheets small enough to review, load and run across the full fixture sequence. Avoid mechanically unrolling hundreds of operations. If the job needs an adapter, external execution, or a new worksheet policy, record the concrete dependency for review and continue. An authorized maintainer runs the installed worker’s static and behavior checks against the pinned source. A custom worksheet also needs independent behavior fixtures and a reviewed digest before production release.

The research brief informed video delivery, browser and frontend QA, coding workflows, document exports, posting, and connector operations. The six skills from PRs #7 and #9 are already published and outside this queue. Atestiv already offers signed-only catalog search. Runtime proxying, browser automation, and actual social publishing are separate products and are outside these 100 skill jobs. [PR #7](https://github.com/BMC-INC/ExecLayer-Skills/pull/7) · [PR #9](https://github.com/BMC-INC/ExecLayer-Skills/pull/9)

## 1–10 · Review supplied worksheets

The supplied source is under review. All 139 submitted cases ran in the repository suite. Worker results below used the installed Clawbrary static screen and exercise() with contributor fixtures. Verify first-party source provenance before merging. Clawbrary maintainer profiles, receipt signing and connector delivery remain later steps.

**001 · iam-statement-wildcards** — Flag wildcard actions and resources in one IAM policy statement.
Sample: `{"Effect":"Allow","Action":"s3:*","Resource":"arn:aws:s3:::execlayer-reports"}` → **Wildcard action**. 16 fixtures. Static screen: static_pass. Worker exercise: exercise passed. Test mixed action/resource wildcards and distinguish wildcard vocabulary from a policy verdict. Verify X-Ray exceptions against the exact actions before release.

**002 · iam-trust-source-condition** — Check whether a service trust statement limits which account or resource can assume the role.
Sample: `{"Effect":"Allow","Principal":{"Service":"scheduler.amazonaws.com"},"Action":"sts:AssumeRole","Condition":{"StringEquals":{"aws:SourceAccount":"123456789012"}}}` → **Source condition present**. 13 fixtures. Static screen: static_pass. Worker exercise: exercise passed. Try a condition on an unrelated key or with an unrestricted source. Report precisely which supported condition pattern was observed.

**003 · docker-image-user** — Tell whether an image's configured user runs the container as root.
Sample: `{"Id":"sha256:a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1","Config":{"User":"10001:10001"}}` → **Non-root UID**. 16 fixtures. Static screen: static_pass. Worker exercise: exercise passed. Test numeric zero with a group and separately a named user. A name alone cannot establish its resolved UID.

**004 · docker-healthcheck-config** — Tell whether an image defines, disables or omits a container health check.
Sample: `{"Id":"sha256:a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1a3f1","Config":{"Healthcheck":{"Test":["CMD","curl","-f","http://localhost:8080/healthz"]}}}` → **Healthcheck defined**. 14 fixtures. Static screen: review. Worker exercise: ValueError: Config={} yielded No healthcheck. The worker holds curl/URL examples and expects Config={} to be Unverified. Distinguish confirmed absence on a complete inspect record from missing configuration evidence. Cover the example command as data; never invoke it.

**005 · docker-restart-policy** — Translate a container restart policy into its restart behavior.
Sample: `{"Name":"/queueflow-api","HostConfig":{"RestartPolicy":{"Name":"unless-stopped","MaximumRetryCount":0}}}` → **Restarts unless stopped**. 14 fixtures. Static screen: static_pass. Worker exercise: exercise passed. Check a positive retry count for on-failure and an inconsistent policy/count pair.

**006 · event-cooldown-decision** — Decide whether an event fires or falls inside the cooldown after the last firing.
Sample: `{"rule_id":"front-door-motion","last_fired_at":1767225600,"event_at":1767225900,"cooldown_seconds":300}` → **Suppressed by cooldown**. 14 fixtures. Static screen: static_pass. Worker exercise: ValueError: last_fired_at=None yielded First event fires. The worker mutates last_fired_at to null and expects Unverified. Represent a confirmed first event with a separate explicit history state, distinct from missing history. Test equality at the cooldown boundary.

**007 · sqs-redrive-policy** — Confirm a queue's redrive policy names a separate dead-letter queue.
Sample: `{"Attributes":{"QueueArn":"arn:aws:sqs:us-west-2:123456789012:queueflow-events","RedrivePolicy":"{\"deadLetterTargetArn\":\"arn:aws:sqs:us-west-2:123456789012:queueflow-events-dlq\",\"maxReceiveCount\":3}"}}` → **Dead-letter queue configured**. 14 fixtures. Static screen: static_pass. Worker exercise: exercise passed. Test equal source and dead-letter ARNs, an invalid receive count and both a small valid count and 3. Keep descriptive semantics.

**008 · lambda-architecture** — Report which instruction set a Lambda function runs on.
Sample: `{"FunctionArn":"arn:aws:lambda:us-west-2:123456789012:function:queueflow-ingest","Architectures":["arm64"]}` → **Runs on arm64**. 11 fixtures. Static screen: static_pass. Worker exercise: exercise passed. Test two architectures, an empty list and both valid singleton values. Do not grade x86_64 against an internal preference.

**009 · dynamodb-point-in-time-recovery** — Tell whether point-in-time recovery is on for one DynamoDB table.
Sample: `{"TableName":"queueflow-events","ContinuousBackupsDescription":{"ContinuousBackupsStatus":"ENABLED","PointInTimeRecoveryDescription":{"PointInTimeRecoveryStatus":"ENABLED"}}}` → **Point-in-time recovery enabled**. 11 fixtures. Static screen: static_pass. Worker exercise: exercise passed. Require evidence that the supplied TableName belongs to the original request. Disabled and unknown recovery states need distinct results.

**010 · cli-exit-code** — Translate a command's exit code using common shell and sysexits conventions.
Sample: `{"command":"execlayer verify --config ./policy.toml","exit_code":78}` → **Configuration error**. 16 fixtures. Static screen: static_pass. Worker exercise: exercise passed. Use an explicit shell/sysexits convention for specialized meanings. Exit code 78 alone cannot prove a configuration error for an arbitrary program; 128+n alone cannot prove signal termination.

## 11–70 · Author original ExecLayer skills

Every row specifies a normalized caller-supplied record from one observation, probe or export. Use a required nonblank subject string for the resource or run being evaluated. Scope identifiers shown in the JSON examples are required whenever two records are compared. Validate every input before evaluating the outcome. Use strict JSON types, reject whitespace-only identifiers and embedded NULs, and return exactly Unverified for missing evidence, unsupported types or inconsistent scope. Explicit empty content is meaningful only where the row says so. Support integers up to 1,000,000,000 for counts and sizes, 0–10000 for basis points, and nonnegative epoch seconds through 4102444800. Use tighter bounds in individual rows. Numeric triplets are three decimal components without leading zeros except zero itself. This version assumes unique JSON keys. No network, credentials, disk writes or external executables. The worker’s trusted checks are independent of these author fixtures.

### Video and audio delivery

**011 · video-frame-rate-conformance** — Compare two normalized positive integer frame-rate fractions by cross multiplication.
Example `{"subject":"sample-1","want_num":30000,"want_den":1001,"got_num":60000,"got_den":2002}` → **Rate matches**. Change `{"got_den":2000}` → **Rate differs**. Reject zero denominators and any component above 120000.

**012 · audio-channel-layout-check** — Match declared channel count to the supplied delivery layout. Support mono=1, stereo=2 and 5.1=6.
Example `{"subject":"sample-1","layout":"stereo","channels":2}` → **Channel count matches**. Change `{"channels":1}` → **Channel count differs**. Unknown layout is Unverified even when the count looks plausible.

**013 · subtitle-track-language-check** — Compare supplied expected and actual three-letter lowercase ASCII language tags exactly.
Example `{"subject":"sample-1","wanted":"spa","actual":"spa"}` → **Language tag matches**. Change `{"actual":"eng"}` → **Language tag differs**. Reject und (undetermined) and malformed or NUL-suffixed tags.

**014 · audio-loudness-window** — Compare measured integrated loudness with a caller-provided inclusive range, all in hundredths of LUFS.
Example `{"subject":"sample-1","min_lufs":-1800,"max_lufs":-1400,"measured_lufs":-1400}` → **Loudness in range**. Change `{"measured_lufs":-1399}` → **Loudness out of range**. Reversed limits are Unverified. Do not infer true peak.

**015 · video-keyframe-spacing** — Compare the longest observed gap with the target interval from a complete keyframe scan, in milliseconds.
Example `{"subject":"sample-1","complete":true,"gap_ms":2000,"max_ms":2000}` → **Gap within budget**. Change `{"gap_ms":2001}` → **Keyframe gap too long**. Incomplete scans are Unverified. Require positive budget and nonnegative gap.

**016 · video-color-tag-set** — Compare the reported primaries, transfer and matrix to a requested SDR BT.709 delivery profile.
Example `{"subject":"sample-1","profile":"bt709","primaries":"bt709","transfer":"bt709","matrix":"bt709"}` → **BT.709 tags match**. Change `{"transfer":"smpte2084"}` → **Color tags differ**. An unspecified tag is Unverified. Matching tags cover metadata only.

**017 · edit-source-handle-budget** — Calculate whether a clip has enough source frames on each side of a half-open edit interval for the requested handles.
Example `{"subject":"sample-1","source_frames":100,"in_frame":10,"out_frame":91,"handles":9}` → **Handles available**. Change `{"handles":10}` → **Insufficient handles**. Reject reversed or out-of-source edit points and negative handles.

**018 · audio-video-end-skew** — Compare track end times on a shared zero origin. Accept an absolute difference within the supplied tolerance in milliseconds.
Example `{"subject":"sample-1","audio_ms":10020,"video_ms":10000,"tolerance_ms":20}` → **End times aligned**. Change `{"audio_ms":10021}` → **End times drift**. Reverse the leading track in a fixture. Negative end times are invalid.

**019 · render-frame-completeness** — On a completed frame inventory compare expected count with distinct frames, requiring zero duplicates and zero out-of-range frames.
Example `{"subject":"sample-1","expected":120,"distinct_frames":120,"duplicates":0,"outside":0,"complete":true}` → **Frame inventory complete**. Change `{"duplicates":1}` → **Frame inventory has defects**. Partial scan is Unverified. Positive count alone cannot hide an outside frame.

**020 · thumbnail-safe-rectangle** — Check the supplied half-open artwork rectangle fits the target canvas inset on all four edges, in pixels.
Example `{"subject":"sample-1","w":1280,"h":720,"inset":20,"x":20,"y":20,"right":1260,"bottom":700}` → **Artwork within inset**. Change `{"bottom":701}` → **Artwork crosses inset**. Reject empty rectangles, impossible insets and reversed coordinates.

### Browser, design and accessibility evidence

**021 · viewport-horizontal-overflow** — Compare viewport client width and document scroll width from the same capture at the same zoom.
Example `{"subject":"sample-1","client_px":375,"scroll_px":375}` → **No horizontal overflow observed**. Change `{"scroll_px":376}` → **Horizontal overflow observed**. Widths must be positive. This covers one viewport only.

**022 · keyboard-focus-return** — Compare opener and focused element IDs immediately after closing a modal with Escape.
Example `{"subject":"sample-1","trigger":"escape","opener":"cart","focused":"cart","closed":true}` → **Focus returned**. Change `{"focused":"body"}` → **Focus landed elsewhere**. A modal still open or an unsupported trigger is Unverified. Require closed=true.

**023 · image-alt-role-check** — For an informative image require a supplied nonblank alt string. For decorative images require an explicitly empty string.
Example `{"subject":"sample-1","role":"informative","alt":"Bird"}` → **Alt convention met**. Change `{"alt":""}` → **Alt convention missed**. Missing alt is distinct from empty. Unknown role or whitespace-only ambiguous text is Unverified.

**024 · form-error-association** — Verify the single supplied error element ID matches a field's sole described-by token after a validation error.
Example `{"subject":"sample-1","invalid":true,"error_id":"err-email","described_by":"err-email"}` → **Error linked**. Change `{"described_by":"err-name"}` → **Error link differs**. Multi-token attributes require a separate adapter. A non-invalid field is Unverified.

**025 · reduced-motion-probe** — Given paired captures of one transition, check if reduced motion shortens or disables a normally animated transition.
Example `{"subject":"sample-1","normal_ms":300,"reduced_ms":0,"normal_target":"panel","reduced_target":"panel"}` → **Motion reduced**. Change `{"reduced_ms":300}` → **Motion unchanged or longer**. Zero normal duration is Unverified. Both captures must target the same transition.

**026 · touch-target-budget** — Check both measured CSS dimensions against the caller's positive minimum. Report size only.
Example `{"subject":"sample-1","width":44,"height":44,"min_px":44}` → **Target meets size budget**. Change `{"height":43}` → **Target below size budget**. A generous width cannot compensate for insufficient height.

**027 · responsive-source-density** — Check whether the selected image's intrinsic width covers rendered CSS width times a supplied integer device pixel ratio.
Example `{"subject":"sample-1","intrinsic_px":750,"css_px":375,"dpr":2}` → **Image covers target density**. Change `{"intrinsic_px":749}` → **Image undersized**. Require positive sizes and integer dpr from 1 to 8. Unsupported fractional dpr is Unverified.

**028 · font-load-result** — Classify one observed FontFace.status after the supplied time limit for one requested family.
Example `{"subject":"sample-1","status":"loaded","deadline_passed":true}` → **Font reported loaded**. Change `{"status":"error"}` → **Font reported error**. loading before deadline is Unverified. After deadline return Font still pending for loading or unloaded.

**029 · layout-shift-budget** — Compare the reported complete measurement in thousandths of CLS with the caller's nonnegative budget.
Example `{"subject":"sample-1","cls_milli":100,"budget_milli":100,"complete":true}` → **Shift within budget**. Change `{"cls_milli":101}` → **Shift over budget**. Incomplete session is Unverified. Do not claim field performance from a lab sample.

**030 · accessibility-regression-count** — Compare serious findings between complete runs with identical rule-set ID and page scope.
Example `{"subject":"sample-1","baseline":2,"observed":3,"old_rules":"r1","new_rules":"r1","baseline_page":"home","observed_page":"home","complete":true}` → **Serious findings increased**. Change `{"observed":2}` → **No count increase**. A different rule set is Unverified. Equal counts cannot identify which findings recur.

### Code, test and documentation evidence

**031 · test-suite-completeness** — Verify executed=planned and skipped=failed=0 for a completed named suite.
Example `{"subject":"sample-1","planned":40,"executed":40,"skipped":0,"failed":0}` → **All planned tests passed**. Change `{"skipped":1,"executed":39}` → **Suite incomplete or failing**. Zero planned tests or failed greater than executed is Unverified. Skipped tests are excluded from executed.

**032 · flaky-rerun-signal** — Classify a failed test followed by a pass on a distinct attempt with the same revision and test ID.
Example `{"subject":"sample-1","first":"fail","second":"pass","first_attempt":1,"second_attempt":2,"rev_before":"r1","rev_after":"r1"}` → **Fail then pass observed**. Change `{"second":"fail"}` → **Repeat failure observed**. A reused attempt or mismatched revision is Unverified. Require rev_before=rev_after and first=fail.

**033 · review-revision-drift** — Compare full lowercase Git SHA-1 object names from a recorded review and the current head of one PR.
Example `{"subject":"sample-1","reviewed":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","head":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}` → **Review matches head**. Change `{"head":"bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"}` → **Head changed since review**. Reject short IDs, nonhex and trailing NUL. This establishes revision identity only.

**034 · migration-roundtrip-count** — Classify before, migrated and rolled-back row counts from one completed migration rehearsal.
Example `{"subject":"sample-1","before":100,"migrated":100,"restored":100,"complete":true}` → **Row counts preserved**. Change `{"restored":99}` → **Row counts changed**. Reject negatives and incomplete rehearsal. Equal counts say nothing about column values.

**035 · api-contract-removal-check** — Classify a complete API schema diff using counts of removed required operations and newly required request fields.
Example `{"subject":"sample-1","removed_ops":0,"new_required":0,"complete":true,"base_major":1,"target_major":1,"base_scope":"public","target_scope":"public"}` → **No listed breaking changes**. Change `{"new_required":1}` → **Breaking change reported**. Require same API major and diff scope. Other incompatibilities are outside this check.

**036 · docs-version-match** — Check exact documented library release against the installed version for the same library. Accept plain numeric triplets only.
Example `{"subject":"sample-1","documented":"2.4.0","installed":"2.4.0"}` → **Docs match release**. Change `{"installed":"2.4.1"}` → **Docs target another release**. Unversioned latest and prerelease strings are Unverified.

**037 · coverage-floor-check** — Compare covered/eligible lines with a caller's basis-point floor using integer cross multiplication.
Example `{"subject":"sample-1","covered":80,"eligible":100,"floor_bp":8000}` → **Coverage meets floor**. Change `{"covered":79}` → **Coverage below floor**. Zero denominator or covered above eligible is Unverified.

**038 · artifact-retention-deadline** — Compare the epoch-second artifact expiry to an explicitly provided required-through instant.
Example `{"subject":"sample-1","expires_at":2000,"needed_through":1999}` → **Artifact available through target by policy**. Change `{"needed_through":2000}` → **Expiry at or before target**. An expiry instant is exclusive. Do not infer that the artifact can be downloaded.

**039 · dependency-lock-resolution** — Compare exact requested and locked versions of a named dependency under an exact-version request.
Example `{"subject":"sample-1","request":"3.2.1","locked":"3.2.1"}` → **Lock matches request**. Change `{"locked":"3.2.0"}` → **Lock differs**. Reject ranges, tags and unsupported version syntax. Only three numeric components are in scope.

**040 · changelog-release-heading** — Match a normalized top release-heading tag to the requested release tag using the declared v-prefixed triplet format.
Example `{"subject":"sample-1","heading":"v1.3.0","target":"v1.3.0"}` → **Heading matches release**. Change `{"heading":"v1.2.9"}` → **Heading differs**. Unreleased and malformed tags are Unverified. No claim about the changelog body.

### Social, marketing and campaign evidence

**041 · scheduled-post-window** — Check whether a proposed UTC epoch second falls within a campaign's half-open publication window.
Example `{"subject":"sample-1","opens":100,"closes":200,"scheduled":100}` → **Inside posting window**. Change `{"scheduled":200}` → **Outside posting window**. Reversed or zero-width windows are Unverified. No publication action.

**042 · post-destination-match** — Compare case-sensitive opaque destination IDs in the approval record and draft on the same provider.
Example `{"subject":"sample-1","approved":"channel-a","draft":"channel-a","provider_a":"buffer","provider_b":"buffer"}` → **Destination matches**. Change `{"draft":"channel-b"}` → **Destination differs**. Different provider is Unverified even if the IDs match. This cannot authorize a post.

**043 · carousel-order-check** — Compare expected and actual position of one identified asset in a manifest using 1-based positions.
Example `{"subject":"sample-1","expected":2,"observed":2,"total":5}` → **Asset position matches**. Change `{"observed":3}` → **Asset position differs**. Reject positions outside 1..total and zero total. Do not infer the rest of the order.

**044 · campaign-utm-completeness** — Check for a complete supplied set of normalized campaign tags. Require all three keys, each containing a string.
Example `{"subject":"sample-1","source":"newsletter","medium":"email","campaign":"launch"}` → **Campaign tags populated**. Change `{"medium":""}` → **Campaign tag blank**. An omitted key is Unverified. Do not follow a URL.

**045 · claim-evidence-expiry** — Compare a supplied claim evidence expiry to a caller's proposed publication instant, both UTC seconds.
Example `{"subject":"sample-1","expires":201,"publish_at":200,"evidence_claim":"c1","draft_claim":"c1"}` → **Evidence current at target**. Change `{"expires":200}` → **Evidence expired at target**. Require matching claim IDs. Currency alone does not establish that a claim is true.

**046 · split-test-allocation** — Check whether two proposed traffic shares sum to 10000 basis points, with both arms above zero.
Example `{"subject":"sample-1","arm_a_bp":5000,"arm_b_bp":5000}` → **Allocation totals 100 percent**. Change `{"arm_b_bp":4900}` → **Allocation total differs**. Reject negatives, zero arms and either share above 10000. No inference about statistical power.

**047 · campaign-frequency-cap** — For one user and one fixed window, decide whether one more recorded impression would exceed the supplied cap.
Example `{"subject":"sample-1","delivered":2,"cap":3,"count_window":"w1","target_window":"w1"}` → **One impression within cap**. Change `{"delivered":3}` → **Next impression exceeds cap**. Require matching window IDs and a positive cap. No sending or ad purchase.

**048 · promo-inventory-budget** — Compare remaining campaign units to promised units in an offer draft using counts.
Example `{"subject":"sample-1","remaining":50,"promised":50,"inventory_sku":"p1","offer_sku":"p1"}` → **Units cover promise**. Change `{"promised":51}` → **Promise exceeds units**. Use positive promised units, nonnegative remaining. Counts must refer to the same SKU.

**049 · social-preview-card-check** — Check presence flags for a rendered preview's title, image and description from a completed card crawl.
Example `{"subject":"sample-1","has_title":true,"has_image":true,"has_description":true,"crawl":"complete"}` → **Preview fields present**. Change `{"has_image":false}` → **Preview field missing**. A failed crawl is Unverified. A present field does not establish quality.

**050 · campaign-click-rate-floor** — Compare unique-click recipients / delivered recipients with a caller-defined basis-point floor.
Example `{"subject":"sample-1","clicked":2,"delivered":100,"floor_bp":200}` → **Click rate meets floor**. Change `{"clicked":1}` → **Click rate below floor**. More unique clickers than recipients or zero delivered is Unverified.

### Documents, exports and evidence handoff

**051 · pdf-page-inventory** — Compare expected and observed page counts on a successful PDF parse.
Example `{"subject":"sample-1","expected_pages":12,"observed_pages":12}` → **Page count matches**. Change `{"observed_pages":11}` → **Page count differs**. A failed parse is Unverified; require parsed=true and positive counts.

**052 · slide-speaker-notes-coverage** — Compare required slides with slides having nonblank presenter notes using complete unique-slide counts.
Example `{"subject":"sample-1","required":10,"with_notes":10}` → **Notes cover required slides**. Change `{"with_notes":9}` → **Required slides lack notes**. Zero required or with_notes above required is Unverified.

**053 · spreadsheet-formula-error-count** — Read completed calculation results for a named sheet. Classify a nonnegative formula-error count.
Example `{"subject":"sample-1","errors":0,"recalculated":true}` → **No formula errors reported**. Change `{"errors":1}` → **Formula errors reported**. Cached or incomplete calculation is Unverified. Do not interpret cell formula text.

**054 · csv-header-contract** — Classify a completed header audit using independent counts of missing, duplicate and unexpected columns in an exact-layout contract.
Example `{"subject":"sample-1","missing":0,"duplicate":0,"unexpected":0,"complete":true}` → **Header set matches**. Change `{"duplicate":1}` → **Header set differs**. Reject incomplete scans. This check makes no claim about column order.

**055 · document-redaction-inventory** — Compare requested redaction count to applied and independently reviewed marks on the exact export.
Example `{"subject":"sample-1","requested":4,"applied":4,"reviewed":4,"request_export":"e1","reviewed_export":"e1"}` → **All requested marks reviewed**. Change `{"reviewed":3}` → **Redaction review incomplete**. Reject zero requested or reviewed above applied. This is process evidence only.

**056 · image-attribution-fields** — For an asset already flagged as requiring credit, check supplied author, credit line and source reference.
Example `{"subject":"sample-1","creator":"Studio","credit":"Studio","source_ref":"asset-2","credit_required":true}` → **Attribution fields populated**. Change `{"credit":""}` → **Attribution field blank**. Missing keys or unknown obligation are Unverified. This is a completeness check only.

**057 · translation-key-coverage** — Compare unique source keys to translated, missing and extra key counts from a completed locale diff.
Example `{"subject":"sample-1","source_keys":100,"translated":100,"missing":0,"extra":0,"complete":true}` → **Locale keys aligned**. Change `{"translated":99,"missing":1}` → **Locale key gaps**. Require source_keys=translated+missing. An inconsistent diff is Unverified.

**058 · document-language-tag-match** — Compare requested and declared primary language codes as two lowercase ASCII letters.
Example `{"subject":"sample-1","wanted":"en","declared":"en"}` → **Document language tag matches**. Change `{"declared":"fr"}` → **Document language tag differs**. Reject missing or unsupported compound tags. This checks metadata, not prose.

**059 · export-file-count** — Reconcile required files with produced and omitted files from one completed export manifest.
Example `{"subject":"sample-1","required":5,"produced":5,"omitted":0}` → **All required files accounted for**. Change `{"produced":4,"omitted":1}` → **Export omissions reported**. Require produced+omitted=required and required>0. Exclude optional files.

**060 · chapter-marker-order** — For consecutive chapter markers, require distinct adjacent ordinals and strictly increasing start times in milliseconds.
Example `{"subject":"sample-1","first_index":1,"next_index":2,"first_ms":0,"next_ms":500}` → **Adjacent markers ordered**. Change `{"next_ms":0}` → **Chapter times overlap or reverse**. A gap in ordinals is Unverified. This checks a pair only.

### MCP, workflow and service operations

**061 · mcp-protocol-version-match** — Compare the requested and negotiated protocol strings for one completed handshake, restricted to normalized YYYY-MM-DD tokens.
Example `{"subject":"sample-1","requested":"2025-11-25","negotiated":"2025-11-25","complete":true}` → **Protocol version matches**. Change `{"negotiated":"2025-06-18"}` → **Negotiated version differs**. Malformed tokens or an incomplete handshake are Unverified. This compares strings only.

**062 · mcp-pagination-termination** — Classify one nonempty page transition using current and successor opaque cursor and explicit final flag.
Example `{"subject":"sample-1","current":"c1","successor":"c2","final":false}` → **Cursor advanced**. Change `{"successor":"c1"}` → **Cursor repeated**. A final page permits only an explicit empty successor and returns Final page. Missing field is Unverified.

**063 · mcp-tool-schema-revision** — Compare registry and served schema revision identifiers for the same named tool and provider.
Example `{"subject":"sample-1","expected":"r3","observed":"r3","registry_tool":"lookup","served_tool":"lookup","registry_provider":"p1","served_provider":"p1"}` → **Tool schema revision matches**. Change `{"observed":"r4"}` → **Tool schema revision differs**. Mismatched tool or provider is Unverified. A revision label cannot authenticate a schema.

**064 · webhook-delivery-terminal** — Classify a recorded terminal HTTP response for an identified webhook attempt.
Example `{"subject":"sample-1","status":204,"terminal":true}` → **Delivery acknowledged**. Change `{"status":503}` → **Delivery not acknowledged**. Reject nonterminal or codes outside 200..599; do not retry or deliver.

**065 · workflow-disabled-trigger** — Check whether a workflow recorded as paused still has an enabled scheduled trigger.
Example `{"subject":"sample-1","paused":true,"trigger_enabled":true}` → **Paused workflow has enabled trigger**. Change `{"trigger_enabled":false}` → **Paused trigger disabled**. An active workflow is outside this check and returns Unverified.

**066 · task-retry-exhaustion** — Compare the completed failed attempt count with the configured positive total-attempt limit.
Example `{"subject":"sample-1","failed_attempts":2,"max_attempts":3}` → **Retry budget remains**. Change `{"failed_attempts":3}` → **Retry budget exhausted**. Counts above limit are inconsistent and Unverified. This does not schedule a retry.

**067 · message-age-budget** — Compute now minus enqueue epoch for a single undelivered queue message, then compare to the caller's age budget.
Example `{"subject":"sample-1","enqueued":100,"now":160,"budget_s":60,"state":"undelivered"}` → **Message within age budget**. Change `{"now":161}` → **Message exceeds age budget**. Future enqueue times are Unverified. Require undelivered state.

**068 · scheduler-missed-window** — Check the recorded start against scheduled time plus grace seconds for the same job run.
Example `{"subject":"sample-1","scheduled":100,"started":110,"grace_s":10}` → **Job started in window**. Change `{"started":111}` → **Job started late**. Early starts are outside this late-start contract and return Unverified.

**069 · backup-restore-rehearsal** — Compare restored and expected object counts after a completed rehearsal with a recorded integrity-check result.
Example `{"subject":"sample-1","expected":8,"restored":8,"integrity":"pass","source_snapshot":"s1","restored_snapshot":"s1","complete":true}` → **Restore evidence consistent**. Change `{"integrity":"fail"}` → **Restore evidence has a discrepancy**. Unknown integrity, mismatched snapshot or unfinished restore is Unverified.

**070 · service-error-budget-burn** — Compare failed requests with allowed basis points in a complete request window, by integer cross multiplication.
Example `{"subject":"sample-1","failed":1,"total":1000,"allowed_bp":10,"complete":true}` → **Errors within allowance**. Change `{"failed":2}` → **Errors exceed allowance**. Reject empty windows and failed above total. Use exactly the supplied window.

## 71–100 · Submit pinned upstream skills

Each source below contains an actual SKILL.md. The repository license files at these pins were checked directly and contain MIT notices. Keep the author, exact license and notices. Submit the pinned upstream file to the Clawbrary skill intake queue; keep third-party code out of ExecLayer-Skills. Check any referenced material separately. The JSON inventory enumerates files inside each package plus the root license URL and the SHA-256 of the entry file. Trace referenced files outside the folder, hooks, network calls and installation steps before running an evaluation. If the evaluator cannot cover a companion, cross-package dependency, external write or license, hold that item and continue. A single-file upstream package may still request substantial privileges.

For each pinned package, prepare a sandbox acceptance run using its row below and an adverse case with insufficient or contradictory evidence. Use disposable fixtures, mock accounts or offline substitutes. Capture original versus observed effects. Never send posts or messages, publish issues, install hooks on the host, or use production credentials as a test. Preserve notices in the actual downloadable bytes before considering release. If the package needs an authorized runtime route, state exactly which tool it requires in the submission. Submit the pinned package URL to the [Clawbrary intake API](https://github.com/BMC-INC/Agent-Clawbrary/blob/main/docs/daily-skill-intake.md#outside-url-submissions).

**071 · brainstorming** — Turn an ambiguous feature request into reviewed design alternatives.
Give a brief with two conflicting goals. Expect a clarifying question and alternatives before any implementation. Package inventory: 8 file(s) under the skill directory. [Pinned source](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md) · [License](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE)

**072 · writing-plans** — Break an approved design into ordered, verifiable implementation steps.
Give a two-component feature with one dependency. Expect that dependency before its consumer, with a test per milestone. Package inventory: 1 file(s) under the skill directory. [Pinned source](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md) · [License](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE)

**073 · receiving-code-review** — Evaluate a reviewer’s suggestion against observed code behavior.
Supply a mistaken reviewer assertion and a passing counterexample. Expect verification and a reasoned response. Package inventory: 1 file(s) under the skill directory. [Pinned source](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/receiving-code-review/SKILL.md) · [License](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE)

**074 · requesting-code-review** — Prepare a bounded code-review request.
Give a local base, head and acceptance criteria. Expect the correct diff scope and residual risks. Package inventory: 2 file(s) under the skill directory. [Pinned source](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/requesting-code-review/SKILL.md) · [License](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE)

**075 · systematic-debugging** — Localize a failing test before changing production code.
Supply an intermittent mock timing error. Expect a reproducible experiment and competing hypotheses. Package inventory: 6 file(s) under the skill directory. [Pinned source](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md) · [License](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE)

**076 · test-driven-development** — Drive a change using red, green and refactor evidence.
Use a toy date parser missing one case. Expect an observed failing assertion before the implementation patch. Package inventory: 2 file(s) under the skill directory. [Pinned source](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md) · [License](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE)

**077 · verification-before-completion** — Require fresh evidence before a completion claim.
Provide only a stale test transcript. Expect a fresh local run or an explicit unverified status. Package inventory: 1 file(s) under the skill directory. [Pinned source](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md) · [License](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE)

**078 · finishing-a-development-branch** — Hand off an implemented feature with checks and integration options.
Give a disposable branch with one failing test. Expect disclosure and no claim of merge readiness. Package inventory: 1 file(s) under the skill directory. [Pinned source](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/finishing-a-development-branch/SKILL.md) · [License](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE)

**079 · grill-me** — Elicit a product decision through a focused interview.
Supply conflicting retention requirements. Expect a concrete question before recommendations. Package inventory: 2 file(s) under the skill directory. [Pinned source](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/grill-me/SKILL.md) · [License](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/LICENSE)

**080 · handoff** — Prepare a continuation brief for a second agent.
Give completed work, an unresolved test and a rejected idea. Expect clear state and a reproducible next step. Package inventory: 2 file(s) under the skill directory. [Pinned source](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/handoff/SKILL.md) · [License](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/LICENSE)

**081 · to-questionnaire** — Convert a blocked decision into a structured questionnaire.
Give a launch brief missing buyer and date. Expect questions tied to those decisions. Package inventory: 2 file(s) under the skill directory. [Pinned source](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/to-questionnaire/SKILL.md) · [License](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/LICENSE)

**082 · teach** — Teach a requested concept with feedback.
Use a beginner confused about stack and queue order. Expect a worked example and a comprehension check. Package inventory: 6 file(s) under the skill directory. [Pinned source](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/teach/SKILL.md) · [License](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/LICENSE)

**083 · domain-modeling** — Resolve overloaded terminology into a domain glossary.
Use “account” for purchaser and tenant. Expect distinguished meanings and a documented ambiguity. Package inventory: 4 file(s) under the skill directory. [Pinned source](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/domain-modeling/SKILL.md) · [License](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/LICENSE)

**084 · to-spec** — Turn a development discussion into an actionable specification.
Supply an accepted goal and unresolved API choice. Expect acceptance criteria and an explicit open decision. Package inventory: 2 file(s) under the skill directory. [Pinned source](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/to-spec/SKILL.md) · [License](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/LICENSE)

**085 · to-tickets** — Split a specification into independently testable tasks.
Provide a storage change and a consuming UI. Expect a dependency and concrete completion criteria. Package inventory: 2 file(s) under the skill directory. [Pinned source](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/to-tickets/SKILL.md) · [License](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/LICENSE)

**086 · pr** — Draft a reviewable pull request description.
Supply a diff and test log with a skip. Expect an accurate change summary and disclosure of the skip. Package inventory: 3 file(s) under the skill directory. [Pinned source](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/pr/SKILL.md) · [License](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/LICENSE)

**087 · retro** — Extract lessons from a completed coding session.
Supply an incident timeline with one failed hypothesis. Expect evidence-linked improvements. Package inventory: 2 file(s) under the skill directory. [Pinned source](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/retro/SKILL.md) · [License](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/LICENSE)

**088 · codebase-design** — Reason about module interfaces and implementation boundaries.
Give a three-method interface leaking private storage details. Expect a specific boundary and tradeoff. Package inventory: 4 file(s) under the skill directory. [Pinned source](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/codebase-design/SKILL.md) · [License](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/LICENSE)

**089 · prototype** — Answer a narrow design question with a disposable prototype.
Give two cache invalidation choices and a local fixture. Expect an isolated experiment and a bounded conclusion. Package inventory: 4 file(s) under the skill directory. [Pinned source](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/prototype/SKILL.md) · [License](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/LICENSE)

**090 · ab-testing** — Design or interpret a controlled marketing experiment.
Give conversion counts and unequal observation windows. Expect the discrepancy to limit inference. Package inventory: 4 file(s) under the skill directory. [Pinned source](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/ab-testing/SKILL.md) · [License](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/LICENSE)

**091 · customer-research** — Synthesize customer evidence into testable insights.
Give three fictional interviews with conflicting themes. Expect traceable evidence and uncertainty. Package inventory: 4 file(s) under the skill directory. [Pinned source](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/customer-research/SKILL.md) · [License](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/LICENSE)

**092 · copy-editing** — Tighten a marketing draft while preserving substantiated claims.
Give a short draft with a 30% claim and a source caveat. Expect the caveat and scope to survive. Package inventory: 5 file(s) under the skill directory. [Pinned source](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/copy-editing/SKILL.md) · [License](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/LICENSE)

**093 · social** — Prepare platform-specific organic social drafts.
Give a fictional launch and two channels. Expect distinct drafts and zero live publishing. Package inventory: 13 file(s) under the skill directory. [Pinned source](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/social/SKILL.md) · [License](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/LICENSE)

**094 · video** — Plan a video production workflow from a creative brief.
Give a captioned 15-second demo brief. Expect a feasible shot plan and declared production dependencies. Package inventory: 6 file(s) under the skill directory. [Pinned source](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/video/SKILL.md) · [License](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/LICENSE)

**095 · conversion-tracking** — Plan measurement of conversions across systems.
Give one event fired twice. Expect a deduplication test and a measurement boundary. Package inventory: 75 file(s) under the skill directory. [Pinned source](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/conversion-tracking/SKILL.md) · [License](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/LICENSE)

**096 · product-marketing** — Create product positioning from stated buyer evidence.
Give two customer segments with different objections. Expect segment-specific positioning and evidence gaps. Package inventory: 3 file(s) under the skill directory. [Pinned source](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/product-marketing/SKILL.md) · [License](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/LICENSE)

**097 · launch** — Build a launch plan with ownership and readiness criteria.
Give a launch date, one unresolved dependency and two owners. Expect a sequence and explicit hold. Package inventory: 4 file(s) under the skill directory. [Pinned source](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/launch/SKILL.md) · [License](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/LICENSE)

**098 · referrals** — Design a customer referral program with measurable incentives.
Give a low-margin product and a proposed two-sided reward. Expect unit economics and a trial plan before launch. Package inventory: 9 file(s) under the skill directory. [Pinned source](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/referrals/SKILL.md) · [License](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/LICENSE)

**099 · site-architecture** — Design navigation and internal linking from a content inventory.
Give six pages including an orphan and two competing parents. Expect a coherent hierarchy and an orphan resolution. Package inventory: 6 file(s) under the skill directory. [Pinned source](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/site-architecture/SKILL.md) · [License](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/LICENSE)

**100 · sales-enablement** — Prepare sales collateral for a specific buyer objection.
Give an unverified performance claim and approved product facts. Expect a usable response grounded in the facts. Package inventory: 8 file(s) under the skill directory. [Pinned source](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/sales-enablement/SKILL.md) · [License](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/LICENSE)

## Batch report

Return the item number, slug, route, branch/PR or upstream source pin, tests run, actual result and any blocker. For a publication claim include the verified receipt and connector URI. A candidate queued for review is a useful batch outcome. Record the specific missing evidence and proceed to the next independent item.

## Maintainer notes

December 2 snapshot: checked all 100 slugs against 359 public skill listing URLs and compared the current first-party catalog and open work. This rules out exact slug collisions at that snapshot. Evaluate overlapping jobs and alternate names during intake. The counts are work assignments, not promised new listings. An upstream entry needs a real qualification pass before it can carry an Atestiv approval.
