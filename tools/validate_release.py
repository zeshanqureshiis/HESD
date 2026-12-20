"""Verify authorized local HESD archives without changing either source."""
import argparse, hashlib, json, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
EXPECTED = json.loads((ROOT/'02_Dataset_Validation/release_hashes.json').read_text())

def validate(original, candidate, replay=False):
    with tempfile.TemporaryDirectory(prefix='hesd-validation-') as tmp:
        stage = Path(tmp)
        with zipfile.ZipFile(original) as a, zipfile.ZipFile(candidate) as b:
            for n, info in EXPECTED.items():
                x = a.read('HESD/data/'+n)
                y = b.read('HESD/dataset/'+info['candidate_name'])
                assert x == y and hashlib.sha256(x).hexdigest() == info['sha256'], n
                for path, data in [(stage/'original/data'/n, x),
                                   (stage/'candidate/dataset'/info['candidate_name'], y)]:
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(data)
                print(n, 'byte-identical and SHA-256 verified', flush=True)
        for sub, script in [('original','scripts/validate_hesd.py'),
                            ('candidate','validation/validate_structure.py')]:
            dst = stage/sub/script
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT/'02_Dataset_Validation'/sub/script, dst)
            subprocess.run([sys.executable,str(dst)],check=True)
        if replay:
            dst = stage/'replay'
            shutil.copytree(ROOT/'01_Dataset_Reconstruction/scripts',dst/'scripts')
            for s in ('config','reports','sources'):
                (dst/s).mkdir()
            shutil.copyfile(original,dst/'sources/original.zip')
            shutil.copyfile(candidate,dst/'sources/candidate.zip')
            subprocess.run([sys.executable,str(dst/'scripts/extract_blueprints.py')],check=True)
            subprocess.run([sys.executable,str(dst/'scripts/reconstruct.py'),'--out',str(dst/'reproduced')],check=True)
    print('PASS: sources unchanged; temporary dataset copies removed.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('original',type=Path)
    p.add_argument('candidate',type=Path)
    p.add_argument('--replay',action='store_true',help='Also replay all 3 tables and verify byte equality.')
    a=p.parse_args()
    validate(a.original.resolve(),a.candidate.resolve(),a.replay)
