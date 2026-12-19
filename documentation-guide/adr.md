# Architecture Decision Record (ADR): Enterprise Reference

[Guide index](README.md) · [SAD](sad.md) · [HLD](hld.md)

## 1. Purpose and decision scope

An ADR records one consequential architecture decision, the context that made it necessary, alternatives considered, rationale, consequences, risks and review conditions. It preserves why the system took its present shape so future teams can maintain it, challenge it with new evidence and avoid reopening settled questions without cause.

Use ADRs for choices with meaningful lifecycle impact: system boundaries, data ownership, integration style, identity, storage, consistency, reliability, model/provider route, deployment, security controls, vendor dependency, build-versus-buy or migration strategy. A routine reversible code choice generally belongs in code review. Do not use an ADR to disguise an unresolved decision: mark it Proposed and name the decision owner and due date.

An ADR complements the SAD/HLD. It does not replace an architecture view, security assessment, risk acceptance, requirements, procurement approval or implementation specification. The ADR captures the choice and links to the artifacts that implement and validate it.

## 2. Lifecycle and governance

Recommended status values: **Proposed**, **Accepted**, **Rejected**, **Deferred**, **Superseded**, **Withdrawn**. Record status transitions with dates and approvers. Keep accepted and superseded records immutable except for corrections; create a new ADR to change a decision. Link the replacement to the prior record.

The author proposes; accountable architecture authority accepts; affected service, security, data, finance, operations and product owners review according to impact. A risk acceptance must be made by the authorized risk owner, not implied by architecture approval. State any conditions, exceptions, expiry or review trigger. Store ADRs near the system and link them from code, diagrams and delivery tickets where practical.

## 3. Writing the decision

**Title:** state the decision as a short affirmative sentence, e.g. “Use durable asynchronous intake for non-interactive scoring.” Avoid a vague topic title.

**Context:** explain the forces that make a choice necessary: business outcome, workload, constraints, existing systems, relevant NFRs, assumptions, deadlines, security/privacy concerns and consequences of doing nothing. Separate known facts from assumptions; cite evidence and give each key assumption an owner.

**Decision:** state the selected approach precisely enough to constrain design. Include scope and exceptions. “Use cloud” is not a decision; “persist requests in an owned queue before returning accepted, with a defined expiry and duplicate-safe consumer” is more actionable.

**Alternatives:** include feasible options, including status quo and staged approaches when appropriate. Describe why each is viable or unsuitable. Compare on common criteria and equivalent workload assumptions: functional fit, latency, resilience, security, privacy, operational skill, cost across the chosen horizon, delivery time, reversibility, supplier dependency and exit. Explain uncertainty instead of inventing precise scores.

**Consequences:** capture benefits and obligations: new components, operational work, contracts, cost, staffing, migration, test burden, limitations, user impact, failure modes and follow-up work. Include positive and negative outcomes.

**Risks and controls:** list remaining risks, likelihood/impact if used by the organization, early signals, mitigations, owner, due date and risk acceptance authority. Link threat model, privacy assessment, controls and residual-risk record.

**Verification:** define how the decision’s intended benefits and constraints will be checked, who owns evidence, and when the decision is revisited. An accepted choice should be falsifiable through measurable outcomes or explicit design conformance.

## 4. Comparison method

Use a short table with decision-relevant criteria. State relative importance before scoring when scores are used, and mark low-confidence inputs. Avoid false precision and universal “best” rankings. A high score must have evidence or explicit judgment, not just a number.

| Criterion | Option A | Option B | Evidence / confidence |
|---|---|---|---|
| User / workflow fit |  |  |  |
| NFR impact |  |  |  |
| Security, privacy, control |  |  |  |
| Delivery effort and skills |  |  |  |
| Full lifecycle cost / exit |  |  |  |
| Reversibility / lock-in |  |  |  |
| Failure modes and support |  |  |  |

If two choices meet requirements, consider reversibility and cost of change. A one-way decision deserves broader review and more evidence than a cheap-to-reverse implementation detail.

## 5. Template

```markdown
# ADR-NNN: <Decision stated affirmatively>
- Status: Proposed | Accepted | Rejected | Deferred | Superseded | Withdrawn
- Date / owner / decision authority:
- Reviewers:
- Related requirements, SAD/HLD, risks and ADRs:
- Scope and affected releases:

## Context
<Problem, forces, constraints, facts, assumptions and evidence>

## Decision
<Choice, scope, exceptions and decision owner>

## Alternatives considered
| Option | Benefits | Drawbacks / risks | Cost / confidence |
|---|---|---|---|

## Rationale
<Why this choice best fits the stated criteria>

## Consequences
<Positive, negative, operational, security, delivery and migration effects>

## Risks, controls and accepted exceptions
<Owner, mitigation, expiry or review trigger>

## Verification and revisit triggers
<Conformance checks, outcome measures and conditions for reconsideration>

## References
<Source evidence, contracts, diagrams and supporting analysis>
```

## 6. Worked example (illustrative)

**Context:** a fictional internal batch scoring capability must accept work during intermittent model endpoint outages. Callers do not require an immediate score. A synchronous design would couple caller availability to inference and make client retries risky. Workload volume and maximum acceptable queue age are assumptions requiring validation.

**Options:** synchronous request/response; durable queue with worker; scheduled file batch. **Decision:** use durable asynchronous intake, acknowledging only after the request and idempotency key are durably stored. A worker records model version and terminal status; callers poll for the result. A queue-age limit and safe expiry prevent stale results from being treated as current.

**Consequences:** improves decoupling but adds queue operations, status storage, replay governance and lag monitoring. Consumers must handle duplicate delivery. User experience changes to pending status. Validate peak sizing, expiry, idempotency and outage recovery in a resilience test. Revisit if user interaction becomes latency-critical or volume makes cost unacceptable. This example is not a recommendation for a specific workload.

## 7. Review and anti-patterns

Review whether the choice is unambiguous; context distinguishes evidence from assumptions; alternatives are genuinely feasible; criteria match requirements; trade-offs and operating obligations are disclosed; residual risk has an authorized owner; implementation and evidence are linked; and revisit triggers are meaningful.

Avoid: recording an implementation detail with no lasting consequence; declaring a decision without alternatives or rationale; retrospective ADRs that hide the actual sequence; changing an accepted record in place; scoring alternatives with unsupported precision; using “standard practice” as evidence; omitting cost of migration and exit; or assuming approval means compliance.

## 8. Domain prompts

- **Financial services:** reversibility, control owner, reconciliation, service-provider concentration, change windows and evidence expected by operational risk.
- **Healthcare:** safety review, downtime workflow, data use, patient impact and clinical authority.
- **Retail:** peak season constraints, supplier participation, inventory consistency and event replay.
- **AI/LLM:** model/provider selection, data retention, evaluation limitations, tool authority, human approval, traceability, fallback and cost limits.

These prompts identify reviewers and trade-offs; verify applicability locally.

## Further reading

- [AWS Prescriptive Guidance: ADR process](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html)
- [Microsoft Azure Well-Architected Framework](https://learn.microsoft.com/azure/well-architected/)
