# ExecLayer Skills

First-party skills authored by ExecLayer Inc. Each skill lives in its own directory under `skills/`. Clawbrary evaluates a pinned commit before Atestiv publishes a signed export. The source repository itself does not grant release approval.

| Skill | Output |
| --- | --- |
| [Release Evidence Triage](skills/release-evidence-triage/SKILL.md) | A claim-by-claim assessment of which release stages the supplied evidence supports. |

Run the pilot's offline checks with `python3 -m unittest discover -s tests -v`.

## Publication policy

Only original ExecLayer skills belong in this repository. Submit third-party work for evaluation at its own source under its original license. Include upstream notices when redistributing it.

Before merging a skill, review its provenance, requested permissions and any overlap with proprietary or patent-sensitive methods. Keep those implementations in a separately licensed repository. The MIT license and trademark notice are in [LICENSE](LICENSE) and [TRADEMARKS](TRADEMARKS).
