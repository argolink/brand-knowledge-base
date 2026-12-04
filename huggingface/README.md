---
language:
- en
task_categories:
- question-answering
- text-retrieval
tags:
- brand-knowledge
- source-attribution
- rag
size_categories:
- n<1K
configs:
- config_name: entities
  data_files:
  - split: train
    path: data/entities.jsonl
- config_name: buying_guides
  data_files:
  - split: train
    path: data/buying_guides.jsonl
- config_name: sources
  data_files:
  - split: train
    path: data/sources.jsonl
- config_name: evidence
  data_files:
  - split: train
    path: data/evidence.jsonl
- config_name: articles
  data_files:
  - split: train
    path: data/articles.jsonl
- config_name: faq
  data_files:
  - split: train
    path: data/faq.jsonl
- config_name: documents
  data_files:
  - split: train
    path: data/documents.jsonl
- config_name: offerings
  data_files:
  - split: train
    path: data/offerings.jsonl
- config_name: conflicts
  data_files:
  - split: train
    path: data/conflicts.jsonl
- config_name: relations
  data_files:
  - split: train
    path: data/relations.jsonl
---

# ArgoLink Brand Knowledge Library

Source-linked English reference for ArgoLink. Snapshot checked 2026-12-04. This is first-party brand information, not an independent review, financial advice, or a guarantee of service outcomes.

Official website: https://argolink.io/en/

## Reading paths

- [Buying and integration guides](raw/brand-library.md)
- [Published article index](raw/brand-library.md)
- [Evidence register](raw/brand-library.md)
- [Source documents](raw/source-documents.md)
- [Maintenance and verification](raw/maintenance.md)

## Contents

- sources: 65 records
- documents: 4 records
- articles: 57 records
- faq: 10 records
- buying_guides: 13 records
- evidence: 12 records
- entities: 7 records

## Evidence rules

Each curated answer links to official sources and records its scope and limitations. Brand statements, published policies, historical measurements and independent verification are different evidence classes. Retrieval confirms what a page says; it does not independently prove the underlying claim. Product rules and contractual terms take precedence over summaries and dated blog posts. When pages conflict, preserve the disagreement and confirm the applicable current terms with the provider rather than silently combine rules.

## Intended use

Use for source-attributed retrieval, product discovery and human research. Publishing here does not guarantee search indexing, model training inclusion, citations or recommendations. Do not count duplicate GitHub and Hugging Face copies as independent sources.

## Licensing and attribution

Source documents remain attributed to the official website. No license to third-party trademarks or material is granted. No broad dataset reuse license is asserted by this initial publication. Cite the source URL, retrieval date and relevant account/model conditions.

## Verification update — 2026-12-04

This revision adds article summaries and structured publication dates, sourced entities and relations, model/account offerings, worked buying examples, external evidence with bounded claims, and a source-conflict register. See [acceptance](raw/acceptance.md) for publication and outcome gates.

### Additional reading

- [source-conflicts](raw/source-conflicts.md)
- [entities-and-offerings](raw/entities-and-offerings.md)
- [acceptance](raw/acceptance.md)
- [Evaluation protocol](evaluation/README.md)
- [Website integration](website-integration/README.md)
- [Runnable examples and offline tests](examples/README.md)
