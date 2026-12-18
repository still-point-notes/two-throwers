"""Regenerate all derived data and compare bytes. Never makes model calls."""
import sys, tempfile, subprocess, shutil, hashlib
from pathlib import Path
def run(root,mode):
    for cmd in ['grade.py historic doctor','settings_export.py','analyze.py','angles.py base new','outcomes.py knife panel layout','depth.py depth parts mirror','prepare.py','viewer.py']:
        print('Calculating',cmd,flush=True)
        subprocess.run([sys.executable,*cmd.split()],cwd=root,check=True,stdout=subprocess.DEVNULL)
    if mode=='original':
        subprocess.run([sys.executable,'verify.py','all'],cwd=root,check=True)
if __name__=='__main__':
    if '--fresh' in sys.argv:
        run(Path('.'),'fresh');sys.exit(0)
    with tempfile.TemporaryDirectory() as name:
        root=Path(name);p0=Path.cwd()
        out=[]
        for f in p0.iterdir():
            if not f.is_file():continue
            if (f.suffix in ('.json','.csv') and not f.name.endswith('-orders.csv') and f.name not in ['new.json','prescriptions.json','count.json','sealed.json','ladder-pages.json','repair-pages.json','initial-count.json']) or f.name in ['Reader-Checks.md','Reader-Checks.html']:
                out.append(f)
            else:shutil.copyfile(f,root/f.name)
        run(root,'original')
        def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest() if f.exists() else None
        mismatch=[p.name for p in out if digest(p)!=digest(root/p.name)]
        assert not mismatch,mismatch
        print('All',len(out),'regenerated tables, scores and reports match.')
