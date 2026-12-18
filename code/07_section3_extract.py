"""Reproduce the targeted written-review comparator evidence for Section 3.
Run: python 07_section3_extract.py /path/to/replication /path/to/output.csv
Requires openpyxl. Row list is purposive and frozen, not a random sample.
No new interpretive coding is calculated; see case matrix for saved annotations.
"""
import csv, sys
from pathlib import Path
from openpyxl import load_workbook
source = Path(sys.argv[1]) / "IPCC_AR6_WGIII_FGD_CommentsResponses_SPM.xlsx"
output = Path(sys.argv[2])
# (Excel row: (expected comment ID, analytical topic)).
selection = {
    709:(604,"historical emissions and differentiation, China umbrella"),
    813:(610,"historical emissions and differentiation, China"),
    776:(11908,"SIDS emissions visibility"),786:(12486,"historical emissions"),
    793:(13516,"historical emissions"),800:(11910,"historical emissions"),
    937:(11912,"SIDS classification"),939:(13046,"LDC/SIDS classification"),
    1021:(11916,"SIDS classification"),
    1251:(7022,"emerging economy terminology"),
    1254:(6894,"technology adoption barriers"),
    4588:(12986,"developed-country financial support"),
    4590:(15648,"finance commitment"),4591:(6994,"international finance"),
    4592:(12054,"finance commitment"),4593:(13590,"finance commitment"),
    4596:(756,"developed-country financial support, China"),
    4598:(12814,"finance commitment"),4611:(13594,"loss and damage finance"),
    4619:(12058,"loss and damage finance"),4622:(6996,"loss and damage finance"),
    4646:(760,"scope of finance, China"),4653:(12062,"vulnerable small-island finance"),
    4673:(12064,"finance commitment"),4685:(13602,"debt and vulnerability")
}
ws=load_workbook(source, read_only=True, data_only=True).active
with output.open("w",encoding="utf-8-sig",newline="") as f:
    w=csv.writer(f)
    w.writerow(["source_file","excel_row","comment_id","draft_from_page","draft_from_line","draft_to_page","draft_to_line","reviewer","topic_locator","original_comment"])
    count=0
    for i,r in enumerate(ws.values,1):
        if i not in selection: continue
        expected,topic=selection[i]
        assert int(r[0])==expected,(i,r[0],expected)
        w.writerow([source.name,i,r[0],*r[1:5],r[6],topic,r[5]])
        count+=1
    assert count==len(selection)
print(f"Verified {count} selected source rows against archived comment IDs; no census or frequency inference.")
