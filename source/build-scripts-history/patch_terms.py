import re,sys,json
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
# 1. header + banner
old_h=s[s.index('<section id="terms">'):s.index('<div class="flow" style="grid-template-columns:repeat(2,minmax(0,1fr))">')]
new_h='''<section id="terms">
  <div class="sh"><h2>편입조건·발행금리 기준</h2><span class="tag real">실제 자료</span><p>P-CBO 조건표는 <b>가장 최근 발행인 신보2026제22차(2026.11.26 발행) 발행조건표</b>로 바꿨습니다. 단위 %, 조달비용 = 기준금리 + 가산금리 + 후순위채 인수(연율). 7.21 안내자료 표는 아래에서 참고로 고를 수 있습니다.</p></div>
  <div class="panel latest">
    <div class="lh"><span class="pill lb">최신</span><h3>신보2026제22차 · 신규 3년 · 대·중견·중소</h3><span class="muted" style="font-size:12px">출처: CF v1.9 「261125 ABS 발행금리 확정」 시트 “금리(신규 3년)”</span></div>
    <div class="dates">
      <div class="dt d1"><span class="k">① 편입기업 회사채 금리 기준일</span><b>2026.11.25 종가</b><span>기초자산(회사채) 발행일 전 영업일 · KOFIA 3년 무보증 등급민평 · AAA <b class="mono">4.057%</b></span></div>
      <div class="dt d2"><span class="k">② 회사채(기초자산) 발행일</span><b>2026.11.26</b><span>사모 회사채 발행 · 만기 2029.11.27</span></div>
      <div class="dt d3"><span class="k">③ P-CBO(선순위) 발행·금리 확정</span><b>2026.11.27 · 4.08%</b><span>AAA(sf) 3년 · 투자자가 받는 금리로, 편입기업이 내는 금리와 다릅니다</span></div>
    </div>
    <div class="explain">
      <p><b>어떤 금리가 어떤 날짜 기준인지</b></p>
      <ul>
        <li>편입기업이 실제 부담하는 회사채 표면금리는 <b>①의 기준금리(11.25 종가) + 등급별 가산금리</b>입니다. 아래 조건표의 “기준금리”가 이 값입니다.</li>
        <li>③의 4.08%는 SPC가 발행한 선순위 유동화증권(P-CBO) 금리로, 시장에서 확정된 값입니다. 편입기업의 조달비용 계산에는 들어가지 않습니다.</li>
        <li>7.21 안내자료(기준금리 4.385%) 대비 <b>기준금리만 0.328%p 내려갔고</b>, 등급별 가산금리와 후순위 인수비율은 같습니다. 그래서 중견·중소 조달비용은 등급과 상관없이 똑같이 0.328%p 낮아졌습니다. 대기업은 등급별 민평을 쓰기 때문에 낮아진 폭이 등급마다 조금씩 다릅니다.</li>
      </ul>
    </div>
  </div>
'''
s=s.replace(old_h,new_h,1)
# 2. table panel: add selector + ABS structure + caveats
old_p='''  <div class="panel">
    <div class="tabs" role="tablist" id="ttabs"></div>'''
new_p='''  <div class="panel">
    <div class="tsel"><label for="tver">기준 시점</label><select id="tver"><option value="new">신보2026제22차 · 기준금리 2026.11.25 종가 (최신)</option><option value="old">7.21 편입안내 붙임2 · 기준금리 4.385% (참고)</option></select><span class="pill" id="tbadge"></span></div>
    <div class="tabs" role="tablist" id="ttabs"></div>'''
