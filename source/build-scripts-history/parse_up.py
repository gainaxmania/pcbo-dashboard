import sys,openpyxl,json,datetime as dt
wb=openpyxl.load_workbook(sys.argv[1],read_only=True,data_only=True)
out=[]
def d(v):
    if isinstance(v,(dt.datetime,dt.date)): return v.strftime('%Y-%m-%d')
    return str(v) if v not in (None,'') else ''
for ws in wb.worksheets:
    rows=list(ws.iter_rows(values_only=True))
    hi=None
    for i,r in enumerate(rows[:15]):
        cells=[str(c).replace('\n','').replace(' ','') if c is not None else '' for c in r]
        if '발행회사' in cells or '업체명' in cells: hi=i;H=cells;break
    nm=H.index('발행회사') if '발행회사' in H else H.index('업체명')
    def col(*names):
        for n in names:
            if n in H: return H.index(n)
        return None
    c_amt=col('액면가액','확정'); c_rate=col('표면금리'); c_iss=col('발행일'); c_mat=col('만기일'); c_uw=col('주관사'); c_sz=col('규모'); c_ind=col('업종')
    c_gr=[i for i,h in enumerate(H) if h.startswith('등급') or h in('적용등급','신보환산등급')]
    sheet=ws.title
    spc=('신보글로벌2026제%s차'%sheet.replace('2026글로벌','').replace('차','')) if '글로벌' in sheet else '신보2026제%s차'%sheet
    for r in rows[hi+1:]:
        n=r[nm] if nm<len(r) else None
        if not n or not isinstance(n,str) or not n.strip() or n.strip() in('합계','소계','계'): continue
        amt=r[c_amt] if c_amt is not None else None
        if not isinstance(amt,(int,float)): continue
        out.append(dict(spc=spc,name=n.strip(),size=r[c_sz] if c_sz is not None else '',amount=round(float(amt),3),
          rate=round(float(r[c_rate])*(100 if c_rate is not None and isinstance(r[c_rate],(int,float)) and r[c_rate]<1 else 1),3) if c_rate is not None and isinstance(r[c_rate],(int,float)) else None,
          issue=d(r[c_iss]) if c_iss is not None else '',mat=d(r[c_mat]) if c_mat is not None else '',uw=r[c_uw] if c_uw is not None else '',
          grades=[r[i] for i in c_gr if i<len(r)],ind=r[c_ind] if c_ind is not None else ''))
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,default=str)
import collections;print(collections.Counter(o['spc'] for o in out)); print(out[0]);print(out[200]);print([o for o in out if '글로벌' in o['spc']][:2])
