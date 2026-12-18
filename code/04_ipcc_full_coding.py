"""Reproduce the full coded corpus from recorded LLM-assisted annotations.

This is NOT an automated semantic classifier. Each new annotation was assigned
by reading its source comment and available reply against frozen Codebook v1.0.
The original pilot decisions are imported unchanged (status metadata updated).
Run with Python 3.10+ and only the standard library. Optional --workbook requires
artifact_tool and the existing pilot workbook. Inputs are never overwritten.
"""
from pathlib import Path
import csv, collections, argparse, hashlib, json

D=Path(__file__).resolve().parent
PILOT='ipcc_pilot_codes_v1.csv'
PILOT_PR='ipcc_pilot_priorities_v1.csv'
RAW='ipcc_extracted_raw.csv'
ANN='ipcc_full_annotations_v1.csv'
ANN_PR='ipcc_new_priority_annotations_v1.csv'
JUST=['Scientific','Methodological','Epistemic uncertainty','Procedural','Developmental','Political or normative','Communicative','Unspecified']
JCOLS=['J: '+x for x in JUST]
PRIORITIES={
 'P01':'Equity and historical responsibility','P02':'Differentiation','P03':'Development and poverty','P04':'Climate finance',
 'P05':'Technology transfer','P06':'Capacity building','P07':'Adaptation','P08':'Loss and damage','P09':'Mitigation ambition',
 'P10':'Differential vulnerability','P11':'Knowledge inclusion','P12':'Just transition and feasibility'}
RESPONSES=['Accepted','Partially accepted','Rejected','Clarified','Acknowledged','Generic revision','Cross-reference','Not applicable','Unavailable','Indeterminate']
TOPICS=['Physical climate science','Scientific methodology','Vulnerability and impacts','Adaptation','Mitigation','Equity','Development','Finance','Technology','Knowledge inclusion','Institutional procedure','Editorial','Other / insufficient context']
SOURCES=['WGI-I','WGI-F','WGII-I','WGIII-I','WGIII-F']
ACTORS=['Government','Individual reviewer']
CODING_COLUMNS=['Record ID','Source ID','Actor','Original comment','Original response','Coding status','Coder','Codebook version','Primary topic','Secondary topic','Object of intervention','Requested action',*JCOLS,'Explicit referent','Intended beneficiary','Representative claim','Priority assessed','Priority codes','Response code','Author-reported change','Textual outcome','Coding uncertainty','Researcher validation','Notes']
PROV=['comment_id','excel_row','reviewer','country','affiliation','from_page','from_line','to_page','to_line','filename']
PR_COLUMNS=['Record ID','Priority','Direction','Specific proposition','Constituency','Alignment','Responsiveness','Evidence source','Excel row','Validation','Actor','Source ID','Coding uncertainty']

