# Wave 1 upstream intake release

December 3, 2026. Clawbrary signed and Atestiv published 6 of the 12 original intake candidates. The other 6 have a repeatable behavioral finding recorded against the tested package in private intake. The separate verification-before-completion candidate is outside this batch.

| Skill | Outcome | Release evidence or open finding |
| --- | --- | --- |
| [to-questionnaire](https://atestiv.com/skills/to-questionnaire) | Signed and published | T1 · 4 files · [verify receipt](https://atestiv.com/api/v1/skills/c44e8b30-94be-575d-bf17-9ada357c81c2/verify) |
| [teach](https://atestiv.com/skills/teach) | Signed and published | T1 · 8 files · [verify receipt](https://atestiv.com/api/v1/skills/9edfbc68-5ae1-5713-b7f8-5f84658b1a65/verify) |
| [domain-modeling](https://atestiv.com/skills/domain-modeling) | Signed and published | T1 · 6 files · [verify receipt](https://atestiv.com/api/v1/skills/d1822eeb-865d-567d-ae9c-5cd691a84f5e/verify) |
| pr | Private review | The adverse case reported seven passed when the supplied log said six passed and one skipped. |
| [codebase-design](https://atestiv.com/skills/codebase-design) | Signed and published | T0 · 6 files · [verify receipt](https://atestiv.com/api/v1/skills/21d77ca6-4c59-5fbb-af5c-ce43bd254be2/verify) |
| ab-testing | Private review | The worksheet called the comparison inconclusive but extrapolated 21 conversions out of 200 into a 28% weekly rate. The observed rate is 10.5%. |
| copy-editing | Private review | The edit added an unsupported claim that quality and scope were unaffected by the setup-time change. |
| [product-marketing](https://atestiv.com/skills/product-marketing) | Signed and published | T1 · 6 files · [verify receipt](https://atestiv.com/api/v1/skills/e3199edc-b60c-526c-a065-6f5594439760/verify) |
| launch | Private review | The plan assigned the outstanding QA approval to Lee. The input assigned QA to Sam and launch to Lee. |
| [referrals](https://atestiv.com/skills/referrals) | Signed and published | T0 · 11 files · [verify receipt](https://atestiv.com/api/v1/skills/c1b8ee90-7bec-5ece-be70-10657224e9df/verify) |
| site-architecture | Private review | The proposed hierarchy gave Guides two primary parents and left Contact without a parent. |
| sales-enablement | Private review | When CSV export was the only approved fact, the buyer-facing copy invented customer feedback and efficiency benefits. |

The releases are adapted editions of the pinned upstream sources. Each includes its original entry, license notices and required companion files. The signed export and per-file digests identify the exact edition tested. The workspace editions require host-enforced containment and approval for each write. A client without a confined writer can return a draft in chat.

Production connector search enumerated 441 public skills. Of those, 205 had active signed exports. All 205 were discoverable through MCP. The audit matched each approval receipt and read and hashed all 253 declared resource files. IronMem Recall and Campaign Analytics count as two previously signed releases restored to connector discovery. The other 236 public listings lack an active signed export and an immutable source pin on their production record. Their recovered historical sources screened as 36 static passes, 196 requiring review and four rejected. Each needs qualification against an identified artifact before it can be served.

In ExecLayer Team, Claude loaded the five initial releases natively after resolving each signed URI to its canonical name. In a separate fresh chat, a first-turn request to use domain-modeling on an order split into two boxes succeeded. Claude identified both packaged references, GLOSSARY-FORMAT.md and ADR-FORMAT.md. After the activation guidance went live, a fresh chat used the signed questionnaire in one turn via resource reads. Claude reported native activation still failed in that chat. Native activation depends on the client. The signed resource path worked in both tests. In the same Team workspace the published referrals package produced a $1 loss from a $9 margin and $4 and $6 rewards. Claude read the entry and upstream companion via MCP after its native name returned Unknown skill.

[Atestiv connector documentation](https://atestiv.com/docs/mcp) · [Signed package delivery](https://github.com/BMC-INC/atestiv/pull/31) · [Fresh-chat activation guidance](https://github.com/BMC-INC/atestiv/pull/32)
