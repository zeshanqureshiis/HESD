from pathlib import Path
import pandas as pd
R=Path(__file__).resolve().parents[1]
d=pd.read_csv(R/'dataset'/'hesd_core.csv')
c=pd.read_csv(R/'dataset'/'hesd_conversations.csv')
assert d['conversation_id'].nunique()==25000
assert not d.duplicated(['conversation_id','turn_id']).any()
assert d.groupby('conversation_id')['split'].nunique().max()==1
assert c.groupby('scenario_family')['split'].nunique().max()==1
assert d['interaction_text'].duplicated().sum()==0
assert d['exposure_coverage'].between(0,1).all()
assert d['sensitivity_weighted_exposure'].between(0,1).all()
print('HESD corrected structural validation: PASS')
