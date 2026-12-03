# ExecLayer Skills

First-party skills authored by ExecLayer Inc. Each skill lives in its own directory under `skills/`. Clawbrary evaluates a pinned commit before Atestiv publishes a signed export. The source repository itself does not grant release approval.

| Skill | Output |
| --- | --- |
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

Run the offline checks with `python3 -m unittest discover -s tests -v`. Each record worksheet includes a copyable JSON sample. The regression cases are in [tests/record-cases.json](tests/record-cases.json).

## Publication policy

Only original ExecLayer skills belong in this repository. Submit third-party work for evaluation at its own source under its original license. Include upstream notices when redistributing it.

Before merging a skill, review its provenance, requested permissions and any overlap with proprietary or patent-sensitive methods. Keep those implementations in a separately licensed repository. The MIT license and trademark notice are in [LICENSE](LICENSE) and [TRADEMARKS](TRADEMARKS).
