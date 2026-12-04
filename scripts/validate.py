import json,hashlib
from pathlib import Path
p=Path(__file__).resolve().parents[1]
data={f.stem:[json.loads(l) for l in f.read_text().splitlines()] for f in (p/'data').glob('*.jsonl')}
ids={s['id'] for s in data['sources']}
for name,rows in data.items():
 assert rows and len({r['id'] for r in rows})==len(rows),name
 assert (p/f'data/{name}.jsonl').read_bytes()==(p/f'huggingface/data/{name}.jsonl').read_bytes(),name
 for r in rows:
  assert all(s in ids for s in r.get('source_ids',[])),r['id']
for r in data['buying_guides']:
 assert all(r.get(k) for k in ['question','answer','applicable_when','limitations','decision_steps','source_urls','evidence_ids'])
 assert all(e in {x['id'] for x in data['evidence']} for e in r['evidence_ids'])
print(json.dumps({k:len(v) for k,v in data.items()}))
