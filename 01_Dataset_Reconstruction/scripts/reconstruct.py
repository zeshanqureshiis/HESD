"""Replay released conversations; not the historical generator or a novel-data generator."""
import csv,json,hashlib,zipfile,argparse,io
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=ROOT/'reproduced');a=p.parse_args();out=a.out.resolve();assert out!=ROOT and ROOT/'sources' not in [out,*out.parents];out.mkdir(parents=True,exist_ok=True)
 cfg=json.loads((ROOT/'config/rules.json').read_text()); core=io.StringIO(newline=''); conv=io.StringIO(newline=''); splits=io.StringIO(newline='');
 cw=csv.DictWriter(core,fieldnames=cfg['fields'],lineterminator='\n');cw.writeheader(); cf=['conversation_id','scenario_family','split','enterprise_domain','user_role','asset_category','turn_count','terminal_class','progressive_flag'];vw=csv.DictWriter(conv,fieldnames=cf,lineterminator='\n');vw.writeheader();sw=csv.DictWriter(splits,fieldnames=['conversation_id','split'],lineterminator='\n');sw.writeheader()
 with (ROOT/'config/conversation_blueprints.jsonl').open() as f:
  for line in f:
   g=json.loads(line);m=g['metadata'];vw.writerow({k:len(g['turns']) if k=='turn_count' else m[k] for k in cf});sw.writerow({k:m[k] for k in sw.fieldnames});seen=set()
   for t in g['turns']:
    r=m|t; r['sensitivity_level'],r['policy_label']=cfg['class_mapping'][r['security_class']];r['is_synthetic']=cfg['constant_is_synthetic'];seen.update(filter(None,r['source_unit_ids'].split('|')));assert len(seen)==int(r['cumulative_unique_units']);cw.writerow(r)
 report={}
 with zipfile.ZipFile(ROOT/'sources/original.zip') as z,zipfile.ZipFile(ROOT/'sources/candidate.zip') as q:
  for name,other,buf in [('HESD.csv','hesd_core.csv',core),('HESD_conversations.csv','hesd_conversations.csv',conv),('HESD_split.csv','hesd_splits.csv',splits)]:
   b=buf.getvalue().encode(); orig=z.read('HESD/data/'+name); candidate=q.read('HESD/dataset/'+other);report[name]={'sha256':digest(b),'original_sha256':digest(orig),'candidate_sha256':digest(candidate),'byte_identical':b==orig==candidate};assert b==orig==candidate,name;(out/name).write_bytes(b)
 (out/'verification.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
if __name__=='__main__':main()
