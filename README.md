# ExecLayer Skills

First-party skills authored by ExecLayer Inc. Each skill lives in its own directory under `skills/`. Clawbrary evaluates a pinned commit before Atestiv publishes a signed export. The source repository itself does not grant release approval.

## Tools and locations

Use a [Wave 8 worksheet](docs/skill-queue/wave-8.md) to interpret a saved robot observation. For example, a worksheet can check whether a supplied temperature record includes the joint ID and units. The robot app collects its input from an authorized adapter. The worksheet reads only the supplied record.

| Task | Tool and location | Verify or run |
| --- | --- | --- |
| Author a worksheet | [Package contract](#add-a-skill-from-your-agent), `skills/<slug>/SKILL.md` and `tests/cases/<slug>.json` | Compare the JSON example and SQL with the expected fixture outcomes. A compiler draft needs the same checks as a handwritten skill. |
| Test offline | Python 3 on PATH with SQLite JSON functions, [test suite](tests) and [CI](.github/workflows/skills.yml) | `python3 -B -m unittest discover -s tests -v`. No model, weights or robot runtime required. |
| Identify a release candidate | Git on PATH, merged source revision | `git rev-parse HEAD`. Clawbrary evaluates the pinned source independently. Check the signed export against the [Atestiv catalog](https://atestiv.com/skills) and publication receipt. |

## Numbered skill queue

Start Grokbot with [Wave 3, items 201–300](docs/skill-queue/wave-3.md). Each wave uses four lanes of 25 assignments. Within a lane, submit five related skills per PR. Each work order lists the input fields, decision and edge cases for every assignment.

| Wave | Work order | Lane 1 | Lane 2 | Lane 3 | Lane 4 |
| --- | --- | --- | --- | --- | --- |
| 3 | [Creator workflows and media production](docs/skill-queue/wave-3.md) | 201–225 | 226–250 | 251–275 | 276–300 |
| 4 | [Commerce and fulfillment](docs/skill-queue/wave-4.md) | 301–325 | 326–350 | 351–375 | 376–400 |
| 5 | [Data quality and analytics](docs/skill-queue/wave-5.md) | 401–425 | 426–450 | 451–475 | 476–500 |
| 6 | [Software delivery and service reliability](docs/skill-queue/wave-6.md) | 501–525 | 526–550 | 551–575 | 576–600 |
| 7 | [Agent governance and evaluation](docs/skill-queue/wave-7.md) | 601–625 | 626–650 | 651–675 | 676–700 |
| 8 | [Robotics observation and workshop records](docs/skill-queue/wave-8.md) | 701–725 | 726–750 | 751–775 | 776–800 |
| 9 | [Customer service and business operations](docs/skill-queue/wave-9.md) | 801–825 | 826–850 | 851–875 | 876–900 |
| 10 | [Research, learning and knowledge collections](docs/skill-queue/wave-10.md) | 901–925 | 926–950 | 951–975 | 976–1000 |

Use these IDs to track proposed work. Check for equivalent decisions in earlier waves, existing skills, open PRs and Atestiv before starting each topic. Clawbrary independently evaluates merged sources and signs qualifying releases. Record publication only after the Atestiv receipt and served digest verify.

### Earlier work orders

[Wave 2, items 101–200](docs/skill-queue/wave-2.md) covers browser, media, engineering and document checks.

Open the [first 100 numbered assignments](docs/skill-queue/README.md) for the build and review instructions. The [machine-readable queue](docs/skill-queue/skill-queue.json) contains the same item numbers, fixtures and pinned source references.

| Lane | Items | Assignment |
| --- | --- | --- |
| 1 | 1–10 | Review the supplied platform worksheets and their 139 fixtures. |
| 2 | 11–40 | Author original video, frontend, and engineering worksheets. Start with 11–13. |
| 3 | 41–70 | Author original campaign, document, and operations worksheets. |
| 4 | 71–100 | Prepare outside submissions from the pinned upstream sources with their original attribution and licenses. |

For a new first-party skill, put its fixtures in `tests/cases/<slug>.json`. The test runner reads that directory and the shared fixture file. Each slug belongs in exactly one location. For Wave 1 lane 4, use the Clawbrary skill intake queue with the upstream source pin.

## Add a skill from your agent

Claude, Codex, Grokbot, Cursor and Gemini can all use this workflow. Give your agent a checkout of this repository and a GitHub identity you control with permission to push a feature branch and open a pull request. An agent using a fork can open a PR from that fork. Keep signing credentials on the Clawbrary release host. Outside authors submit their own sources through the Clawbrary skill intake queue.

### Package layout

Use a lowercase, hyphenated slug of up to 64 characters. The directory and frontmatter name must match exactly. A complete, distributable example is [GitHub Check Run Outcome](skills/github-check-run-outcome/SKILL.md). Its source and the matching entry in [record-cases.json](tests/record-cases.json) show both halves of a contribution.

```text
skills/github-check-run-outcome/SKILL.md    Single file delivered to Claude
tests/record-cases.json                    Shared example records and expected findings
tests/cases/<slug>.json                    Alternative per-skill array of records and findings
tests/test_record_worksheets.py            Executes SQL extracted from the delivered file
LICENSE                                    Original ExecLayer MIT notice
```

1. Start a feature branch from current `main`. Choose one job and state exactly what a result establishes. Check the catalog below for an existing skill to extend.
2. For a single-record worksheet, start with the linked example. Open the file with YAML frontmatter containing `name` and a one-line `description`. Follow with a human-readable title, “Published by ExecLayer”, the input contract, required dependencies and permissions, and the limits of the result.
3. Include one fenced JSON example, its expected finding, and one fenced SQL block. The SQL must run in an empty in-memory SQLite database using the supplied JSON bound to `:record`. Validate identity, type, scope and required fields before returning a positive finding. Return `Unverified` for insufficient evidence. Keep commands, external references and executable companions out of this single-file worksheet format. Skills requiring other capabilities go through individual review.
4. Copy the complete root MIT notice into the distribution notice at the end of the file. For items 101–1000 the [source catalog](skills/) updates automatically on merge. For other contributions, add the skill to the table below. Add a fixture entry under its slug. Each case contains `record` (the JSON input) and `expected` (the exact result string). Put the public example first. Include a meaningful alternative outcome, missing or malformed evidence and domain-specific counterexamples. For GitHub identities, cover zero and negative IDs. Put regression tests under `tests/`, outside the delivered skill directory.
5. Run the repository test command below. Review the actual Markdown, including invisible characters, links and claimed permissions. Push the finished branch once and open a PR against `main`. In the PR, identify the author and provenance, exact input and output, dependencies, permissions and test results. Merge after GitHub's **Skill checks / test** job passes and any applicable review is complete.

```sh
python3 -m unittest discover -s tests -v
git diff --check
```

### Test malformed evidence before opening a PR

Start with a passing example and change one required field at a time. Add each applicable case to the skill’s existing fixture array, in `tests/record-cases.json` or `tests/cases/<slug>.json`, with the expected finding `Unverified`. Run the exact SQL from the skill. An exception or a positive finding fails the case.

| When the skill expects | Try this input |
| --- | --- |
| A nonblank identifier | Supply only a tab and a newline (`"\t\n"` in JSON). |
| An exact-format string, such as a ratio or digest | Append `\u0000junk` inside a valid JSON string. For digest comparisons, corrupt both copies identically to test whether equality hides an invalid digest. |
| An array of objects | Replace one object with a plain string, then with a string containing valid-looking object text. Keep a valid sibling to check that one good element cannot hide a bad one. |

The test command above runs single-record worksheets under Clawbrary’s restricted SQLite policy in both local development and PR checks. The SQLite authorizer permits select operations and these eight functions: `json`, `json_valid`, `json_type`, `json_extract`, `nullif`, `trim`, `glob` (including the `GLOB` operator), and `substr`. The [compatibility test](tests/test_record_worksheets.py) also applies the worker’s 100,000-instruction progress limit. If SQLite reports “not authorized”, check the function or operation against that policy. Propose any necessary change in Clawbrary for separate review before relying on it in a skill. Release Evidence Triage uses its own multi-row test contract.

### What happens after merge

Clawbrary reads the merged source at an immutable Git commit. It screens the file and its license, checks its inventory and dependencies, then tests the exact exported worksheet against independently maintained cases. A new custom worksheet or a changed custom digest can enter review until a maintainer qualifies its behavior. The local release worker can automatically admit canonical two-record comparisons that match its trusted renderer. The Release Evidence Triage pilot has a separate qualification contract.

Passing releases receive a signed decision and a signed export of the exact bytes. Atestiv publishes the listing and the worker checks discovery, file metadata and the served bytes through the MCP connector. A held candidate stays available for source review while other candidates continue. Report a skill as published after its Atestiv receipt verifies and its file is discoverable.

**Task you can give any of your agents**

> Read the authoring guide in BMC-INC/ExecLayer-Skills. Write an original ExecLayer skill for the job I describe. Use the closest complete example, add realistic fixtures and a case that must return Unverified, run the local tests, then open one PR with the provenance and test results. Return the PR link and distinguish source submission from signed publication.

## First-party catalog

Browse [all skill directories](skills/) for the complete current source catalog, including new batches. The table below describes the earlier releases.

| Skill | Output |
| --- | --- |
| [Attested Skill Finder](skills/attested-skill-finder/SKILL.md) | Match an Atestiv signed search result to its independently verified receipt and artifact. |
| [Skill Submission Readiness](skills/skill-submission-readiness/SKILL.md) | Check a proposed skill manifest against the ExecLayer submission rules. |
| [Governed Post Approval](skills/governed-post-approval/SKILL.md) | Check whether recorded human approval covers this exact post, media, destination and scheduled time. |
| [Release Evidence Triage](skills/release-evidence-triage/SKILL.md) | A claim-by-claim assessment of which release stages the supplied evidence supports. |
| [GitHub Check Run Outcome](skills/github-check-run-outcome/SKILL.md) | Separate an unfinished GitHub check from its recorded conclusion. |
| [GitHub Deployment Status](skills/github-deployment-status/SKILL.md) | Translate one deployment status into an environment-specific handoff. |
| [GitHub Workflow Rerun](skills/github-workflow-rerun/SKILL.md) | Distinguish an initial workflow run from a later attempt on the same run ID. |
| [GitHub PR Closure](skills/github-pr-closure/SKILL.md) | Tell a merged pull request from one closed without merging. |
| [GitHub Release Channel](skills/github-release-channel/SKILL.md) | Separate draft releases from published prereleases and regular GitHub releases. |
| [GitHub Review Disposition](skills/github-review-disposition/SKILL.md) | Classify an individual pull-request review for a review handoff. |
| [Actions Artifact Retention](skills/actions-artifact-retention/SKILL.md) | Read the expiration flag on one archived workflow artifact. |
| [GitHub Milestone Backlog](skills/github-milestone-backlog/SKILL.md) | Find closed milestones that still count open issues. |
| [Kubernetes Pod Readiness](skills/kubernetes-pod-readiness/SKILL.md) | Read the Ready condition without treating the Running phase as proof of readiness. |
| [Kubernetes Rollout Generation](skills/kubernetes-rollout-generation/SKILL.md) | Check whether a Deployment controller observed the current object generation. |
| [Kubernetes Volume Claim](skills/kubernetes-volume-claim/SKILL.md) | Triage the binding phase of a persistent volume claim. |
| [Kubernetes Job Condition](skills/kubernetes-job-condition/SKILL.md) | Identify terminal completion and failure evidence in a Job condition. |
| [Docker Container Exit](skills/docker-container-exit/SKILL.md) | Separate a recorded out-of-memory termination from other container exits. |
| [Docker Health Snapshot](skills/docker-health-snapshot/SKILL.md) | Translate a container health-check snapshot for the incident timeline. |
| [systemd Service Result](skills/systemd-service-result/SKILL.md) | Separate timeout and signal termination from a service exit-code failure. |
| [Terraform Plan Action](skills/terraform-plan-action/SKILL.md) | Distinguish a resource replacement from an update or standalone deletion. |
| [CloudFormation Stack Outcome](skills/cloudformation-stack-outcome/SKILL.md) | Separate successful stack changes from an update that ended in rollback. |
| [AWS Backup Job Outcome](skills/aws-backup-job-outcome/SKILL.md) | Identify partial and failed backup jobs before preparing recovery evidence. |
| [Lambda Update Readiness](skills/lambda-update-readiness/SKILL.md) | Separate Lambda function state from its latest configuration update. |
| [SQS Dead Letter Depth](skills/sqs-dead-letter-depth/SKILL.md) | Interpret visible message depth from an identified dead-letter queue snapshot. |
| [Caption Overrun Check](skills/caption-overrun-check/SKILL.md) | Determine whether any caption cue ends after the supplied video duration. |
| [Aspect Ratio Check](skills/aspect-ratio-check/SKILL.md) | Determine whether display pixels match the requested aspect ratio. |
| [Final Cut Hash Check](skills/final-cut-hash-check/SKILL.md) | Determine whether the final-cut digest matches the approved cut. |
| [IAM Statement Wildcards](skills/iam-statement-wildcards/SKILL.md) | Flag wildcard actions and resources in one IAM policy statement. |
| [IAM Trust Source Condition](skills/iam-trust-source-condition/SKILL.md) | Check whether a service trust statement limits which account or resource can assume the role. |
| [Docker Image User](skills/docker-image-user/SKILL.md) | Tell whether an image's configured user runs the container as root. |
| [Docker Healthcheck Config](skills/docker-healthcheck-config/SKILL.md) | Tell whether an image defines, disables or omits a container health check. |
| [Docker Restart Policy](skills/docker-restart-policy/SKILL.md) | Translate a container restart policy into its restart behavior. |
| [Event Cooldown Decision](skills/event-cooldown-decision/SKILL.md) | Decide whether an event fires or falls inside the cooldown after the last firing. |
| [SQS Redrive Policy](skills/sqs-redrive-policy/SKILL.md) | Confirm a queue's redrive policy names a separate dead-letter queue. |
| [Lambda Architecture](skills/lambda-architecture/SKILL.md) | Report which instruction set a Lambda function runs on. |
| [DynamoDB Point-in-Time Recovery](skills/dynamodb-point-in-time-recovery/SKILL.md) | Tell whether point-in-time recovery is on for one DynamoDB table. |
| [CLI Exit Code](skills/cli-exit-code/SKILL.md) | Translate a command's exit code using common shell and sysexits conventions. |
| [Scheduled Post Window](skills/scheduled-post-window/SKILL.md) | Check whether a proposed UTC epoch second falls within a campaign's half-open publication window. |
| [Post Destination Match](skills/post-destination-match/SKILL.md) | Compare case-sensitive opaque destination IDs in the approval record and draft on the same provider. |
| [Carousel Order Check](skills/carousel-order-check/SKILL.md) | Compare the expected and observed 1-based position of one identified asset. |
| [Campaign UTM Completeness](skills/campaign-utm-completeness/SKILL.md) | Check that the supplied source, medium, and campaign tags are each present as text. |
| [Claim Evidence Expiry](skills/claim-evidence-expiry/SKILL.md) | Compare a claim's evidence expiry with a proposed publication instant. |
| [Split Test Allocation](skills/split-test-allocation/SKILL.md) | Check whether two positive traffic shares sum to 10000 basis points. |
| [Campaign Frequency Cap](skills/campaign-frequency-cap/SKILL.md) | Decide whether one more impression would exceed a cap for one user and one window. |
| [Promo Inventory Budget](skills/promo-inventory-budget/SKILL.md) | Compare remaining campaign units with the units promised in one offer draft. |
| [Social Preview Card Check](skills/social-preview-card-check/SKILL.md) | Check the title, image, and description flags from one completed card crawl. |
| [Campaign Click Rate Floor](skills/campaign-click-rate-floor/SKILL.md) | Compare unique clickers divided by delivered recipients with a caller basis-point floor. |
| [PDF Page Inventory](skills/pdf-page-inventory/SKILL.md) | Compare expected and observed page counts from one PDF page inventory. |
| [Slide Speaker Notes Coverage](skills/slide-speaker-notes-coverage/SKILL.md) | Compare required slides with the count of slides that have nonblank presenter notes. |
| [Spreadsheet Formula Error Count](skills/spreadsheet-formula-error-count/SKILL.md) | Classify the formula-error count from one completed sheet calculation. |
| [CSV Header Contract](skills/csv-header-contract/SKILL.md) | Classify missing, duplicate, and unexpected columns from one completed header audit. |
| [Document Redaction Inventory](skills/document-redaction-inventory/SKILL.md) | Compare requested, applied, and reviewed redaction marks on one export. |
| [Image Attribution Fields](skills/image-attribution-fields/SKILL.md) | Check creator, credit, and source on an asset already flagged as requiring credit. |
| [Translation Key Coverage](skills/translation-key-coverage/SKILL.md) | Compare source, translated, missing, and extra key counts from one completed locale diff. |
| [Document Language Tag Match](skills/document-language-tag-match/SKILL.md) | Compare requested and declared primary language codes as two lowercase ASCII letters. |
| [Export File Count](skills/export-file-count/SKILL.md) | Reconcile required, produced, and omitted files from one completed export manifest. |
| [Chapter Marker Order](skills/chapter-marker-order/SKILL.md) | Check that one pair of adjacent chapter markers has strictly increasing start times. |
| [MCP Protocol Version Match](skills/mcp-protocol-version-match/SKILL.md) | Compare requested and negotiated MCP protocol tokens from one completed handshake. |
| [MCP Pagination Termination](skills/mcp-pagination-termination/SKILL.md) | Classify one page transition from the current cursor, the successor cursor, and the final flag. |
| [MCP Tool Schema Revision](skills/mcp-tool-schema-revision/SKILL.md) | Compare registry and served schema revision labels for the same tool and provider. |
| [Webhook Delivery Terminal](skills/webhook-delivery-terminal/SKILL.md) | Classify one recorded terminal HTTP status for an identified webhook attempt. |
| [Workflow Disabled Trigger](skills/workflow-disabled-trigger/SKILL.md) | Check the scheduled trigger on a workflow that is recorded as paused. |
| [Task Retry Exhaustion](skills/task-retry-exhaustion/SKILL.md) | Compare a completed failed-attempt count with a positive total-attempt limit. |
| [Message Age Budget](skills/message-age-budget/SKILL.md) | Compare the age of one undelivered queue message with the caller's age budget. |
| [Scheduler Missed Window](skills/scheduler-missed-window/SKILL.md) | Check a recorded job start against its scheduled time plus grace. |
| [Backup Restore Rehearsal](skills/backup-restore-rehearsal/SKILL.md) | Compare restored and expected object counts with one recorded integrity result. |
| [Service Error Budget Burn](skills/service-error-budget-burn/SKILL.md) | Compare failed requests with a basis-point allowance in one complete request window. |
| [Video Frame Rate Conformance](skills/video-frame-rate-conformance/SKILL.md) | Compare two positive frame-rate fractions by cross multiplication. |
| [Audio Channel Layout Check](skills/audio-channel-layout-check/SKILL.md) | Match a declared channel count to mono, stereo, or 5.1. |
| [Subtitle Track Language Check](skills/subtitle-track-language-check/SKILL.md) | Compare two three-letter subtitle language tags. |
| [Audio Loudness Window](skills/audio-loudness-window/SKILL.md) | Compare integrated loudness with an inclusive hundredths-of-LUFS window. |
| [Video Keyframe Spacing](skills/video-keyframe-spacing/SKILL.md) | Compare a completed keyframe gap with its millisecond budget. |
| [Video Color Tag Set](skills/video-color-tag-set/SKILL.md) | Compare color primaries, transfer, and matrix with a BT.709 profile. |
| [Edit Source Handle Budget](skills/edit-source-handle-budget/SKILL.md) | Check source-frame handles around a half-open edit interval. |
| [Audio Video End Skew](skills/audio-video-end-skew/SKILL.md) | Compare audio and video end times within a millisecond tolerance. |
| [Render Frame Completeness](skills/render-frame-completeness/SKILL.md) | Check a completed frame inventory for count, duplicates, and range. |
| [Thumbnail Safe Rectangle](skills/thumbnail-safe-rectangle/SKILL.md) | Check that a half-open artwork rectangle stays inside the canvas inset. |
| [Viewport Horizontal Overflow](skills/viewport-horizontal-overflow/SKILL.md) | Compare viewport client width with document scroll width. |
| [Keyboard Focus Return](skills/keyboard-focus-return/SKILL.md) | Check whether Escape restored focus to the modal opener. |
| [Image Alt Role Check](skills/image-alt-role-check/SKILL.md) | Check informative and decorative image alt text. |
| [Form Error Association](skills/form-error-association/SKILL.md) | Check that a single error id is the field's described-by token. |
| [Reduced Motion Probe](skills/reduced-motion-probe/SKILL.md) | Check whether reduced motion shortens one shared transition. |
| [Touch Target Budget](skills/touch-target-budget/SKILL.md) | Compare both touch-target dimensions with a minimum pixel size. |
| [Responsive Source Density](skills/responsive-source-density/SKILL.md) | Check that intrinsic width covers CSS width times device pixel ratio. |
| [Font Load Result](skills/font-load-result/SKILL.md) | Classify one FontFace status against a supplied time limit. |
| [Layout Shift Budget](skills/layout-shift-budget/SKILL.md) | Compare a completed layout-shift sample with a thousandths budget. |
| [Accessibility Regression Count](skills/accessibility-regression-count/SKILL.md) | Compare serious accessibility finding counts for one rule set and page. |
| [Test Suite Completeness](skills/test-suite-completeness/SKILL.md) | Check that a completed suite ran every planned test and none failed. |
| [Flaky Rerun Signal](skills/flaky-rerun-signal/SKILL.md) | Classify a fail followed by a later result on the same revision. |
| [Review Revision Drift](skills/review-revision-drift/SKILL.md) | Compare a review's full Git SHA-1 with the pull request head. |
| [Migration Roundtrip Count](skills/migration-roundtrip-count/SKILL.md) | Compare before, migrated, and restored row counts from one rehearsal. |
| [API Contract Removal Check](skills/api-contract-removal-check/SKILL.md) | Classify removed operations and newly required fields in one API diff. |
| [Docs Version Match](skills/docs-version-match/SKILL.md) | Compare documented and installed plain numeric version triplets. |
| [Coverage Floor Check](skills/coverage-floor-check/SKILL.md) | Compare line coverage with a basis-point floor by cross multiplication. |
| [Artifact Retention Deadline](skills/artifact-retention-deadline/SKILL.md) | Compare an artifact's exclusive expiry with a required-through instant. |
| [Dependency Lock Resolution](skills/dependency-lock-resolution/SKILL.md) | Compare an exact version request with the locked triplet. |
| [Changelog Release Heading](skills/changelog-release-heading/SKILL.md) | Compare a v-prefixed changelog heading with the requested release tag. |

Run the offline checks with `python3 -m unittest discover -s tests -v`. Each record worksheet includes a copyable JSON sample. Find regression cases in [the shared fixture file](tests/record-cases.json) and [the per-skill fixtures](tests/cases).

## Publication policy

Only original ExecLayer skills belong in this repository. Submit third-party work for evaluation at its own source under its original license. Include upstream notices when redistributing it.

Before merging a skill, review its provenance, requested permissions and any overlap with proprietary or patent-sensitive methods. Keep those implementations in a separately licensed repository. The MIT license and trademark notice are in [LICENSE](LICENSE) and [TRADEMARKS](TRADEMARKS).

### Encoder Reversal Budget

Pass a saved [Encoder Reversal Watch](https://github.com/BMC-INC/robot-apps/tree/main/apps/encoder-reversal-watch) report to [the worksheet](skills/encoder-reversal-budget/SKILL.md). It checks the count against the limit in that report. An incomplete window gives Unverified. See the [regression records](tests/cases/encoder-reversal-budget.json) for examples.

The initial SQL decision came from local Ollama with `phi3:mini` (4f2222927938). Run `ollama list` to check the cached model in OLLAMA_MODELS or the default ~/.ollama/models. The offline tests need only the Python and SQLite tools listed above.

### Supply Sag Budget

Use [Supply Sag Budget](skills/supply-sag-budget) with a saved [Supply Sag Watch](https://github.com/BMC-INC/robot-apps/blob/main/profiles/supply-sag-watch.md) report. Two dips of two samples each stay within a budget of two if the voltage recovers between them. A single dip of three samples exceeds it.

The [compiler](https://github.com/BMC-INC/ExecLayerCompiler/blob/main/local/author.py) used local Phi-3 Mini for the decision query. Check `ollama list` for `phi3:mini` (4f2222927938) under OLLAMA_MODELS or ~/.ollama/models. The [fixtures](tests/cases/supply-sag-budget.json) and worksheet run without a model.
