// ---- data import ----
const TODAY='2026-11-30';
const FIELDS=[
 ["company","기업명",["기업명","편입기업","편입기업명","발행회사","발행인","발행인명","회사명","법인명"],"DART·신보 엑셀",true],
 ["corpNo","법인등록번호",["법인등록번호","법인번호","사업자등록번호","crno"],"DART·금융위 API",false],
 ["isin","ISIN",["isin","isincd","표준코드","종목코드","채권코드"],"금융위 API",false],
 ["spc","유동화회사",["유동화회사","유동화회사명","spc","spc명"],"DART",false],
 ["round","회차",["회차","발행회차","편입회차"],"DART·신보 엑셀",false],
 ["product","상품",["상품","상품구분","유형"],"신보 엑셀",false],
 ["size","기업구분",["기업구분","기업규모","규모"],"신보 엑셀",false],
 ["structure","구조",["구조","발행구조","spc/신탁"],"신보 엑셀",false],
 ["kind","편입구분",["편입구분","신규/차환","신규차환"],"신보 엑셀",false],
 ["grade","신용등급",["신용등급","등급","회사채등급"],"DART·신보 엑셀",false],
 ["amount","발행금액",["발행금액","편입금액","발행액","발행금액(억원)","편입금액(억원)"],"DART·금융위 API",true],
 ["balance","잔액",["잔액","채권잔액","편입잔액","잔액(억원)","bondbal"],"금융위 API",false],
 ["rate","발행금리",["발행금리","표면이율","금리","이자율","bondsrfcinrt"],"DART·금융위 API",false],
 ["issueDate","발행일",["발행일","발행일자","기표일자","bondissudt"],"DART·금융위 API",true],
 ["maturity","만기일",["만기일","만기일자","bondexprdt"],"DART·금융위 API",false],
 ["underwriter","주간사",["주간사","추천주간사","인수인"],"DART·신보 엑셀",false],
 ["industry","업종",["업종","산업"],"신보 엑셀",false],
 ["region","지역",["지역","소재지"],"신보 엑셀",false],
 ["balanceAsOf","잔액 기준일",["기준일","기준일자","잔액기준일","basdt"],"금융위 API",false]
];
const norm=s=>String(s??'').toLowerCase().replace(/\s|_/g,'');
function mapHeader(h){const n=norm(h).replace(/\(원\)$/,'');return FIELDS.find(f=>f[2].some(a=>norm(a)===n))}
function toDate(v){if(v==null||v==='')return'';if(v instanceof Date)return v.toISOString().slice(0,10);
  if(typeof v==='number'&&v>20000&&v<80000){const d=new Date(Math.round((v-25569)*864e5));return d.toISOString().slice(0,10)}
  const s=String(v).replace(/[^\d]/g,'');return s.length===8?`${s.slice(0,4)}-${s.slice(4,6)}-${s.slice(6)}`:String(v)}
