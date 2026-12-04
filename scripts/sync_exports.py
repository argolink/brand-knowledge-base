from pathlib import Path
import shutil
p=Path(__file__).resolve().parents[1]
for f in (p/'data').glob('*.jsonl'):shutil.copyfile(f,p/'huggingface/data'/f.name)
(p/'huggingface/raw/brand-library.md').write_text('\n'.join((p/f'docs/{n}.md').read_text() for n in ['buying-guides','article-library','evidence-register']))
shutil.copyfile(p/'docs/source-documents.md',p/'huggingface/raw/source-documents.md')
shutil.copyfile(p/'MAINTENANCE.md',p/'huggingface/raw/maintenance.md')
print('Exports synchronized; run scripts/validate.py before publication.')
