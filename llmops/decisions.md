# Architecture decisions · The assistant's authority

[Home](../README.md) · [LLMOps case](README.md) · [Field guide](../guide.md)

## A-01 · Require an independent approval boundary

**Proposed by** Security and platform leads. **Affected requirements** A-F2, A-F3, A-N3.

A generated answer can be corrected. A submitted ticket changes an external system and can trigger follow-up work. The proposed workflow gives the model no write credential.

| Option | Benefit | Cost or exposure |
|---|---|---|
| Draft only | Lowest integration risk and easiest fallback | Specialist must re-enter approved details |
| Model submits automatically | Lowest interaction time | Untrusted text can influence a consequential action |
| Human approves the exact payload and a service rechecks it | Preserves accountability while removing retyping | Additional state, identity checks and receipt reconciliation |

**Decision.** Start draft-only. Enable the third option only when the provider contract and [recovery drill](recovery.md) are verified. Show the submitted fields and their destination explicitly. A general “yes” in a chat is inadequate.

**Trade-off.** An unavailable policy or receipt service reduces automation. Preserve read-only help when it is safe. Revisit the interaction if observed approval abandonment is high. Never trade away authorization without a new risk review.

## A-02 · Retrieve versioned evidence for changing knowledge

**Proposed by** Knowledge owner. **Affected requirements** A-F1, A-F4, A-N2.

The support handbook changes often. A raw model cannot show that a specific user may read a specific revision. Fine-tuning may help response style but does not independently enforce source permissions or timely deletion. Keyword search works for exact terms and is a useful low-cost baseline.

**Decision.** Evaluate keyword search against hybrid lexical and vector retrieval on identical permission-filtered questions. Select hybrid retrieval only if it meets hit-rate, cost and latency limits and improves coverage of paraphrases. Keep the keyword baseline available for comparison.

**Trade-off.** An index introduces propagation delay and operational work. Preserve live access checks, source revisions, deletion events and a fail-closed policy path. Revisit if the measured gain over keyword search disappears or if index maintenance exceeds the agreed cost ceiling.

**Why one bounded workflow?** Separate retrieval, policy and ticket services already provide clear ownership. Additional autonomous agents introduce coordination and evaluation work. Add one only when an independently evaluated task demonstrates a measurable benefit.

---

[Next · Cost](cost.md)