const toNum=v=>{if(v==null||v==='')return null;const n=parseFloat(String(v).replace(/[,%\s]/g,''));return isNaN(n)?null:n};
function rowsFromSheet(rows){
  const hdr=Object.keys(rows[0]||{}),map={},won={};
  hdr.forEach(h=>{const f=mapHeader(h);if(f&&!map[f[0]]){map[f[0]]=h;won[f[0]]=/\(원\)\s*$/.test(h)}});
  const out=rows.map((r,i)=>{const o={};for(const k in map)o[k]=r[map[k]];
    ['amount','balance','rate'].forEach(k=>{if(k in o){o[k]=toNum(o[k]);if(won[k]&&o[k]!=null)o[k]=Math.round(o[k]/1e8)}});
    ['issueDate','maturity','balanceAsOf'].forEach(k=>{if(k in o)o[k]=toDate(o[k])});
    return o});
  return {map,out,unmapped:hdr.filter(h=>!mapHeader(h))};
}
function finalize(o,i,src){
  const r=Object.assign({id:'U'+(i+1),company:'',size:'미분류',industry:'',region:'',product:'P-CBO',structure:'',kind:'',grade:'',amount:0,balance:null,rate:null,underwriter:'',corpNo:'',isin:'',spc:'',source:src,balanceAsOf:''},o);
  r.company=String(r.company||'').trim(); r.amount=r.amount||0; r.rate=r.rate??0;
  if(!r.maturity&&r.issueDate){const d=new Date(r.issueDate);if(!isNaN(d)){d.setFullYear(d.getFullYear()+3);r.maturity=d.toISOString().slice(0,10)}}
  if(!r.round)r.round=(r.issueDate||'').slice(0,7);
  r.status=r.issueDate>TODAY?'발행예정':((r.maturity&&r.maturity<=TODAY)||r.balance===0?'상환완료':'잔액보유');
  if(r.balance==null)r.balance=r.status==='잔액보유'?r.amount:0;
  if(r.status!=='잔액보유')r.balance=0;
  return r;
}
function setMsg(t,c){const m=$('#imp-msg');m.textContent=t;m.className='msg '+(c||'')}
function srcUI(){
  const sample=!SRC;
  $('#srcbar').hidden=false;
  $('#srctag').textContent=sample?'샘플':'불러온 데이터';
  $('#srctag').className='tag '+(sample?'sample':'real');
  if(!sample)$('#srctext').textContent=`${SRC.name}에서 불러온 ${DATA.length}건을 보고 있습니다${SRC.merged?` (잔액 갱신 ${SRC.merged}건 반영)`:''}. 이 브라우저에만 보관됩니다. 발행계획·발행조건표·안내자료는 업로드된 실제 자료입니다.`;
  document.querySelectorAll('.js-srctag').forEach(e=>{e.textContent=sample?'샘플 데이터':'불러온 데이터';e.className='tag js-srctag '+(sample?'sample':'real')});
}
const SRC_TEXT=$('#srctext').innerHTML;
function save(){try{localStorage.setItem('pcbo-import',JSON.stringify({DATA,SRC}))}catch(e){}}
try{const s=JSON.parse(localStorage.getItem('pcbo-import')||'null');if(s&&s.DATA&&s.DATA.length){DATA=s.DATA;SRC=s.SRC}}catch(e){}
years();
$('#imp-file').addEventListener('change',async e=>{
  const f=e.target.files[0];if(!f)return;
  if(!window.XLSX){setMsg('엑셀 읽기 도구를 불러오지 못했습니다. 새로고침 후 다시 시도해 주세요.','err');return}
  try{
    const wb=XLSX.read(await f.arrayBuffer(),{type:'array',cellDates:true});
    const rows=XLSX.utils.sheet_to_json(wb.Sheets[wb.SheetNames[0]],{defval:''});
    if(!rows.length){setMsg('첫 시트에 데이터 행이 없습니다.','err');return}
    const {map,out,unmapped}=rowsFromSheet(rows);
    const mode=$('#imp-mode').value;
    if(mode==='replace'){
      const miss=FIELDS.filter(x=>x[4]&&!map[x[0]]).map(x=>x[1]);
      if(miss.length){setMsg(`필수 열을 찾지 못했습니다: ${miss.join(', ')}. 열 이름을 아래 표의 이름으로 바꿔 주세요.`,'err');return}
      const src=/금융위|api/i.test(f.name)?'금융위 API':/dart/i.test(f.name)?'DART':'불러온 파일';
      DATA=out.map((o,i)=>finalize(o,i,src)).filter(r=>r.company);SRC={name:f.name,merged:0};
      setMsg(`${f.name}: ${DATA.length}건을 불러왔습니다. 인식한 열 ${Object.keys(map).length}개${unmapped.length?`, 무시한 열: ${unmapped.join(', ')}`:''}.`,'ok');
    }else{
      if(!map.isin&&!(map.corpNo&&map.issueDate)){setMsg('병합하려면 ISIN 열, 또는 법인등록번호와 발행일 열이 필요합니다.','err');return}
      let n=0;
      out.forEach(u=>{const t=DATA.find(r=>(u.isin&&r.isin===u.isin)||(!u.isin&&u.corpNo&&r.corpNo===u.corpNo&&r.issueDate===u.issueDate));
        if(!t)return;n++;['balance','rate','maturity','balanceAsOf'].forEach(k=>{if(u[k]!=null&&u[k]!=='')t[k]=u[k]});
        Object.assign(t,finalize(t,0,t.source),{id:t.id});});
      SRC={name:SRC?SRC.name:'샘플 데이터',merged:(SRC&&SRC.merged||0)+n};
      setMsg(`${f.name}: ${out.length}행 중 ${n}건을 맞춰 잔액·금리·만기를 갱신했습니다.${out.length-n?` 맞는 편입 건이 없는 ${out.length-n}행은 건너뛰었습니다.`:''}`,n?'ok':'err');
    }
    save();st.page=0;st.sel=null;years();render();
  }catch(err){setMsg('파일을 읽지 못했습니다: '+err.message,'err')}
  e.target.value='';
});
$('#imp-reset').onclick=()=>{DATA=SAMPLE;SRC=null;try{localStorage.removeItem('pcbo-import')}catch(e){}$('#srctext').innerHTML=SRC_TEXT;st.sel=null;years();render();setMsg('샘플 데이터로 되돌렸습니다.','ok')};
$('#tpl').textContent=FIELDS.map(f=>f[1]==='잔액 기준일'?'기준일':f[2][0]).join(',');
$('#tpl-copy').onclick=async()=>{try{await navigator.clipboard.writeText($('#tpl').textContent);$('#tpl-copy').textContent='복사됨'}catch(e){const r=document.createRange();r.selectNodeContents($('#tpl'));getSelection().removeAllRanges();getSelection().addRange(r);$('#tpl-copy').textContent='선택됨, Ctrl+C로 복사'}};
$('#maptbl').innerHTML=FIELDS.map(f=>`<tr style="cursor:default"><td><b>${f[1]}</b></td><td class="sub" style="white-space:normal">${f[2].join(', ')}</td><td>${f[3]}</td><td>${f[4]?'필수':''}</td></tr>`).join('');
