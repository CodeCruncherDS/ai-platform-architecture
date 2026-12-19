# Runbook · A market has no valid forecast at 05:20 UTC

[Home](../README.md) · [MLOps case](README.md) · [Field guide](../guide.md)

**Impact.** Buyers have 40 minutes until planning. The dashboard shows 69,993 rows for market B instead of 70,000. Treat a contained late market as high priority. Escalate immediately to the incident commander for any incorrect visible forecast, unintended access or multi-market outage.

## First five minutes

1. Confirm the planning date, affected market, manifest ID and last successful commit. Read the serving view as a market-scoped user. Preserve the relevant logs.
2. Pause publication for B. Leave A and C running if their own checks pass. Tell planners how to identify the last confirmed date.
3. Compare the frozen roster with staged keys. Seven missing rows might indicate one missing pair across seven horizons. Count and identify the actual mismatches before choosing a fix.

## Diagnose before replay

| Observation | Action | Stop if |
|---|---|---|
| Roster or source revision missing | Engage the data steward. Request a corrected revision and a fresh validation report. | The input is unapproved or arrived after cutoff without an exception. |
| Expected keys exist but one partition failed | Recompute only that partition with the same pinned release. Validate the full batch afterward. | Input, model or feature revision changed. |
| Commit request timed out | Compare ledger key, batch and digest with the intended output. An exact match means success. | A different batch already owns the date. Escalate for controlled correction. |
| Bad output is already visible | Halt downstream exports. Record who consumed it. Use an approved revision to restore the last complete pointer, with the true date. | Buyer impact remains unknown or the previous version is unsafe. |
| Ledger unavailable across markets | Invoke the [DR plan](recovery.md) and fence writers. | The former writer can still publish. |

## Deadline and communication

At 05:30, compare remaining runtime with the deadline. If validation cannot finish safely, tell buyers to use their manual fallback. At 06:00 mark a missed market-day and expose the prior version as stale or unavailable. Never manufacture seven zero rows to pass the check.

> Market B's forecast is delayed while we validate missing product records. Markets A and C are unaffected. Use the date shown in the planning view. We will update you at 05:45 UTC.

Only use that example after verifying A and C. Update every 15 minutes until the planning owner accepts the state.

## Exit criteria

Confirm 70,000 distinct expected keys, one ledger pointer, the correct forecast origin, a successful buyer read and no duplicate notification. Record the actual completion time, input revision and downstream correction. Add the failure as a regression test and assign follow-up ownership.

---

[Next · Traceability](traceability.md)
