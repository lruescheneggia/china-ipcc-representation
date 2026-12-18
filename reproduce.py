"""Reproduce public statistics from saved categorical decisions; no LLM/API calls."""
from pathlib import Path
import csv,importlib.util,subprocess,sys,json,collections,tempfile
R=Path(__file__).resolve().parent
D=R/'data'; O=R/'reproduced'; O.mkdir(exist_ok=True)
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
spec=importlib.util.spec_from_file_location('frozen',R/'code/04_ipcc_full_coding.py'); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.D=O
rows=read(D/'ipcc_full_coded_v1.csv'); ps=read(D/'ipcc_full_priority_positions_v1.csv')
assert len(rows)==len({r['Record ID'] for r in rows})==405
assert collections.Counter(r['Actor'] for r in rows)=={'Government':182,'Individual reviewer':223}
assert len(ps)==172 and len({(p['Record ID'],p['Priority']) for p in ps})==172
assert sum(r['Coding status'].startswith('Pilot') for r in rows)==40
assert len({p['Record ID'] for p in ps})==123
for r in rows:
    for j in m.JCOLS:r[j]=int(r[j]);assert r[j] in (0,1)
m.stats(rows,ps)
assert read(O/'ipcc_full_statistics_v1.csv')==read(R/'results/ipcc_full_statistics_v1.csv')
with (O/'section2_audit_results.json').open('w',encoding='utf-8') as f:subprocess.run([sys.executable,str(R/'code/06_section2_audit.py'),str(D),str(D/'ipcc_plenary_index_v1.csv')],stdout=f,check=True)
assert json.loads((O/'section2_audit_results.json').read_text())==json.loads((R/'results/section2_audit_results.json').read_text())
assert len(read(D/'ipcc_section3_relational_cases.csv'))==12
assert len(read(D/'ipcc_section3_comparator_locators.csv'))==25
assert collections.Counter(r['Session'] for r in read(D/'ipcc_plenary_index_v1.csv'))=={'WGI':23,'WGII':23,'WGIII':52,'SR15':8}
print('PASS: all saved descriptive statistics and Section 2 audit match; 12 cases and 25 comparator locators verified structurally.')
