import json,sys,re,os,glob
pages,roster_f,rules_f,out=sys.argv[1:5]
roster=json.load(open(roster_f)); rules=json.load(open(rules_f))
slug=lambda r: re.sub(r'[^A-Za-z0-9]+','_',r['name']).strip('_')+'__'+re.sub(r'[^A-Za-z]','',r['state'])
by={slug(r)+'.md':r for r in roster}
EXTRA={"campaign-finance":["money (in|out of) politics","get (big )?money out","corporate pacs?","citizens united","campaign finance","dark money","super pacs?","special interest money"],
"term-limits":["term limits?\\b"],"redistricting":["gerrymander","fair maps","redistricting"],"pardon-reform":["\\bpardon"],
"ethics":["stock trading","trad(e|ing) (individual )?stocks","ban (members of congress|lawmakers|politicians|members) from (owning|trading)","insider trading","supreme court ethics","code of ethics","ethics code"],
"lobbying":["revolving door","(ban|bar|prohibit|stop|block).{0,60}(from )?(becoming |working as )?lobby","lobbying ban","cooling.off","foreign (agents?|lobby)"],"executive-compliance":["def(y|ying|ied) (the )?(supreme )?courts?","obey (the )?(supreme )?courts?","(defy|defying|ignor\\w+|violat\\w+|comply with|follow) (federal )?(court|judicial) (orders?|rulings?)"],
"privacy":["surveillance","fourth amendment","warrantless","\\bfisa\\b","section 702"],"thirteenth-exception":["thirteenth amendment","13th amendment","involuntary servitude","prison labor","slavery as (a )?punishment"]}
R={a:[re.compile(p,re.I) for p in rules[a]+EXTRA[a]] for a in rules}
rows=[]; stats={'files':0,'with_text':0}
for f in glob.glob(os.path.join(pages,'*.md')):
    r=by.get(os.path.basename(f)); 
    if not r: continue
    stats['files']+=1
    t=open(f,encoding='utf8',errors='ignore').read(); url=(re.search(r'^URL:\s*(\S+)',t,re.M) or [None,''])[1]
    body=t.split('\n',3)[-1] if t.count('\n')>=3 else ''
    if len(body.strip())<80: continue
    stats['with_text']+=1
    sents=[re.sub(r'\s+',' ',s).strip() for s in re.split(r'(?<=[.!?])\s+|\n+',body)]
    for a,ps in R.items():
        s=[x for x in sents if 20<len(x)<700 and any(p.search(x) for p in ps)]
        if s: rows.append(dict(name=r['name'],party=r['party'],chamber_2027=r['chamber'],state=r['state'],seat=r['seat'],status=r['status'],bioguide=r.get('bioguide',''),amendment=a,tier='4-statement',role='Ballotpedia campaign themes',evidence=' / '.join(s[:4])[:900],introduced='2026 campaign',source=url))
json.dump(rows,open(out,'w'),indent=1); print(stats,'candidate rows',len(rows))
