# Architecture Decision Record (ADR)

[Documentation guide](README.md) · [Lifecycle and supporting documents](lifecycle.md)

**Why was one option selected?**

An ADR records one consequential choice and the circumstances that made it reasonable. The collection forms a decision history. It is particularly useful when changing direction later would be expensive or affect several teams.

## Ownership and timing

The decision proposer drafts it while options are still open. The responsible decision owner records acceptance, rejection or deferral.

## What to include

### Identity and status

Use a stable ID, a title stating the choice, date, owner, decision status and related records. A proposed option has no approval authority.

### Context and drivers

Describe the constraint, relevant measurements, uncertainty and consequences of doing nothing. Identify the most important evaluation criteria.

### Alternatives and rationale

Compare feasible options under the same workload, cost horizon, risk tolerance and staffing assumptions. Explain which criterion determined the choice.

### Consequences and review

Record the benefits, disadvantages, mitigation, operational obligations and trigger for reconsideration. Link affected designs and tests.

## Factors to consider before writing

| Decision | What to establish |
|---|---|
| Is the decision consequential? | Prioritize costly reversals, shared interfaces and changes to data ownership. Keep routine implementation notes close to the code. |
| Is the comparison fair? | Hold volume, reliability, time horizon and staffing constant. Include the current approach and cite measurements for disputed assumptions. |
| When should the choice change? | State the strongest downside, owner, mitigation and measurable condition for reopening the decision. |

### How the industry changes the document

- **Healthcare** — Compare centralized access and locally cached records using freshness, downtime availability and reconciliation effort.
- **SaaS** — Compare shared and isolated tenant infrastructure on support cost, fault containment and migration difficulty.

**Evidence to bring to review** — A dated recommendation, alternatives table, decision owner and record of any superseded choice.

[Industry guidance and source notes](industry-practices.md)

## Why it matters

An ADR prevents future teams from discarding a locally sensible decision because its original constraint is invisible. It also makes it easier to reverse a choice when the evidence changes.

## Review question

Could a reviewer identify the strongest rejected option and the new information that would make it preferable?

## Common mistake

Rewriting an accepted record erases decision history. Preserve its reasoning and link a replacement record that explicitly supersedes it.
