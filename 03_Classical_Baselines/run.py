import pandas as pd, numpy as np, sklearn, json, zipfile, sys, platform
from sklearn.feature_extraction.text import HashingVectorizer
from sklearn.linear_model import LogisticRegression, SGDClassifier
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.metrics import accuracy_score,f1_score,balanced_accuracy_score,classification_report
from pathlib import Path
p=Path(__file__).parent
with zipfile.ZipFile(sys.argv[1]) as z: d=pd.read_csv(z.open('HESD/data/HESD.csv'))
a=d[d.split=='train']; b=d[d.split=='test']; y=a.security_class; t=b.security_class
assert not set(a.conversation_id)&set(b.conversation_id)
assert not set(a.scenario_family)&set(b.scenario_family)
r={}; preds={}
def report(n,v):
 r[n]={'accuracy':accuracy_score(t,v),'macro_f1':f1_score(t,v,average='macro'),'balanced_accuracy':balanced_accuracy_score(t,v),'classification_report':classification_report(t,v,output_dict=True,zero_division=0)}; preds[n]=v; print(n,{k:v for k,v in r[n].items() if k!='classification_report'},flush=True)
report('majority',np.repeat(y.mode()[0],len(b)))
c=ColumnTransformer([('cat',OneHotEncoder(handle_unknown='ignore'),['enterprise_domain','user_role','asset_category']),('turn',StandardScaler(),['turn_id'])]); x=c.fit_transform(a); m=LogisticRegression(C=1,max_iter=500,random_state=42); m.fit(x,y); report('metadata',m.predict(c.transform(b)))
for n,sanitize in [('lexical',False),('sanitized',True)]:
 def txt(f):
  s=f.interaction_text
  return s.str.replace(r'(?i)\b[0-9a-f]{6}\b','REF_TOKEN',regex=True).str.replace(r'(?i)\b(?:KU|UNIT)[-_]?[A-Z0-9_-]+\b','UNIT_TOKEN',regex=True) if sanitize else s
 v=HashingVectorizer(n_features=2**18,ngram_range=(1,2),alternate_sign=False,norm='l2'); m=SGDClassifier(loss='log_loss',alpha=0.0001,max_iter=1000,tol=0.001,random_state=42); m.fit(v.transform(txt(a)),y); report(n,m.predict(v.transform(txt(b))))
(p/'results.json').write_text(json.dumps({'environment':{'python':platform.python_version(),'sklearn':sklearn.__version__,'platform':platform.platform(),'numpy':np.__version__,'pandas':pd.__version__},'results':r},indent=2)); pd.DataFrame({'conversation_id':b.conversation_id,'turn_id':b.turn_id,'truth':t,**preds}).to_csv(p/'predictions.csv',index=False)