def read(name):
    with (D/name).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def write(name,rows,cols=None):
    cols=cols or list(rows[0]);
    with (D/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore'); w.writeheader();w.writerows(rows)
def digest(name): return hashlib.sha256((D/name).read_bytes()).hexdigest()

def assemble():
    raw=read(RAW); pilot=read(PILOT); ann=read(ANN); pp=read(PILOT_PR); ap=read(ANN_PR)
    rm={r['record_id']:r for r in raw}; pm={r['Record ID']:r for r in pilot}; am={r['Record ID']:r for r in ann}
    assert len(raw)==len(rm)==405 and len(pilot)==len(pm)==40 and len(ann)==len(am)==365
    assert not(set(pm)&set(am)) and set(pm)|set(am)==set(rm)
    priority_by=collections.defaultdict(list)
    for r in pp+ap: priority_by[r['Record ID']].append(r)
    coded=[]; priority=[]
    for r in raw:
        rid=r['record_id']; ispilot=rid in pm; a=dict(pm[rid] if ispilot else am[rid]);
        x={k:a.get(k,'') for k in CODING_COLUMNS};
        x.update({'Record ID':rid,'Source ID':r['source_id'],'Actor':r['actor'],'Original comment':r['comment'],'Original response':r['response'],
                  'Coding status':'Pilot coded v1.0' if ispilot else 'Full corpus coded v1.0','Coder':'ChatGPT LLM; researcher review of pilot' if ispilot else 'ChatGPT LLM; validation pending',
                  'Codebook version':'1.0 frozen','Researcher validation':'Pilot approved; no independent double coding' if ispilot else 'Pending',
                  **{k:r[k] for k in PROV}})
        codes=[]
        for pr in priority_by[rid]:
            y={k:pr.get(k,'') for k in PR_COLUMNS}; y.update({'Evidence source':r['filename'],'Excel row':r['excel_row'],'Actor':r['actor'],'Source ID':r['source_id'],
            'Coding uncertainty':x['Coding uncertainty'],'Validation':'Pilot approved; no independent double coding' if ispilot else 'Pending'})
            assert y['Priority'] in PRIORITIES and y['Direction'] in ['Advances','Qualifies','Opposes','Neutral','Unclear','Neutral / Unclear']
            assert y['Alignment']=='Not assessed' and y['Responsiveness']=='Not assessed' and y['Specific proposition']
            assert y['Priority'] not in codes, (rid,y['Priority']);codes.append(y['Priority']);priority.append(y)
        # preserve the actual pilot assignments, including their sequence.
        expected=[v.strip() for v in x['Priority codes'].split(';') if v.strip() and v.strip()!='None']
        assert set(expected)==set(codes),(rid,expected,codes)
        assert x['Priority assessed']=='Yes' and x['Primary topic'] in TOPICS and (not x['Secondary topic'] or x['Secondary topic'] in TOPICS), (rid,x['Primary topic'],x['Secondary topic'])
        for k in JCOLS: x[k]=int(x[k]); assert x[k] in (0,1)
        assert x[JCOLS[-1]]==int(sum(x[k] for k in JCOLS[:-1])==0),rid
        assert x['Response code'] in RESPONSES and x['Author-reported change'] in ['Yes','No','Unclear','Unavailable']
        assert bool(r['response'].strip())==(x['Response code']!='Unavailable'),rid
        assert x['Textual outcome']=='Unobservable' and x['Notes'] and x['Representative claim'] in ['Explicit','Absent','Unclear']
        assert x['Coding uncertainty'] in ['Low','Medium','High']
        assert (x['Author-reported change']=='Unavailable')==(x['Response code']=='Unavailable'),rid
        if ispilot:
            # Substantive pilot fields must be unchanged. Only status metadata differ.
            for k in CODING_COLUMNS[8:]:
                if k=='Researcher validation': continue
                assert str(x[k])==str(pm[rid][k]),(rid,k,x[k],pm[rid][k])
        coded.append(x)
    assert len(coded)==405 and len({x['Record ID'] for x in coded})==405
    assert collections.Counter(x['Actor'] for x in coded)=={'Government':182,'Individual reviewer':223}
    assert sum(x['Response code']=='Unavailable' for x in coded)==155
    assert sum(x['Coding status'].startswith('Pilot') for x in coded)==40
    assert len([y for y in priority if y['Record ID'] in pm])==18
    write('ipcc_full_coded_v1.csv',coded,CODING_COLUMNS+PROV)
    write('ipcc_full_priority_positions_v1.csv',priority,PR_COLUMNS)
    return coded,priority,rm

def stats(coded,priority):
    # Scope is the available corpus. WGII-F is not observed; never impute zero.
    out=[]
    def add(group,category,scope,n,den):
        out.append({'Analysis':group,'Category':category,'Scope':scope,'Count':n,'Denominator':den,'Percent':round(100*n/den,4) if den else ''})
    for actor in ['All']+ACTORS:
        for source in ['All']+SOURCES:
            subset=[r for r in coded if (actor=='All' or r['Actor']==actor) and (source=='All' or r['Source ID']==source)]
            if not subset: continue
            ids={r['Record ID'] for r in subset}; prs=[r for r in priority if r['Record ID'] in ids];scope=actor+' | '+source;n=len(subset)
            add('Coverage','Coded comments',scope,n,n)
            add('Coverage','At least one priority',scope,len({r['Record ID'] for r in prs}),n)
            for topic in TOPICS: add('Primary topic',topic,scope,sum(r['Primary topic']==topic for r in subset),n)
            for j in JCOLS: add('Justification',j[3:],scope,sum(r[j] for r in subset),n)
            for p,name in PRIORITIES.items(): add('Priority',p+' '+name,scope,len({r['Record ID'] for r in prs if r['Priority']==p}),n)
            for d in ['Advances','Qualifies','Opposes','Neutral','Unclear','Neutral / Unclear']: add('Priority direction',d,scope,sum(r['Direction']==d for r in prs),len(prs))
            available=[r for r in subset if r['Response code']!='Unavailable']; specific=[r for r in available if r['Response code'] in ['Accepted','Partially accepted','Rejected']]
            for resp in RESPONSES:
                add('Response—all comments',resp,scope,sum(r['Response code']==resp for r in subset),n)
                if resp!='Unavailable': add('Response—available replies',resp,scope,sum(r['Response code']==resp for r in available),len(available))
                if resp in ['Accepted','Partially accepted','Rejected']: add('Response—specific dispositions only',resp,scope,sum(r['Response code']==resp for r in specific),len(specific))
            for u in ['Low','Medium','High']: add('Coding uncertainty',u,scope,sum(r['Coding uncertainty']==u for r in subset),n)
            for c in ['Explicit','Absent','Unclear']: add('Representative claim',c,scope,sum(r['Representative claim']==c for r in subset),n)
    write('ipcc_full_statistics_v1.csv',out)
    return out

def overlaps(coded,rm):
    """Known non-exhaustive overlap audit; no deletion/deduplication of source rows."""
    groups=[('O01','WGI-F',['419','421','423','425','427','429','431','455','463'],'Umbrella and issue-specific requests','WGI general comment summarises scientific, length, terminology and national concerns also raised in narrower records.'),
            ('O02','WGIII-F',['604','606','608','610','612'],'Umbrella and repeated section proposals','Comment 604 contains detailed B3 proposals repeated in the four specific records.'),
            ('O03','WGIII-F',['552','554','556','558','560','562'],'Umbrella and repeated issue proposals','Comment 552 contains thematic statements repeated in the following records; unique national concerns also occur in umbrella.'),
            ('O04','WGII-I',['66689','68297'],'Near-identical separate records','Same requests on SR15 citation, confidence, intermediate warming levels and species shelters.'),
            ('O05','WGII-I',['66693','68311'],'Near-identical separate records','Same criticism of adaptation progress and missing confidence.'),
            ('O06','WGIII-I',['15339','3769'],'Near-identical separate records','Same differentiated consumption/population explanation.'),
            ('O07','WGIII-I',['15347','3781'],'Near-identical separate records','Same food-sector comparison and developing-country necessities concern.')]
    result=[]
    for gid,src,ids,kind,note in groups:
        for idx,cid in enumerate(ids):
            matches=[r for r in rm.values() if r['source_id']==src and r['comment_id']==cid]
            assert len(matches)==1,(gid,cid)
            r=matches[0];result.append({'Overlap group':gid,'Record ID':r['record_id'],'Source ID':src,'Original comment ID':cid,'Relation':kind,'Role':'Umbrella' if idx==0 and gid in ['O01','O02','O03'] else 'Related submission','Notes':note,'Treatment':'Retain original row; sensitivity checks only; not independent argument counts.'})
    normalized=collections.defaultdict(list)
    for r in rm.values(): normalized[(r['source_id'],' '.join(r['comment'].lower().split()))].append(r)
    exact=[group for group in normalized.values() if len(group)>1]
    for i,group in enumerate(exact,1):
        for r in group: result.append({'Overlap group':f'EX{i:02d}','Record ID':r['record_id'],'Source ID':r['source_id'],'Original comment ID':r['comment_id'],'Relation':'Exact normalised text','Role':'Repeated text','Notes':'Same lowercase whitespace-normalised comment text within source.','Treatment':'Retain row; do not infer independent evidence.'})
    write('ipcc_overlap_audit_v1.csv',result)
    return result

def create_workbook(coded,priority,overlap):
    from artifact_tool import Blob,SpreadsheetFile
    w=SpreadsheetFile.import_xlsx(Blob.load(str(D/'IPCC_AR6_Master_Pilot_v1.xlsx')))
    try: w.render({'sheet_name':'15 Coding v1','range':'A1:G3','scale':0.7}).save(str(D/'_ipcc_existing_preview.png'))
    except Exception as e: print('Existing render:',str(e)[:250])
    s=w.worksheets.get_item('15 Coding v1'); original=s.get_range('A2:E406').values
    old={str(r[0]):r for r in original}
    assert len(old)==405
    # Verify original evidence in the workbook before touching analytical cells.
    for r in coded:
        o=old[r['Record ID']]; assert str(o[1])==r['Source ID'] and str(o[2])==r['Actor'];
        assert str(o[3] or '')==r['Original comment'] and str(o[4] or '')==r['Original response'],r['Record ID']
    # Match the existing sheet's source order, preserving columns A:E exactly.
    cm={r['Record ID']:r for r in coded}; ordered=[cm[str(r[0])] for r in original]
    s.get_range('F2:AE406').values=[[r[k] if r[k]!='' else None for k in CODING_COLUMNS[5:]] for r in ordered]
    s.get_range('F1:AE1').format={'fill':'#176D72','font':{'bold':True,'color':'#FFFFFF'},'wrap_text':True,'row_height':36}
    s.get_range('F2:AE406').format.wrap_text=True
    s.get_range('AC2:AD406').format.column_width=25;s.get_range('AE2:AE406').format.column_width=70
    s.get_range('D2:E406').format.column_width=62;s.get_range('A2:AE406').format.row_height=55
    s.freeze_panes.freeze_rows(1)
    s.tables.add('A1:AE406',True,'FullCodingV1')
    ps=w.worksheets.get_item('16 Priority positions'); ps.get_range_by_indexes(0,0,len(priority)+1,len(PR_COLUMNS)).values=[PR_COLUMNS]+[[r[k] for k in PR_COLUMNS] for r in priority]
    def format_sheet(sheet,rows,cols,table):
        area=sheet.get_range_by_indexes(0,0,rows,cols);area.format.wrap_text=True
        area.format.column_width=22;area.format.row_height=40
        sheet.get_range_by_indexes(0,0,1,cols).format={'fill':'#176D72','font':{'bold':True,'color':'#FFFFFF'},'wrap_text':True,'row_height':32}
        sheet.freeze_panes.freeze_rows(1)
        if table: sheet.tables.add(area,True,table)
    format_sheet(ps,len(priority)+1,len(PR_COLUMNS),'FullPriorityV1');ps.get_range('D:D').format.column_width=65;ps.get_range('E:E').format.column_width=36;ps.get_range('H:H').format.column_width=47
    # README documents the frozen and authoritative versions without modifying old pilot summary.
    readme=w.worksheets.get_item('00 Readme')
    replacements={7:'Use sheets 13–17 and 19–21 for current analysis. Original 02–12 are archival v0.1. Teal headers denote analysis; 1/0 are assessed present/absent.',
                  8:'40 pilot observations reviewed and approved by user; retained without changes to substantive decisions. No independent double coding.',
                  12:'All 405 written comments coded using frozen v1.0: 40 approved pilot + 365 new LLM-assisted annotations pending verification. Plenary, comparator and text tracing remain templates.',
                  15:'Full coding completed with the same codebook; inspect Medium/High uncertainty and known overlaps before drawing conclusions.',
                  16:'Version 1.0 frozen by researcher. Current coding: 15 Coding v1 and 16 Priority positions. 18 Pilot v1 summary retains original pilot counts.',
                  17:'Pilot approved; 365 new records not independently verified. Section 3 alignment/responsiveness not assessed.'}
    for row,text in replacements.items():readme.get_range(f'B{row}').values=[[text]]
    readme.get_range('A19:B22').values=[['Authoritative results','19 Full summary; formula-driven counts, not representation estimates.'],['Overlap audit','20 Overlap audit: examples of nested and near-identical submissions; all original records retained.'],['Coding audit','21 Full coding audit: validation, exceptions and interpretation constraints.'],['Reproduction','04_ipcc_full_coding.py joins recorded annotations with raw and pilot CSVs, validates and exports counts; not an automated semantic classifier.']]
    readme.get_range('A19:B22').format.wrap_text=True;readme.get_range('A19:B22').format.row_height=50
    # New formula-driven descriptive tables: all records vs actors. Missing stage explicitly shown.
    sm=w.worksheets.add('19 Full summary');sm.merge_cells('A1:F1');sm.get_range('A1').values=[['AR6 SPM review corpus | frozen codebook v1.0']]
    sm.get_range('A1:F1').format={'fill':'#163B49','font':{'bold':True,'color':'#FFFFFF'},'row_height':32}
    sm.merge_cells('A2:F2');sm.get_range('A2').values=[['All counts refer to available original comment rows; no representational alignment or textual influence inferred. WGII final government review missing.']];sm.get_range('A2:F2').format.wrap_text=True;sm.get_range('A2:F2').format.row_height=33
    cbase="'15 Coding v1'!"; pbase="'16 Priority positions'!";p_end=len(priority)+1
    def cr(col):return f'{cbase}${col}$2:${col}$406'
    def pr(col):return f'{pbase}${col}$2:${col}${p_end}'
    rows=[]; formulas=[]; headings=[]
    # Write labels and formulas in blocks. Columns B/C/D counts, E total share, F scope notes.
    def header(label):
        rows.append([label,'All','Government','Individual reviewer','% of all comments','Definition / denominator']);formulas.append([None]*4);headings.append(len(rows)+3)
    def metric(label,total,g,i,denom,notes):
        rows.append([label,None,None,None,None,notes]);n=len(rows)+3;formulas.append([total,g,i,f'=IFERROR(B{n}/{denom},0)' if denom else None]);return n
    def cc(col,criterion,actor=None):
        if actor is None:return f'=COUNTIF({cr(col)},{criterion})'
        return f'=COUNTIFS({cr(col)},{criterion},{cr("C")},"{actor}")'
    def pc(col,criterion,actor=None):
        if actor is None:return f'=COUNTIF({pr(col)},{criterion})'
        return f'=COUNTIFS({pr(col)},{criterion},{pr("K")},"{actor}")'
    header('Coverage')
    totalrow=metric('Coded comments',f'=COUNTA({cr("A")})',cc('C','"Government"'),cc('C','"Individual reviewer"'),None,'All available original comment rows')
    metric('Pilot comments',cc('F','"Pilot coded v1.0"'),cc('F','"Pilot coded v1.0"','Government'),cc('F','"Pilot coded v1.0"','Individual reviewer'),f'$B${totalrow}','Researcher-approved pilot, no independent double coding')
    metric('New coded comments',cc('F','"Full corpus coded v1.0"'),cc('F','"Full corpus coded v1.0"','Government'),cc('F','"Full corpus coded v1.0"','Individual reviewer'),f'$B${totalrow}','LLM-assisted; researcher validation pending')
    metric('At least one priority',f'=COUNTIFS({cr("X")},"Yes",{cr("Y")},"<>None")',f'=COUNTIFS({cr("X")},"Yes",{cr("Y")},"<>None",{cr("C")},"Government")',f'=COUNTIFS({cr("X")},"Yes",{cr("Y")},"<>None",{cr("C")},"Individual reviewer")',f'$B${totalrow}','Unique comments with one or more priority codes')
    metric('No applicable priority',cc('Y','"None"'),cc('Y','"None"','Government'),cc('Y','"None"','Individual reviewer'),f'$B${totalrow}','Assessed, no match; not uncoded')
    assignrow=metric('Priority assignments',f'=COUNTA({pr("A")})',pc('K','"Government"'),pc('K','"Individual reviewer"'),None,'Comment × priority rows; multiple per comment permitted')
    header('Source coverage')
    for src in SOURCES:metric(src,cc('B',f'"{src}"'),cc('B',f'"{src}"','Government'),cc('B',f'"{src}"','Individual reviewer'),f'$B${totalrow}','Counts of retained Chinese-labelled records')
    rows.append(['WGII-F',None,None,None,None,'Not retrieved; missing, not zero']);formulas.append([None]*4)
    header('Stated justification (multiple allowed)')
    for col,name in zip('MNOPQRST',JUST):metric(name,cc(col,'1'),cc(col,'1','Government'),cc(col,'1','Individual reviewer'),f'$B${totalrow}','Percentages can sum to >100%')
    header('Primary topic')
    for name in TOPICS:metric(name,cc('I',f'"{name}"'),cc('I',f'"{name}"','Government'),cc('I',f'"{name}"','Individual reviewer'),f'$B${totalrow}','One primary topic per comment')
    header('Priority addressed (multiple allowed)')
    for p,name in PRIORITIES.items():metric(p+' '+name,pc('B',f'"{p}"'),pc('B',f'"{p}"','Government'),pc('B',f'"{p}"','Individual reviewer'),f'$B${totalrow}','Unique comment-priority pair; not support or representation')
    header('Priority direction (assignment-level)')
    for d in ['Advances','Qualifies','Opposes','Neutral','Unclear']:metric(d,pc('C',f'"{d}"'),pc('C',f'"{d}"','Government'),pc('C',f'"{d}"','Individual reviewer'),None,'Counts over priority assignments; directional share in CSV')
    header('Author response (all original comments)')
    for r in RESPONSES:metric(r,cc('Z',f'"{r}"'),cc('Z',f'"{r}"','Government'),cc('Z',f'"{r}"','Individual reviewer'),f'$B${totalrow}','Recorded replies only; unavailable ≠ rejected')
    header('Coding uncertainty')
    for r in ['Low','Medium','High']:metric(r,cc('AC',f'"{r}"'),cc('AC',f'"{r}"','Government'),cc('AC',f'"{r}"','Individual reviewer'),f'$B${totalrow}','LLM coding flag; not a probability or reliability statistic')
    header('Explicit representative claim')
    for r in ['Explicit','Absent','Unclear']:metric(r,cc('W',f'"{r}"'),cc('W',f'"{r}"','Government'),cc('W',f'"{r}"','Individual reviewer'),f'$B${totalrow}','Explicit claims to speak for another constituency only')
    end=len(rows)+3;sm.get_range(f'A4:F{end}').values=rows
    # Only write formula cells individually; avoid clearing static labels and header rows.
    for idx,fr in enumerate(formulas,4):
        if any(fr):sm.get_range(f'B{idx}:E{idx}').formulas=[fr]
    sm.get_range(f'A4:F{end}').format.wrap_text=True;sm.get_range(f'A4:F{end}').format.row_height=29
    sm.get_range('A:A').format.column_width=40;sm.get_range('B:D').format.column_width=17;sm.get_range('E:E').format.column_width=20;sm.get_range('F:F').format.column_width=54
    sm.get_range(f'E4:E{end}').set_number_format('0.0%')
    for h in headings:sm.get_range(f'A{h}:F{h}').format={'fill':'#176D72','font':{'bold':True,'color':'#FFFFFF'},'wrap_text':True,'row_height':28}
    sm.freeze_panes.freeze_rows(4)
    ov=w.worksheets.add('20 Overlap audit');oc=list(overlap[0]);ov.get_range_by_indexes(0,0,len(overlap)+1,len(oc)).values=[oc]+[[r[k] for k in oc] for r in overlap];format_sheet(ov,len(overlap)+1,len(oc),'KnownOverlapV1');ov.get_range('F:H').format.column_width=43
    au=w.worksheets.add('21 Full coding audit');audit=[['Check / decision','Result / guidance'],['Corpus integrity','405 unique IDs: 182 government, 223 individual reviewer. 40 pilot and 365 new. Original source comment/response text verified against input workbook.'],['Pilot preservation','All substantive fields and 18 priority rows retained; only validation and version metadata updated. User reviewed and approved; no independent double coding.'],['Coding coverage','All eight binary justification fields assessed; exactly one primary topic; priority assessed Yes for all; no blank priority assessment; explicit absence distinguished from missing.'],['Response availability','155 FGD comments have no author responses; 250 have a recorded response. No unavailable response coded as rejection.'],['Response classification','A generic reply is not a specific disposition. Explicit agreement may be recorded even when the passage was removed; independent textual outcome remains unobservable.'],['Frozen codebook','Definitions in 13 and 14 unchanged. Headline statements counted as text; box and authorship used as descriptive object labels; praise without an edit is Other / no requested change; capacity-building topic mapped to institutional procedure with P06 for priority.'],['Uncertainty','Medium/high flags require targeted human review. Some threshold/pathway, feasibility and inclusion codes are borderline under pilot definitions.'],['Overlapping submissions','Nested general and specific rows and near-identical text retained because the unit is original comment row. 20 Overlap audit lists known overlaps, not exhaustive.'],['Priority directions','Direction concerns specific proposition and may be technical framing rather than political endorsement. P09 includes both scientific framing and policy goals. Do not equate P09 or Advances with support for mitigation ambition.'],['Representation','No relational alignment, responsiveness, effectiveness or aggregate representation score assigned. Independent constituency benchmark remains provisional.'],['Data gaps','WGII FGD comments and WGII/WGIII FGD SPM drafts not retrieved; author responses missing for FGD. ENB plenary coding and textual comparisons not yet completed.'],['Replication','Python joins saved LLM annotations and source records; computational results reproducible; an independent LLM run need not produce the same decisions.']]
    au.get_range_by_indexes(0,0,len(audit),2).values=audit;format_sheet(au,len(audit),2,'FullAuditV1');au.get_range('A:A').format.column_width=32;au.get_range('B:B').format.column_width=115;au.get_range('A2:B13').format.row_height=55
    # Final scoped checks.
    print(w.inspect({'kind':'table','range':'19 Full summary!A4:F10','include':'values,formulas','table_max_rows':7,'table_max_cols':6}).ndjson)
    print(w.inspect({'kind':'match','search_term':'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A','options':{'use_regex':True,'max_results':20},'summary':'formula error scan'}).ndjson[:2500])
    try:w.render({'sheet_name':'19 Full summary','range':'A1:F15','scale':1}).save(str(D/'_ipcc_full_preview.png'))
    except Exception as e:print('Final render:',str(e)[:250])
    SpreadsheetFile.export_xlsx(w).save(str(D/'IPCC_AR6_Master_Full_Coded_v1.xlsx'))

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--workbook',action='store_true');args=ap.parse_args()
    coded,priority,rm=assemble();res=stats(coded,priority);overlap=overlaps(coded,rm)
    summary={'comments':len(coded),'actors':dict(collections.Counter(r['Actor'] for r in coded)),'pilot':sum(r['Coding status'].startswith('Pilot') for r in coded),
             'priority_comments':len({r['Record ID'] for r in priority}),'priority_assignments':len(priority),'directions':dict(collections.Counter(r['Direction'] for r in priority)),
             'responses':dict(collections.Counter(r['Response code'] for r in coded)), 'uncertainty':dict(collections.Counter(r['Coding uncertainty'] for r in coded)),
             'justifications':{j:sum(r[j] for r in coded) for j in JCOLS},'input_sha256':{n:digest(n) for n in [RAW,PILOT,PILOT_PR,ANN,ANN_PR]}}
    (D/'ipcc_full_validation_v1.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding='utf-8');print(json.dumps(summary,indent=2,ensure_ascii=False))
    if args.workbook:create_workbook(coded,priority,overlap)
