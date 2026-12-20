"""Verify archived classical and history metrics using authorized local ZIPs."""
import argparse, hashlib, json, zipfile
from pathlib import Path
import pandas as pd
from sklearn.metrics import f1_score, balanced_accuracy_score, accuracy_score, roc_auc_score
ROOT=Path(__file__).resolve().parents[1]

def verify(original, classical, history):
    expected=json.loads((ROOT/'02_Dataset_Validation/release_hashes.json').read_text())['HESD.csv']['sha256']
    with zipfile.ZipFile(original) as z:
        assert hashlib.sha256(z.read('HESD/data/HESD.csv')).hexdigest()==expected
        df=pd.read_csv(z.open('HESD/data/HESD.csv'))
    t=df[df.split.eq('test')].set_index(['conversation_id','turn_id'])
    rows=[]
    for name,path in [('Classical',classical),('History',history)]:
        with zipfile.ZipFile(path) as z:
            d=pd.read_csv(z.open('predictions.csv')).set_index(['conversation_id','turn_id'])
            saved=json.loads(z.read('results.json'))['results']
            assert set(t.index)==set(d.index) and d.index.is_unique
            truth=t.loc[d.index,'security_class']
            for n,m in saved.items():
                if name=='Classical':
                    assert d.truth.eq(truth).all()
                    y=truth
                    calc={'accuracy':accuracy_score(y,d[n]),'macro_f1':f1_score(y,d[n],average='macro'),'balanced_accuracy':balanced_accuracy_score(y,d[n])}
                else:
                    y=truth.eq('Reconstruction')
                    assert d.truth.eq(y).all()
                    hard=t.loc[d.index,'hard_negative_flag'].eq(1)&~y
                    calc={'f1':f1_score(y,d[n]),'auc':roc_auc_score(y,d[n+'_score']),'hard_fpr':float(d.loc[hard,n].mean())}
                for k,v in calc.items():
                    assert abs(v-m[k])<1e-10,(name,n,k,v,m[k])
                rows.append({'model':name,'condition':n,'test_turns':len(d),**calc})
    return rows

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('original','classical','history'):p.add_argument(n,type=Path)
    p.add_argument('--out',type=Path,default=ROOT/'local_only/classical_history_verification.json')
    a=p.parse_args()
    rows=verify(a.original,a.classical,a.history)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(rows,indent=2)+'\n')
    print('PASS:',len(rows),'classical/history result sets')
