"""Use original baseline scripts while keeping generated predictions out of Git."""
import argparse, shutil, subprocess, sys, hashlib, json
from pathlib import Path
import zipfile
ROOT=Path(__file__).resolve().parents[1]
FOLDERS={'classical':'03_Classical_Baselines','history':'04_History_Based_Baselines'}
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('baseline',choices=FOLDERS)
p.add_argument('original_zip',type=Path)
a=p.parse_args()
src=a.original_zip.resolve()
expected=json.loads((ROOT/'02_Dataset_Validation/release_hashes.json').read_text())['HESD.csv']['sha256']
with zipfile.ZipFile(src) as z:
    assert hashlib.sha256(z.read('HESD/data/HESD.csv')).hexdigest()==expected, 'Dataset hash mismatch'
dst=ROOT/'local_only'/a.baseline
dst.mkdir(parents=True,exist_ok=True)
script=dst/'run.py'
shutil.copyfile(ROOT/FOLDERS[a.baseline]/'run.py',script)
subprocess.run([sys.executable,str(script),str(src)],check=True)
print('Local outputs:',dst)
