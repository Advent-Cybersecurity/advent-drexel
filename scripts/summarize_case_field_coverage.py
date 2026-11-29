"""Summarize the purposive Drexel case ledger; reads JSON and runs no models."""

import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
LEDGER = "closest-case-claim-ledger-2026-11-26.json"
EXTRACTIONS = [
    "selected-case-extraction-2026-11-27.json",
    "live-update-case-extraction-2026-11-27.json",
    "revision-placement-case-extraction-2026-11-27.json",
    "remaining-case-extraction-2026-11-28.json",
]
FIELDS = [
    "model_placement",
    "model_to_code_authorship",
    "response_to_artifact_lineage",
    "code_activation",
    "process_continuity",
    "two_distinct_active_revisions",
    "remote_result_after_each_revision",
    "defender_telemetry",
]
STATUSES = ["documented", "reported", "mechanism", "not_reported", "outside_scope"]


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def main():
    ledger_ids = {case["id"] for case in load(LEDGER)["cases"]}
    if len(ledger_ids) != 31:
        raise ValueError("Ledger coverage changed; review the denominator")

    extracted = {}
    for name in EXTRACTIONS:
        record = load(name)
        for case in record["cases"]:
            case_id = case["id"]
            if case_id in extracted:
                raise ValueError(f"Duplicate extraction: {case_id}")
            if "field_status" in case:
                status = dict(zip(record["field_order"], case["field_status"], strict=True))
            else:
                status = {field: value["status"] for field, value in case["fields"].items()}
            if set(status) != set(FIELDS) or set(status.values()) - set(STATUSES):
                raise ValueError(f"Unexpected fields or status: {case_id}")
            extracted[case_id] = status

    missing = sorted(ledger_ids - extracted.keys())
    if missing:
        raise ValueError(f"Unextracted ledger cases: {missing}")

    counts = {}
    for field in FIELDS:
        raw = Counter(extracted[case_id][field] for case_id in ledger_ids)
        counts[field] = {status: raw[status] for status in STATUSES}

    result = {
        "as_of": "2026-11-28",
        "population": "31 purposively selected closest component cases; not a prevalence sample",
        "ledger": LEDGER,
        "extractions": EXTRACTIONS,
        "case_count": len(ledger_ids),
        "additional_extracted_cases_excluded": sorted(extracted.keys() - ledger_ids),
        "field_status_counts": counts,
        "interpretation": "A status in one field does not establish a joined per-case chain. Not reported means no inspected public evidence, not that an event did not happen.",
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
