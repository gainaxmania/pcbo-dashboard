p='site/template.html'; t=open(p).read()
def R(a,b):
    global t
    assert t.count(a)==1,(a[:90],t.count(a)); t=t.replace(a,b)
# css
R(".st-상환완료{background:var(--off-soft);color:var(--off)}",".st-상환완료{background:var(--off-soft);color:var(--off)}\n.st-차환완료{background:var(--accent-soft);color:var(--accent)}\n.link{font-size:12px;color:var(--accent)}")
R(".filters{display:grid;grid-template-columns:2fr repeat(5,minmax(0,1fr)) auto;",".filters{display:grid;grid-template-columns:2fr repeat(6,minmax(0,1fr)) auto;")
R('<label>상태<select id="f-status"><option value="">전체</option><option>잔액보유</option><option>발행예정</option><option>상환완료</option></select></label>',
  '<label>상태<select id="f-status"><option value="">전체</option><option>잔액보유</option><option>차환완료</option><option>상환완료</option><option>발행예정</option></select></label>\n    <label>잔액 기준일<input type="date" id="f-asof" value="2026-11-30" min="2023-09-01" max="2030-12-31"></label>')
R("input[type=search],select{","input[type=search],input[type=date],select{")
# kpis
R('''    ["누적 발행금액",fmt(Math.round(amt)),"억원","발행예정 제외"],
    ["현재 잔액(추정)",fmt(Math.round(bal)),"억원",`${fmt(live.length)}건 만기 전`],''','''    ["누적 발행금액",fmt(Math.round(amt)),"억원",`신규 ${fmt(Math.round(sum(rows.filter(r=>r.kind==='신규'&&r.status!=='발행예정'))))} · 차환 ${fmt(Math.round(sum(rows.filter(r=>r.kind==='차환'&&r.status!=='발행예정'))))}억원`],
    [`잔액 (${ASOF})`,fmt(Math.round(bal)),"억원",`${fmt(live.length)}건 · 차환으로 대체된 ${fmt(rows.filter(r=>r.status==='차환완료').length)}건 제외`],''')
R("function kpis(rows){","const sum=a=>a.reduce((s,r)=>s+r.amount,0);\nfunction kpis(rows){")
R("`만기 전 잔액 가중 · 상환완료 ${fmt(rows.filter(r=>r.status==='상환완료').length)}건`","`잔액 가중 · 만기상환 ${fmt(rows.filter(r=>r.status==='상환완료').length)}건`")
# history links
R("${x.note?`<br><span class=\"sub\">${x.note}</span>`:''}</span><span style=\"text-align:right\">",
  "${x.refOf&&BYID[x.refOf]?`<br><span class=\"link\">← ${BYID[x.refOf].issueDate} 발행 ${fmt(BYID[x.refOf].amount)}억을 차환 (${fmt(Math.round((BYID[x.refOf].amount-x.amount)*10)/10)}억 상환)</span>`:x.kind==='차환'?'<br><span class=\"sub\">차환 전 원 발행분은 자료 범위(2023.9~) 밖</span>':''}${x.refBy&&BYID[x.refBy]?`<br><span class=\"link\">→ ${BYID[x.refBy].issueDate} 차환으로 ${fmt(BYID[x.refBy].amount)}억 연장</span>`:''}${x.note?`<br><span class=\"sub\">${x.note}</span>`:''}</span><span style=\"text-align:right\">")
