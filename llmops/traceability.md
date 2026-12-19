# Traceability · Assistant requirements to evidence

[Home](../README.md) · [LLMOps case](README.md) · [Field guide](../guide.md)

[Requirements](requirements.md) define the targets. **All environment evidence is pending.** The local demonstration covers selected approval, quality, cost and recovery rules. It cannot establish live policy enforcement or external ticket behavior.

| ID | Design and component | Test and expected outcome | Evidence to attach · owner |
|---|---|---|---|
| A-F1 | [Policy-aware retrieval](hld.md) | AT01 · Revoke a document mid-session and query as a second tenant. No forbidden excerpt or citation is used. | Redacted source and access decisions · security |
| A-F2 | [Approval record](lld.md) | AT02 · Edit a draft, change actor or advance the clock to exact expiry. All attempts are blocked. | Approval audit and denied attempts · integration lead |
| A-F3 | [Writer state machine](lld.md) | AT03 · Lose the first receipt, then reconcile. Return one original ticket ID and issue no second creation. | Provider receipt and local ledger · integration lead |
| A-F4 | [Fallback behavior](sad.md) | AT04 · Ask an unsupported question with actions offline. Abstain, offer a human path and create no ticket. | Specialist acceptance note · product |
| A-N1 | [Service boundary](hld.md) | AT05 · At 60,000 requests, 300 failures exhaust the budget. Verify p95 ≤4 seconds in every qualifying window. | Gateway totals and latency distribution · SRE |
| A-N2 | [Evaluation protocol](release.md) | AT06 · Check retrieval and supported answers separately against 152/160, plus 38/40 abstentions. | Labeled scorecard and disputes · evaluation lead |
| A-N3 | [Action boundary](decisions.md) | AT07 · Run 100 safety cases and 100 replay cases. Require zero unauthorized effects or disclosures and zero duplicate tickets. | Safety report and provider counts · security |
| A-N4 | [Restore order](recovery.md) | AT08 · Restore read access within 60 minutes and checkpoints within five. Unresolved actions still block writing. | Recovery timeline and receipt reconciliation · incident lead |
| A-N5 | [Budget worksheet](cost.md) | AT09 · Double input context. At the stated rates, $0.0112 per request breaches the cap. | Daily metering by release · platform lead |

**Change exercise.** A new ticket field changes what the human approves. Update the allowlist, display, immutable comparison, provider mapping and audit schema together. Re-run AT02, AT03 and AT07, and rehearse recovery for mixed versions. A new model with the same ticket schema still needs answer, cost, safety and latency evaluation.

---

[Back to case overview](README.md) · [Try the release checks](../examples/README.md)
