import json,sys,urllib.request,urllib.parse,re,os,time,html,ssl
sites=json.load(open(sys.argv[1])); out=sys.argv[2]
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15'}
ctx=ssl.create_default_context()
def get(u):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25,context=ctx).read().decode('utf8','ignore')
    except Exception as e: return ''
def text(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style|nav|footer).*?</\1>','',h,flags=re.S))))
res={}
for name,v in sites.items():
    for w in v.get('website') or []:
        h=get(w); 
        if not h: continue
        pages={w:text(h)}
        links=set(urllib.parse.urljoin(w,l) for l in re.findall(r'href="([^"#]+)"',h) if re.search(r'issue|priorit|platform|agenda|position|where-.*stand|plan',l,re.I))
        for l in list(links)[:6]:
            if urllib.parse.urlparse(l).netloc==urllib.parse.urlparse(w).netloc:
                t=get(l); 
                if t: pages[l]=text(t)
            time.sleep(0.5)
        res.setdefault(name,{}).update(pages)
    print(name, len(res.get(name,{})),'pages',flush=True)
json.dump(res,open(out,'w'))
