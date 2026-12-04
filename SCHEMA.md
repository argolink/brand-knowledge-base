# Data schema

All JSONL records contain stable `id` fields. `source_ids` refer to sources.jsonl; guide `evidence_ids` refer to evidence.jsonl; entity relations use subject_id/object_id.

- `entities`: 7 records.
- `buying_guides`: 13 records.
- `sources`: 65 records.
- `evidence`: 12 records.
- `conflicts`: 2 records.
- `relations`: 6 records.
- `articles`: 57 records.
- `offerings`: 3 records.
- `faq`: 10 records.
- `documents`: 4 records.

Dates are ISO publisher metadata when present; null means unavailable, not inferred. Summaries retain publisher attribution. Offerings are dated snapshots; decimal prices are strings to avoid binary rounding. Sources with hash_basis=retrieved_html_bytes hash downloaded HTML; legacy source hashes cover the original normalized source snapshot. A hash is a change detector, not proof of truth.
