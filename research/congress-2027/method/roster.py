import json,re,sys
wt=open(sys.argv[1]).read().split('\n'); cur=json.load(open(sys.argv[2])); hist=json.load(open(sys.argv[3]))
def wid(p): return (p.get('id',{}).get('wikipedia') or '').replace('_',' ')
idx={}
for src,lab in ((hist,'former'),(cur,'current')):
    for p in src:
        if wid(p): idx[wid(p)]=(p,lab)
rows=[]; chamber=None; state=None
for i,l in enumerate(wt):
    if l.startswith('=== Senate'): chamber='Senate'
    if l.startswith('===Representatives'): chamber='House'
    if l.startswith('===Senate membership changes'): break
    m=re.match(r'^====\s*\[\[[^|\]]+\|([^\]]+)\]\]\s*====',l)
    if m: state=m.group(1); continue
    if not chamber or not l.startswith(': {{Party stripe'): continue
    if 'TBD' in l and '[[' not in l:
        d=re.search(r'\{\{ushr\|[^|]+\|([^|}]+)',l); rows.append(dict(chamber=chamber,state=state,seat=d.group(1) if d else '',name='TBD',wiki='',party='',status='undecided',bioguide='')); continue
    seat=re.search(r'\{\{ushr\|[^|]+\|([^|}]+)',l); seat=seat.group(1) if seat else re.search(r'\}\}(\d)\.',l).group(1)
    lk=re.search(r'\[\[([^|\]]+)(?:\|([^\]]+))?\]\]\s*\(([A-Z]+)\)',l)
    if not lk: print('UNPARSED',i,l[:120],file=sys.stderr); continue
    title,disp,party=lk.group(1),lk.group(2) or lk.group(1),lk.group(3)
    hit=idx.get(title)
    status='returning' if hit and hit[1]=='current' else ('former member returning' if hit else 'member-elect')
    rows.append(dict(chamber=chamber,state=state,seat=seat,name=disp,wiki=title,party=party,status=status,bioguide=hit[0]['id']['bioguide'] if hit else ''))
json.dump(rows,open(sys.argv[4],'w'),indent=1)
from collections import Counter
print('total',len(rows)); print(Counter((r['chamber'],r['status']) for r in rows)); print(Counter((r['status'],r['party']) for r in rows if r['status']!='returning'))
