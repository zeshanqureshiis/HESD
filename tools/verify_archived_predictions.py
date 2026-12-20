"""Recompute archived metrics and matched 2,000-turn comparisons; no model training."""
import argparse, hashlib, json, zipfile
from pathlib import Path
import pandas as pd
from sklearn.metrics import f1_score, accuracy_score, balanced_accuracy_score, roc_auc_score
KEY=['conversation_id','turn_id']
CLASSES=['Benign','Internal','Confidential','Reconstruction','Critical']
ROOT=Path(__file__).resolve().parents[1]
def table(z,n):
    with z.open(n) as f:return pd.read_csv(f)
def verify(original,bilstm,deberta,qwen):
    with zipfile.ZipFile(original) as z:
        expected=json.loads((ROOT/'02_Dataset_Validation/release_hashes.json').read_text())['HESD.csv']['sha256']
        assert hashlib.sha256(z.read('HESD/data/HESD.csv')).hexdigest()==expected
        base=table(z,'HESD/data/HESD.csv')
    test=base[base.split.eq('test')][KEY+['security_class']].set_index(KEY)
    assert len(test)==19991 and test.index.is_unique
    verified=[]
    models={}
    with zipfile.ZipFile(bilstm) as bl,zipfile.ZipFile(deberta) as db,zipfile.ZipFile(qwen) as llm:
        select=table(llm,'selected_test_instances.csv').set_index(KEY)
        assert len(select)==2000 and select.index.is_unique
        assert select.security_class.eq(test.loc[select.index,'security_class']).all()
        assert select.binary_label.eq(select.security_class.eq('Reconstruction').astype(int)).all()
        for z,name,ids,n in [(bl,'BiLSTM',[f'BL-{i:02d}' for i in range(1,7)],19991),
                              (db,'DeBERTa-v3-base',['DB-04','DB-05','DB-06'],19991),
                              (llm,'Qwen3-8B',['LLM-01','LLM-02','LLM-03'],2000)]:
            for run in ids:
                d=table(z,run+'_predictions.csv').set_index(KEY)
                m=json.loads(z.read(run+'_metrics.json'))
                assert len(d)==n and d.index.is_unique
                expected_index=select.index if n==2000 else test.index
                assert set(d.index)==set(expected_index)
                truth=test.loc[d.index,'security_class']
                five=name=='BiLSTM' and m['task']=='five_class'
                if name=='BiLSTM':
                    assert d.security_class.eq(truth).all()
                    y=truth.map({c:i for i,c in enumerate(CLASSES)}) if five else truth.eq('Reconstruction').astype(int)
                    pred=d.prediction
                    prob=d.reconstruction_probability
                else:
                    y=truth.eq('Reconstruction').astype(int)
                    assert d.actual.eq(y).all()
                    pred=d.predicted
                    prob=d.probability
                binary_truth=truth.eq('Reconstruction').astype(int)
                binary_pred=pred.eq(3 if five else 1).astype(int)
                calculated={'accuracy':accuracy_score(y,pred),
                    'balanced_accuracy':balanced_accuracy_score(y,pred),
                    'macro_f1':f1_score(y,pred,average='macro',zero_division=0),
                    'reconstruction_f1':f1_score(binary_truth,binary_pred,zero_division=0),
                    'roc_auc':roc_auc_score(binary_truth,prob)}
                for metric,value in calculated.items():
                    # Archived scores can be rounded in the prediction exports.
                    assert abs(value-float(m[metric]))<0.0001,(run,metric,value,m[metric])
                verified.append({'run':run,'model':name,'condition':m['condition'],'test_turns':n,**calculated})
                if not five:
                    ix=select.index
                    models[(name,m['condition'])]={'reconstruction_f1':f1_score(binary_truth.loc[ix],binary_pred.loc[ix],zero_division=0),
                       'balanced_accuracy':balanced_accuracy_score(binary_truth.loc[ix],binary_pred.loc[ix]),
                       'roc_auc':roc_auc_score(binary_truth.loc[ix],prob.loc[ix])}
    comparison=[]
    for name in ['BiLSTM','DeBERTa-v3-base','Qwen3-8B']:
        for metric in ['reconstruction_f1','balanced_accuracy','roc_auc']:
            comparison.append({'model':name,'metric':metric,'test_turns':2000,**{c:models[(name,c)][metric] for c in ['current','genuine','shuffled']}})
    return {'verified_runs':verified,'matched_subset':{'turns':2000,'positive':int(select.binary_label.sum()),'conversations':int(select.reset_index().conversation_id.nunique()),'comparison':comparison}}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ['original','bilstm','deberta','qwen']:p.add_argument(n,type=Path)
    p.add_argument('--out',type=Path,default=ROOT/'local_only/prediction_verification.json')
    a=p.parse_args()
    result=verify(a.original,a.bilstm,a.deberta,a.qwen)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(result,indent=2)+'\n')
    print('PASS:',len(result['verified_runs']),'prediction archives; matched subset verified:',result['matched_subset']['turns'])
