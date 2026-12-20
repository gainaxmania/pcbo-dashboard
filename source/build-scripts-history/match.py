import json,re,collections
d=json.load(open('site/data/pcbo-dart.json'))
up=json.load(open('up/up.json'))
U=collections.defaultdict(list)
for u in up: U[u['spc']].append(u)
def key(s): return re.sub(r'유동화전문.*','',s)
MASK='O○0*＊●◯'
def norm(n): return re.sub(r'\((기타|조)\)','',n.replace('㈜','(주)').replace(' ',''))
def pat(n):
    n=norm(n);out='';prev=False
    for ch in n:
        if ch in MASK:
            if not prev: out+='.+'
            prev=True
        else: out+=re.escape(ch);prev=False
    return re.compile('^'+out+'$')
ISM=lambda r: r.get('masked') or bool(re.search(r'[가-힣)][O○*＊]|[O○*＊]{2,}',r['company']))
LOG=[]
res=collections.Counter();assign={};unm=[]
for spc in U:
    rows=[r for r in d if key(r['spc'])==spc]
    used=set()
    # first exact name non-masked match to consume
    for r in rows:
        if ISM(r): continue
        for i,u in enumerate(U[spc]):
            if i not in used and norm(u['name'])==norm(r['company']) and abs(u['amount']-r['amount'])<0.06: used.add(i);break
    for r in rows:
        if not ISM(r): continue
        p=pat(r['company'])
        c=[i for i,u in enumerate(U[spc]) if i not in used and abs(u['amount']-r['amount'])<0.06 and p.match(norm(u['name']))]
        if len(c)>1:
            c2=[i for i in c if r.get('grade') in [str(g) for g in U[spc][i]['grades']]]; c=c2 or c
        if len(c)>1 and r.get('rate'):
            c2=[i for i in c if U[spc][i]['rate'] and abs(U[spc][i]['rate']-r['rate'])<0.006]; c=c2 or c
        if len(c)>1 and r.get('industry'):
            c2=[i for i in c if U[spc][i].get('ind') and str(U[spc][i]['ind']).replace(' ','')[:2]==r['industry'][:2]]; c=c2 or c
        if len(c)>1:
            mk=sum(ch in MASK for ch in norm(r['company']))
            vis=len(norm(r['company']))-mk
            c2=[i for i in c if len(norm(U[spc][i]['name']))-vis==mk]; c=c2 or c
        if len(c)==1: used.add(c[0]);assign[r['id']]=U[spc][c[0]]['name'];res['ok']+=1;LOG.append((spc,r['company'],U[spc][c[0]]['name'],r['amount'],r.get('rate','')))
        elif len(c)>1: res['ambig']+=1;unm.append((spc,r['company'],r['amount'],r.get('rate'),[U[spc][i]['name'] for i in c]))
        else:
            # relax: pattern on length-insensitive first char + amount
            res['none']+=1;unm.append((spc,r['company'],r['amount'],r.get('rate'),[]))
    left=[U[spc][i]['name'] for i in range(len(U[spc])) if i not in used]
    left=[x for x in left if x not in('Max','Min')]
    if left: print(spc,'unused upload rows',len(left),left[:8])
print(res);print(len(unm));[print(x) for x in unm[:25]]
json.dump(assign,open('up/assign.json','w'),ensure_ascii=False)

import csv
with open('/mnt/project-files/pcbo/기업명_복원_2026제15-23차_글로벌2026.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow(['유동화회사(회차)','DART 표기(마스킹)','복원 기업명','발행금액(억원)','발행금리(%)']);w.writerows(LOG)
