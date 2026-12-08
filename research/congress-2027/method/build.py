import json,sys,csv
from collections import Counter,defaultdict
d,out=sys.argv[1],sys.argv[2]
roster=json.load(open(f'{d}/roster.json')); fixst={r['name']:r for r in roster if r['seat']=='Delegate'}
rows=sum((json.load(open(f'{d}/{t}.json')) for t in ('tier1','tier2','tier3','tier4')),[])
for r in rows:
    if r['name'] in fixst and r['state']=='Wyoming': r['state']=fixst[r['name']]['state']; r['seat']='Delegate'
A=['campaign-finance','term-limits','redistricting','pardon-reform','ethics','lobbying','executive-compliance','privacy','thirteenth-exception']
F=['name','party','chamber_2027','state','seat','status','bioguide','amendment','tier','role','evidence','introduced','source']
rows.sort(key=lambda r:(r['state'],r['chamber_2027'],r['name'],A.index(r['amendment']),r['tier']))
with open(f'{out}/evidence.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=F,extrasaction='ignore'); w.writeheader(); w.writerows(rows)
code={'1-bill':'B','2-vote':'V','3-pledge':'P','4-statement':'S'}
cell=defaultdict(lambda: defaultdict(Counter))
for r in rows: cell[r['name']+'|'+r['state']][r['amendment']][code[r['tier']]]+=1
with open(f'{out}/members.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['name','party','chamber_2027','state','seat','status']+A+['issues_with_evidence'])
    for m in sorted(roster,key=lambda x:(x['state'],x['chamber'],str(x['seat']))):
        c=cell.get(m['name']+'|'+m['state'],{})
        vals=[' '.join(f"{k}{v}" for k,v in sorted(c[a].items())) if a in c else '' for a in A]
        w.writerow([m['name'],m['party'],m['chamber'],m['state'],m['seat'],m['status']]+vals+[sum(1 for v in vals if v)])
pp=lambda p:'R' if p=='R' else ('D' if p in('D','DFL') else 'other')
st=defaultdict(lambda: defaultdict(set))
for r in rows: st[(r['amendment'],r['tier'])][pp(r['party'])].add(r['name']+r['state'])
print('rows',len(rows),'members with evidence',len({r['name']+r['state'] for r in rows}))
for a in A: print(f"{a:22}"+'  '.join(f"{t[2:]}: R{len(st[(a,t)]['R'])}/D{len(st[(a,t)]['D'])}" for t in ('1-bill','3-pledge','4-statement') if st[(a,t)]))
me=[r for r in roster if r['status']=='member-elect']; s4={r['name'] for r in rows if r['tier']=='4-statement' and r['status']=='member-elect'}
print('members-elect with statements:',len(s4),'of',len(me), Counter(pp(r['party']) for r in me if r['name'] in s4))
