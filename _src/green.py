GREEN_CSS = '''
:root{--honey:#185B46;--honey-2:#2A7A5F;--honey-d:#185B46;--cream:#FCFBF8;--cream-2:#F4F3EF;--brown:#20231F;--brown-d:#143A2E;--ink:#20231F;--mute:#62665F;--line:#DEDFD9}
body{background:#FCFBF8}
h2.title{font-weight:750;letter-spacing:-.04em}
h2.title em,.dark h2.title em,.summer h2.title em{color:inherit}
.btn-honey{background:#185B46!important;color:#fff!important;border-color:#185B46!important}
.btn-honey:hover{background:#104332!important}
.btn-line{border-color:currentColor}
.dark{background:#143A2E}
.summer{background:#F4F3EF!important;color:#20231F!important}
.summer .lead,.summer .note{color:#62665F!important}
.why{background:#F4F3EF}
.why-list i{color:#185B46}
.why-list p{color:#62665F}
.calc-card .row.big{background:#185B46!important;color:#fff!important}
.calc-card .row.big .pct{color:#fff!important;opacity:.8}
.calc-card .fixed{background:#F4F3EF!important}
.calc-card .pct{color:#185B46}
input[type=range]{accent-color:#185B46}
header.solid,header.scrolled{background:rgba(252,251,248,.96)!important}
.hero::after,.hero-bg::after{background:linear-gradient(90deg,rgba(15,20,17,.78) 0%,rgba(15,20,17,.45) 48%,rgba(15,20,17,.1) 100%)!important}
.tag,.soon{background:#F4F3EF!important;color:#185B46!important}
.hero .tag{background:rgba(255,255,255,.14)!important;color:#fff!important}
.hero h1 em{color:#fff!important}
.hero-chips i{color:#9FD3BF!important;font-style:normal}
.cta-band{background:#185B46!important}
footer{background:#20231F!important}
.m3{background:#FCFBF8;border-top:1px solid #DEDFD9}
.m3-in{display:grid;grid-template-columns:1fr 1px 1.1fr;gap:56px;align-items:center}
.m3-in .rule{align-self:stretch;background:#DEDFD9}
.m3 h2{font-size:clamp(34px,4.6vw,60px);line-height:1.15;letter-spacing:-.045em;font-weight:750}
.m3 h2+p{margin-top:22px;font-size:17px;color:#62665F;max-width:430px;line-height:1.75}
.m3 .k{display:grid;grid-template-columns:auto 1fr;gap:6px 28px;align-items:center;padding:26px 0;border-bottom:1px solid #DEDFD9}
.m3 .k:first-child{padding-top:0}.m3 .k:last-child{border-bottom:0}
.m3 .k b{font-size:clamp(64px,8vw,120px);line-height:.95;font-weight:650;letter-spacing:-.05em;color:#185B46;white-space:nowrap}
.m3 .k b small{font-size:.32em;font-weight:700;margin-left:2px}
.m3 .k b .pre{font-size:.32em;font-weight:700;margin-right:4px}
.m3 .k strong{display:block;font-size:18px;margin-bottom:4px}
.m3 .k span{font-size:15px;color:#62665F;line-height:1.6}
.m3 .note{margin-top:30px}
.m3 .go{margin-top:28px;display:flex;gap:10px;flex-wrap:wrap}
@media(max-width:860px){.m3-in{grid-template-columns:1fr;gap:34px}.m3-in .rule{display:none}.m3 .k{grid-template-columns:1fr}}
'''
def merit3(depth):
    r='../'*depth
    return f'''<section class="m3" id="merit"><div class="wrap m3-in">
<div class="rv"><h2>사장님이 벌어야,<br>본사도 법니다.</h2><p>기계와 재료는 본사가 대고, 월세와 인건비를 먼저 뺀 뒤 남은 금액에서만 나눕니다. 처음부터 큰돈을 쓰지 않아도 됩니다.</p>
<div class="go"><a class="btn btn-honey" href="{r}startup/calculator/">내 자리로 계산해 보기</a><a class="btn btn-line" href="{r}startup/">창업 조건 자세히</a></div></div>
<div class="rule"></div>
<div class="rv">
<div class="k"><b>0<small>원</small></b><div><strong>가맹비 · 기계 구매비 · 고정 로열티</strong><span>성형기는 본사 소유로 설치합니다. 장비 보증금 500만원은 반납 시 돌려받습니다.</span></div></div>
<div class="k"><b><span class="pre">약</span>23<small>%</small></b><div><strong>매출 대비 본사 몫</strong><span>월 매출 2,000만원·월세 200만원일 때 465만원. 기계 사용료와 재료가 모두 들어간 금액입니다.</span></div></div>
<div class="k"><b>0<small>원</small></b><div><strong>못 번 달의 본사 몫</strong><span>월세와 인건비 공제액을 넘기지 못한 달은 본사도 가져가지 않습니다.</span></div></div>
<p class="note">※ 계산 예시이며 고정 수수료율이나 수익 보장이 아닙니다. 점포·인테리어 비용은 별도입니다.</p>
</div></div></section>'''
