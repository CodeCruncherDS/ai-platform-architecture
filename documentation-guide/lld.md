# Low-Level Design (LLD)

[Documentation guide](README.md) · [Lifecycle and supporting documents](lifecycle.md)

**What exactly must the implementation do?**

The LLD translates a component or interface from the HLD into precise behavior. It lets independent developers and testers reach the same conclusion about valid inputs, state changes and failures.

## Ownership and timing

The implementing engineer drafts it before coding a significant interface. Consumers and QA review it alongside schema, protocol or persistence changes.

## What to include

### Interface contract

Specify operation names, types, required fields, units, allowed values, authorization context, version and error responses. Pair a valid input with a rejected one.

### State and consistency

Define keys, constraints, state transitions, transaction boundaries and who can write. Explain how two concurrent requests resolve a conflict.

### Failure semantics

Set timeouts, retry limits and duplicate handling. Specify how to distinguish a failed operation from a successful operation whose acknowledgment was lost.

### Compatibility and diagnostics

Describe migrations, old-client behavior, correlation IDs, redaction, metrics and the tests that prove compatibility.

## Factors to consider before writing

| Decision | What to establish |
|---|---|
| What makes two requests the same? | Define operation identity, key scope, retention, replay behavior and what happens when the payload changes. |
| Where can state become inconsistent? | Identify the last durable write, concurrency rules and how to recover after a lost acknowledgment. |
| What can change independently? | Specify field defaults, compatibility windows, migration order and expected responses for old clients. |

### How the industry changes the document

- **Payments** — Distinguish a declined payment from an unknown outcome. Document how to retrieve the first result before another attempt.
- **Retail** — Distinguish a repeated scan from two physical units. Specify unit of measure, lot identifiers and correction events.

**Evidence to bring to review** — A request and response pair, a state transition table and tests for duplicates, timeouts and incompatible versions.

[Industry guidance and source notes](industry-practices.md)

## Why it matters

A vague instruction such as “retry on timeout” can duplicate an external effect. A precise design states whether to query the original operation, retry under the same identity or escalate uncertainty.

## Review question

Can two implementers independently produce compatible behavior for a duplicate request, an invalid field and a crash between writing and acknowledging?

## Common mistake

Repeating source code makes the document stale. Preserve contracts, invariants and failure behavior, and link implementation-specific details to versioned code.
