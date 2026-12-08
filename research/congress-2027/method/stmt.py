import json,sys,urllib.request,urllib.parse,re,time
roster=json.load(open(sys.argv[1])); pages=json.load(open(sys.argv[2])); rules=json.load(open(sys.argv[3])); out=sys.argv[4]
UA={'User-Agent':'NBoR-research/1.0 (michael@newbillofrights.net)'}
EXTRA={"campaign-finance":["money (in|out of) politics","get (big )?money out","corporate pac","pac money","citizens united","campaign finance","dark money","super pacs?"],
"term-limits":["term limits?\\b"],"redistricting":["gerrymander","fair maps","redistricting"],"pardon-reform":["\\bpardon"],
"ethics":["stock trading","trad(e|ing) (individual )?stocks","ban (members of congress|lawmakers|politicians|members) from (owning|trading)","insider trading","supreme court ethics","code of ethics"],
"lobbying":["lobbyists?","revolving door","drain the swamp"],"executive-compliance":["defy (the )?courts?","obey (the )?courts?","court orders?","ignore (the )?courts?"],
"privacy":["surveillance","fourth amendment","data brokers?","warrantless"],"thirteenth-exception":["thirteenth amendment","13th amendment","involuntary servitude","prison labor","slavery as (a )?punishment"]}
SKIP={"privacy":["privacy"]}
R={a:[re.compile(p,re.I) for p in rules[a]+EXTRA[a]] for a in rules}
me=[r for r in roster if r['status']=='member-elect']
wtext={}
for i in range(0,len(me),20):
    for r in me[i:i+20]:
        q='https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode({'action':'query','prop':'extracts','explaintext':1,'titles':r['wiki'],'format':'json','redirects':1})
        try: d=json.load(urllib.request.urlopen(urllib.request.Request(q,headers=UA),timeout=30)); wtext[r['name']]=next(iter(d['query']['pages'].values())).get('extract','')
        except Exception: wtext[r['name']]=''
        time.sleep(0.3)
rows=[]
for r in me:
    srcs=[(u,t,'campaign or official site') for u,t in pages.get(r['name'],{}).items()]+[('https://en.wikipedia.org/wiki/'+urllib.parse.quote(r['wiki'].replace(' ','_')),wtext.get(r['name'],''),'Wikipedia (secondary; verify against its cited source)')]
    for a,ps in R.items():
        for u,t,kind in srcs:
            s=[x.strip() for x in re.split(r'(?<=[.!?])\s+',t) if any(p.search(x) for p in ps) and len(x)<600]
            if s:
                rows.append(dict(name=r['name'],party=r['party'],chamber_2027=r['chamber'],state=r['state'],seat=r['seat'],status=r['status'],bioguide='',amendment=a,tier='4-statement',role=kind,evidence=' / '.join(s[:3])[:700],introduced='',source=u))
json.dump(rows,open(out,'w'),indent=1)
from collections import Counter
print('rows',len(rows),'members',len({x['name'] for x in rows})); print(Counter(x['amendment'] for x in rows)); print(Counter(x['role'][:9] for x in rows))
