p='site/template.html'; t=open(p).read()
def R(a,b):
    global t
    assert t.count(a)==1,(a[:80],t.count(a)); t=t.replace(a,b)
import re
# banner
s=t.index('<div class="sample-bar" id="srcbar">'); e=t.index('</div></div>',s)+len('</div></div>')
t=t[:s]+'''<div class="sample-bar src-real" id="srcbar"><div class="wrap"><span class="tag real" id="srctag">DART 공시</span><span id="srctext">편입기업 목록은 DART에 공시된 신보 P-CBO 유동화전문회사 82개 회차(2023.9~2026.11 발행) 자료입니다. <b>잔액은 추정치</b>로, 만기 전이면 발행금액 전액을 잔액으로 봤습니다. 2026제15차 이후 일부 회차는 공시에서 기업명이 가려져 있습니다(예: (주)서OOOOO). P-CBS(직접발행) 편입기업은 아직 들어 있지 않습니다.</span></div></div>'''+t[e:]
R(".sample-bar{background:var(--sample-soft);color:var(--sample);border-bottom:1px solid var(--line)}",".sample-bar{background:var(--sample-soft);color:var(--sample);border-bottom:1px solid var(--line)}\n.sample-bar.src-real{background:var(--sunk);color:var(--fg)}")
R('<span class="tag sample js-srctag">샘플 데이터</span><p>기준일 2026.11.30 · 금액 단위 억원 · 행을 누르면 기업별 발행 이력과 조건을 볼 수 있습니다.</p>',
  '<span class="tag real js-srctag">DART 공시</span><p>기준일 2026.11.30 · 금액 단위 억원 · 잔액은 추정 · 행을 누르면 기업별 발행 이력과 DART 원문 링크를 볼 수 있습니다.</p>')
R('<span class="tag sample js-srctag">샘플 데이터</span><p>위 필터가 그대로 적용됩니다. 회차는 ABS 발행월 기준입니다.</p>',
  '<span class="tag real js-srctag">DART 공시</span><p>위 필터가 그대로 적용됩니다. 차트는 발행월 기준, 표는 유동화전문회사(회차) 기준입니다.</p>')
R('<h3>회차별 발행금액 (억원)</h3>','<h3>발행월별 편입금액 (억원)</h3>')
R('<th>회차</th><th>발행일</th><th>구조</th><th class="n">편입기업</th>','<th>유동화전문회사(회차)</th><th>발행일</th><th>구조</th><th class="n">편입기업</th>')
R('<tbody id="rtbody"></tbody></table></div></div>','<tbody id="rtbody"></tbody></table></div></div>'.replace('<tbody','<tbody'))
R('<div class="panel"><div class="tscroll"><table><thead><tr><th>유동화','<div class="panel"><div class="tscroll" style="max-height:440px;overflow-y:auto"><table><thead><tr><th>유동화')
R('<footer><div class="wrap">시안 v1 · 샘플 데이터는 실제 편입기업·발행 내역이 아닙니다. 실제 데이터 연결 방식(신보 공시, 주간사 자료, 내부 엑셀 등)이 정해지면 같은 구조로 교체합니다.</div></footer>',
  '<footer><div class="wrap">시안 v4 · 편입기업 데이터 출처: DART 신보 P-CBO 유동화 공시(2023~2026). 잔액·상태는 만기일 기준 추정이며 조기상환·차환은 반영되지 않았습니다. 법인등록번호·ISIN은 DART에 없어 비어 있습니다.</div></footer>')
