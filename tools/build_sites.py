# 用法：python3 tools/build_sites.py 施工單.csv  → 產生 data/sites.js
import csv,sys,re,collections,json
rows=list(csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')))
PAT=re.compile(r'^[A-Z]+\d+P\d+[A-Z]?$')
tree=collections.OrderedDict()
def S(): return {'main':collections.Counter(),'sub':collections.defaultdict(collections.Counter),'bldg':collections.Counter(),'floor':collections.defaultdict(collections.Counter),'safety':collections.defaultdict(collections.Counter)}
for r in rows:
    p=r['廠別'].strip()
    mc=r['主承商'].strip()
    m=re.search(r'^(.*?)\s*\(([^)]*)\)\s*$',mc)
    name,site=(m.group(1).strip(),m.group(2).strip()) if m else (mc,p)
    if not PAT.match(site) and site!=p: site=p
    if site in('TC',):site=p
    d=tree.setdefault(p,{}).setdefault(site,S())
    d['main'][name]+=1
    sub=re.sub(r'\s*\([^)]*\)\s*$','',r['次承商'].strip())
    if sub and sub!=name: d['sub'][name][sub]+=1
    for a in r['施工區域'].split('\n'):
        mm=re.match(r'\s*(.+?)棟\s*(\S+?)\s*樓',a)
        if mm:
            b=mm.group(1).strip();f=mm.group(2).strip()
            d['bldg'][b]+=1;d['floor'][b][f]+=1
    for n in re.split(r'[\n、,，/]',r['工安']):
        n=n.strip()
        if n: d['safety'][name][n]+=1
out={}
for p,sites in sorted(tree.items()):
    out[p]={}
    for s,d in sorted(sites.items()):
        ks=lambda c:[k for k,_ in c.most_common()]
        out[p][s]={'m':ks(d['main']),'s':{k:ks(v) for k,v in d['sub'].items()},'b':ks(d['bldg']),'f':{k:ks(v) for k,v in d['floor'].items()},'g':{k:ks(v) for k,v in d['safety'].items()}}
j=json.dumps(out,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
import os
os.makedirs('data',exist_ok=True)
open('data/sites.js','w',encoding='utf-8').write('// 廠區資料：由 tools/build_sites.py 從施工單 CSV 產生\nwindow.SITES='+j+';\n')
print('已寫入 data/sites.js',len(j.encode()),'bytes')
for p in out:
  for s in out[p]: print(p,s,'主承商',len(out[p][s]['m']),'家')
