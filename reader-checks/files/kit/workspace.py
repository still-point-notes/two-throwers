"""Copy reusable inputs into a NEW path for a separate inference replay."""
from pathlib import Path
import shutil,sys
out=Path(sys.argv[1]).resolve()
out.mkdir()
for f in Path('.').iterdir():
    if not f.is_file() or f.name in ('settings-export.sha256','before-field.sha256','Reader-Checks.md'):continue
    if f.suffix in ('.py','.md','.tpl','.sh','.sha256') or f.name in ('sealed.json','ladder-pages.json','repair-pages.json') or f.name.endswith(('-orders.csv','-sealed.jsonl','-nudge.jsonl')) or f.name.startswith('fresh-'):
        shutil.copy2(f,out/f.name)
print(out)