# filter: kind -> assetType
R('<label>편입구분<select id="f-kind"><option value="">전체</option><option>신규</option><option>차환</option></select></label>','<label>자산구분<select id="f-kind"><option value="">전체</option></select></label>')
R("&&(!st.kind||r.kind===st.kind)","&&(!st.kind||r.assetType===st.kind)")
R("const SAMPLE = __DATA__;\nlet DATA = SAMPLE, SRC = null;","let SAMPLE = [], DATA = [], SRC = null;")
R("function years(){","function assetOpts(){const s=$('#f-kind');s.innerHTML='<option value=\"\">전체</option>';[...new Set(DATA.map(r=>r.assetType).filter(Boolean))].sort().forEach(y=>{const o=document.createElement('option');o.textContent=y;s.append(o)});s.value=st.kind}\nfunction years(){assetOpts();")
R("[r.company,r.industry,r.underwriter,r.region,r.grade,r.isin,r.corpNo,r.spc]","[r.company,r.industry,r.underwriter,r.grade,r.isin,r.corpNo,r.spc,r.assetType]")
# table cells
R('<td><span class="co">${r.company}</span><div class="sub">${r.industry} · ${r.region}</div></td>','<td><span class="co">${r.company}</span><div class="sub">${[r.industry,r.underwriter].filter(Boolean).join(\' · \')}</div></td>')
R('<td>${r.product}<div class="sub">${r.structure} · ${r.kind}</div></td>','<td>${r.product}<div class="sub">${[r.assetType||r.structure,r.kind].filter(Boolean).join(\' · \')}</div></td>')
R('<td class="mono">${r.round}</td>','<td class="mono">${(r.spc||r.round).replace(/^신보/,\'\').replace(/유동화전문\\(유\\)$/,\'\')}</td>')
R('const COLS=[["company","기업명"],["size","구분"],["product","상품"],["round","회차"]','const COLS=[["company","기업명"],["size","구분"],["product","상품"],["spc","회차"]')
R("<td class=\"n\">${r.rate.toFixed(2)}%</td>","<td class=\"n\">${r.rate.toFixed(3)}%</td>")
# detail
R("<dt>업종·지역</dt><dd>${r.industry} · ${r.region}</dd>","<dt>업종</dt><dd>${r.industry||'-'}</dd>")
R("<dt>최근 신용등급</dt><dd class=\"mono\">${r.grade}</dd>","<dt>최근 신용등급</dt><dd class=\"mono\">${r.grade}${r.extGrade&&r.extGrade!==r.grade?` (외부 ${r.extGrade})`:''}</dd>")
R("<dt>출처</dt><dd>${r.source||'-'}</dd></dl>","<dt>출처</dt><dd>${r.source||'-'}</dd></dl>${r.masked?'<p class=\"note\">공시에서 기업명이 가려진 건입니다. 같은 표기의 다른 기업이 함께 묶였을 수 있습니다.</p>':''}")
R("<span class=\"sub\">만기 ${x.maturity} · ${x.structure} · ${x.isin||'ISIN 미상'}</span><br><span class=\"sub\">${x.spc||''}</span>",
  "<span class=\"sub\">만기 ${x.maturity} · ${[x.assetType,x.underwriter].filter(Boolean).join(' · ')}</span><br><span class=\"sub\">${x.spc||''}${x.url?` · <a href=\"${x.url}\" target=\"_blank\" rel=\"noopener\">DART 원문</a>`:''}</span>${x.note?`<br><span class=\"sub\">${x.note}</span>`:''}")
