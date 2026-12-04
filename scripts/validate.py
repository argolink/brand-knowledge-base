import json,re,hashlib
from pathlib import Path
p=Path(__file__).resolve().parents[1]
data={f.stem:[json.loads(l) for l in f.read_text().splitlines()] for f in (p/'data').glob('*.jsonl')}
ids={s['id'] for s in data['sources']};entities={r['id'] for r in data['entities']};evidence={r['id'] for r in data['evidence']}
for name,rows in data.items():
 assert rows and len({r['id'] for r in rows})==len(rows),name
 assert (p/f'data/{name}.jsonl').read_bytes()==(p/f'huggingface/data/{name}.jsonl').read_bytes(),name
 for r in rows:
  assert all(s in ids for s in r.get('source_ids',[])),r['id']
  assert all(s in entities for s in r.get('entity_ids',[])),r['id']
for r in data['sources']:
 assert r['url'].startswith('https://') and re.fullmatch('[0-9a-f]{64}',r['content_sha256'])
for r in data['buying_guides']:
 assert all(r.get(k) for k in ['question','answer','applicable_when','limitations','decision_steps','source_urls','evidence_ids','detail_markdown'])
 assert all(e in evidence for e in r['evidence_ids'])
 assert len(r['detail_markdown'])>180,r['id']
for r in data['articles']:
 assert r['summary'] and r['summary_method']
 assert 'published_date_candidate' not in r
 assert not any(re.search(r'Related posts|More articles you may',h,re.I) for h in r['section_headings'])
 for k in ['published_at','modified_at']:
  assert r[k] is None or re.match(r'\d{4}-\d{2}-\d{2}',r[k]),r['id']
for r in data['relations']:
 assert r['subject_id'] in entities and r['object_id'] in entities
for r in data['offerings']:assert r['entity_id'] in entities
for doc in (p/'docs').glob('*.md'):
 assert doc.read_bytes()==(p/'huggingface/raw'/doc.name).read_bytes(),doc.name
# Check relative Markdown document links in both independently readable roots.
for root in [p,p/'huggingface']:
 for f in root.rglob('*.md'):
  if '.git' in f.parts:continue
  for target in re.findall(r'\]\(([^)]+)\)',f.read_text()):
   if re.match(r'^(https?://|mailto:|#)',target):continue
   assert (f.parent/target.split('#')[0]).exists(),(str(f),target)
print(json.dumps({'status':'PASS','counts':{k:len(v) for k,v in data.items()},'articles_with_publisher_dates':sum(bool(r['published_at']) for r in data['articles'])}))
