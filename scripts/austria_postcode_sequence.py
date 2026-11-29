#!/usr/bin/env python3
"""Read-only comparison of the canonical Austrian PLZ sequence with the EDM export.

The production sequence is already populated. This script intentionally does not
create, replace, reorder or change metadata in sequence.json. A difference between
the current source export and the committed inventory requires investigation and
an explicit, reviewed sequence update.
"""
from __future__ import annotations

import csv
import io
import json
import re
import urllib.request
from pathlib import Path

URL = (
    "https://www.edm.gv.at/edm_portal/redaList.do"
    "?6578706f7274=1&d-49520-e=1&seqCode=598c5vaxpkprtj&ubastyle_lang=de"
)
ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "data/austria/sequence.json"

request = urllib.request.Request(
    URL,
    headers={"User-Agent": "Wildwavestylez-Travel-PLZ-Inventory/1.0"},
)
with urllib.request.urlopen(request, timeout=60) as response:
    raw = response.read()

source_text = raw.decode("utf-8-sig")
try:
    dialect = csv.Sniffer().sniff(source_text[:8192], delimiters=";,\\t")
except csv.Error:
    dialect = csv.excel

codes: set[str] = set()
for row in csv.reader(io.StringIO(source_text), dialect):
    if not row:
        continue
    candidate = re.sub(r"[^0-9]", "", row[0].strip())
    if re.fullmatch(r"\\d{4}", candidate):
        codes.add(candidate)

source_sequence = sorted(codes, key=int)
if len(source_sequence) != 2234:
    raise SystemExit(
        f"Expected 2234 official EDM postcode rows, extracted {len(source_sequence)}; "
        "canonical inventory was not changed."
    )
if source_sequence[0] != "1010" or len(source_sequence) != len(set(source_sequence)):
    raise SystemExit(
        "Unexpected first postcode or duplicate values; canonical inventory was not changed."
    )

current = json.loads(TARGET.read_text(encoding="utf-8"))
current_sequence = current.get("sequence")

if current.get("country") != "Austria":
    raise SystemExit("Canonical file country is not Austria; no files were changed.")
if current.get("mode") != "production":
    raise SystemExit("Canonical sequence is not marked production; no files were changed.")
if current.get("count") != len(current_sequence or []):
    raise SystemExit("Canonical count does not match its sequence; no files were changed.")
if current_sequence != source_sequence:
    raise SystemExit(
        "EDM export differs from the committed production sequence. "
        "Review the differences and approve any update explicitly; no files were changed."
    )

print(
    f"Verified: {len(current_sequence)} Austrian PLZ match the current EDM export "
    f"({current_sequence[0]}–{current_sequence[-1]}). "
    "The production sequence was left unchanged."
)
