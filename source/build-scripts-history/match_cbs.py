import pandas as pd,csv,json,re
M=r'[*＊O○]'
up=[]
d=pd.read_excel('up2/c2.xls',header=None)
for _,r in d.iterrows():
    if isinstance(r[1],(int,float)) and r[1]==r[1] and isinstance(r[4],str):
        up.append(dict(file='2026-2 명세(한투추정)',name=r[4].strip(),date=str(r[9])[:10],amt=round(r[12]/1e8,3),grade=r[7],rate=round(r[11]*100,3),extra=''))
d=pd.read_excel('up2/c3.xlsx',header=None)
for _,r in d.iterrows():
    if isinstance(r[1],(int,float)) and r[1]==r[1] and isinstance(r[2],str):
        ex=f"사업자번호 {r[4]} · 지역 {r[3]} · 기준금리 {r[10]*100:.3f}+가산 {r[9]*100:.2f}=결정금리 {r[11]*100:.3f}% · 후순위 인수 {r[14]*100:.1f}%({r[15]/1e8:.1f}억)"+(f" · 연대보증인 {r[16]}" if r[16]!='-' else '')
        up.append(dict(file='2026-3 명세(한투)',name=r[2].strip(),date=str(r[12])[:10],amt=round(r[8]/1e8,3),grade=r[7],rate=round(r[11]*100,3),extra=ex))
rows=list(csv.DictReader(open('/mnt/project-files/pcbo/신보_PCBS_편입기업_DART_2026.csv',encoding='utf-8-sig')))
A={};used=set();log=[]
def pat(m): # masked -> regex
    m=m.replace('(주)','㈜');out='';
    for part in re.split(r'(%s+)'%M,m): out+= '.+' if re.fullmatch(M+'+',part or 'x') else re.escape(part)
    return '^'+out+'$'
for i,r in enumerate(rows):
    if r['기업명 마스킹']!='Y': continue
    c=[j for j,u in enumerate(up) if j not in used and u['date']==r['발행일'] and abs(u['amt']-float(r['발행금액(억원)']))<0.06 and u['grade']==r['신용등급'] and re.match(pat(r['기업명']),u['name'].replace('(주)','㈜'))]
    real=[j for j in c if not re.search(M,up[j]['name'])]
    st='복원' if len(real)==1 else ('원본도 마스킹' if c and not real else ('후보 여러개' if real else '매칭 없음'))
    if len(real)==1:
        j=real[0];used.add(j);u=up[j]
        A[f"C{i+1:04d}"]=dict(name=u['name'],note=f"기업명 복원: DART 표기 {r['기업명']} (출처 {u['file']})"+(f" · {u['extra']}" if u['extra'] else '')+(f" · 명세 금리 {u['rate']}% (DART {r['발행금리(%)']}%)" if abs(u['rate']-float(r['발행금리(%)']))>0.0005 else ''))
    log.append([r['유동화회사(회차)'],r['발행일'],r['기업명'],A.get(f"C{i+1:04d}",{}).get('name',''),st,r['신용등급'],r['발행금액(억원)'],r['발행금리(%)'],(up[real[0]]['rate'] if len(real)==1 else '')])
json.dump(A,open('up/assign_c.json','w'),ensure_ascii=False,indent=0)
w=csv.writer(open('/mnt/project-files/pcbo/기업명_복원_PCBS_2026-2_3.csv','w',encoding='utf-8-sig',newline=''))
w.writerow(['회차','발행일','DART 표기','복원 기업명','결과','등급','발행금액(억원)','DART 금리(%)','명세 금리(%)']);w.writerows(log)
for l in log: print(l)
print(len(A),'restored; unused upload names:',[up[j]['name'] for j in range(len(up)) if j not in used])
