p='site/template.html'; t=open(p).read()
def R(a,b):
    global t
    assert t.count(a)==1,(a[:70],t.count(a)); t=t.replace(a,b)
# chart label
R("s+=`<text x=\"${x+bw/2}\" y=\"${H-B+14}\" text-anchor=\"middle\">${a.k.slice(2,4)}.${a.k.slice(5)}</text>`;",
  "s+=`<text x=\"${x+bw/2}\" y=\"${H-B+14}\" text-anchor=\"middle\">${a.k.slice(2,4)}.${a.k.slice(5,7)}</text>`+(a.k.includes('직접')?`<text x=\"${x+bw/2}\" y=\"${H-B+26}\" text-anchor=\"middle\">직접</text>`:'');")
R("s+=`<text x=\"${L}\" y=\"${H-6}\">회차 (연.월)</text></svg>`;","s+=`<text x=\"${L}\" y=\"${H-2}\">회차 (연.월, 직접 = P-CBS 직접발행)</text></svg>`;")
R("const W=640,H=260,L=44,R=8,T=12,B=40","const W=680,H=270,L=44,R=8,T=12,B=46")
# rounds: P-CBS real table
R('''  <div class="sh" style="margin-top:8px"><h3 style="font-size:15px">2026년 하반기 발행계획(안)</h3>''','''  <div class="sh" style="margin-top:8px"><h3 style="font-size:15px">P-CBS 직접발행 내역 (2026년)</h3><span class="tag real">실제 자료</span><p>출처: 신용보증기금 유동화수익증권 2026-3 IM(2026.11) p.3, p.10. 2026-1·2026-2 금액은 IM의 2026년 신규 편입 발행계획 표 기준이며 확정 발행액과 다를 수 있습니다. 편입기업 명단은 IM에 없습니다.</p></div>
  <div class="panel"><div class="tscroll"><table><thead><tr><th>회차</th><th>발행시기</th><th>대상</th><th class="n">발행금액(억원)</th><th>구성</th><th class="n">편입기업</th></tr></thead>
  <tbody>
   <tr style="cursor:default"><td class="mono"><b>2026-1</b></td><td>2026년 6월</td><td>대·중견</td><td class="n">2,690</td><td class="sub">IM 발행계획 표 기준</td><td class="n">-</td></tr>
   <tr style="cursor:default"><td class="mono"><b>2026-2</b></td><td>2026년 10월</td><td>대·중견</td><td class="n">2,700</td><td class="sub">IM 발행계획 표 기준</td><td class="n">-</td></tr>
   <tr style="cursor:default"><td class="mono"><b>2026-3</b></td><td class="mono">2026-11-24</td><td>대·중견</td><td class="n">약 2,110</td><td class="sub">선순위 2,069 (AAA(sf), 3년) · 후순위 41 (C(sf), 3년 7개월)</td><td class="n">15개사</td></tr>
  </tbody></table></div></div>

  <div class="sh" style="margin-top:8px"><h3 style="font-size:15px">2026년 하반기 발행계획(안)</h3>''')
# product explainer in terms section
R('''  <div class="facts">
    <div class="fact"><b>만기·형태</b>''','''  <div class="flow" style="grid-template-columns:repeat(2,minmax(0,1fr))">
    <div class="panel step"><span class="k">P-CBO · SPC 방식</span><h3>유동화회사보증 채무증권</h3><p>주간사가 편입기업 회사채를 인수해 유동화회사(SPC)에 넘기고, SPC가 신보 보증을 받아 유동화증권을 발행합니다. 증권신고서가 DART에 공시됩니다. 아래 등급별 조건표가 이 방식 기준입니다.</p></div>
    <div class="panel step"><span class="k">P-CBS · 직접발행</span><h3>신보 유동화수익증권</h3><p>2026년부터 신보가 회사채를 고유계정으로 직접 인수해 신탁계정에 자기신탁하고 수익증권을 발행합니다. 선순위 AAA(sf)는 신보가 지급보증하고, 후순위는 편입기업이 매입합니다. 특수채로 분류되며 증권신고서 제출이 면제됩니다. 2026년 3회 발행. <b>편입조건은 아직 제공되지 않았습니다.</b></p></div>
  </div>
  <div class="facts">
    <div class="fact"><b>만기·형태</b>''')