R("<span class=\"mono\">${x.issueDate}</span> ${x.product}<br>","<span class=\"mono\">${x.issueDate}</span> ${x.product} ${x.kind||''} ${x.tenor?x.tenor+'년':''}<br>")
R("<dt>현재 잔액</dt><dd class=\"mono\">${fmt(bal)}억원</dd><dt>잔액 기준일</dt><dd class=\"mono\">${r.balanceAsOf||'-'}</dd>","<dt>잔액</dt><dd class=\"mono\">${fmt(Math.round(bal*10)/10)}억원</dd><dt>잔액 기준일</dt><dd class=\"mono\">${ASOF}</dd>")
# engine
R("// ---- data import ----",'''// ---- 잔액 재계산 ----
// 만기 3년 = 신규, 2년 = 차환(기존 발행분 일부 상환 후 연장). 차환 건은 같은 기업의 직전 발행분 중
// 만기일이 차환 발행일 ±45일 안에 있는 건과 연결하고, 그 직전 발행분은 차환 발행일에 잔액 0이 된다.
let ASOF='2026-11-30', BYID={}, DUPS=0;
const dms=s=>Date.parse(s+'T00:00:00Z');
function prepare(arr){
  const seen=new Set(),out=[];DUPS=0;
  arr.forEach(r=>{
    r.tenor=r.issueDate&&r.maturity?Math.round((dms(r.maturity)-dms(r.issueDate))/(365.25*864e5)):null;
    if(!r.kind)r.kind=r.tenor!=null&&r.tenor<=2?'차환':'신규';
    delete r.refBy;delete r.refOf;r.endDate=r.maturity;
    const k=!r.masked&&[r.company,r.issueDate,r.maturity,r.amount,r.rate,r.underwriter].join('|');
    if(k&&seen.has(k)){DUPS++;return} if(k)seen.add(k); out.push(r)});
  const by={};out.forEach(r=>{if(!r.masked)(by[r.company]=by[r.company]||[]).push(r)});
  Object.values(by).forEach(list=>{
    list.sort((a,b)=>a.issueDate<b.issueDate?-1:1);
    list.filter(s=>s.kind==='차환').forEach(s=>{
      let best=null,bd=46*864e5;
      list.forEach(p=>{if(p===s||p.refBy||p.issueDate>=s.issueDate||!p.maturity)return;const g=Math.abs(dms(p.maturity)-dms(s.issueDate));if(g<bd){bd=g;best=p}});
      if(best){best.refBy=s.id;s.refOf=best.id;if(s.issueDate<best.endDate)best.endDate=s.issueDate}
    });
  });
  BYID={};out.forEach(r=>BYID[r.id]=r);
  return out;
}
function recompute(){
  DATA.forEach(r=>{
    if(r.issueDate>ASOF)r.status='발행예정';
    else if(r.endDate&&ASOF>=r.endDate)r.status=r.refBy?'차환완료':'상환완료';
    else r.status='잔액보유';
    r.balance=r.status==='잔액보유'?(r.apiBalance!=null?r.apiBalance:r.amount):0;
  });
}
function reload(arr){DATA=prepare(arr);recompute()}
$('#f-asof').addEventListener('change',e=>{if(!e.target.value)return;ASOF=e.target.value;recompute();st.page=0;render()});
// ---- data import ----''')
R("then(d=>{SAMPLE=d;if(!SRC)DATA=d;years();render()})","then(d=>{SAMPLE=d;reload(SRC?DATA:d);years();render()})")
R("DATA=out.map((o,i)=>finalize(o,i,src)).filter(r=>r.company);SRC={name:f.name,merged:0};","reload(out.map((o,i)=>finalize(o,i,src)).filter(r=>r.company));SRC={name:f.name,merged:0};")
R("Object.assign(t,finalize(t,0,t.source),{id:t.id});});","if(u.balance!=null&&u.balance!=='')t.apiBalance=u.balance;});\n      recompute();")
R("$('#imp-reset').onclick=()=>{DATA=SAMPLE;SRC=null;","$('#imp-reset').onclick=()=>{reload(SAMPLE);SRC=null;")
# banner text
R("<b>잔액은 추정치</b>로, 만기 전이면 발행금액 전액을 잔액으로 봤습니다.","<b>잔액은 재계산한 추정치</b>입니다. 만기 3년은 신규, 2년은 차환으로 보고, 차환된 직전 발행분은 차환일에 잔액에서 빼서 중복을 없앴습니다. 기준일을 바꾸면 그날의 잔액으로 다시 계산합니다.")
R("<p>기준일 2026.11.30 · 금액 단위 억원 · 잔액은 추정 ·","<p>금액 단위 억원 · 잔액 기준일은 오른쪽 위 필터에서 바꿀 수 있습니다 ·")
# data section explanation panel
R('<div class="panel imp">','''<div class="panel step"><span class="k">잔액 계산 방식</span><h3>신규·차환 연결로 중복 제거</h3><p>① 만기 3년 = 신규, 만기 2년 = 차환. ② 차환 건마다 같은 기업의 직전 발행분 중 만기일이 차환 발행일 ±45일 안에 있는 건을 찾아 연결합니다. ③ 연결된 직전 발행분은 차환 발행일에 잔액이 0이 되고(상태 '차환완료'), 차이(직전 금액 − 차환 금액)는 상환액으로 봅니다. ④ 기준일 잔액 = 발행일 ≤ 기준일 &lt; 종료일(만기일 또는 차환일)인 건의 발행금액 합계. ⑤ 기업명·발행일·만기일·금액·금리·주간사가 모두 같은 행은 한 번만 셉니다. 기업명이 가려진 건은 연결하지 않습니다. <span id="eng-stats"></span></p></div>
  <div class="panel imp">''')
R("function render(){srcUI();","function render(){srcUI();engStats();")
R("function reload(arr){","function engStats(){const e=$('#eng-stats');if(!e)return;const l=DATA.filter(r=>r.refOf).length,c=DATA.filter(r=>r.kind==='차환').length;e.textContent=`현재 데이터: 차환 ${fmt(c)}건 중 ${fmt(l)}건이 자료 안의 직전 발행분과 연결됐고, 나머지는 원 발행분이 2023년 9월 이전이라 자료에 없습니다. 중복 제거 ${DUPS}건.`}\nfunction reload(arr){")
open(p,'w').write(t);open('site/index.html','w').write(t);print('ok')
