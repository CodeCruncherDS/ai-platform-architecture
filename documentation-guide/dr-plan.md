# Disaster Recovery Plan (DR Plan)

[Documentation guide](README.md) · [Lifecycle and supporting documents](lifecycle.md)

**How can service be restored after a major disruption?**

The DR plan defines how to regain a minimum acceptable service after loss of critical infrastructure, data or dependencies. Business continuity planning also addresses how people continue essential work while recovery proceeds.

## Ownership and timing

Business owners define tolerable interruption and loss. Operations and system owners design recovery before launch and retest after major architectural changes.

## What to include

### Impact and invocation

Rank critical services, define when to declare a disaster, who may invoke recovery, how to communicate and which manual alternatives are available.

### Recovery objectives

Recovery time objective (RTO) sets the target maximum time to restore a defined service. Recovery point objective (RPO) sets the tolerable loss of data measured in time. Define both for each critical state.

### Recovery sequence

List dependencies in restore order. Identify usable copies, access prerequisites, how to stop conflicting writers, how to reconcile missing changes and when users can return.

### Validation and failback

Specify integrity checks, user acceptance, criteria for returning to the original environment, decision owners and evidence from timed exercises.

## Why it matters

A disruption at 10:00 with a last usable recovery point at 09:42 and verified service at 10:35 gives a 35-minute recovery and an 18-minute data gap. A 60-minute RTO passes while a 15-minute RPO fails. The two objectives require separate evidence.

## Review question

Can the team recover when normal access, communications or the primary location are unavailable? Has it demonstrated both objectives during a drill?

## Common mistake

A scheduled backup provides little evidence of restore readiness until a team tests integrity, access, restoration time and reconciliation.
