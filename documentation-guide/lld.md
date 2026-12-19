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

## Why it matters

A vague instruction such as “retry on timeout” can duplicate an external effect. A precise design states whether to query the original operation, retry under the same identity or escalate uncertainty.

## Review question

Can two implementers independently produce compatible behavior for a duplicate request, an invalid field and a crash between writing and acknowledging?

## Common mistake

Repeating source code makes the document stale. Preserve contracts, invariants and failure behavior, and link implementation-specific details to versioned code.
