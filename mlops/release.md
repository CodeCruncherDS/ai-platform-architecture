# Release and validation · From candidate to buyer

[Home](../README.md) · [MLOps case](README.md) · [Field guide](../guide.md)

**Release unit.** A reviewed manifest binds source revision, dependency image, feature definition, input contract, model version, evaluation set and publication policy. A retraining event only creates a candidate. A production approver must promote it.

## Validation plan and model card

The model predicts daily units over seven horizons for active store–SKU pairs. Use last week's matching weekday as the initial baseline. Do not treat the forecast as an ordering instruction. Flag new products, stockouts and unusually low-volume series for analyst review. Measure bias by market and horizon alongside WAPE so systematic under-forecasting is visible.

| Stage | Test and evidence to retain | Who can stop the release? |
|---|---|---|
| Pull request | Unit tests for availability cutoffs, feature transformations, missing keys, zeros and schema compatibility. Record source revision and test report. | Reviewing engineer |
| Staging | Replay four untouched weekly folds, perform three capacity runs and verify regional access denials. Retain aggregate errors and worst market. | ML lead and data steward |
| Failure rehearsal | Inject a missing market, duplicate writers, an interrupted commit and a region outage. Retain ledger history, elapsed times and restored checksums. | On-call lead |
| User acceptance | A planner retrieves a fresh market, spots the stale market, identifies its date and rejects a mixed-date export. Retain the acceptance note. | Planning owner |
| Production readiness | Match actual identities, versions, access grants and alerts to the SAD. Attach a rollback rehearsal, support rota, exceptions and approval. | Release owner |

## Example decision

A candidate on the same evaluation window improves pooled WAPE from 20% to 18%. Market A improves from 20% to 17%, B from 24% to 19% and C regresses from 16% to 18%. With equal total actuals, these slices produce the stated pooled values. **Hold the candidate** because market C exceeds the one-point regression limit. Keep the approved version live and examine C's stockout and launch slices.

## Rollout and rollback

1. In staging, use masked snapshots. Build once and verify the same artifact identity at each promotion. Require all blocking [traceability rows](traceability.md) to have environment evidence.
2. Shadow all three markets for seven planning days without changing buyer views. Compare completeness and elapsed time. Wait for the last seven-day horizon to mature before judging quality.
3. Enable market A for seven successful cycles. Expand only after that cohort's outcomes mature, the quality rule holds and buyers approve. Then enable B and C with separate publication checks.
4. Halt expansion on a missed deadline, conflicting pointer, material quality regression or access violation. Freeze affected jobs. Restore the last approved manifest for subsequent runs. For a bad published batch, use the [correction procedure](runbook.md) and notify downstream consumers.
5. For the first 14 days after full rollout, review freshness each morning and matured errors each week. Transfer ownership when the last cohort has at least seven fully observed forecast origins, no open critical incident and a named primary and backup operator. Extend support if actuals arrive late.

**Current status.** This is a proposed release plan. No staging, user acceptance, security approval or production rollout is claimed.

---

[Next · Recovery](recovery.md)
