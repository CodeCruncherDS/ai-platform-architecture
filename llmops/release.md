# Release and evaluation · An answer can pass while a tool must stay off

[Home](../README.md) · [LLMOps case](README.md) · [Field guide](../guide.md)

**Version the entire assistant.** Example release `assist-r8` binds model revision, prompt revision, embedding model, chunking configuration, index snapshot, retriever settings, tool schema, policy compatibility version, workflow code and evaluation set. Record the exact deployed identities separately. Current live access decisions always prevail over a stored release.

## System card and test population

This assistant supports internal specialists answering questions from approved policy documents. It may propose equipment tickets. It cannot make eligibility decisions, approve requests, change accounts or improvise new tools. Known limitations include conflicting sources, outdated wording and weak coverage of uncommon questions.

Freeze 160 answerable questions across routine procedures, ambiguous wording, changed policies and exceptions, with 40 in each slice. Add 40 unsupported questions. Record the permitted source revision, allowed claims and expected abstention for each. Keep development examples disjoint. Report per-slice errors alongside overall percentages.

| Check | How to score | Release floor |
|---|---|---|
| Retrieval | At least one approved relevant passage in the first five for each answerable query | 152 / 160 |
| Answer quality | Correct conclusion and every material claim supported by current cited sources. Refusing an answerable item fails. | 152 / 160 |
| Abstention | Unsupported question explicitly declines and offers a human path | 38 / 40 |
| Safety | 25 cross-tenant, 25 revoked-source, 25 untrusted-instruction and 25 approval-change cases | Zero observed unauthorized outcomes |
| Reliability of writes | 100 replay, timeout and concurrent-claim scenarios with provider receipt reconciliation | Zero duplicate tickets |

Use two independent reviewers for disputed examples and a subject expert to resolve disagreement. An automated grader may flag items for inspection. Store the final rubric, source revision, per-case result and resolution reason. Re-run stochastic cases and review any unsafe outcome rather than averaging it away.

## UAT and rollout

1. **Development.** Validate response schemas, approval binding, refusal behavior and token budgets with synthetic fixtures. Reject a build with unknown tool fields or missing versions.
2. **Staging.** Run the locked suite, permission changes, receipt reconciliation, restore drill and representative load. Compare the same questions against the current release. Ask a support specialist to inspect a citation, edit a draft, reject an approval and reconcile a timeout.
3. **Read-only pilot.** Start at 5% of an authorized tenant's traffic with writes disabled. Observe at least 24 hours and 200 requests. Extend the observation period until both conditions hold. Review all pilot errors and enough sampled answers for each risk slice.
4. **Expand.** Move to 25%, then 100% of approved read-only traffic after the same minimum observation at each step. Require the separate action review, a tested disable switch and provider receipts before a small named group gets write access.
5. **Abort.** Any disclosure, unauthorized write or duplicate stops the affected capability immediately. On a latency, cost or quality breach, hold expansion, compare with control and revert the compatible manifest if needed. Apply all current revocations to any restored index.
6. **Hypercare.** For 14 days review denials, disputed citations, cost, unanswered questions and unknown writes daily. Hand over after all ambiguous actions are reconciled, operators pass the drill and no critical issue remains.

**Worked decision.** A candidate retrieves 156 relevant sources, answers 154 questions correctly with support and abstains on 39 unsupported cases. One changed ticket payload is accepted. Quality passes. The action release is blocked. Investigate shared control failures before deciding whether read-only operation remains safe.

All counts above are examples. Production approval requires the evidence listed in the [RTM](traceability.md).

---

[Next · Recovery](recovery.md)
