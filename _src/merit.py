from html import escape as e
CMP = [
 ('문 열기 전 본사에 내는 돈','가맹비·교육비·장비 구매비. 장비만 수천만원인 경우도 흔합니다.','장비 보증금 500만원뿐. 계약이 끝나 반납하면 돌려받습니다.'),
 ('매달 고정으로 나가는 돈','로열티·광고분담금은 매출과 상관없이 나갑니다.','고정 수수료 없음. 월세·인건비를 뺀 금액의 30%만.'),
 ('재료비','매출의 30% 안팎을 사장님이 따로 결제합니다.','따로 안 냅니다. 본사 30% 안에 들어 있습니다.'),
 ('재료값이 오르면','사장님 마진이 그만큼 줄어듭니다.','사장님 몫 70%는 그대로입니다.'),
 ('장사가 안 된 달','로열티와 재료 대금은 그대로 나갑니다.','월세+인건비를 못 넘기면 본사 몫은 0원입니다.'),
 ('기계가 고장 나면','외부 A/S 기사를 기다립니다.','기계를 만든 본사가 직접 고칩니다.'),
 ('그만둘 때','산 장비는 중고로 헐값에 처분합니다.','장비 반납, 보증금 500만원 반환.'),
]
def sim(s, r=200, l=250):
    base=s-r-l; hq=round(base*.3); own=base-hq
    return base,hq,own
