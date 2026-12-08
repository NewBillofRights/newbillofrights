import json,sys,urllib.request,urllib.parse,time
roster=json.load(open(sys.argv[1])); out=sys.argv[2]
UA={'User-Agent':'NBoR-research/1.0 (michael@newbillofrights.net)'}
me=[r for r in roster if r['status']=='member-elect' and r['wiki']]
res={}
for i in range(0,len(me),40):
    chunk=me[i:i+40]
    q='https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode({'action':'query','prop':'pageprops','titles':'|'.join(r['wiki'] for r in chunk),'format':'json','redirects':1})
    d=json.load(urllib.request.urlopen(urllib.request.Request(q,headers=UA)))
    red={x['from']:x['to'] for x in d['query'].get('redirects',[])}
    qid={p['title']:p.get('pageprops',{}).get('wikibase_item') for p in d['query']['pages'].values()}
    for r in chunk:
        res[r['name']]={'wiki':r['wiki'],'qid':qid.get(red.get(r['wiki'],r['wiki']))}
qids=[v['qid'] for v in res.values() if v['qid']]
for i in range(0,len(qids),45):
    q='https://www.wikidata.org/w/api.php?'+urllib.parse.urlencode({'action':'wbgetentities','ids':'|'.join(qids[i:i+45]),'props':'claims','format':'json'})
    d=json.load(urllib.request.urlopen(urllib.request.Request(q,headers=UA)))['entities']
    for v in res.values():
        e=d.get(v['qid'] or '')
        if e:
            c=e.get('claims',{}).get('P856',[])
            v['website']=[x['mainsnak'].get('datavalue',{}).get('value') for x in c if x['mainsnak'].get('datavalue')]
    time.sleep(1)
json.dump(res,open(out,'w'),indent=1)
print('members-elect:',len(me),' with wikidata id:',sum(1 for v in res.values() if v['qid']),' with website:',sum(1 for v in res.values() if v.get('website')))
