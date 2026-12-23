
import csv,json,collections
from pathlib import Path
import pyarrow.parquet as pq
G=Path(__file__).resolve().parent; R=Path(__import__('os').environ.get('FULL_SNAPSHOTS_DIR',G.parent)) # folder with the full per-dataset Parquet files
def rows(n): return pq.read_table(R/n/f'{n}.parquet').to_pylist()
def flat(v):
    if v is None: return ''
    if isinstance(v,bool): return str(v).lower()
    if isinstance(v,(list,dict)): return json.dumps(v,ensure_ascii=False,separators=(',',':'))
    return v
def write(name,data):
    cols=next(csv.reader(open(G/f'data/{name}.csv',encoding='utf-8')))
    missing=[c for c in cols if c not in data[0]]
    cols=[c for c in cols if c in data[0]]
    json.dump([{c:r.get(c) for c in cols} for r in data],open(G/f'data/{name}.json','w'),ensure_ascii=False,indent=1,default=str)
    with open(G/f'data/{name}.csv','w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(cols)
        for r in data: w.writerow([flat(r.get(c)) for c in cols])
    print(name,len(data),'missing cols',missing)
e=sorted(rows('edqm-cep-certificates'),key=lambda r:str(r['issueDate'] or ''),reverse=True)[:500]; write('edqm-cep-certificates-newest-500',e)
u=sorted(rows('fda-opdp-untitled-letters'),key=lambda r:str(r['issuedDate']),reverse=True); write('fda-opdp-untitled-letters-full-table',u)
p=[r for r in rows('fda-paragraph-iv') if str(r['submissionDate'] or '')[:2]=='20' or str(r['submissionDate'] or '')[:2]=='19']
p=sorted(p,key=lambda r:str(r['submissionDate']),reverse=True)[:300]; write('fda-paragraph-iv-newest-300',p)
o=[r for r in rows('fda-orange-book') if r.get('applicationType')=='N' and str(r.get('marketingStatus')).upper()=='RX' and r.get('loeYear') and 2027<=int(r['loeYear'])<=2030]
o.sort(key=lambda r:(str(r['lossOfExclusivityDate']),r['ingredient'])); print('orange matching',len(o)); write('fda-orange-book-loe-2027-2030',o[:400])
m=[r for r in rows('ema-epar') if r.get('medicineStatus')=='Authorised' and r.get('marketingAuthorisationDate')]
m.sort(key=lambda r:(str(r['marketingAuthorisationDate']), str(r['name'])), reverse=True); print('ema authorised with date',len(m)); write('ema-epar-newest-authorised-300',m[:300])
