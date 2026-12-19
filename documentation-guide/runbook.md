# Operational Runbook

[Documentation guide](README.md) · [Lifecycle and supporting documents](lifecycle.md)

**What should an operator do when a specific symptom appears?**

A runbook is an executable procedure for a recurring task or recognizable production symptom. It translates operational knowledge into ordered actions, decision points and safe stopping conditions.

## Ownership and timing

A service engineer drafts it with the on-call team before production. Update it after incidents, tooling changes and rehearsals by new operators.

## What to include

### Entry conditions

Start with the alert name, impact, affected population, severity, required access and the situations in which the procedure must stop.

### Diagnosis

List safe checks in order. For each one describe the expected observation, what a different result implies and where the operator should go next.

### Containment and remediation

Identify the least disruptive action, authorization requirements, rollback conditions and when to escalate. Link to approved tooling without embedding secrets.

### Exit and communication

Verify the user-visible outcome and data consistency. State the update cadence, escalation role, evidence to preserve and closure conditions.

## Factors to consider before writing

| Decision | What to establish |
|---|---|
| Can the operator recognize the incident? | Include the actual alert wording, impact checks, required access, escalation role and a backup route if normal tools fail. |
| Which actions are reversible? | Order read-only observations before changes. For each step give the expected result, next branch and condition for stopping. |
| How will recovery be proved? | Check the user journey and downstream consistency. Assign an update cadence and identify evidence that must be preserved. |

### How the industry changes the document

- **Payments** — A timeout may hide a completed transfer. Check the authoritative receipt and escalate uncertainty before permitting replay.
- **Manufacturing** — For delayed production events, verify sequence numbers and lot records. Escalate any proposed physical intervention to authorized site staff.

**Evidence to bring to review** — A rehearsal by a new operator with timestamps, observed errors and updated escalation details.

[Industry guidance and source notes](industry-practices.md)

## Why it matters

During an incident an operator may know only the symptom. A decision table can prevent unsafe retries by asking whether an earlier operation already completed before allowing another attempt.

## Review question

Can someone outside the development team follow it during a rehearsal, recognize an unexpected state and safely stop?

## Common mistake

A list of commands without expected results leaves the operator guessing. Include observable checks and escalation criteria. Link to the DR plan when ordinary remediation is insufficient.
