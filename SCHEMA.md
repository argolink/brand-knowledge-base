# Data schema

All files are UTF-8 JSON Lines. Each row has a stable `id`. `source_ids` refer to `data/sources.jsonl`; guides also reference `evidence_ids`.

- sources: publisher title, canonical source URL, retrieval date, normalized content hash and verification scope.
- documents: readable official source snapshots, attribution and source URLs.
- faq: official FAQ excerpts or explicitly labeled editorial summaries.
- buying_guides: direct answer, applicable conditions, limitations, decision steps and evidence links.
- articles: published first-party article discovery index; headings and date candidates are not validated factual claims.
- evidence: claim, source, verification status, scope and limitations.
- entities: brand identity and official website.

Null date candidates mean unknown. Retrieval date does not mean the original statement was published or last revised that day. Update the JSONL and readable documentation together; run `python3 scripts/sync_exports.py` and `python3 scripts/validate.py`.
