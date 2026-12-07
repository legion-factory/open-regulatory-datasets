import json,glob,csv,os,re
L=os.environ.get('ACTOR_RUNS_DIR','local')  # directory with one local Actor run per dataset (storage/datasets/default)
def load(d):
    fs=sorted(f for f in glob.glob(f'{L}/{d}/storage/datasets/default/*.json') if not os.path.basename(f).startswith('__'))
    return [json.load(open(f)) for f in fs]
def flat(v):
    if v is None: return ''
    if isinstance(v,bool): return str(v).lower()
    if isinstance(v,(list,dict)): return json.dumps(v,ensure_ascii=False,separators=(',',':'))
    return v
def write(name,rows,cols=None):
    cols=cols or list(rows[0].keys())
    json.dump([{c:r.get(c) for c in cols} for r in rows],open(f'data/{name}.json','w'),ensure_ascii=False,indent=1)
    with open(f'data/{name}.csv','w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(cols)
        for r in rows: w.writerow([flat(r.get(c)) for c in cols])
    print(name,len(rows))
e=load('edqm'); write('edqm-cep-certificates-newest-500',e)
u=load('untitled'); write('fda-opdp-untitled-letters-full-table',u,[c for c in u[0].keys() if c!='pdfText'])
p=[r for r in load('paraiv') if r.get('status')=='ok']
p=[r for r in p if re.match(r'\d{4}-\d\d-\d\d$',r.get('submissionDate') or '')]
p.sort(key=lambda r:r['submissionDate'],reverse=True); write('fda-paragraph-iv-newest-300',p[:300],[c for c in p[0].keys() if c not in('status','error')])
o=[r for r in load('orange') if r.get('loeYear')]
o.sort(key=lambda r:(r['lossOfExclusivityDate'],r['ingredient']))
cols=[c for c in o[0].keys() if c not in('psgs','psgCount','hasPsg','approvalDateNote')]
write('fda-orange-book-loe-2027-2030',o,cols)
import collections
print(collections.Counter(r['status'] for r in e),min(r['issueDate'] for r in e),max(r['issueDate'] for r in e))
print(p[0]['submissionDate'],p[299]['submissionDate'],collections.Counter(r['exclusivityStatus'] for r in p[:300]))
print(o[0]['lossOfExclusivityDate'],o[-1]['lossOfExclusivityDate'],collections.Counter(r['loeYear'] for r in o))
print(u[-1]['issuedDate'],u[0]['issuedDate'],len(u))
