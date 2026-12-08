(function(){
  var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
  var hd=$('#hd');
  function onS(){if(hd)hd.classList.toggle('solid',window.scrollY>40||document.body.classList.contains('sub'))}
  window.addEventListener('scroll',onS,{passive:true});onS();
  var b=$('#burger'),mn=$('#menu');
  if(b&&mn){b.addEventListener('click',function(){var o=mn.classList.toggle('open');b.setAttribute('aria-expanded',o)});
    $$('a',mn).forEach(function(a){a.addEventListener('click',function(){mn.classList.remove('open');b.setAttribute('aria-expanded',false)})});}
  $$('.ph img').forEach(function(im){function bad(){im.style.display='none'}if(im.complete&&im.naturalWidth===0)bad();else im.addEventListener('error',bad)});
  $$('video[data-src]').forEach(function(v){v.addEventListener('loadeddata',function(){v.classList.add('on');v.play().catch(function(){})});v.addEventListener('error',function(){v.remove()});v.src=v.dataset.src;v.load()});
  var tb=$$('.bi-tabs button'),it=$$('.bi-item');
  tb.forEach(function(x){x.addEventListener('click',function(){tb.forEach(function(y){y.classList.toggle('on',y===x)});it.forEach(function(z,i){z.classList.toggle('on',i==x.dataset.i)})})});
  var els=$$('.rv');
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.08,rootMargin:'0px 0px -40px 0px'});els.forEach(function(e){io.observe(e)})}else els.forEach(function(e){e.classList.add('in')});
  // 배분 계산기
  function man(v){return Math.round(v).toLocaleString('ko-KR')+'만원'}
  $$('.calc-card').forEach(function(card){
    var s=$('[data-k=s]',card),r=$('[data-k=r]',card),d=$('[data-k=d]',card),p=$('[data-k=p]',card);
    function calc(){
      var S=+s.value,R=+r.value,base=S-R-250;
      $('[data-o=s]',card).textContent=man(S);$('[data-o=r]',card).textContent=man(R);
      var neg=base<0;$('[data-o=base]',card).textContent=neg?'적자 구간':man(base);
      $('[data-o=hq]',card).textContent=neg?'-':man(base*0.3);$('[data-o=own]',card).textContent=neg?'-':man(base*0.7);
      var hp=$('[data-o=hqp]',card),op=$('[data-o=ownp]',card),mg=$('[data-o=msg]',card);
      if(hp){var pq=neg||!S?0:Math.round(base*0.3/S*100),po=neg||!S?0:Math.round(base*0.7/S*100);hp.textContent='매출의 '+pq+'%';op.textContent='매출의 '+po+'%';
        mg.innerHTML=neg?'월세와 인건비를 못 넘긴 달은 <b>본사 몫이 0원</b>입니다.':'기계 사용료·재료·포장재까지 다 합쳐도 본사 몫은 <b>매출의 '+pq+'%</b>. 일반 외식업은 재료비만 매출의 30% 안팎이 나갑니다.'}
      var ex=$('[data-o=extra]',card);
      if(ex){var D=d&&+d.value,P=p&&+p.value;if(D>0){var day=S*10000/D;var t='일평균 매출 '+Math.round(day).toLocaleString('ko-KR')+'원';if(P>0)t+=' · 하루 약 '+Math.round(day/P).toLocaleString('ko-KR')+'건';ex.textContent=t}else ex.textContent='영업일·객단가를 넣으면 일평균 매출이 계산됩니다'}
      try{sessionStorage.setItem('hoho_calc',JSON.stringify({sales:S,rent:R}))}catch(_){}
    }
    [s,r,d,p].forEach(function(x){if(x)x.addEventListener('input',calc)});calc();
  });
  // 상담 신청
  var f=$('#f');
  if(f){
    try{var c=JSON.parse(sessionStorage.getItem('hoho_calc')||'null');if(c&&$('#m')&&!$('#m').value)$('#cal-note').textContent='배분 계산기 입력값(매출 '+c.sales+'만원 · 월세 '+c.rent+'만원)을 함께 보낼 수 있습니다.'}catch(_){}
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var n=$('#n'),ph=$('#p'),ag=$('#ag'),ok=true;
      var nb=!n.value.trim();$('#fi-n').classList.toggle('bad',nb);if(nb)ok=false;
      var pv=ph.value.replace(/[^0-9]/g,''),pb=!(pv.length>=9&&pv.length<=11);$('#fi-p').classList.toggle('bad',pb);if(pb)ok=false;
      $('#ag-l').classList.toggle('bad',!ag.checked);if(!ag.checked)ok=false;
      if(!ok)return;
      var d={id:'L'+Date.now().toString(36).toUpperCase(),name:n.value.trim(),phone:ph.value.trim(),area:($('#a')||{}).value||'',type:($('#t')||{}).value||'',budget:($('#bg')||{}).value||'',space:($('#sp')||{}).value||'',msg:($('#m')||{}).value||'',src:location.pathname,status:'신규',memo:'',at:new Date().toISOString()};
      try{var c=JSON.parse(sessionStorage.getItem('hoho_calc')||'null');if(c&&$('#withcalc')&&$('#withcalc').checked)d.calc=c}catch(_){}
      try{var list=JSON.parse(localStorage.getItem('hoho_leads')||'[]');list.push(d);localStorage.setItem('hoho_leads',JSON.stringify(list))}catch(_){}
      $('#fbody').style.display='none';$('#ok').style.display='block';
    });
  }
})();
// 히어로 슬라이드: 영상은 끝까지 재생, 사진은 5초
(function(){
  var hs=document.getElementById('hs');if(!hs)return;
  var sl=[].slice.call(hs.querySelectorAll('.sl')),dots=document.getElementById('hd2'),i=0,tm;
  var ok=sl.map(function(){return true});
  sl.forEach(function(s,k){var v=s.querySelector('video');if(v){v.src=v.dataset.hs;v.addEventListener('error',function(){ok[k]=false;if(k===i)next()});v.addEventListener('ended',function(){if(k===i)next()})}
    var b=document.createElement('button');b.setAttribute('aria-label',(k+1)+'번째 장면');b.onclick=function(){go(k)};dots.appendChild(b)});
  var bs=[].slice.call(dots.children);
  function go(k){clearTimeout(tm);sl[i].classList.remove('on');var pv=sl[i].querySelector('video');if(pv)pv.pause();i=k;sl[i].classList.add('on');bs.forEach(function(b,j){b.classList.toggle('on',j===i)});
    var v=sl[i].querySelector('video');if(v){v.currentTime=0;var p=v.play();if(p&&p.catch)p.catch(function(){tm=setTimeout(next,5000)});tm=setTimeout(next,12000)}else tm=setTimeout(next,5000)}
  function next(){var k=i;do{k=(k+1)%sl.length}while(!ok[k]&&k!==i);go(k)}
  if(matchMedia('(prefers-reduced-motion: reduce)').matches){bs[0].classList.add('on');return}
  go(0);
})();