R("${x.product} ${x.kind}<br>","${x.product}<br>")
R("<span class=\"mono sub\">${x.rate.toFixed(2)}%</span>","<span class=\"mono sub\">${x.rate.toFixed(3)}%</span>")
# bars: many months
R("const W=680,H=270,L=44,R=8,T=12,B=46,cw=(W-L-R)/rs.length,bw=Math.min(28,cw*.6)","const W=680,H=270,L=48,R=8,T=12,B=46,cw=(W-L-R)/rs.length,bw=Math.min(28,cw*.7),every=Math.ceil(rs.length/12)")
R("if(a.t)s+=`<text class=\"lbl\"","if(a.t&&rs.length<=16)s+=`<text class=\"lbl\"")
R("s+=`<text x=\"${x+bw/2}\" y=\"${H-B+14}\" text-anchor=\"middle\">${a.k.slice(2,4)}.${a.k.slice(5,7)}</text>`+","if(i%every===0)s+=`<text x=\"${x+bw/2}\" y=\"${H-B+14}\" text-anchor=\"middle\">${a.k.slice(2,4)}.${a.k.slice(5,7)}</text>`+")
R("<title>${a.k} ${sz} ${fmt(a[sz])}억원</title>","<title>${a.k} ${sz} ${fmt(Math.round(a[sz]))}억원 (합계 ${fmt(Math.round(a.t))}억원)</title>")
R("s+=`<text x=\"${L}\" y=\"${H-2}\">회차 (연.월, 직접 = P-CBS 직접발행)</text></svg>`;","s+=`<text x=\"${L}\" y=\"${H-2}\">발행월 (연.월) · 막대에 마우스를 올리면 금액이 보입니다</text></svg>`;")
R('const GORDER=["AAA","AA+","AA","AA-","A+","A","A0","A-","BBB+","BBB","BBB-","BB+","BB","K1","K2","K3","K4","K5","K6","K7","K8"];',
  'const GORDER=["AAA","AA+","AA","AA-","A+","A","A0","A-","BBB+","BBB","BBB-","BB+","BB","BB-","B+","B","B-","K0","K1","K2","K3","K4","K5","K6","K7","K8","K9","K10","K11","K12","K13","K14","K15","미상"];')
