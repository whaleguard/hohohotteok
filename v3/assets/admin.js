(function(){
var KEY='hoho_leads', AUTH='hoho_admin_ok', PIN='1234';
var STATUS=['신규','연락시도','연락완료','현장방문','계약협의','계약완료','보류','종료'];
var root=document.getElementById('root');
var esc=function(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
function load(){try{return JSON.parse(localStorage.getItem(KEY)||'[]')}catch(_){return[]}}
function save(l){try{localStorage.setItem(KEY,JSON.stringify(l))}catch(_){toast('저장 실패: 브라우저 저장소를 쓸 수 없습니다')}}
function toast(t){var el=document.getElementById('toast');el.textContent=t;el.classList.add('on');setTimeout(function(){el.classList.remove('on')},1800)}
function fmt(iso){if(!iso)return'';var d=new Date(iso);return d.getFullYear()+'.'+String(d.getMonth()+1).padStart(2,'0')+'.'+String(d.getDate()).padStart(2,'0')+' '+String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0')}
var site=null;fetch('../data/site.json').then(function(r){return r.json()}).then(function(j){site=j;if(view==='menu'||view==='pseo'||view==='cond')render()}).catch(function(){});

function sample(){
  var names=['테스트 김','테스트 이','테스트 박','테스트 최','테스트 정','테스트 강','테스트 조','테스트 윤','테스트 장','테스트 임','테스트 한','테스트 오'];
  var areas=['부산 해운대구','용인 기흥구','서울 종로구','인천 연수구','전주 완산구','제주 제주시','부산 중구','대구 중구','수원 팔달구','강릉시'];
  var types=['TYPE 1 시그니처(단독)','TYPE 2 헤리티지(관광지)','TYPE 3 팩토리(플래그십)','숍인숍','쇼핑몰·휴게소','아직 모름'];
  var l=[],now=Date.now();
  for(var i=0;i<24;i++){var t=new Date(now-i*36e5*(5+i%7));l.push({id:'T'+(1000+i),name:names[i%names.length]+(i+1),phone:'010-0000-'+String(1000+i),area:areas[i%areas.length],type:types[i%types.length],space:['아직 없음','확보함','운영 중인 매장 있음','건물주'][i%4],budget:['상담 후 결정','3천만원 이하','3천~5천만원','5천만원 이상'][i%4],msg:'테스트 문의입니다. 매장 '+(3+i%4)+'평 검토 중.',src:'/contact/',status:STATUS[i%STATUS.length],owner:['','담당A','담당B'][i%3],next:i%3===0?new Date(now+864e5*(1+i%5)).toISOString().slice(0,10):'',memos:i%2?[{t:'1차 통화, 자리 사진 요청',at:t.toISOString(),by:'담당A'}]:[],at:t.toISOString(),test:true})}
  return l;
}

var view='dash', q='', fs='', ft='', sortK='at', sortD=-1, page=1, PER=10, cur=null;
function filtered(){var l=load();return l.filter(function(x){
  if(fs&&x.status!==fs)return false;if(ft&&x.type!==ft)return false;
  if(q){var s=(x.name+' '+x.phone+' '+x.area+' '+x.msg+' '+(x.memo||'')).toLowerCase();if(s.indexOf(q.toLowerCase())<0)return false}return true
}).sort(function(a,b){var A=a[sortK]||'',B=b[sortK]||'';return A>B?sortD:A<B?-sortD:0})}

function shell(inner){
  var items=[['dash','대시보드'],['leads','상담 목록'],['sched','일정'],['menu','메뉴·가격'],['cond','창업조건'],['pseo','PSEO 페이지'],['data','데이터 관리']];
  var nav=items.map(function(i){return '<button data-v="'+i[0]+'" class="'+(view===i[0]?'on':'')+'">'+i[1]+'</button>'}).join('');
  return '<div class="mnav">'+nav+'</div><div class="app"><aside><div class="lg"><img src="../img/logo-mark.png" alt="">호호호떡 관리자</div>'+nav+'<div class="sp"></div><a href="../">← 홈페이지</a><button data-act="logout">로그아웃</button></aside><main>'+inner+'</main></div>'+drawer();
}
function drawer(){
  if(!cur)return '<div class="drawer" id="dw"></div>';
  var x=load().find(function(y){return y.id===cur});if(!x)return '<div class="drawer" id="dw"></div>';
  var memos=(x.memos||[]).slice().reverse().map(function(m){return '<div class="memo">'+esc(m.t)+'<br><small>'+esc(m.by||'')+' · '+fmt(m.at)+'</small></div>'}).join('')||'<p class="sub">메모가 없습니다.</p>';
  var calc=x.calc?'<dt>계산기</dt><dd>매출 '+esc(x.calc.sales)+'만 · 월세 '+esc(x.calc.rent)+'만</dd>':'';
  return '<div class="drawer on" id="dw"><header><b>'+esc(x.name)+' '+(x.test?'<span class="st">테스트</span>':'')+'</b><button class="btn sm" data-act="close">닫기</button></header><div class="bd">'+
  '<dl class="kv"><dt>접수번호</dt><dd>'+esc(x.id)+'</dd><dt>연락처</dt><dd>'+esc(x.phone)+'</dd><dt>희망 지역</dt><dd>'+esc(x.area)+'</dd><dt>매장 형태</dt><dd>'+esc(x.type)+'</dd><dt>매장 확보</dt><dd>'+esc(x.space||'')+'</dd><dt>투자 규모</dt><dd>'+esc(x.budget||'')+'</dd><dt>유입</dt><dd>'+esc(x.src||'')+'</dd><dt>접수일</dt><dd>'+fmt(x.at)+'</dd>'+calc+'<dt>문의</dt><dd>'+esc(x.msg)+'</dd></dl>'+
  '<div class="fld"><label>상태</label><select id="d-st">'+STATUS.map(function(s){return '<option'+(s===x.status?' selected':'')+'>'+s+'</option>'}).join('')+'</select></div>'+
  '<div class="fld"><label>담당자</label><input id="d-ow" value="'+esc(x.owner||'')+'" placeholder="담당자 이름"></div>'+
  '<div class="fld"><label>다음 연락·방문일</label><input id="d-nx" type="date" value="'+esc(x.next||'')+'"></div>'+
  '<button class="btn pri" data-act="savelead" style="width:100%;margin-bottom:18px">저장</button>'+
  '<div class="fld"><label>메모 추가</label><textarea id="d-mm" rows="3" placeholder="통화 내용, 다음 할 일"></textarea></div><button class="btn hon" data-act="addmemo" style="width:100%;margin-bottom:14px">메모 등록</button>'+memos+
  '<button class="btn" data-act="del" style="width:100%;margin-top:20px;color:var(--bad)">이 접수 삭제</button></div></div>';
}

function vDash(){
  var l=load(),c={};STATUS.forEach(function(s){c[s]=0});l.forEach(function(x){c[x.status]=(c[x.status]||0)+1});
  var today=new Date().toISOString().slice(0,10),wk=Date.now()-7*864e5;
  var newW=l.filter(function(x){return new Date(x.at).getTime()>wk}).length;
  var area={};l.forEach(function(x){var a=(x.area||'미입력').split(' ')[0];area[a]=(area[a]||0)+1});
  var max=Math.max.apply(null,Object.values(area).concat([1]));
  var areaHtml=Object.entries(area).sort(function(a,b){return b[1]-a[1]}).slice(0,8).map(function(e){return '<div><span>'+esc(e[0])+'</span><i style="width:'+(e[1]/max*100)+'%"></i><b>'+e[1]+'</b></div>'}).join('')||'<p class="sub">데이터가 없습니다.</p>';
  var smax=Math.max.apply(null,Object.values(c).concat([1]));
  var stHtml=STATUS.map(function(s){return '<div><span><span class="st '+s+'">'+s+'</span></span><i style="width:'+(c[s]/smax*100)+'%"></i><b>'+c[s]+'</b></div>'}).join('');
  var due=l.filter(function(x){return x.next&&x.next<=today&&x.status!=='종료'&&x.status!=='계약완료'}).length;
  return '<h1>대시보드</h1><p class="sub">창업 상담 접수 현황</p><div class="kpis"><div class="kpi"><span>전체 접수</span><b>'+l.length+'</b></div><div class="kpi"><span>최근 7일 신규</span><b>'+newW+'</b></div><div class="kpi"><span>미처리(신규)</span><b>'+c['신규']+'</b></div><div class="kpi"><span>오늘까지 연락할 건</span><b>'+due+'</b></div></div>'+
  '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px"><div class="card"><h3>상태별</h3><div class="bars">'+stHtml+'</div></div><div class="card"><h3>지역별</h3><div class="bars">'+areaHtml+'</div></div></div>'+
  (l.length?'':'<div class="card empty">접수 데이터가 없습니다. <button class="btn hon" data-act="seed">테스트 데이터 넣기</button></div>');
}
function vLeads(){
  var l=filtered(),pages=Math.max(1,Math.ceil(l.length/PER));if(page>pages)page=pages;
  var rows=l.slice((page-1)*PER,page*PER).map(function(x){return '<tr class="r" data-id="'+esc(x.id)+'"><td>'+fmt(x.at)+'</td><td><b>'+esc(x.name)+'</b>'+(x.test?' <span class="st">테스트</span>':'')+'</td><td class="hide-m">'+esc(x.phone)+'</td><td>'+esc(x.area)+'</td><td class="hide-m">'+esc(x.type)+'</td><td><span class="st '+esc(x.status)+'">'+esc(x.status)+'</span></td><td class="hide-m">'+esc(x.owner||'')+'</td><td class="hide-m">'+esc(x.next||'')+'</td></tr>'}).join('');
  var types=[...new Set(load().map(function(x){return x.type}).filter(Boolean))];
  var pg='';for(var i=1;i<=pages;i++)pg+='<button class="btn sm'+(i===page?' pri':'')+'" data-pg="'+i+'">'+i+'</button>';
  var h=function(k,t){return '<th data-sort="'+k+'">'+t+(sortK===k?(sortD<0?' ↓':' ↑'):'')+'</th>'};
  return '<h1>상담 목록</h1><p class="sub">'+l.length+'건 · 행을 누르면 상세·상태 변경·메모</p><div class="tools"><input id="q" placeholder="이름·연락처·지역·문의 검색" value="'+esc(q)+'"><select id="fs"><option value="">전체 상태</option>'+STATUS.map(function(s){return '<option'+(s===fs?' selected':'')+'>'+s+'</option>'}).join('')+'</select><select id="ft"><option value="">전체 형태</option>'+types.map(function(s){return '<option'+(s===ft?' selected':'')+'>'+esc(s)+'</option>'}).join('')+'</select><button class="btn" data-act="csv">CSV 내려받기</button></div>'+
  '<div class="scroll"><table><tr>'+h('at','접수일')+h('name','이름')+'<th class="hide-m">연락처</th>'+h('area','지역')+'<th class="hide-m">형태</th>'+h('status','상태')+'<th class="hide-m">담당</th>'+h('next','다음 연락')+'</tr>'+(rows||'<tr><td colspan="8" class="empty">조건에 맞는 접수가 없습니다</td></tr>')+'</table></div><div class="pager">'+pg+'</div>';
}
function vSched(){
  var l=load().filter(function(x){return x.next}).sort(function(a,b){return a.next>b.next?1:-1});
  var today=new Date().toISOString().slice(0,10);
  var rows=l.map(function(x){var late=x.next<today;return '<tr class="r" data-id="'+esc(x.id)+'"><td style="'+(late?'color:var(--bad);font-weight:800':'')+'">'+esc(x.next)+(late?' (지남)':'')+'</td><td><b>'+esc(x.name)+'</b></td><td>'+esc(x.area)+'</td><td><span class="st '+esc(x.status)+'">'+esc(x.status)+'</span></td><td>'+esc(x.owner||'')+'</td></tr>'}).join('');
  return '<h1>일정</h1><p class="sub">다음 연락·현장 방문 예정</p><div class="scroll"><table><tr><th>날짜</th><th>이름</th><th>지역</th><th>상태</th><th>담당</th></tr>'+(rows||'<tr><td colspan="5" class="empty">예정된 일정이 없습니다. 상담 상세에서 다음 연락일을 넣으세요.</td></tr>')+'</table></div>';
}
function vMenu(){
  if(!site)return '<h1>메뉴·가격</h1><p class="sub">불러오는 중…</p>';
  var ov={};try{ov=JSON.parse(localStorage.getItem('hoho_menu_ov')||'{}')}catch(_){}
  var rows=site.menu.map(function(m){var o=ov[m.slug]||{};return '<tr><td><b>'+esc(m.name)+'</b><br><small style="color:var(--mute)">'+esc(m.cat)+' · '+esc(m.launch)+'</small></td><td><input data-mp="'+m.slug+'" type="number" step="100" value="'+(o.price||m.price)+'" style="width:110px;padding:8px;border:1px solid var(--line);border-radius:8px"></td><td><input data-mk="'+m.slug+'" type="number" step="100" value="'+(o.kfv||m.kfv)+'" style="width:110px;padding:8px;border:1px solid var(--line);border-radius:8px"></td><td><select data-ms="'+m.slug+'" style="padding:8px;border:1px solid var(--line);border-radius:8px">'+['판매중','출시예정','품절','숨김'].map(function(s){return '<option'+((o.state||(m.launch==='2차'?'출시예정':'판매중'))===s?' selected':'')+'>'+s+'</option>'}).join('')+'</select></td></tr>'}).join('');
  return '<h1>메뉴·가격</h1><p class="sub">변경 후 JSON으로 내보내 GitHub에 반영하면 홈페이지에 적용됩니다.</p><div class="scroll"><table><tr><th>메뉴</th><th>일반·해운대</th><th>민속촌</th><th>상태</th></tr>'+rows+'</table></div><div class="tools" style="margin-top:12px"><button class="btn pri" data-act="savemenu">변경 저장</button><button class="btn" data-act="expmenu">JSON 내보내기</button></div>';
}
function vCond(){
  var c=site?site.conditions:{deposit:5000000,labor_deduction:2500000,owner_rate:.7,hq_rate:.3};
  return '<h1>창업조건</h1><p class="sub">홈페이지 계산기와 안내 문구의 기준값</p><div class="card"><dl class="kv"><dt>장비 보증금</dt><dd>'+c.deposit.toLocaleString()+'원 (계약 종료 후 정상 반납 시 반환)</dd><dt>인건비 공제</dt><dd>'+c.labor_deduction.toLocaleString()+'원 (고정 기준)</dd><dt>점주 배분율</dt><dd>'+(c.owner_rate*100)+'%</dd><dt>본사 배분율</dt><dd>'+(c.hq_rate*100)+'% (기계·재료 포함)</dd><dt>기술이전료</dt><dd>대안 검토 중</dd></dl><p class="sub">값 변경은 data/site.json 수정 후 재배포합니다.</p></div>';
}
function vPseo(){
  if(!site)return '<h1>PSEO 페이지</h1><p class="sub">불러오는 중…</p>';
  var st={};try{st=JSON.parse(localStorage.getItem('hoho_pseo')||'{}')}catch(_){}
  var list=site.regions.map(function(r){return {u:'guide/region/'+r.slug+'/',t:r.title,k:r.title}}).concat(site.guides.map(function(g){return {u:'guide/'+g.grp+'/'+g.slug+'/',t:g.title,k:g.kw}}));
  var rows=list.map(function(p){var s=st[p.u]||'발행';return '<tr><td><a href="../'+p.u+'" target="_blank" style="text-decoration:underline">'+esc(p.t)+'</a></td><td>'+esc(p.k)+'</td><td class="hide-m">/'+esc(p.u)+'</td><td><select data-ps="'+esc(p.u)+'" style="padding:8px;border:1px solid var(--line);border-radius:8px">'+['초안','검수중','발행','보류'].map(function(x){return '<option'+(x===s?' selected':'')+'>'+x+'</option>'}).join('')+'</select></td></tr>'}).join('');
  return '<h1>PSEO 페이지</h1><p class="sub">지역·매장 형태별 검색 유입 페이지 '+list.length+'개 · 2차 지역 10개는 데이터 검증 후 추가</p><div class="scroll"><table><tr><th>페이지</th><th>대표 키워드</th><th class="hide-m">URL</th><th>상태</th></tr>'+rows+'</table></div>';
}
function vData(){
  var l=load();
  return '<h1>데이터 관리</h1><p class="sub">이 브라우저에 저장된 접수 '+l.length+'건</p><div class="card"><h3>백업·복원</h3><div class="tools"><button class="btn" data-act="backup">JSON 백업</button><label class="btn">JSON 복원<input type="file" id="restore" accept=".json" hidden></label><button class="btn" data-act="csv">CSV 내려받기</button></div></div><div class="card"><h3>테스트 데이터</h3><div class="tools"><button class="btn hon" data-act="seed">테스트 데이터 24건 넣기</button><button class="btn" data-act="cleartest">테스트 데이터만 삭제</button><button class="btn" data-act="clearall" style="color:var(--bad)">전체 삭제</button></div></div><div class="card"><h3>정식 운영 전환 시</h3><p class="sub" style="margin:0">실제 접수는 서버(DB) 연결 후 받습니다. 개인정보는 GitHub·브라우저 저장소에 저장하지 않습니다.</p></div>';
}

function render(){
  if(sessionStorage.getItem(AUTH)!=='1'){root.innerHTML='<div class="login"><img src="../img/logo-mark.png" alt=""><h1>관리자 로그인</h1><p class="sub">데모 비밀번호: 1234</p><input id="pin" type="password" inputmode="numeric" autocomplete="off"><button class="btn pri" data-act="login" style="width:100%">들어가기</button></div>';var p=document.getElementById('pin');p.focus();p.onkeydown=function(e){if(e.key==='Enter')doLogin()};return}
  var v={dash:vDash,leads:vLeads,sched:vSched,menu:vMenu,cond:vCond,pseo:vPseo,data:vData}[view]();
  root.innerHTML=shell(v);
  var qi=document.getElementById('q');if(qi){qi.oninput=function(){q=qi.value;page=1;var pos=qi.selectionStart;render();var n=document.getElementById('q');n.focus();n.setSelectionRange(pos,pos)}}
  var f1=document.getElementById('fs');if(f1)f1.onchange=function(){fs=f1.value;page=1;render()};
  var f2=document.getElementById('ft');if(f2)f2.onchange=function(){ft=f2.value;page=1;render()};
  var rs=document.getElementById('restore');if(rs)rs.onchange=function(){var fl=rs.files[0];if(!fl)return;var rd=new FileReader();rd.onload=function(){try{var d=JSON.parse(rd.result);if(!Array.isArray(d))throw 0;save(d);toast(d.length+'건 복원');render()}catch(_){toast('올바른 백업 파일이 아닙니다')}};rd.readAsText(fl)};
  [].forEach.call(document.querySelectorAll('[data-ps]'),function(s){s.onchange=function(){var st={};try{st=JSON.parse(localStorage.getItem('hoho_pseo')||'{}')}catch(_){}st[s.dataset.ps]=s.value;localStorage.setItem('hoho_pseo',JSON.stringify(st));toast('상태 저장')}});
}
function doLogin(){var p=document.getElementById('pin');if(p.value===PIN){sessionStorage.setItem(AUTH,'1');render()}else{toast('비밀번호가 다릅니다');p.value=''}}
function dl(name,text,type){var b=new Blob([text],{type:type});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},500)}
function csv(){var l=filtered();var cols=['id','at','name','phone','area','type','space','budget','status','owner','next','msg','src'];var head=['접수번호','접수일','이름','연락처','지역','형태','매장확보','투자규모','상태','담당','다음연락','문의','유입'];var out=[head].concat(l.map(function(x){return cols.map(function(c){return c==='at'?fmt(x.at):(x[c]||'')})})).map(function(r){return r.map(function(v){v=String(v);return /[",\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v}).join(',')}).join('\n');dl('hoho_leads_'+new Date().toISOString().slice(0,10)+'.csv','﻿'+out,'text/csv;charset=utf-8')}

document.addEventListener('click',function(e){
  var t=e.target.closest('[data-v],[data-act],[data-id],[data-pg],[data-sort]');if(!t)return;
  if(t.dataset.v){view=t.dataset.v;cur=null;render();return}
  if(t.dataset.pg){page=+t.dataset.pg;render();return}
  if(t.dataset.sort){if(sortK===t.dataset.sort)sortD=-sortD;else{sortK=t.dataset.sort;sortD=-1}render();return}
  if(t.dataset.id&&!t.dataset.act){cur=t.dataset.id;render();return}
  var a=t.dataset.act,l=load();
  if(a==='login')doLogin();
  else if(a==='logout'){sessionStorage.removeItem(AUTH);render()}
  else if(a==='close'){cur=null;render()}
  else if(a==='savelead'){var x=l.find(function(y){return y.id===cur});x.status=document.getElementById('d-st').value;x.owner=document.getElementById('d-ow').value.trim();x.next=document.getElementById('d-nx').value;x.memos=x.memos||[];x.memos.push({t:'상태 → '+x.status,at:new Date().toISOString(),by:x.owner||'관리자'});save(l);toast('저장했습니다');render()}
  else if(a==='addmemo'){var tx=document.getElementById('d-mm').value.trim();if(!tx){toast('메모를 입력하세요');return}var x2=l.find(function(y){return y.id===cur});x2.memos=x2.memos||[];x2.memos.push({t:tx,at:new Date().toISOString(),by:x2.owner||'관리자'});save(l);toast('메모 등록');render()}
  else if(a==='del'){if(t.dataset.confirm!=='1'){t.dataset.confirm='1';t.textContent='한 번 더 누르면 삭제됩니다';return}save(l.filter(function(y){return y.id!==cur}));cur=null;toast('삭제했습니다');render()}
  else if(a==='csv')csv();
  else if(a==='seed'){save(l.filter(function(x){return!x.test}).concat(sample()));toast('테스트 데이터 24건');render()}
  else if(a==='cleartest'){save(l.filter(function(x){return!x.test}));toast('테스트 데이터 삭제');render()}
  else if(a==='clearall'){if(t.dataset.confirm!=='1'){t.dataset.confirm='1';t.textContent='한 번 더 누르면 전체 삭제';return}save([]);toast('전체 삭제');render()}
  else if(a==='backup')dl('hoho_leads_backup.json',JSON.stringify(l,null,1),'application/json');
  else if(a==='savemenu'||a==='expmenu'){var ov={};[].forEach.call(document.querySelectorAll('[data-mp]'),function(i){var s=i.dataset.mp;ov[s]={price:+i.value,kfv:+document.querySelector('[data-mk="'+s+'"]').value,state:document.querySelector('[data-ms="'+s+'"]').value}});localStorage.setItem('hoho_menu_ov',JSON.stringify(ov));if(a==='expmenu'){var m=site.menu.map(function(x){var o=ov[x.slug]||{};return Object.assign({},x,{price:o.price||x.price,kfv:o.kfv||x.kfv,state:o.state})});dl('menu.json',JSON.stringify(m,null,1),'application/json')}toast(a==='expmenu'?'JSON 내보냄':'저장했습니다')}
});
render();
})();
