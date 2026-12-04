from pathlib import Path
import shutil
p=Path(__file__).resolve().parents[1]
for f in (p/'data').glob('*.jsonl'):shutil.copyfile(f,p/'huggingface/data'/f.name)
for f in (p/'docs').glob('*.md'):shutil.copyfile(f,p/'huggingface/raw'/f.name)
(p/'huggingface/raw/brand-library.md').write_text('\n\n'.join((p/f'docs/{n}.md').read_text() for n in ['buying-guides','article-library','evidence-register','entities-and-offerings','source-conflicts']))
shutil.copyfile(p/'MAINTENANCE.md',p/'huggingface/raw/maintenance.md')
for folder in ['examples','evaluation','website-integration']:
 if (p/folder).exists():shutil.copytree(p/folder,p/'huggingface'/folder,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
print('Exports synchronized.')

for f in (p/"huggingface/examples").glob("*.md"):
 f.write_text(f.read_text().replace("../docs/", "../raw/"))
