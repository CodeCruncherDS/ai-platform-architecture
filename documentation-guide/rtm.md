# Requirements Traceability Matrix (RTM)

[Documentation guide](README.md) · [Lifecycle and supporting documents](lifecycle.md)

**How do we know every approved requirement was delivered and verified?**

The RTM maps requirements to design, implementation, verification and release evidence. It supports forward tracing from a requirement to proof and reverse tracing from a changed component to affected promises.

## Ownership and timing

A business analyst or QA lead starts the matrix during requirements discovery. Engineers, testers and release owners maintain it through delivery and subsequent changes.

## What to include

### Identity and source

Assign a stable requirement ID, source, priority, owner, acceptance condition and approved revision. Retain superseded entries so historical releases remain auditable.

### Design and implementation

Link each requirement to relevant design sections, decisions, components, work items and implementation revisions. One requirement can span several components.

### Verification

Record test IDs, expected behavior, execution environment, actual outcome, evidence location and build tested. Include failure cases and non-functional requirements.

### Disposition

Show pending, passed, failed, blocked or waived status. A waiver needs a named approver, reason, expiry and follow-up. Keep it distinct from a passing result.

## Factors to consider before writing

| Decision | What to establish |
|---|---|
| What is the unit of verification? | Split compound requirements into independently testable obligations. Preserve IDs and revision history when requirements change. |
| Can evidence be traced in both directions? | Link each obligation to design, implementation, test and evidence. Start from a changed component and identify affected requirements in reverse. |
| What counts as accepted? | Separate planned coverage, executed results, unresolved defects and approved exceptions. Record environment, release ID, waiver expiry and accountable reviewer. |

### How the industry changes the document

- **Healthcare** — Trace an identified workflow hazard to its control, failure test and acceptance by the appropriate domain reviewer.
- **Retail and manufacturing** — Trace lot-history requirements to receiving, transformation and shipment tests. Separate software test evidence from the physical event records themselves.

**Evidence to bring to review** — An export showing missing links, stale test results, unresolved exceptions and the exact release being assessed.

[Industry guidance and source notes](industry-practices.md)

## Why it matters

A requirement may have a linked test that nobody has executed. Separating coverage from execution and acceptance stops teams from treating a complete spreadsheet as release approval. Reverse tracing also narrows regression testing after a change.

## Review question

Select a requirement at random. Can the reviewer reach evidence for the exact release, then trace the tested component back to every requirement it affects?

## Common mistake

Counting test links as successful verification inflates readiness. Track coverage, execution and pass rates separately.

## Illustrative matrix entry

| Requirement | Design | Verification | Evidence | Status |
|---|---|---|---|---|
| NFR-01 · Restore within 60 minutes | DR-01 §3 | TEST-08 · Timed restoration | Awaiting signed drill report | Pending |

If the recovery method changes, use the design reference to locate every dependent requirement and repeat its relevant verification.
