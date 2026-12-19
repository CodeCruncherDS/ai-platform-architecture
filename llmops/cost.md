# Total cost of ownership · Cost per useful answer

[Home](../README.md) · [LLMOps case](README.md) · [Field guide](../guide.md)

**Question.** What does the support team pay for an answer a specialist can use? Model tokens are one part of that number. All rates are fictional USD examples, independent of vendor prices. Assume 60,000 requests per month and 48,000 verified useful answers for the unit-cost scenario.

| Monthly driver | Assumption | USD |
|---|---|---:|
| Input tokens | 60,000 × 2,000 tokens × $2 per million | 240 |
| Output tokens | 60,000 × 400 tokens × $8 per million | 192 |
| Index embeddings | 30 million tokens × $0.10 per million | 3 |
| Retrieval and index storage | Fixed allowance | 220 |
| Runtime, database and queues | Fixed allowance | 240 |
| Observability and audit retention | Fixed allowance | 105 |
| Backup and recovery capacity | Fixed allowance | 120 |
| Operations | 24 hours × $50 | 1,200 |
| Evaluation and review | 8 hours × $50 | 400 |
| **Monthly recurring total** | | **2,720** |

Initial build and integration cost 160 hours × $50 = $8,000. Annual operations cost $32,640. **First-year TCO is $40,640.**

## Interpret the denominators

- **Inference cost per request** is $432 / 60,000 = $0.0072. The example averages include retries. Any separate reranker inference fee must be added. Compare the actual daily ratio with A-N5.
- **Recurring cost per useful answer** is $2,720 / 48,000 = $0.0567, rounded. Define useful as a supported answer accepted by the specialist. Count unique completed outcomes, exclude duplicates and report appropriate abstentions separately.
- At 36,000 useful answers with unchanged spend the ratio rises to $0.0756. A cheaper model can increase cost per useful outcome if quality falls.

## Sensitivity and budget response

Doubling input context to 4,000 tokens adds $240 each month. Inference rises to $0.0112 per request, above the proposed $0.010 limit. First-year cost rises to $43,520. Compare retrieval thresholds, duplicate context removal and a shorter prompt on the locked evaluation set before expanding traffic.

The worksheet excludes taxes, discounts, provider incident fees and existing support-desk licenses. It assumes fixed traffic, staffing and retrieval capacity. Finance owns rate validation. The platform team reports per-release tokens, support effort, outcome rates and cost each month.

[Recalculate the examples](../examples/README.md)

---

[Next · Release](release.md)
