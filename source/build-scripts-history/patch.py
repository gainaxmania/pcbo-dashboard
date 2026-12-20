import sys
p='site/template.html'; t=open(p).read()
def R(a,b):
    global t
    assert t.count(a)==1,(a[:60],t.count(a)); t=t.replace(a,b)
R('<a href="#docs">편입안내자료</a>','<a href="#docs">편입안내자료</a><a href="#data">데이터 연결</a>')
R('<div class="sample-bar"><div class="wrap"><span class="tag sample">샘플</span><span>','<div class="sample-bar" id="srcbar"><div class="wrap"><span class="tag sample" id="srctag">샘플</span><span id="srctext">')
R('기업명 뒤에 (예시)가 붙어 있습니다.','기업명 뒤에 (예시)가 붙어 있습니다. 실제 자료는 아래 <a href="#data">데이터 연결</a>에서 엑셀·CSV로 불러올 수 있습니다.')
R('<div class="sh"><h2>편입기업 현황</h2><span class="tag sample">샘플 데이터</span>','<div class="sh"><h2>편입기업 현황</h2><span class="tag sample js-srctag">샘플 데이터</span>')
R('<div class="sh"><h2>회차별 요약</h2><span class="tag sample">샘플 데이터</span>','<div class="sh"><h2>회차별 요약</h2><span class="tag sample js-srctag">샘플 데이터</span>')
# CSS
R('footer{color:var(--muted)','''.flow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
@media (max-width:860px){.flow{grid-template-columns:minmax(0,1fr)}}
.step{padding:14px 16px;display:grid;gap:6px;align-content:start}
.step h3{font-size:14px}.step p{margin:0;font-size:13px;color:var(--muted)}
.step .k{font-size:11px;font-weight:600;color:var(--accent);letter-spacing:.04em}
.imp{padding:16px;display:grid;gap:12px}
.imp .row{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.imp input[type=file]{font-size:13px;max-width:100%}
.msg{font-size:13px;padding:8px 10px;border-radius:6px;background:var(--sunk)}
.msg.ok{background:var(--ok-soft);color:var(--ok)}.msg.err{background:var(--sample-soft);color:var(--sample)}
code{font-family:var(--mono);font-size:12px;background:var(--sunk);padding:1px 5px;border-radius:4px}
footer{color:var(--muted)''')
# detail fields
R("<dt>현재 잔액</dt><dd class=\"mono\">${fmt(bal)}억원</dd><dt>추천 주간사</dt><dd>${r.underwriter}</dd></dl>",
  "<dt>현재 잔액</dt><dd class=\"mono\">${fmt(bal)}억원</dd><dt>잔액 기준일</dt><dd class=\"mono\">${r.balanceAsOf||'-'}</dd><dt>법인등록번호</dt><dd class=\"mono\">${r.corpNo||'-'}</dd><dt>추천 주간사</dt><dd>${r.underwriter||'-'}</dd><dt>출처</dt><dd>${r.source||'-'}</dd></dl>")