R('<div class="sh"><h2>편입조건·발행금리 기준</h2><span class="tag real">실제 자료</span><p>신규 편입 조달비용','<div class="sh"><h2>편입조건·발행금리 기준</h2><span class="tag real">실제 자료</span><p>아래 조건과 표는 P-CBO 기준입니다. 신규 편입 조달비용')
R("@media (max-width:860px){.flow{grid-template-columns:minmax(0,1fr)}}","@media (max-width:860px){.flow{grid-template-columns:minmax(0,1fr)!important}}")
# terms tab for P-CBS
R(''' "중소기업":{cols:''',''' "P-CBS":{none:true,note:"P-CBS(직접발행 유동화수익증권)의 편입조건(한도·가산금리·후순위 인수비율)은 아직 제공되지 않았습니다. 받는 대로 이 탭에 넣겠습니다. 참고로 2026-3 IM의 증권 조건은 선순위 국고채 기준금리 + SP(수요예측으로 확정), 후순위 별도 금리입니다."},
 "중소기업":{cols:''')
R("  const t=TERMS[tsel];\n","  const t=TERMS[tsel];\n  if(t.none){$('#ttable').innerHTML=`<tbody><tr style=\"cursor:default\"><td style=\"white-space:normal;padding:24px\"><span class=\"pill st-발행예정\">미제공</span> 편입조건 자료가 아직 없습니다.</td></tr></tbody>`;$('#tnote').textContent=t.note;return}\n")
R('let tsel="중견기업";','let tsel="중견기업";')
# docs
R(''' {id:"meet",title:"2026년도 하반기 주간사 간담회 자료",''',''' {id:"im",title:"신용보증기금 유동화수익증권 2026-3 IM (P-CBS)",meta:"Information Memorandum · 2026.11 · 18쪽",pdf:"docs/2026-11-pcbs-im-2026-3.pdf",pages:18,pad:2,warn:"자료 안내문에 비밀 정보이며 발행회사 동의 없이 제3자 배포 불가로 적혀 있습니다. 이 페이지를 다른 사람과 공유할 때 주의해 주세요.",
  pts:["P-CBS: 신보 신탁계정이 직접 발행하는 유동화수익증권 (자기신탁)","2026-3: 총 약 2,110억원 (선순위 2,069억 AAA(sf) 3년, 후순위 41억 C(sf) 3년 7개월)","기초자산: 대·중견기업 15개사 회사채, 발행일 2026.11.24, 수요예측 11.20","선순위 금리: 국고채 기준금리 + SP, 특수채 분류, 증권신고서 면제","직접발행 비중 확대: 2027년 신규 1.5조, 2029년 신규+차환 5조 100% 전환 목표"]},
 {id:"meet",title:"2026년도 하반기 주간사 간담회 자료",''')
R(".docs{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px}",".docs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}\n@media (max-width:1100px){.docs{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}\n.warn{font-size:12px;padding:8px 10px;border-radius:6px;background:var(--warn-soft);color:var(--warn)}")
R('''<div class="meta">${d.meta}</div></div>''','''<div class="meta">${d.meta}</div></div>${d.warn?`<div class="warn">${d.warn}</div>`:''}''')
R('''<img src="docs/${d.id}-${i+1}.png" alt="" loading="lazy">''','''<img src="docs/${d.id}-${String(i+1).padStart(d.pad||1,'0')}.png" alt="" loading="lazy">''')
R("$('#v-img').src=`docs/${vd.id}-${vp}.png`;","$('#v-img').src=`docs/${vd.id}-${String(vp).padStart(vd.pad||1,'0')}.png`;")
# data section note
R("<div class=\"panel step\"><span class=\"k\">참고 · 총량</span>","<div class=\"panel step\"><span class=\"k\">P-CBS 주의</span><h3>직접발행분은 증권신고서가 없습니다</h3><p>P-CBS는 증권신고서 제출이 면제되어 DART에는 자산유동화계획 등록·양도 등록 공시로 올라옵니다. 편입기업 명단이 어디까지 공개되는지는 실제 공시로 확인해야 합니다.</p></div>\n    <div class=\"panel step\"><span class=\"k\">참고 · 총량</span>")
R(".flow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}",".flow{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}\n@media (max-width:1100px){.flow{grid-template-columns:repeat(2,minmax(0,1fr))}}")
# import normalization
R("  if(!r.round)r.round=(r.issueDate||'').slice(0,7);","  if(!r.round)r.round=(r.issueDate||'').slice(0,7);\n  r.product=/cbs|수익증권|직접/i.test(String(r.product))?'P-CBS':'P-CBO';")
# sample bar
R("기업명 뒤에 (예시)가 붙어 있습니다.","기업명 뒤에 (예시)가 붙어 있습니다. P-CBS는 신보 직접발행분(2026-1~3) 회차에 배치했습니다.")
open(p,'w').write(t)
open('site/index.html','w').write(t.replace("__DATA__",open('gen/data3.json').read().strip()))
print('ok')
