# Release review lab

[Home](../README.md) · [Forecast decision](../mlops/release.md) · [Assistant decision](../llmops/release.md)

Run the examples offline with Python 3.10+ using the repository root as your working directory. They have no third-party dependencies. All amounts and case counts are synthetic.

```sh
python3 examples/review.py
python3 -m unittest discover -s examples -v
```

Inspect the [inputs](scenario.json), [calculation and policy examples](review.py) and [tests](test_review.py). The command prints release decisions and what-if costs. An initial **HOLD** is expected. A successful unit test means the rule produced its expected result.

## Three short exercises

1. **Forecast quality.** The default candidate improves average error but regresses in market C. In a working copy change C's `candidate_abs_error` from 1,800 to 1,700. Exactly one percentage point of regression is allowed, and the pooled improvement still passes. Try changing actual units to zero. That needs manual review.
2. **Action authority.** Change `unauthorized_outcomes` from 1 to 0 and rerun. The aggregate fixture now clears the sample checks. The separate edited action and exact-expiry action remain blocked. A passing quality report never grants authority to submit a ticket.
3. **Cost.** The program doubles input tokens in memory. Compare the resulting per-request amount with A-N5. Reduce the context and decide what retrieval tests you would repeat before accepting the savings.

Restore the supplied fixture before running regression tests against the published sample. Keep a copy if you want to compare scenarios.

## Boundaries

The example compares aggregate counts from a hypothetical evaluator. It does not evaluate an LLM, train a model or verify the underlying dataset. The in-memory approval predicate illustrates preconditions for a transaction. It provides no authentication, live authorization, durable replay protection or provider guarantees. See the [full contract](../llmops/lld.md). An SLO calculation is a formula check, not a measurement of service reliability.