R("el.innerHTML=`<div><span class=\"tag sample\">샘플</span></div>","el.innerHTML=`<div>${r.source==='샘플'?'<span class=\"tag sample\">샘플</span>':`<span class=\"tag real\">${r.source}</span>`}</div>")
R("<span class=\"sub\">만기 ${x.maturity} · ${x.structure} · 3개월 후급</span>","<span class=\"sub\">만기 ${x.maturity} · ${x.structure} · ${x.isin||'ISIN 미상'}</span><br><span class=\"sub\">${x.spc||''}</span>")
# section
R('</div></main>','''<section id="data">
  <div class="sh"><h2>데이터 연결</h2><p>공개 자료만으로는 기업별 발행금액·잔액이 한 곳에 모여 있지 않아, 두 단계로 채우도록 구성했습니다. 불러온 파일은 지금 보고 있는 브라우저 안에서만 쓰이고 다른 사람에게 보이거나 서버로 전송되지 않습니다.</p></div>
  <div class="flow">
    <div class="panel step"><span class="k">1단계 · 편입 목록</span><h3>DART 증권신고서 또는 신보 제공 엑셀</h3><p>회차(유동화회사)별 편입기업, 법인등록번호, 발행금액, 발행금리, 발행일·만기일, 신용등급. 기업별 기재 여부는 신고서 1건으로 확인이 필요합니다.</p></div>
    <div class="panel step"><span class="k">2단계 · 잔액·조건 갱신</span><h3>금융위원회 채권기본정보 API</h3><p>ISIN 또는 법인등록번호+발행일로 맞춰 채권잔액, 표면이율, 만기일, 보증기관을 덮어씁니다. 일 1회 갱신, 인증키 필요. 비상장 사모사채 포함 여부는 샘플 호출로 확인해야 합니다.</p></div>
    <div class="panel step"><span class="k">참고 · 총량</span><h3>공공데이터포털 신보 데이터</h3><p>보증종류별 현황(연간 잔액)은 총량 추이용입니다. 유동화 수수료·검토 데이터는 기업명 없이 내부 ID만 있어 기업별 화면에는 쓰기 어렵습니다.</p></div>
  </div>
  <div class="panel imp">
    <div class="row"><label for="imp-mode" style="font-size:12px;color:var(--muted)">불러오기 방식</label>
      <select id="imp-mode" style="width:auto"><option value="replace">편입 목록으로 교체 (1단계)</option><option value="merge">잔액·조건 갱신 (2단계, ISIN 기준 병합)</option></select>
      <input type="file" id="imp-file" accept=".xlsx,.xls,.csv">
      <button class="ghost" id="imp-reset" type="button">샘플 데이터로 되돌리기</button></div>
    <div class="msg" id="imp-msg">엑셀(.xlsx)이나 CSV의 첫 행을 열 이름으로 읽습니다. 열 이름은 아래 표의 이름 중 하나면 자동으로 맞춥니다. 금액 단위는 억원입니다(원 단위 열은 열 이름에 "(원)"을 붙이면 억원으로 바꿉니다).</div>
    <div class="row"><b style="font-size:13px">CSV 머리행 템플릿</b><button class="ghost" id="tpl-copy" type="button">복사</button></div>
    <code id="tpl" style="display:block;overflow-x:auto;white-space:nowrap;padding:8px"></code>
    <div class="tscroll"><table><thead><tr><th>항목</th><th>인식하는 열 이름</th><th>출처</th><th>필수</th></tr></thead><tbody id="maptbl"></tbody></table></div>
  </div>
</section>

</div></main>''')
R('<script>\nconst DATA = __DATA__;','<script src="https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js"></script>\n<script>\nconst SAMPLE = __DATA__;\nlet DATA = SAMPLE, SRC = null;')
R("[...new Set(DATA.map(r=>r.issueDate.slice(0,4)))].sort().reverse().forEach(y=>{const o=document.createElement('option');o.textContent=y;$('#f-year').append(o)});",
  "function years(){const s=$('#f-year');s.innerHTML='<option value=\"\">전체</option>';[...new Set(DATA.map(r=>r.issueDate.slice(0,4)))].sort().reverse().forEach(y=>{const o=document.createElement('option');o.textContent=y;s.append(o)});s.value=st.year}\nyears();")
R("[r.company,r.industry,r.underwriter,r.region,r.grade]","[r.company,r.industry,r.underwriter,r.region,r.grade,r.isin,r.corpNo,r.spc]")
R('const GORDER=["AA",','const GORDER=["AAA","AA+","AA",')
R("const ks=GORDER.filter(k=>g[k]);","const ks=[...GORDER.filter(k=>g[k]),...Object.keys(g).filter(k=>!GORDER.includes(k)).sort()];")
R("function render(){","function render(){srcUI();")
R("render();\n\n// terms", open('gen/import.js').read()+"\nrender();\n\n// terms")
open('site/template.html','w').write(t)
o=t.replace("__DATA__",open('gen/data2.json').read().strip())
open('site/index.html','w').write(o); print("ok")