R("live.forEach(r=>g[r.grade]=(g[r.grade]||0)+r.balance);","live.forEach(r=>g[r.grade]=(g[r.grade]||0)+r.balance);for(const k in g)g[k]=Math.round(g[k]);")
R("const max=Math.max(...ks.map(k=>g[k])),W=360,rh=18,L=44,R=56","const max=Math.max(...ks.map(k=>g[k])),W=360,rh=16,L=44,R=60")
# round table by spc
s=t.index("function roundTable(rows){"); e=t.index("function render(){")
t=t[:s]+'''function roundTable(rows){
  const by={};rows.forEach(r=>{const k=r.spc||r.round;(by[k]=by[k]||[]).push(r)});
  const ks=Object.keys(by).sort((a,b)=>by[a][0].issueDate<by[b][0].issueDate?1:by[a][0].issueDate>by[b][0].issueDate?-1:a<b?1:-1);
  $('#rtbody').innerHTML=ks.map(k=>{const x=by[k];
    const amt=x.reduce((a,r)=>a+r.amount,0),bal=x.reduce((a,r)=>a+r.balance,0),wr=amt?x.reduce((a,r)=>a+r.rate*r.amount,0)/amt:0;
    const stt=x.some(r=>r.status==='발행예정')?'발행예정':x.some(r=>r.status==='잔액보유')?'잔액보유':'상환완료';
    return `<tr style="cursor:default"><td>${k}</td><td class="mono">${x[0].issueDate}</td><td>${[...new Set(x.map(r=>r.structure))].join('·')}</td><td class="n">${new Set(x.map(r=>r.company)).size}</td><td class="n">${fmt(Math.round(amt))}</td><td class="n">${bal?fmt(Math.round(bal)):'-'}</td><td class="n">${wr.toFixed(2)}%</td><td><span class="pill st-${stt}">${stt}</span></td></tr>`}).join('')||'<tr><td colspan="8" class="empty">해당 회차가 없습니다.</td></tr>';
}
'''+t[e:]
# kpi rounding
R('["누적 발행금액",fmt(amt),"억원","발행예정 제외"]','["누적 발행금액",fmt(Math.round(amt)),"억원","발행예정 제외"]')
R('["현재 잔액",fmt(bal),"억원",`${live.length}건 잔액보유`]','["현재 잔액(추정)",fmt(Math.round(bal)),"억원",`${fmt(live.length)}건 만기 전`]')
R('["편입기업",fmt(cos),"개사",`발행 ${rows.length}건`]','["편입기업",fmt(cos),"개사",`편입 ${fmt(rows.length)}건`]')
R("<td class=\"n\">${fmt(r.amount)}</td><td class=\"n\">${r.balance?fmt(r.balance):'-'}</td>","<td class=\"n\">${fmt(r.amount)}</td><td class=\"n\">${r.balance?fmt(r.balance):'-'}</td>")
R("$('#count').textContent=`${rows.length}건 중","$('#count').textContent=`${fmt(rows.length)}건 중")
# srcUI
s=t.index("function srcUI(){"); e=t.index("const SRC_TEXT=")
t=t[:s]+'''function srcUI(){
  const base=!SRC;
  $('#srctag').textContent=base?'DART 공시':'불러온 데이터';
  document.querySelectorAll('.js-srctag').forEach(e=>{e.textContent=base?'DART 공시':'불러온 데이터'});
  if(!base)$('#srctext').textContent=`${SRC.name}에서 불러온 ${fmt(DATA.length)}건을 보고 있습니다${SRC.merged?` (잔액 갱신 ${SRC.merged}건 반영)`:''}. 이 브라우저에만 보관됩니다. 기본 DART 데이터로 돌아가려면 아래 데이터 연결에서 되돌리기를 누르세요.`;
}
'''+t[e:]
R("localStorage.setItem('pcbo-import',","localStorage.setItem('pcbo-import-v4',")
R("localStorage.getItem('pcbo-import')","localStorage.getItem('pcbo-import-v4')")
R("localStorage.removeItem('pcbo-import')","localStorage.removeItem('pcbo-import-v4')")
R("setMsg('샘플 데이터로 되돌렸습니다.','ok')","setMsg('기본 DART 데이터로 되돌렸습니다.','ok')")
R('<button class="ghost" id="imp-reset" type="button">샘플 데이터로 되돌리기</button>','<button class="ghost" id="imp-reset" type="button">기본 DART 데이터로 되돌리기</button>')
R("if(!SRC){setMsg('잔액 갱신은 실제 편입 목록에 맞춰 넣습니다. 먼저 1단계로 편입 목록을 불러와 주세요.','err');return}\n","")
R("SRC={name:SRC?SRC.name:'샘플 데이터',merged:","if(!SRC){DATA=DATA.map(r=>({...r}))}\n      SRC={name:SRC?SRC.name:'DART 기본 데이터',merged:")
# load
R("\nrender();\n\n// terms","\n$('#tbody').innerHTML='<tr><td colspan=\"11\" class=\"empty\" style=\"padding:24px\">DART 편입기업 데이터를 불러오는 중입니다…</td></tr>';\nfetch('data/pcbo-dart.json').then(r=>{if(!r.ok)throw new Error(r.status);return r.json()}).then(d=>{SAMPLE=d;if(!SRC)DATA=d;years();render()}).catch(err=>{$('#tbody').innerHTML=`<tr><td colspan=\"11\" class=\"empty\" style=\"padding:24px\">데이터 파일을 불러오지 못했습니다(${err.message}). 새로고침해 보세요.</td></tr>`});\n\n// terms")
# data section step1 text
R("<p>회차(유동화회사)별 편입기업, 법인등록번호, 발행금액, 발행금리, 발행일·만기일, 신용등급. 기업별 기재 여부는 신고서 1건으로 확인이 필요합니다.</p>","<p>현재 기본 데이터로 반영됨: 82개 회차, 편입 5,014건. 회차별 편입기업, 발행금액, 발행금리, 발행일·만기일, 신용등급, 주간사. 신보 제공 엑셀이 있으면 같은 열 구조로 교체할 수 있습니다.</p>")
open(p,'w').write(t)
open('site/index.html','w').write(t)
print('ok')
