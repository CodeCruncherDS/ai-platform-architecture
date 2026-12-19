# Total cost of ownership · Batch forecasting

[Home](../README.md) · [MLOps case](README.md) · [Field guide](../guide.md)

**Question.** How much should the planning team budget for a complete market forecast? This worksheet uses fictional USD rates, a 365-day year, 52 training cycles and three daily market runs. Replace the figures with a measured pilot and dated supplier quotes before budgeting.

| Driver | Illustrative basis | Annual USD |
|---|---|---:|
| Regional scoring and validation | 3 × 365 × $12 per market batch | 13,140 |
| Shared model training | 52 × $85 per weekly run | 4,420 |
| Storage, queries and transfers | 12 × $180 | 2,160 |
| Logging and orchestration | 12 × $120 | 1,440 |
| Backup storage and recovery capacity | 12 × $180 | 2,160 |
| Support labor | 12 × 20 hours × $50 | 12,000 |
| **Recurring total** | | **35,320** |
| Initial engineering and migration | 120 hours × $50 | 6,000 |
| **Year one** | | **41,320** |

At 1,095 successful market-days, recurring cost is **$32.26 per market-day**. Including setup, the first year costs **$37.74 per market-day**. If some deliveries miss the objective, divide the same spend by the smaller count of on-time, valid deliveries. A retry consumes compute even if it never becomes visible.

## Sensitivity and recommendation

- A 50% increase in batch cost adds $6,570 per year. First-year spend becomes $47,890. Measure skewed partitions and unnecessary rescoring before buying more capacity.
- Ten additional support hours per month add $6,000 per year. Automation that saves those hours warrants investigation if it preserves recovery guarantees.
- Compare any online alternative using the same deadline, complete export, recovery objectives and staffing. A low per-request price does not price the work of guaranteeing a complete forecast.

Rates bundle compute and platform charges per job. The model assumes unchanged retention, staffing and training frequency. It excludes taxes, enterprise discounts, unplanned major incidents and the retailer's existing source systems. Finance owns the rate refresh. Platform engineering reports failed runs, data scanned, compute time and cost per accepted delivery monthly.

[Recalculate base and sensitivity cases](../examples/README.md)

---

[Next · Release](release.md)
