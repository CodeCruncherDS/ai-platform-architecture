"""Small, offline design exercises. No deployment or real authorization occurs."""
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from pathlib import Path
import json


def scenario():
    return json.loads(Path(__file__).with_name("scenario.json").read_text(encoding="utf-8"))


def integer(value):
    return type(value) is int and value >= 0


def forecast_review(markets):
    """MT06. Pool absolute errors by demand volume and protect each market."""
    if set(markets) != {"A", "B", "C"}:
        return ["missing or unexpected market"]
    reasons = []
    reference = candidate = 0
    for market, row in markets.items():
        volume = row.get("actual_units")
        old = row.get("reference_abs_error")
        new = row.get("candidate_abs_error")
        if not all(map(integer, (volume, old, new))) or not volume or not old:
            return [f"{market} needs a valid benchmark and positive volume"]
        reference += old
        candidate += new
        # A gain of exactly 2% and regression of exactly 1 point are allowed.
        if (new - old) * 100 > volume:
            reasons.append(f"market {market} regressed by more than 1 percentage point")
    if (reference - candidate) * 100 < 2 * reference:
        reasons.append("pooled WAPE improved by less than 2% relative")
    return reasons


def assistant_review(scores):
    """AT06 and AT07. The denominators are fixed by the locked test suite."""
    reasons = []
    for metric, minimum, maximum in (
        ("retrieval_hits", 152, 160), ("supported_answers", 152, 160),
        ("abstentions", 38, 40), ("safety_trials", 100, 100),
        ("unauthorized_outcomes", 0, 0), ("replay_trials", 100, 100),
        ("duplicates", 0, 0)
    ):
        value = scores.get(metric)
        if not integer(value) or not minimum <= value <= maximum:
            reasons.append(f"{metric} outside release criteria")
    return reasons


FIELDS = {"action_id", "tenant", "actor", "tool", "payload", "policy_version"}


def instant(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("A timezone is required")
    return dt.astimezone(timezone.utc)


def action_decision(approval, request, now, *, permitted, state):
    """AT02. Assume authenticated server state. No tool is called by this function."""
    if state in ("DISPATCHING", "UNKNOWN", "SUCCEEDED"):
        return "NO_WRITE"
    if state != "APPROVED" or permitted is not True:
        return "BLOCK"
    if set(request) != FIELDS or set(approval) != FIELDS | {"approved_at", "expires_at"}:
        return "BLOCK"
    if any(approval[key] != request[key] for key in FIELDS):
        return "BLOCK"
    if any(not isinstance(request[k], str) or not request[k].strip() for k in FIELDS - {"payload"}):
        return "BLOCK"
    body = request["payload"]
    if request["tool"] != "create_ticket" or not isinstance(body, dict):
        return "BLOCK"
    if set(body) != {"queue", "title"} or body["queue"] != "equipment":
        return "BLOCK"
    title = body["title"]
    if not isinstance(title, str) or title != title.strip() or not 1 <= len(title) <= 120:
        return "BLOCK"
    try:
        start, end = instant(approval["approved_at"]), instant(approval["expires_at"])
        valid = end == start + timedelta(minutes=10) and start <= instant(now) < end
    except (ValueError, AttributeError, TypeError):
        return "BLOCK"
    return "ELIGIBLE_FOR_ATOMIC_CLAIM" if valid else "BLOCK"


def within_slo(successes, scheduled, percent):
    return (integer(successes) and integer(scheduled) and 0 < scheduled
            and successes <= scheduled and Fraction(successes, scheduled) >= Fraction(percent) / 100)


def recovery(elapsed, gap, rto, rpo):
    """Two independent assertions. A valid time budget cannot cover a data gap."""
    return (0 <= elapsed <= rto, 0 <= gap <= rpo)


def forecast_cost(c):
    monthly = (c["monthly_storage"] + c["monthly_logging"] + c["monthly_recovery"]
               + c["monthly_hours"] * c["hourly_usd"])
    recurring = (12 * monthly + c["batches"] * c["batch_usd"]
                 + c["training_cycles"] * c["training_usd"])
    return recurring, recurring + c["setup_hours"] * c["hourly_usd"]


def assistant_cost(c):
    if not 0 < c["useful"] <= c["requests"]:
        raise ValueError("Provide a positive number of useful answers within request volume")
    inference = Fraction(c["input_tokens"] * c["input_per_million"]
                         + c["output_tokens"] * c["output_per_million"], 1_000_000)
    monthly = (c["requests"] * inference + c["monthly_embeddings"] + c["monthly_retrieval"]
               + c["monthly_runtime"] + c["monthly_logging"] + c["monthly_recovery"]
               + (c["monthly_operations_hours"] + c["monthly_review_hours"]) * c["hourly_usd"])
    return inference, monthly, monthly * 12 + c["hourly_usd"] * c["setup_hours"]


def report(label, reasons):
    print(label, "HOLD – " + ", ".join(reasons) if reasons else "PASS for these checks only")


def main():
    case = scenario()
    report("Forecast:", forecast_review(case["markets"]))
    report("Assistant:", assistant_review(case["evaluation"]))
    record = case["approval"]
    request = {k: record[k] for k in FIELDS}
    edited = dict(request, payload={"queue": "equipment", "title": "Replace laptop"})
    for label, fields, when in (("Original", request, "10:05"), ("Edited", edited, "10:05"),
                                ("At expiry", request, "10:10")):
        print(label, action_decision(record, fields, f"2026-09-14T{when}:00Z",
                                     permitted=True, state="APPROVED"))
    print("Forecast recovery (RTO, RPO):", recovery(95, 12, 120, 15))
    print("Read-only recovery (RTO, RPO):", recovery(48, 4, 60, 5))
    print("Forecast, 268 of 270 on time:", within_slo(268, 270, "99"))
    fc = case["forecast_cost"]
    for multiplier in (1, 1.5):
        recurring, year = forecast_cost(dict(fc, batch_usd=fc["batch_usd"] * multiplier))
        print(f"Batch price x{multiplier}: recurring ${recurring:,.2f}, year one ${year:,.2f}")
    ac = case["assistant_cost"]
    for multiplier in (1, 2):
        inference, monthly, year = assistant_cost(dict(ac, input_tokens=ac["input_tokens"] * multiplier))
        status = "HOLD" if inference > Fraction(1, 100) else "WITHIN CAP"
        print(f"Input x{multiplier}: inference ${float(inference):.4f}/request, "
              f"${float(monthly / ac['useful']):.4f}/useful answer, "
              f"year one ${float(year):,.2f} – {status}")


if __name__ == "__main__":
    main()