assert old_p in s; s=s.replace(old_p,new_p,1)
old_e='''    <p class="note" id="tnote" style="padding:10px 12px"></p>
  </div>
</section>'''
new_e='''    <p class="note" id="tnote" style="padding:10px 12px"></p>
  </div>
  <div class="grid2">
    <div class="panel">
      <h3 style="margin:0 0 8px">제22차 유동화증권 구조</h3>
      <div class="tscroll"><table><thead><tr><th>구분</th><th>등급</th><th class="n">금액(억원)</th><th class="n">금리</th><th>만기</th></tr></thead><tbody>
        <tr style="cursor:default"><td>선순위 1-1</td><td>AAA(sf)</td><td class="n">63.86</td><td class="n">4.08%</td><td>3년</td></tr>
        <tr style="cursor:default"><td>선순위 1-2</td><td>AAA(sf)</td><td class="n">1,034.70</td><td class="n">4.08%</td><td>3년</td></tr>
        <tr style="cursor:default"><td>후순위 2-1</td><td>C(sf)</td><td class="n">1.14</td><td class="n">4.28%</td><td>3년 3개월</td></tr>
        <tr style="cursor:default"><td>후순위 2-2</td><td>C(sf)</td><td class="n">15.83</td><td class="n">4.28%</td><td>3년 3개월</td></tr>
        <tr style="cursor:default"><td><b>합계</b></td><td></td><td class="n"><b>1,115.53</b></td><td></td><td></td></tr>
      </tbody></table></div>
      <p class="note">신보 보증료 연 0.5%, 신용공여 한도 1,098.5억원(수협은행, 은행채 AAA 3년 3.963% + 1.00% = 4.963%). 주관회사 12개사: NH·코리아에셋·BNK·DB·KB·IBK·SK·교보·유안타·유진·한국투자·키움.</p>
    </div>
    <div class="panel">
      <h3 style="margin:0 0 8px">원본 파일에서 확인할 점</h3>
      <ul class="cav">
        <li><b>ABS 발행금리용 표의 날짜 표기:</b> 시트에 “2026-11-26 종가(ABS 발행금리용)”라고 적혀 있지만 표 머리글은 “2026-10-30 종가기준”입니다. 이 페이지는 편입기업 금리에 ① 11.25 종가 표만 썼습니다.</li>
        <li><b>차환 2년 시트는 쓰지 않았습니다:</b> “금리(차환 2년)”(2023.5.26 자료)와 “금리(차환 2년물)”(2014년 자료)는 이전 템플릿이 남아 있는 것으로 보입니다. 제22차는 신규 발행입니다.</li>
        <li><b>중소 K11~K15:</b> 원본에 후순위 인수비율이 비어 있어 조달비용도 비워 뒀습니다. 표면금리만 표시합니다.</li>
        <li><b>대기업 개별민평:</b> 개별민평이 있는 기업은 등급민평 대신 개별민평을 씁니다(예: 씨제이씨지브이㈜ 11.25 기준 7.093%).</li>
        <li><b>버전 이력:</b> v1.1에서 금리기준일(10.30)을 고쳤고, v1.7에서 계획등록용 기준금리를 고친 뒤 v1.9에서 ABS 발행금리를 확정했습니다.</li>
      </ul>
    </div>
  </div>
</section>'''
assert old_e in s; s=s.replace(old_e,new_e,1)
# 3. CSS
css='''.latest{border:2px solid var(--accent);background:linear-gradient(var(--accent-soft),var(--surface) 70%)}
.latest .lh{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;margin-bottom:12px}.latest .lh h3{margin:0;font-size:17px}
.pill.lb{background:var(--accent);color:var(--accent-fg)}
.dates{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
@media (max-width:760px){.dates{grid-template-columns:minmax(0,1fr)}}
.dt{background:var(--surface);border:1px solid var(--line);border-top:4px solid var(--accent);border-radius:8px;padding:10px 12px;display:flex;flex-direction:column;gap:3px;font-size:12.5px;color:var(--muted)}
.dt .k{font-weight:700;color:var(--text);font-size:12px}.dt>b{font-size:20px;color:var(--text);font-variant-numeric:tabular-nums}
.dt.d2{border-top-color:var(--off)}.dt.d3{border-top-color:var(--warn)}
.explain{margin-top:12px;font-size:13.5px}.explain p{margin:0 0 4px}.explain ul,.cav{margin:0;padding-left:18px;display:grid;gap:5px;font-size:13px}
.tsel{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-bottom:8px;font-size:13px}.tsel label{font-weight:700}.tsel select{max-width:100%}
.grid2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}@media (max-width:900px){.grid2{grid-template-columns:minmax(0,1fr)}}
td.empty{color:var(--muted)}
'''
s=s.replace('.facts{display:grid',css+'.facts{display:grid',1)
# 4. JS
a=s.index('// terms tables (real, from 붙임2)'); b=s.index('terms();',a)+len('terms();')
oldjs=s[a:b]
m=re.search(r'const TERMS=(\{.*?\n\});',oldjs,re.S)
oldT=m.group(1)
B=4.057
def row(g,base,sp,sub): 
    cpn=round(base+sp,3); cost=None if sub is None else round(cpn+sub,3); return [g,base,sp,cpn,sub,cost]
