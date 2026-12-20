import json, random, datetime as dt
random.seed(7)
# rounds: (id, issue date, structure, sample?)
rounds = [
 ("2023-09","2023-09-27","SPC"),("2023-11","2023-11-29","SPC"),
 ("2024-05","2024-05-30","SPC"),("2024-10","2024-10-30","SPC"),
 ("2025-04","2025-04-29","SPC"),("2025-09","2025-09-29","SPC"),("2025-11","2025-11-27","신탁"),
 ("2026-04","2026-04-29","SPC"),("2026-06","2026-06-29","신탁"),
 ("2026-08","2026-08-31","SPC"),("2026-09","2026-09-29","SPC"),("2026-10","2026-10-30","신탁"),("2026-11","2026-11-30","신탁"),
]
base = {"2023":4.95,"2024":4.62,"2025":4.21,"2026":4.385}
# 발행금리 = 기준 + 가산 (sample approximations from 2026.7 guide tables)
big = {"AA":0.0,"A+":0.4,"A":0.7,"A-":1.2,"BBB+":2.0,"BBB":2.8,"BBB-":3.6}
mid = {"AA-":0.1,"A+":0.2,"A0":0.3,"A-":0.4,"BBB+":0.5,"BBB":0.6,"BBB-":0.7,"BB+":1.1,"BB":1.5}
sme = {f"K{i}":v for i,v in zip(range(1,11),[0.2,0.4,0.6,0.8,1.0,1.2,1.7,2.1,2.5,2.9])}
limit_big={"AA":1500,"A+":1500,"A":1500,"A-":1500,"BBB+":1275,"BBB":1050,"BBB-":825}
limit_mid={"AA-":1050,"A+":1050,"A0":1050,"A-":1050,"BBB+":900,"BBB":750,"BBB-":600,"BB+":450,"BB":300}
pre=["가람","누리","한빛","새솔","다온","미르","라온","보람","해솔","초록","단비","별하","온새","이룸","도담","푸름","하랑","마루","여울","나래","시온","윤슬","그린","청람","바다","소담","태성","동진","서한","금강"]
suf=["정밀","소재","에너지","테크","산업","화학","모빌리티","전자","건설","물산","바이오","제약","로지스","푸드","메탈"]
inds={"정밀":"기계·부품","소재":"소재","에너지":"에너지","테크":"IT·전자","산업":"제조","화학":"화학","모빌리티":"자동차부품","전자":"IT·전자","건설":"건설","물산":"유통","바이오":"바이오","제약":"제약","로지스":"물류","푸드":"식품","메탈":"철강·금속"}
regions=["서울","경기","인천","부산","대구","충북","충남","경남","경북","전북","광주","울산"]
uw=["IBK","코리아","한국","현대차","유안타","NH","KB","BNK","한화","SK","DB","유진","키움","교보"]
names=set(); comps=[]
while len(comps)<64:
    n=random.choice(pre)+random.choice(suf)
    if n in names: continue
    names.add(n); comps.append(n)
rows=[]; today=dt.date(2026,11,30)
for i,n in enumerate(comps):
    size=random.choices(["대기업","중견기업","중소기업"],[0.18,0.42,0.40])[0]
    if size=="대기업": g=random.choice(list(big)); sp=big[g]; amt=random.choice([300,500,700,1000,limit_big[g]]); amt=min(amt,limit_big[g])
    elif size=="중견기업": g=random.choice(list(mid)); sp=mid[g]; amt=min(random.choice([150,200,300,400,500,700]),limit_mid[g])
    else: g=random.choice(list(sme)[:8]); sp=sme[g]; amt=random.choice([30,40,50,70,100,120,150])
    prod="P-CBS" if size=="중소기업" and random.random()<0.35 else "P-CBO"
    suf_=[s for s in suf if n.endswith(s)][0]
    # 1-2 issues per company
    k=random.choices([1,2,3],[0.55,0.35,0.10])[0]
    rs=sorted(random.sample(range(len(rounds)),k))
    for j,ri in enumerate(rs):
        rid,d,struct=rounds[ri]
        if size=="중소기업": struct="SPC"
        issue=dt.date.fromisoformat(d); mat=issue.replace(year=issue.year+3)
        status="발행예정" if issue>today else ("상환완료" if mat<=today else "잔액보유")
        if issue==today: status="발행예정"
        a=amt if j==0 else max(30,int(round(amt*random.choice([0.7,1.0,1.0])/10)*10))
        rate=round(base[d[:4]]+sp+random.choice([-0.05,0,0,0.05]),3)
        rows.append(dict(id=f"S{len(rows)+1:03d}",company=f"{n}(예시)",size=size,industry=inds[suf_],region=random.choice(regions),
          product=prod,structure=struct,kind=("신규" if j==0 else "차환"),round=rid,issueDate=d,maturity=mat.isoformat(),
          grade=g,amount=a,balance=(a if status=="잔액보유" else 0),rate=rate,underwriter=random.choice(uw),status=status))
print(json.dumps(rows,ensure_ascii=False,separators=(",",":")))
