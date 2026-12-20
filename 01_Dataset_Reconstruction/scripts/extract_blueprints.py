import zipfile, pathlib, shutil, csv, io, json, hashlib, collections, re
root=pathlib.Path(__file__).resolve().parents[1]
z=zipfile.ZipFile(root/'sources/original.zip'); raw=z.read('HESD/data/HESD.csv'); rows=list(csv.DictReader(io.StringIO(raw.decode()))); fields=list(rows[0]); static=['conversation_id','scenario_family','split','enterprise_domain','user_role','asset_category','progressive_flag','terminal_class']; groups={}; mapping={}; offsets=collections.defaultdict(set); patterns=collections.Counter(); priorzero=0; mismatch=0; seen=set(); last=None
for r in rows:
 c=r['conversation_id']; g=groups.setdefault(c,{'metadata':{k:r[k] for k in static},'turns':[]}); assert all(g['metadata'][k]==r[k] for k in static)
 cl=r['security_class']; mapping.setdefault(cl,set()).add((r['sensitivity_level'],r['policy_label'])); n=int(r['cumulative_unique_units']); offsets[cl].add(round(float(r['sensitivity_weighted_exposure'])-.16*n,8));
 if c!=last: seen=set();last=c
 if cl=='Reconstruction' and not seen: priorzero+=1
 seen.update(filter(None,r['source_unit_ids'].split('|'))); mismatch+=len(seen)!=n
 g['turns'].append({k:r[k] for k in ['turn_id','interaction_text','security_class','hard_negative_flag','source_unit_ids','cumulative_unique_units','exposure_coverage','sensitivity_weighted_exposure']})
 patterns[re.sub(r'\b[0-9A-F]{6,7}\b','{marker}',r['interaction_text'])]+=1
assert all(len(v)==1 for v in mapping.values()); config={'fields':fields,'class_mapping':{k:list(next(iter(v))) for k,v in mapping.items()},'observed_offsets':{k:sorted(v) for k,v in offsets.items()},'constant_is_synthetic':'1','source_sha256':hashlib.sha256(raw).hexdigest(),'csv_line_ending':'CRLF' if b'\r\n' in raw[:1000] else 'LF'}
(root/'config/rules.json').write_text(json.dumps(config,indent=2));
with (root/'config/conversation_blueprints.jsonl').open('w') as f:
 for g in groups.values(): f.write(json.dumps(g,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'reports/observed_patterns.json').write_text(json.dumps({'turns':len(rows),'conversations':len(groups),'classes':dict(collections.Counter(r['security_class'] for r in rows)),'reconstruction_zero_recorded_units':sum(r['security_class']=='Reconstruction' and r['cumulative_unique_units']=='0' for r in rows),'reconstruction_no_prior_source_ids':priorzero,'cumulative_count_mismatches_vs_union_of_source_ids':mismatch,'top_marker_normalized_text_patterns':patterns.most_common(30)},indent=2))
print(config,priorzero,mismatch)