mp={"AAA":4.057,"AA+":4.152,"AA":4.191,"AA-":4.242,"A+":4.627,"A":4.900,"A-":5.356}
G=["AAA","AA+","AA","AA-","A+","A","A-","BBB+","BBB","BBB-","BB+","BB","BB-"]
big_sp=[0]*7+[0.8,1.6,2.4,3.9,5.4,6.9]; sub=[0.4]*7+[0.5]*3+[0.8,1.0,1.2]
mid_sp=[0,0,0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,1.1,1.5,1.9]
big=[row(g,mp.get(g,5.356),big_sp[i],sub[i]) for i,g in enumerate(G)]
mid=[row(g,B,mid_sp[i],sub[i]) for i,g in enumerate(G)]
ksp=[0.2,0.4,0.6,0.8,1.0,1.2,1.7,2.1,2.5,2.9,3.3,3.7,3.7,3.7,3.7]
ksub=[0.2,0.3,0.4,0.5,0.6,0.7,1.0,1.2,1.4,1.6,None,None,None,None,None]
sme=[row('K%d'%(i+1),B,ksp[i],ksub[i]) for i in range(15)]
yj_sp=[0,0,0.1,0.2,0.7,0.9,1.1,1.6,1.9,2.2]
yj=[row(g,B,yj_sp[i],sub[i]) for i,g in enumerate(G[:10])]
bs=[row(g,B,mid_sp[i],3.0) for i,g in enumerate(G[:10])]
# checks
assert [r[5] for r in yj]==[4.457,4.457,4.557,4.657,5.157,5.357,5.557,6.157,6.457,6.757],[r[5] for r in yj]
assert big[-1][5]==13.456 and mid[-1][5]==7.157 and sme[9][5]==8.557 and sme[14][3]==7.757
old=json.loads(re.sub(r'(\{|,)\s*"?(cols|note|rows|none)"?:',r'\1"\2":',oldT).replace("true","true"))
def diff(rows,k):
    o={r[0]:r[4] for r in old[k]['rows']} if k in old and 'rows' in old[k] else {}
    for r in rows: r.append(round(r[5]-o[r[0]],3) if (r[0] in o and r[5] is not None) else None)
    return rows
