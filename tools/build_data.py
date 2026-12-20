"""DART 원본 CSV → data/pcbo-dart.json 재생성.

사용법 (저장소 맨 위 폴더에서):  python tools/build_data.py

- 입력: source/data-raw/신보_PCBO_편입기업_DART_2020-2026.csv, 신보_PCBS_편입기업_DART_2026.csv
- 마스킹 기업명 복원: source/data-raw/기업명_복원_매핑.json (행 id → 실제 기업명)
  * id는 CSV 행 순서로 매겨지므로(D0001.., C0001..), CSV 중간에 행을 끼워 넣으면 매핑이 어긋납니다.
    새 회차는 CSV 맨 아래에 추가하세요.
- 잔액·상태는 화면(JS)이 기준일에 맞춰 다시 계산하므로 JSON에는 넣지 않습니다.
"""
import csv, json, re, os, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'source', 'data-raw')
OUT = os.path.join(ROOT, 'data', 'pcbo-dart.json')
TODAY = '2026-11-30'  # '발행예정' 판단 기준일(화면에서는 쓰지 않음)

SZ = {'중소': '중소기업', '중견': '중견기업', '대기업': '대기업', '대': '대기업'}
def ind(s):
    s = re.sub(r'\(\d+~\d+\)', '', s).strip(); return {'도매 및 소매업': '도소매업'}.get(s, s)
def f(x):
    try: return round(float(x), 3)
    except: return 0
def conv(path, prefix, product, structure):
    out = []
    for i, r in enumerate(csv.DictReader(open(path, encoding='utf-8-sig'))):
        d = r['발행일']; st = '상환완료' if r['상태(추정)'] == '만기 도래' else ('발행예정' if d > TODAY else '잔액보유')
        out.append(dict(id=f"{prefix}{i+1:04d}", company=r['기업명'], corpNo=r['법인등록번호'], isin=r['ISIN'], spc=r['유동화회사(회차)'],
          round=d[:7], size=SZ.get(r['기업구분'], r['기업구분'] or '미분류'), grade=r['신용등급'] or '미상', amount=f(r['발행금액(억원)']),
          rate=f(r['발행금리(%)']), issueDate=d, maturity=r['만기일'], underwriter=re.sub(r'\(주\)|㈜', '', r['주간사']).strip(),
          balance=f(r['잔액(억원, 추정)']) if st == '잔액보유' else 0, status=st, assetType=r['자산구분'], industry=ind(r['업종']), region='',
          extGrade=r['외부신용등급'], masked=r['기업명 마스킹'] == 'Y', note=r['비고'] if r['비고'] != '-' else '', url=r['출처(DART)'],
          product=r.get('상품') or product, structure=('SPC(해외)' if '해외' in (r.get('상품') or '') else structure),
          kind=r.get('신규/연장(추정)', ''), source='DART', balanceAsOf='추정'))
    return out

M = json.load(open(os.path.join(RAW, '기업명_복원_매핑.json'), encoding='utf-8'))
a = conv(os.path.join(RAW, '신보_PCBO_편입기업_DART_2020-2026.csv'), 'D', 'P-CBO', 'SPC')
for o in a:
    if o['id'] in M['pcbo']:
        o['note'] = '기업명 복원: DART 표기 ' + o['company'] + (' / ' + o['note'] if o['note'] else '')
        o['company'] = M['pcbo'][o['id']]; o['masked'] = False
for o in a:
    if o['masked'] and not re.search(r'[O○*＊]', re.sub(r'\([A-Za-z .,&-]+\)', '', o['company'])): o['masked'] = False
b = conv(os.path.join(RAW, '신보_PCBS_편입기업_DART_2026.csv'), 'C', 'P-CBS', '신탁(직접)')
for o in b:
    if o['id'] in M['pcbs']:
        o['note'] = M['pcbs'][o['id']]['note'] + (' / ' + o['note'] if o['note'] else '')
        o['company'] = M['pcbs'][o['id']]['name']; o['masked'] = False

DROP = {'source', 'balanceAsOf', 'region', 'status', 'balance', 'round'}
def slim(o): return {k: v for k, v in o.items() if k not in DROP and v not in ('', False, None)}
with open(OUT, 'w', encoding='utf-8', newline='\n') as fo:
    fo.write('[\n' + ',\n'.join(json.dumps(slim(o), ensure_ascii=False, separators=(',', ':')) for o in a + b) + '\n]\n')
print('P-CBO', len(a), dict(collections.Counter(x['product'] for x in a)), '/ P-CBS', len(b), '/ 저장:', OUT)
