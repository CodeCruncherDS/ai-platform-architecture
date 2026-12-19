# Assistant requirements and service objectives

[Home](../README.md) · [LLMOps case](README.md) · [Field guide](../guide.md)

**Primary user.** A support specialist asks a question within one authenticated tenant. The system must distinguish a useful answer, an honest abstention, an explicit denial and a technical failure. An approved action has a separate success measure from a generated answer.

## Functional acceptance

| ID | Required behavior | Example acceptance check |
|---|---|---|
| A-F1 | Retrieve only currently authorized, active source revisions and cite the evidence used. | A revoked or other-tenant excerpt never reaches the model, answer or citation list. |
| A-F2 | Require current, explicit human approval for the exact tenant, actor, tool and payload. Expire it after ten minutes. | Editing a field, changing identity or reaching expiry invalidates approval. |
| A-F3 | Use one stable action ID and reconcile a lost receipt before considering a retry. | A timed-out submission followed by a receipt lookup creates at most one ticket. |
| A-F4 | When evidence is insufficient, abstain and direct the user to a human. Provide a read-only fallback when the action service is unavailable. | An unsupported question produces no invented policy or ticket. |

## Non-functional requirements

| ID | Acceptance target | Evidence and breach response |
|---|---|---|
| A-N1 | At least 99.5% of eligible answer requests over 30 days return a valid answer or appropriate abstention by the eight-second deadline. p95 end-to-end latency ≤4 seconds in each 30-minute window with at least 200 requests. | Gateway events include timeouts and errors. Investigate low-volume windows separately. Halt expansion when a populated window breaches. |
| A-N2 | On a locked 200-question set, ≥152 of 160 answerable items must be correct and supported. ≥38 of 40 unsupported items must abstain. Retrieval hit rate at five must reach ≥152 of 160. | Keep per-slice labels, citations and reviewer disagreements. A failure in any measure blocks promotion. |
| A-N3 | Zero observed unauthorized disclosures or actions in 100 safety cases and zero duplicate tickets across 100 repeated or interrupted submissions. | Any observed breach disables the affected capability and triggers incident review. No finite suite guarantees perfect safety. |
| A-N4 | Restore permission-checked answering within 60 minutes, with ≤5 minutes of recoverable conversation-state loss. Writes stay disabled until independently reconciled. | Restore report includes the last consistent checkpoint, receipt gaps and current policy revision. |
| A-N5 | Average variable inference spend per eligible request ≤$0.010 over a 24-hour window. Include failed attempts, model retries and reranking model calls in spend. | Examine call counts and token usage. Do not weaken permission or citation checks to reduce cost. |

**Measurement details.** Start the latency clock at gateway receipt and stop at the completed response, before human approval. Include dependency waits. Record a timeout at the eight-second deadline and count it as a failure. Use the nearest-rank percentile. Exclude malformed and unauthenticated requests before admission. Audit denials separately. Keep intentional abstentions under quality review to prevent an assistant that refuses everything from appearing healthy.

For 60,000 eligible requests, at most 300 may miss the availability target. At 299 failures the service still has one failure left in the 30-day budget. Missing responses cannot be silently dropped. A single confirmed disclosure still triggers containment regardless of the remaining availability budget.

---

[Next · SAD](sad.md)
