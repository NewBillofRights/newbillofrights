import json,sys,csv
bills=json.load(open(sys.argv[1])); ex=json.load(open(sys.argv[2])); roster=json.load(open(sys.argv[3]))
by={r['bioguide']:r for r in roster if r['bioguide']}
rows=[]; nex=0
for b in bills:
    for a in b['matches']:
        if b['bill'] in ex.get(a,[]): nex+=1; continue
        url=f"https://www.congress.gov/bill/{b['congress']}th-congress/"+{'hr':'house-bill','s':'senate-bill','hjres':'house-joint-resolution','sjres':'senate-joint-resolution'}[b['type']]+f"/{b['number']}"
        for role,ids in (('sponsor',b['sponsors']),('cosponsor',b['cosponsors'])):
            for i in ids:
                m=by.get(i)
                if not m: continue
                rows.append(dict(name=m['name'],party=m['party'],chamber_2027=m['chamber'],state=m['state'],seat=m['seat'],status=m['status'],bioguide=i,amendment=a,tier='1-bill',role=role,
                  evidence=f"{b['bill'].upper()}: {b['title'][:160]}",introduced=b['introduced'],source=url))
json.dump(rows,open(sys.argv[4],'w'),indent=1)
from collections import Counter,defaultdict
print('excluded bill-amendment pairs:',nex,' evidence rows:',len(rows))
mem=defaultdict(set)
for r in rows: mem[r['amendment']].add((r['bioguide'],r['party']))
print(f"{'amendment':22} members  R   D   other")
for a,s in sorted(mem.items(),key=lambda x:-len(x[1])):
    c=Counter(p for _,p in s); print(f"{a:22} {len(s):5} {c['R']:4} {c['D']+c['DFL']:4} {sum(v for k,v in c.items() if k not in ('R','D','DFL')):4}")
print('members with any tier-1 evidence:',len({r['bioguide'] for r in rows}),'of',sum(1 for r in roster if r['bioguide']))
