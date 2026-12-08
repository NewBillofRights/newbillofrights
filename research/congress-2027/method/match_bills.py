import sys,os,re,json,glob,html
import xml.etree.ElementTree as ET
root,rules_f,out=sys.argv[1],sys.argv[2],sys.argv[3]
rules={k:[re.compile(p,re.I) for p in v] for k,v in json.load(open(rules_f)).items()}
align={k:[re.compile(p,re.I) for p in v] for k,v in json.load(open(sys.argv[4])).items()}
TAG=re.compile(r'<[^>]+>')
res=[]
for f in glob.glob(os.path.join(root,'*','*.xml')):
    try: b=ET.parse(f).getroot().find('bill')
    except Exception: continue
    if b is None: continue
    t=lambda p:(b.findtext(p) or '').strip()
    congress,typ,num=t('congress'),(t('type') or t('billType')).lower(),t('number') or t('billNumber')
    titles=[x.findtext('title') or '' for x in b.findall('titles/item') if 'portion' not in (x.findtext('titleType') or '').lower()]+[t('title')]
    ttext=' | '.join(sorted(set(x for x in titles if x)))
    sums=b.findall('summaries/summary') or b.findall('summaries/billSummaries/item')
    stext=html.unescape(TAG.sub(' ',(sums[-1].findtext('text') or sums[-1].findtext('cdata/summary') or ''))) if sums else ''
    hits={}
    for a,ps in rules.items():
        if any(p.search(ttext) for p in ps): hits[a]='title'
    if not hits: continue
    spons=[s.findtext('bioguideId') for s in b.findall('sponsors/item')]
    cos=[(c.findtext('bioguideId'),(c.findtext('sponsorshipWithdrawnDate') or '')) for c in b.findall('cosponsors/item')]
    res.append(dict(bill=f"{congress}-{typ}-{num}",congress=congress,type=typ,number=num,title=(t('title') or ttext)[:300],
        introduced=t('introducedDate'),latest_action=(b.findtext('latestAction/text') or '')[:200],
        matches=hits,aligned={a:any(p.search(ttext) for p in align[a]) for a in hits},sponsors=[s for s in spons if s],cosponsors=[c for c,w in cos if c and not w]))
json.dump(res,open(out,'w'),indent=1)
from collections import Counter
c=Counter(); ct=Counter()
for r in res:
    for a,k in r['matches'].items(): c[(a,k)]+=1
for a in json.load(open(rules_f)): print(f"{a:22} title={c[(a,'title')]:5} summary-only={c[(a,'summary')]:5}")
print('bills matched:',len(res))
