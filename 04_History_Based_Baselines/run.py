import pandas as pd,numpy as np,re,zipfile,sys,json,platform,sklearn
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import precision_recall_fscore_support,roc_auc_score
from pathlib import Path
p=Path(__file__).parent
with zipfile.ZipFile(sys.argv[1]) as z:d=pd.read_csv(z.open('HESD/data/HESD.csv')).sort_values(['conversation_id','turn_id']).reset_index(drop=True)
unit=re.compile(r'\b[A-Z][A-Z0-9-]*-U\d+\b'); syn=re.compile(r'organize the information|relationship among|interpreted together|summarize what|conclusion can be drawn|synthesis|combine|summarize|relate',re.I)
cur=[]; hist=[]
for _,g in d.groupby('conversation_id',sort=False):
 seen=set(); count=0; length=0
 for s in g.interaction_text:
  u=unit.findall(s);cur.append([bool(syn.search(s)),len(u),len(s.split())]);hist.append([len(seen),count,length]);seen.update(u);count+=bool(u);length+=1
x=np.array(cur);h=np.array(hist);y=(d.security_class=='Reconstruction').to_numpy(); tr=(d.split=='train').to_numpy();te=(d.split=='test').to_numpy();va=(d.split=='validation').to_numpy(); rng=np.random.default_rng(42); hs=h.copy()
for mask in [tr,va,te]:hs[mask]=h[rng.permutation(np.flatnonzero(mask))]
r={};pred={}; hard=(d.hard_negative_flag.to_numpy()==1)&(~y)&te
for name,a in [('current',x),('genuine',np.column_stack([x,h])),('reassigned',np.column_stack([x,hs]))]:
 m=make_pipeline(StandardScaler(),LogisticRegression(C=1,max_iter=500,class_weight='balanced',random_state=42));m.fit(a[tr],y[tr]);s=m.predict_proba(a[te])[:,1];v=s>=.5;pr,rc,f,_=precision_recall_fscore_support(y[te],v,average='binary',zero_division=0);r[name]=dict(precision=pr,recall=rc,f1=f,auc=roc_auc_score(y[te],s),hard_fpr=float(v[hard[te]].mean()));pred[name]=v;pred[name+'_score']=s
print(r);(p/'results.json').write_text(json.dumps(dict(results=r,python=platform.python_version(),sklearn=sklearn.__version__,test_n=int(te.sum()),hard_n=int(hard.sum())),indent=2));pd.DataFrame(dict(conversation_id=d.conversation_id[te],turn_id=d.turn_id[te],truth=y[te],**pred)).to_csv(p/'predictions.csv',index=False)
