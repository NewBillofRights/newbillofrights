import json,sys,unicodedata
rows=json.load(open(sys.argv[1])); cur=json.load(open(sys.argv[2]))
ST={'Alabama':'AL','Alaska':'AK','Arizona':'AZ','Arkansas':'AR','California':'CA','Colorado':'CO','Connecticut':'CT','Delaware':'DE','Florida':'FL','Georgia':'GA','Hawaii':'HI','Idaho':'ID','Illinois':'IL','Indiana':'IN','Iowa':'IA','Kansas':'KS','Kentucky':'KY','Louisiana':'LA','Maine':'ME','Maryland':'MD','Massachusetts':'MA','Michigan':'MI','Minnesota':'MN','Mississippi':'MS','Missouri':'MO','Montana':'MT','Nebraska':'NE','Nevada':'NV','New Hampshire':'NH','New Jersey':'NJ','New Mexico':'NM','New York':'NY','North Carolina':'NC','North Dakota':'ND','Ohio':'OH','Oklahoma':'OK','Oregon':'OR','Pennsylvania':'PA','Rhode Island':'RI','South Carolina':'SC','South Dakota':'SD','Tennessee':'TN','Texas':'TX','Utah':'UT','Vermont':'VT','Virginia':'VA','Washington':'WA','West Virginia':'WV','Wisconsin':'WI','Wyoming':'WY'}
n=lambda s: unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
fixed=0
for r in rows:
    if r['status']!='member-elect': continue
    last=n(r['name'].split()[-1].replace('Jr.','').replace('III',''))
    hits=[p for p in cur if n(p['name']['last'])==last and p['terms'][-1]['state']==ST.get(r['state'],'?')]
    if len(hits)==1:
        p=hits[0]; print(f"FIX {r['name']:28} {r['state']:14} -> {p['name'].get('official_full')} ({p['id']['bioguide']}, now {p['terms'][-1]['type']})")
        r['status']='returning'; r['bioguide']=p['id']['bioguide']; fixed+=1
json.dump(rows,open(sys.argv[1],'w'),indent=1)
from collections import Counter
print('fixed',fixed); print(Counter((r['chamber'],r['status']) for r in rows))
