#!/usr/bin/env python3
"""Build the Austrian database viewer index from canonical GitHub JSON records."""
# Regenerated on every Austrian record or sequence change.
# Index values are copied directly from each record's canonical metadata.
# Sequence order is preserved for stable viewer pagination.
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "austria"
sequence_data = json.loads((DATA / "sequence.json").read_text(encoding="utf-8"))
sequence = sequence_data.get("sequence")
if not isinstance(sequence, list) or sequence_data.get("count") != len(sequence):
    raise SystemExit("Invalid Austria sequence.json count or sequence.")

records = []
seen = set()
for postcode in sequence:
    if not isinstance(postcode, str) or len(postcode) != 4 or not postcode.isdigit():
        raise SystemExit(f"Invalid Austrian postcode in sequence: {postcode!r}")
    if postcode in seen:
        raise SystemExit(f"Duplicate Austrian postcode in sequence: {postcode}")
    seen.add(postcode)
    path = DATA / "records" / f"{postcode}.json"
    if not path.is_file():
        raise SystemExit(f"Missing Austrian record: {path}")
    record = json.loads(path.read_text(encoding="utf-8"))
    if record.get("postcode") != postcode:
        raise SystemExit(f"Postcode mismatch in {path}")
    status = record.get("status")
    if status not in {"placeholder", "validated", "published"}:
        raise SystemExit(f"Invalid status in {path}: {status!r}")
    city = record.get("city")
    if city is not None and not isinstance(city, str):
        raise SystemExit(f"Invalid city in {path}: {city!r}")
    records.append({"postcode": postcode, "city": city, "status": status})

record_files = {p.stem for p in (DATA / "records").glob("*.json")}
if record_files != seen:
    missing = sorted(seen - record_files)
    extra = sorted(record_files - seen)
    raise SystemExit(f"Record inventory mismatch; missing={missing[:10]}, extra={extra[:10]}")

index = {
    "country": "AT",
    "source_of_truth": "data/austria/records/{postcode}.json",
    "sequence": "data/austria/sequence.json",
    "count": len(records),
    "records": records,
}
target = DATA / "database_index.json"
target.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Built {target.relative_to(ROOT)}: {len(records)} records, {sum(bool(r['city']) for r in records)} with city.")
