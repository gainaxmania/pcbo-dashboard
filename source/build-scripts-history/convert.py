import csv,json,re
SZ={'중소':'중소기업','중견':'중견기업','대기업':'대기업','대':'대기업'}
def ind(s):
    s=re.sub(r'\(\d+~\d+\)','',s).strip(); return {'도매 및 소매업':'도소매업'}.get(s,s)
def f(x):
    try: return round(float(x),3)
    except: return 0
def conv(path,prefix,product,structure):
    out=[]
    for i,r in enumerate(csv.DictReader(open(path,encoding='utf-8-sig'))):
        d=r['발행일'];st='상환완료' if r['상태(추정)']=='만기 도래' else ('발행예정' if d>'2026-11-30' else '잔액보유')
        out.append(dict(id=f"{prefix}{i+1:04d}",company=r['기업명'],corpNo=r['법인등록번호'],isin=r['ISIN'],spc=r['유동화회사(회차)'],
          round=d[:7],size=SZ.get(r['기업구분'],r['기업구분'] or '미분류'),grade=r['신용등급'] or '미상',amount=f(r['발행금액(억원)']),
          rate=f(r['발행금리(%)']),issueDate=d,maturity=r['만기일'],underwriter=re.sub(r'\(주\)|㈜','',r['주간사']).strip(),
          balance=f(r['잔액(억원, 추정)']) if st=='잔액보유' else 0,status=st,assetType=r['자산구분'],industry=ind(r['업종']),region='',
          extGrade=r['외부신용등급'],masked=r['기업명 마스킹']=='Y',note=r['비고'] if r['비고']!='-' else '',url=r['출처(DART)'],
          product=r.get('상품') or product,structure=('SPC(해외)' if '해외' in (r.get('상품') or '') else structure),kind=r.get('신규/연장(추정)',''),source='DART',balanceAsOf='추정'))
    return out
a=conv('/mnt/project-files/pcbo/신보_PCBO_편입기업_DART_2020-2026.csv','D','P-CBO','SPC')
import os
A=json.load(open('up/assign.json')) if os.path.exists('up/assign.json') else {}
for o in a:
    if o['id'] in A:
        o['note']=('기업명 복원: DART 표기 '+o['company']+(' / '+o['note'] if o['note'] else ''));o['company']=A[o['id']];o['masked']=False
for o in a:
    if o['masked'] and not re.search(r'[O○*＊]',re.sub(r'\([A-Za-z .,&-]+\)','',o['company'])): o['masked']=False
print('restored',sum(1 for o in a if o['id'] in A))
b=conv('/mnt/project-files/pcbo/신보_PCBS_편입기업_DART_2026.csv','C','P-CBS','신탁(직접)')
AC=json.load(open('up/assign_c.json')) if os.path.exists('up/assign_c.json') else {}
for o in b:
    if o['id'] in AC:
        o['note']=AC[o['id']]['note']+(' / '+o['note'] if o['note'] else '');o['company']=AC[o['id']]['name'];o['masked']=False
print('pcbs restored',sum(1 for o in b if o['id'] in AC))
with open('site/data/pcbo-dart.json','w') as fo:
    DROP={'source','balanceAsOf','region','status','balance','round'}
    def slim(o): return {k:v for k,v in o.items() if k not in DROP and v not in ('',False,None)}
    fo.write('[\n'+',\n'.join(json.dumps(slim(o),ensure_ascii=False,separators=(',',':')) for o in a+b)+'\n]\n')
import collections,os;print(len(a),len(b),collections.Counter(x['product'] for x in a),os.path.getsize('site/data/pcbo-dart.json'))
