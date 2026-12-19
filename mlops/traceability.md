# Traceability · Forecast requirements to evidence

[Home](../README.md) · [MLOps case](README.md) · [Field guide](../guide.md)

[Requirements](requirements.md) are the authority for each threshold. The table specifies the evidence a real release would need. **All environment results remain pending.** Local arithmetic examples cover only parts of M-N1, M-N2 and M-N4.

| ID | Design and component | Test and expected outcome | Evidence to attach · owner |
|---|---|---|---|
| M-F1 | [Snapshot contract](lld.md) | MT01 · Duplicate one key, omit another and inject future data. Reject all three conditions. | Rejection report · data steward |
| M-F2 | [Market publisher](hld.md) | MT02 · Delay C. A and B publish, C shows the true stale date. | Buyer view and ledger · planning owner |
| M-F3 | [Pinned manifest](decisions.md) | MT03 · Move an alias mid-run. All partitions retain the original version. | Manifest and partition audit · ML lead |
| M-F4 | [Training workflow](release.md) | MT04 · Fail candidate evaluation. Daily scoring continues on the approved model. | Registry and job history · ML lead |
| M-N1 | [Schedule monitor](hld.md) | MT05 · Of 270 opportunities, 268 successes pass and 267 fail. Missing commits count as misses. | Schedule-to-ledger join · operations |
| M-N2 | [Promotion gate](release.md) | MT06 · Block a 10% pooled improvement when market C regresses two points. | Fold report and release decision · model reviewer |
| M-N3 | [Capacity and isolation](sad.md) | MT07 · Three full runs meet 90 minutes per market and every cross-market read is denied. | Timings and grants test · platform lead |
| M-N4 | [Standby recovery](recovery.md) | MT08 · Restore within 120 minutes with at most 15 minutes of ledger loss. | Drill timeline and reconciled keys · incident lead |
| M-N5 | [Commit protocol](lld.md) | MT09 · Race two writers and replay 100 attempts. Exactly one complete version is visible. | Transaction log and view checks · QA |

**Change exercise.** Moving to a 14-day horizon doubles the expected rows to 140,000 per market. Revisit the roster product, label maturity, runtime benchmark, cost estimate, replay budget and training folds. At minimum rerun MT01, MT02, MT03, MT06, MT07, MT08 and MT09. Link new evidence to a distinct release ID.

---

[Back to case overview](README.md) · [Try the release checks](../examples/README.md)