PERSONA = [
 ('외식 경험이 없는 분','반죽은 성형기가 같은 크기로 빚고, 사람은 철판에서 굽기만 합니다. 개점 전 셰프 실습 교육으로 맛을 맞춥니다.','kitchen.jpg'),
 ('이미 가게가 있는 분','카페·분식·편의점·매점 한쪽 3평이면 됩니다. 장비를 사지 않으니 기존 매장에 매출 하나를 더 얹는 셈입니다.','store-a2.jpg'),
 ('좋은 자리를 가진 분','관광지 부스, 상가 1층 공실, 쇼핑몰 자투리 자리. 유리창 앞 쇼키친이 지나가는 사람을 세웁니다.','store-c.jpg'),
]
def merit_section(depth):
    r='../'*depth
    rows=''.join(f'<tr><th>{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td></tr>' for a,b,c in CMP)
    s=2000; base,hq,own=sim(s)
    seg=[('월세',200,'rent'),('인건비 공제',250,'lab'),('본사 30%',hq,'hq'),('사장님 70%',own,'own')]
    bar=''.join(f'<div class="seg {c}" style="flex:{v}"><b>{v:,}만</b><span>{n}</span></div>' for n,v,c in seg)
    mini=''
    for x in (1500,2000,3000,4000):
        b,h,o=sim(x)
        mini+=f'<tr><td class="num">{x:,}만</td><td class="num">{h:,}만 <small>({h/x*100:.0f}%)</small></td><td class="num strong">{o:,}만</td></tr>'
    per=''.join(f'<div class="rv"><div class="ph"><img src="{r}img/{img}" alt="" loading="lazy"></div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t,d,img in PERSONA)
    return f'''<section class="merit" id="merit"><div class="wrap">
<div class="merit-head rv"><h2>장사가 안 되면,<br>본사도 한 푼 못 가져갑니다</h2><p>보통 외식 창업은 문을 열기도 전에 본사에 돈부터 냅니다. 호호호떡은 기계도 재료도 본사가 대고, 사장님이 번 만큼에서만 나눕니다. 본사가 먼저 돈을 버는 구조가 아닙니다.</p></div>
<div class="merit-big rv"><div><b>0<i>원</i></b><span>가맹비 · 교육비 · 로열티</span></div><div><b>0<i>원</i></b><span>자동 성형기 구매비</span></div><div><b>0<i>원</i></b><span>재료비 별도 결제</span></div><div><b>0<i>원</i></b><span>적자 달 본사 몫</span></div></div>
<h3 class="merit-sub rv">일반 외식 프랜차이즈와 무엇이 다른가</h3>
<div class="scroll rv"><table class="cmp"><thead><tr><th></th><th>흔한 외식 프랜차이즈</th><th>호호호떡</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">※ 일반 프랜차이즈 항목은 업계에서 흔한 구조를 예로 든 것이며 브랜드마다 다릅니다.</p>
<div class="merit-sim">
<div class="rv"><h3 class="merit-sub" style="margin-top:0">월 매출 2,000만원, 월세 200만원 매장이라면</h3>
<div class="sbar">{bar}</div><p class="sleg">월세 200만 · 인건비 공제 250만 · 본사 {hq:,}만 · <strong>사장님 {own:,}만</strong></p>
<p class="sim-lead">기계 사용료, 재료, 포장재, 브랜드까지 모두 들어간 본사 몫이 <strong>매출의 {hq/s*100:.0f}%</strong>입니다. 일반 외식업은 재료비만으로 매출의 30% 안팎이 나갑니다.</p></div>
<div class="rv"><table class="tbl mini"><tr><th>월 매출</th><th>본사 몫 (매출 대비)</th><th>사장님 몫</th></tr>{mini}</table>
<a class="btn btn-honey" href="{r}startup/calculator/" style="margin-top:18px">내 자리로 계산해 보기 →</a></div>
</div>
<p class="note">※ 월세 200만원·인건비 공제 250만원을 가정한 배분 계산이며 매출 전망이나 수익 보장이 아닙니다. 전기료·카드수수료·세금은 포함하지 않았습니다.</p>
<h3 class="merit-sub rv">이런 분께 맞습니다</h3>
<div class="persona">{per}</div>
</div></section>'''

MERIT_CSS = '''
.merit{background:#1d130d;color:#f6eedf}
.merit .note{color:rgba(246,238,223,.55)}
.merit{padding-top:110px}
.merit-head{display:grid;grid-template-columns:1.1fr 1fr;gap:48px;align-items:end;margin-bottom:56px}
.merit-head h2{font-size:clamp(34px,5vw,62px);line-height:1.12;letter-spacing:-.045em;font-weight:800;color:#fff}
.merit-head p{font-size:18px;color:rgba(246,238,223,.78);line-height:1.7}
.merit-big{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid rgba(246,238,223,.25);border-bottom:1px solid rgba(246,238,223,.25)}
.merit-big div{padding:30px 20px 28px 0}
.merit-big div+div{padding-left:24px;border-left:1px solid rgba(246,238,223,.15)}
.merit-big b{display:block;font-size:clamp(52px,7vw,92px);line-height:1;font-weight:800;letter-spacing:-.05em;color:#e39b2d}
.merit-big i{font-style:normal;font-size:.36em;margin-left:4px;color:#f6eedf}
.merit-big span{display:block;margin-top:12px;font-size:15px;color:rgba(246,238,223,.8)}
.merit-sub{font-size:clamp(22px,2.6vw,30px);letter-spacing:-.03em;margin:84px 0 22px;color:#fff}
.cmp{width:100%;border-collapse:collapse;min-width:640px;font-size:16px}
.cmp th,.cmp td{text-align:left;padding:18px 16px;border-bottom:1px solid rgba(246,238,223,.14);vertical-align:top;line-height:1.55}
.cmp thead th{font-size:14px;color:rgba(246,238,223,.6);font-weight:600;border-bottom:1px solid rgba(246,238,223,.35)}
.cmp thead th:last-child{color:#e39b2d}
.cmp tbody th{width:20%;font-weight:700;color:#fff;padding-left:0}
.cmp tbody td:nth-child(2){color:rgba(246,238,223,.55);width:38%}
.cmp tbody td:last-child{color:#fff;font-weight:600;background:rgba(227,155,45,.08)}
.merit-sim{margin-top:72px;display:grid;grid-template-columns:1.35fr 1fr;gap:56px;align-items:end}
.sbar{display:flex;height:120px;margin:10px 0 22px;gap:3px}
.seg{display:flex;flex-direction:column;justify-content:flex-end;padding:12px;min-width:0;overflow:hidden}
.seg b{font-size:clamp(16px,1.8vw,22px);font-weight:800;letter-spacing:-.02em;white-space:nowrap}
.seg span{font-size:12.5px;opacity:.85;white-space:nowrap}
.seg.rent{background:#4a3a2e}.seg.lab{background:#5d4a3b}.seg.hq{background:#8a4b1f}.seg.own{background:#e39b2d;color:#2a1a12}
.sleg{display:none;font-size:14px;color:rgba(246,238,223,.75);margin:-10px 0 14px}.sleg strong{color:#e39b2d}
.sim-lead{font-size:17px;color:rgba(246,238,223,.8);line-height:1.7}
.sim-lead strong{color:#e39b2d}
.merit .tbl.mini{width:100%;color:#f6eedf;background:transparent;margin-top:0;font-size:16px}
.merit .tbl.mini td.num{text-align:right}.merit .tbl.mini th:not(:first-child){text-align:right}
.merit .tbl.mini th,.merit .tbl.mini td{border-color:rgba(246,238,223,.14);background:transparent;color:inherit}
.merit .tbl.mini th{color:rgba(246,238,223,.6)}
.merit .tbl.mini small{opacity:.6}
.merit .tbl.mini .strong{color:#e39b2d;font-weight:800}
.persona{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px}
.persona .ph{aspect-ratio:4/3;border-radius:4px;overflow:hidden;margin-bottom:18px}
.persona .ph img{width:100%;height:100%;object-fit:cover}
.persona h3{font-size:21px;color:#fff;margin-bottom:8px;letter-spacing:-.02em}
.persona p{font-size:15.5px;color:rgba(246,238,223,.72);line-height:1.65}
@media (max-width:860px){.merit-head,.merit-sim{grid-template-columns:1fr;gap:24px}.merit-big{grid-template-columns:1fr 1fr}.merit-big div:nth-child(3){padding-left:0;border-left:0}.merit-big div:nth-child(n+3){border-top:1px solid rgba(246,238,223,.15)}.persona{grid-template-columns:1fr}.sbar{height:96px}.seg span,.seg b{display:none}.sleg{display:block}.sbar{height:56px}.merit-sub{margin-top:60px}}
'''