NEW={
 "대기업":{"rows":diff(big,"대기업"),"note":"기준금리 = 등급민평(11.25 종가). A- 이상은 해당 등급민평을 그대로 쓰고, BBB+ 이하는 A- 등급민평(5.356%)에 등급별 가산금리를 더합니다. 일괄가산 0. 개별민평 보유 기업은 개별민평 적용."},
 "중견기업":{"rows":diff(mid,"중견기업"),"note":"기준금리 = AAA 3년 등급민평 4.057%(11.25 종가), 모든 등급 동일. 가산금리·후순위 인수비율은 7.21 안내와 같습니다."},
 "중소기업":{"rows":diff(sme,"중소기업"),"note":"기준금리 = AAA 3년 4.057%(11.25 종가). 외부등급 환산: AA-~BBB- → K1, BB+ → K4, BB → K5, BB- → K6. K11~K15는 원본에 후순위 인수비율이 비어 있어 조달비용을 비워 뒀습니다."},
 "여전사":{"rows":diff(yj,"여전사"),"note":"제22차 조건표에 새로 있는 구분입니다(7.21 안내자료에는 없음). 기준금리 4.057%(11.25 종가)."},
 "부신사":{"rows":diff(bs,"부신사"),"note":"제22차 조건표에 새로 있는 구분입니다. 가산금리는 중견기업과 같고 후순위 인수비율이 3.0%로 높습니다. 기준금리 4.057%(11.25 종가)."},
 "P-CBS":{"none":True,"note":"P-CBS(직접발행 유동화수익증권)의 편입조건은 아직 제공되지 않았습니다. 받는 대로 이 탭에 넣겠습니다. 참고로 2026-3 IM의 증권 조건은 선순위 국고채 기준금리 + SP(수요예측으로 확정), 후순위 별도 금리입니다."}
}
js='''// terms tables: NEW = 신보2026제22차 CF v1.9 "금리(신규 3년)" (기준 2026-11-25 종가), OLD = 7.21 붙임2
const TERMS_OLD=%s;
const TERMS_NEW=%s;
let tsel="중견기업",tver="new";
const f3=v=>v==null?'—':v.toFixed(3).replace(/(\\.\\d*?)0+$/,'$1').replace(/\\.$/,'');
const fd=v=>v==null?'-':v===0?'0':(v>0?'+':'')+f3(v);
function terms(){
  const T=tver==='new'?TERMS_NEW:TERMS_OLD;
  if(!T[tsel])tsel="중견기업";
  $('#tbadge').textContent=tver==='new'?'기준금리 적용일 2026.11.25 종가':'7.21 안내 기준(참고용, 현재 조건 아님)';
  $('#tbadge').className='pill '+(tver==='new'?'lb':'st-발행예정');
  $('#ttabs').innerHTML=Object.keys(T).map(k=>`<button role="tab" aria-selected="${k===tsel}" data-k="${k}">${k}</button>`).join('');
  $('#ttabs').querySelectorAll('button').forEach(b=>b.onclick=()=>{tsel=b.dataset.k;terms()});
  const t=T[tsel];
  if(t.none){$('#ttable').innerHTML=`<tbody><tr style="cursor:default"><td style="white-space:normal;padding:24px"><span class="pill st-발행예정">미제공</span> 편입조건 자료가 아직 없습니다.</td></tr></tbody>`;$('#tnote').textContent=t.note;return}
  if(tver==='new'){
    $('#ttable').innerHTML=`<thead><tr><th>등급</th><th class="n">기준금리<br><small>11.25 종가</small></th><th class="n">가산금리</th><th class="n">표면금리</th><th class="n">후순위 인수</th><th class="n">조달비용</th><th class="n">7.21 대비</th></tr></thead><tbody>${t.rows.map(r=>`<tr style="cursor:default"><td class="mono"><b>${r[0]}</b></td><td class="n">${r[1].toFixed(3)}</td><td class="n">${r[2]?f3(r[2]):'-'}</td><td class="n">${f3(r[3])}</td><td class="n ${r[4]==null?'empty':''}">${r[4]==null?'—':f3(r[4])}</td><td class="n ${r[5]==null?'empty':''}"><b>${f3(r[5])}</b></td><td class="n ${r[6]<0?'dn':r[6]>0?'up':''}">${fd(r[6])}</td></tr>`).join('')}</tbody>`;
  } else {
    $('#ttable').innerHTML=`<thead><tr>${t.cols.map((c,i)=>`<th class="${i?'n':''}">${c}</th>`).join('')}</tr></thead><tbody>${t.rows.map(r=>`<tr style="cursor:default"><td class="mono"><b>${r[0]}</b></td><td class="n">${r[1].toFixed(3)}</td><td class="n">${r[2]?r[2].toFixed(2):'-'}</td><td class="n">${r[3].toFixed(2)}</td><td class="n"><b>${r[4].toFixed(3)}</b></td><td class="n ${r[5]<0?'dn':r[5]>0?'up':''}">${r[5]?(r[5]>0?'+':'')+f3(r[5]):'-'}</td></tr>`).join('')}</tbody>`;
  }
  $('#tnote').textContent=t.note;
}
$('#tver').onchange=e=>{tver=e.target.value;terms()};
terms();'''%(oldT,json.dumps(NEW,ensure_ascii=False))
s=s[:a]+js+s[b:]
open(p,'w',encoding='utf-8').write(s)
print('ok',p)
