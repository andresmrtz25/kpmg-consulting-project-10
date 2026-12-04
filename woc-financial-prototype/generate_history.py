"""Generate aggregate history from the original WOC course CSV (not distributed)."""
import csv, sys
from collections import defaultdict
from decimal import Decimal
if len(sys.argv)!=2:
    raise SystemExit('Usage: python generate_history.py path/to/original_woc_csv > historical-aggregates.csv')
groups=defaultdict(list); ids=set()
with open(sys.argv[1],encoding='utf-8-sig',newline='') as f:
    for row in csv.DictReader(f):
        if row['Investment_ID'] in ids: raise ValueError('Duplicate investment ID')
        ids.add(row['Investment_ID'])
        groups[(row['Location'],row['Asset_Type'])].append(Decimal(row['ROI_Percent']))
w=csv.writer(sys.stdout,lineterminator='\n');w.writerow(['Location','Asset_Type','Record_Count','Mean_Reported_ROI_Percent'])
for (location,asset),values in sorted(groups.items()):
    w.writerow([location,asset,len(values),f'{sum(values)/len(values):.10f}'])
