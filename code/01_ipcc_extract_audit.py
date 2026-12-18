#!/usr/bin/env python3
"""Reconstruct the five-source review corpus and verify the master workbook.
Usage: python 01_ipcc_extract_audit.py [directory containing the original XLSX files]
Python 3.10+; standard library only. Does not assign qualitative codes.
"""
import csv, sys, re, zipfile, hashlib
from pathlib import Path
from collections import Counter
from xml.etree import ElementTree as ET

ROOT = Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
NS = {'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
SOURCES = [
 ('WGI-I','IPCC_AR6_WGI_FirstDraft_CommentsResponses_SPM.xlsx',1),
 ('WGI-F','IPCC_AR6_WGI_FGD_Comments_SPM.xlsx',1),
 ('WGII-I','IPCC_AR6_WGII_SOD_CommentsResponses_SPM.xlsx',2),
 ('WGIII-I','IPCC_AR6_WGIII_SOD_CommentsResponses_SPM.xlsx',4),
 ('WGIII-F','IPCC_AR6_WGIII_FGD_CommentsResponses_SPM.xlsx',4)]

def rows(path, sheet=1):
    with zipfile.ZipFile(path) as z:
        strings = []
        if 'xl/sharedStrings.xml' in z.namelist():
            strings = [''.join(t.text or '' for t in s.findall('.//m:t',NS)) for s in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',NS)]
        root=ET.fromstring(z.read(f'xl/worksheets/sheet{sheet}.xml'))
        for row in root.findall('m:sheetData/m:row',NS):
            values={}
            for cell in row.findall('m:c',NS):
                v=cell.find('m:v',NS); t=cell.get('t'); col=re.match(r'[A-Z]+',cell.get('r')).group()
                values[col]=strings[int(v.text)] if t=='s' and v is not None else ''.join(x.text or '' for x in cell.findall('.//m:t',NS)) if t=='inlineStr' else (v.text or '') if v is not None else ''
            yield int(row.get('r')),values

def normal(s): return ' '.join(s.split()).casefold()

def write_csv(path, records):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(records[0])); w.writeheader(); w.writerows(records)

records=[]; audit=[]
for sid,filename,header in SOURCES:
    path=ROOT/filename; count=Counter()
    for r,c in rows(path):
        g=lambda k:c.get(k,'')
        if r<=header or not re.fullmatch(r'\d+(?:\.0)?',g('A').strip()): continue
        count['all']+=1
        reviewer=country=affiliation=response=''
        if sid=='WGI-I':
            reviewer=' '.join((g('I').strip(),g('H').strip())).strip(); country=g('K'); affiliation=g('J'); response=g('G')
        else:
            reviewer=g('G')
            if sid=='WGI-F': affiliation=g('H')
            elif sid.endswith('-I'): country=g('H'); response=g('I')
        # Explicit official attribution takes precedence over recorded country.
        is_gov=normal(reviewer) in {'government of china','china, government of','government of the people\'s republic of china'}
        if sid=='WGIII-F' and normal(reviewer)=='government of china, china meteorological administration': is_gov=True
        if is_gov: actor='Government'
        elif sid.endswith('-I') and normal(country)=='china': actor='Individual reviewer'
        else: continue
        count[actor]+=1
        records.append(dict(record_id=f'{sid}-{g("A")}-r{r}',source_id=sid,actor=actor,comment_id=g('A'),excel_row=r,reviewer=reviewer,country=country,affiliation=affiliation,from_page=g('B'),from_line=g('C'),to_page=g('D'),to_line=g('E'),comment=g('F'),response=response,filename=filename))
    audit.append(dict(source_id=sid,filename=filename,all_comments=count['all'],government=count['Government'],individual=count['Individual reviewer'],sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    print(sid,dict(count))
write_csv(ROOT/'ipcc_extracted_raw.csv',records); write_csv(ROOT/'ipcc_source_audit.csv',audit)
master=ROOT/'IPCC_AR6_Master_Empirical_Workbook.xlsx'
if master.exists():
    expected={c['A']:c for sh in (4,5) for r,c in rows(master,sh) if r>1 and c.get('A')}
    actual={x['record_id']:x for x in records}
    assert len(actual)==len(records),'Duplicate extracted IDs'
    assert actual.keys()==expected.keys(),f'ID mismatch: missing {expected.keys()-actual.keys()}, extra {actual.keys()-expected.keys()}'
    for k,x in actual.items():
        for field,col in [('comment','O'),('response','P')]:
            assert normal(x[field])==normal(expected[k].get(col,'')),f'Text mismatch: {k} {field}'
    print('Verified all record IDs and comment/response text against master (normalised whitespace/case).')
