# -*- coding: utf-8 -*-
import os, re, json, shutil, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from green import GREEN_CSS, merit3
GREEN = os.environ.get('GREEN')=='1'
from merit import merit_section as _ms, MERIT_CSS
V2 = os.environ.get('V2')=='1'
def merit_section(d): return _ms(d) if V2 else ''
from content import MENU, CATS, REGIONS, GUIDES, FAQ, ADVANTAGES, STRENGTHS

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/hohohotteok'
BASE_URL = 'https://hohofood.kr'
e = html.escape

def won(n): return f'{n:,}원'

BASE_CSS = open(os.path.join(SRC, 'base.css'), encoding='utf-8').read()
EXTRA_CSS = r'''
body.sub{padding-top:78px}
.page-hero{position:relative;padding:clamp(56px,8vw,110px) 0 clamp(40px,6vw,80px);background:var(--brown-d);color:#fff;overflow:hidden}
.page-hero .bg{position:absolute;inset:0}
.page-hero .bg img{width:100%;height:100%;object-fit:cover;opacity:.45}
.page-hero .bg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(25,14,7,.95),rgba(25,14,7,.55) 60%,rgba(25,14,7,.25))}
.page-hero .wrap{position:relative}
.crumb{font-size:13px;color:rgba(255,255,255,.65);margin-bottom:18px;display:flex;gap:8px;flex-wrap:wrap}
.crumb a:hover{color:var(--honey)}
.page-hero h1{font-size:clamp(34px,5.4vw,64px);line-height:1.1;letter-spacing:-.04em;font-weight:900;max-width:820px}
.page-hero h1 em{font-style:normal;color:var(--honey)}
.page-hero p{margin-top:16px;font-size:clamp(16px,1.7vw,20px);color:rgba(255,255,255,.82);max-width:640px}
.subnav{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:78px;z-index:40}
.subnav .wrap{display:flex;gap:6px;overflow-x:auto;padding:10px 0;scrollbar-width:none}
.subnav a{flex:none;font-size:14.5px;font-weight:700;padding:9px 16px;border-radius:999px;color:var(--mute)}
.subnav a.on,.subnav a:hover{background:var(--cream);color:var(--brown)}
.prose{max-width:760px}
.prose h2{font-size:clamp(24px,3vw,34px);letter-spacing:-.03em;margin:46px 0 12px;line-height:1.25}
.prose h2:first-child{margin-top:0}
.prose p{color:#4a3d34;font-size:17px;margin:10px 0}
.prose ul{margin:12px 0 0 20px;color:#4a3d34}
.prose li{margin:6px 0}
.two{display:grid;grid-template-columns:1.2fr 1fr;gap:clamp(30px,5vw,70px);align-items:start}
.side-card{position:sticky;top:150px;background:#fff;border:1px solid var(--line);border-radius:24px;padding:28px}
.side-card h3{font-size:19px;margin-bottom:10px}
.side-card p{color:var(--mute);font-size:15px;margin-bottom:18px}
.cards3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:30px}
.lcard{display:block;border-radius:22px;overflow:hidden;background:#fff;border:1px solid var(--line);transition:transform .25s}
.lcard:hover{transform:translateY(-4px)}
.lcard .ph{aspect-ratio:4/3}
.lcard .tx{padding:18px 20px 22px}
.lcard h3{font-size:18px;letter-spacing:-.02em}
.lcard p{font-size:14px;color:var(--mute);margin-top:4px}
.lcard .tag{display:inline-block;font-size:12px;font-weight:800;color:var(--brown);background:var(--cream);padding:4px 10px;border-radius:999px;margin-bottom:8px}
.tbl{width:100%;border-collapse:collapse;margin-top:20px;font-size:15.5px;background:#fff;border-radius:18px;overflow:hidden}
.tbl th,.tbl td{padding:14px 16px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.tbl th{background:var(--cream);font-weight:800;color:var(--brown);white-space:nowrap}
.tbl td.num{text-align:right;white-space:nowrap;font-weight:700}
.scroll{overflow-x:auto}
.cta-band{background:var(--honey);color:var(--brown-d);padding:clamp(44px,6vw,70px) 0}
.cta-band .wrap{display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}
.cta-band h2{font-size:clamp(24px,3.2vw,38px);letter-spacing:-.03em;line-height:1.2}
.cta-band p{color:var(--brown);margin-top:6px}
.cta-band .btn{background:var(--brown-d);color:#fff}
.pd{display:grid;grid-template-columns:1fr 1fr;gap:clamp(30px,5vw,70px);align-items:center}
.pd .ph{border-radius:28px;aspect-ratio:1/1}
.pd .price-box{display:flex;gap:12px;margin:22px 0;flex-wrap:wrap}
.pd .price-box div{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 18px}
.pd .price-box b{display:block;font-size:24px;color:var(--brown)}
.pd .price-box span{font-size:13px;color:var(--mute)}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.chips span{font-size:13px;font-weight:700;padding:6px 12px;border-radius:999px;background:var(--cream);color:var(--brown)}
.adv{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:34px}
.adv div{background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px}
.adv b{display:block;font-size:16.5px;margin-bottom:4px}
.adv span{font-size:14px;color:var(--mute)}
.timeline{display:grid;gap:0;margin-top:30px;border-left:3px solid var(--honey);padding-left:26px}
.timeline div{position:relative;padding:0 0 28px}
.timeline div::before{content:"";position:absolute;left:-35px;top:4px;width:15px;height:15px;border-radius:50%;background:var(--brown);border:3px solid var(--cream)}
.timeline b{font-size:18px}
.timeline p{color:var(--mute);font-size:15px;margin-top:2px}
.demo-note{background:#fff3d6;border:1px solid #f1d38b;color:#7a5200;border-radius:14px;padding:12px 16px;font-size:14px;margin-bottom:18px}
.video-hero{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity 1s}
.video-hero.on{opacity:1}
.auto-main video.on{display:block}
.reg-list{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}
.reg-list a{padding:10px 16px;border-radius:999px;background:#fff;border:1px solid var(--line);font-weight:700;font-size:14.5px}
.reg-list a:hover{background:var(--honey);border-color:var(--honey)}


.why{background:var(--cream-2)}
.calc-card .pct{display:block;font-style:normal;font-size:13px;font-weight:700;color:var(--honey-d);margin-top:3px}
.calc-card .row.big .pct{color:#2a1a12;opacity:.75}
.calc-card .pct-note{margin-top:14px;font-size:15px;line-height:1.6;color:var(--ink);font-weight:600}.calc-card .pct-note b{color:var(--honey-d)}
.why-head{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:end;margin-bottom:40px}
.why-head p{color:var(--mute);font-size:17px}
.why-list{display:grid;grid-template-columns:1fr 1fr;column-gap:64px;border-top:2px solid var(--ink)}
.why-list div{display:grid;grid-template-columns:44px 1fr;gap:6px 14px;padding:26px 0;border-bottom:1px solid var(--line)}
.why-list i{font-style:normal;font-weight:800;font-size:15px;color:var(--honey-d);padding-top:4px}
.why-list b{font-size:clamp(19px,2vw,23px);letter-spacing:-.025em;line-height:1.3}
.why-list p{grid-column:2;color:#5a4a3f;font-size:15.5px}
.why-proof{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:46px;border-top:1px solid var(--line)}
.why-proof div{padding:22px 18px 0 0}
.why-proof b{display:block;font-size:clamp(26px,3vw,36px);font-weight:800;letter-spacing:-.03em}
.why-proof span{font-size:14px;color:var(--mute)}
@media (max-width:860px){.why-head,.why-list{grid-template-columns:1fr}.why-proof{grid-template-columns:1fr 1fr}}

/* ===== de-AI: editorial tone ===== */
:root{--r:6px}
.eyebrow{display:none!important}
h2.title em,.hero h1 em,.page-hero h1 em,.dark h2.title em,.summer h2.title em{color:inherit!important}
h2.title{font-weight:800;letter-spacing:-.03em}
.marquee{display:none}
.btn{border-radius:4px;font-weight:700;box-shadow:none!important}
.btn-honey{box-shadow:none}
.mf,.mc,.ice,.type,.lcard,.bigset,.store,.calc-card,.side-card,.flow,.set,.sm-card,form,.bi-img,.show-img,.auto-main,.auto-drop,.brand-img,.jumak-img,.sup-img,.sup-img2,.c-photo,.ph,.pd .ph,.tbl,.formula,.show-list div,.sup-list div,.fixed,.row.big,.adv div,.cta-band .btn{border-radius:4px!important}
.sticker{display:none}
.tag,.soon,.best,.store .t,.sig,.chips span,.price-key span,.type .sz,.lcard .tag,.store .spec span,.who h3 i,.badge-live,.bi-tabs button{border-radius:2px!important}
.sig{color:var(--mute);letter-spacing:.06em}
/* 창업조건: 박스 대신 표처럼 */
.terms{gap:0!important;border-top:2px solid rgba(255,255,255,.85);border-bottom:1px solid rgba(255,255,255,.25)}
.term{background:none!important;border:0!important;border-right:1px solid rgba(255,255,255,.18)!important;border-radius:0!important;padding:26px 22px 24px!important}
.term:last-child{border-right:0!important}
.term.hl{background:none!important;color:#fff!important}
.term.hl b{color:var(--honey)}
.term small{color:rgba(255,255,255,.55)!important;font-weight:600;letter-spacing:0}
.term.hl small,.term.hl span{color:rgba(255,255,255,.68)!important}
.who{gap:48px!important;margin-top:40px!important}
.who>div{background:none!important;border:0!important;border-top:1px solid rgba(255,255,255,.3)!important;border-radius:0!important;padding:22px 0 0!important}
.who h3 i{display:none}
.who li{padding-left:0!important;border-bottom:1px solid rgba(255,255,255,.1);padding:10px 0!important}
.who li::before{display:none}
/* 자동화 흐름: 카드 대신 2단 표 */
.flow{background:none!important;border:0!important;border-top:2px solid currentColor!important;border-radius:0!important;padding:22px 0 0!important}
.flow.machine{color:#fff!important}
.flow.machine li::before,.flow li::before{background:none!important;color:var(--honey)!important;width:auto;height:auto;font-size:15px}
.flow h3{letter-spacing:0;opacity:1;color:var(--honey)}
/* 쇼키친/지원 리스트 */
.show-list div,.sup-list div{background:none!important;border:0!important;border-bottom:1px solid var(--line)!important;padding:14px 0!important}
.show-list b{background:none!important;color:var(--brown)!important;width:auto;height:auto}
.values div{grid-template-columns:90px 1fr}
.adv{gap:0!important;border-top:2px solid var(--ink)}
.adv div{background:none!important;border:0!important;border-bottom:1px solid var(--line)!important;padding:18px 18px 18px 0!important}
.steps .step{border-top-width:2px}
.mc,.mf,.lcard,.type{background:none!important;border:0!important}
.mc .tx,.mf .tx,.lcard .tx,.type .tx{padding-left:0!important;padding-right:0!important}
.cta-band{background:var(--brown-d);color:#fff}
.cta-band p{color:rgba(255,255,255,.7)}
.cta-band .btn{background:var(--honey);color:var(--brown-d)}
.page-hero h1{font-weight:800}
/* 히어로 슬라이드 */
.hero-bg .sl{position:absolute;inset:0;opacity:0;transition:opacity 1.4s ease}
.hero-bg .sl.on{opacity:1}
.hero-bg .sl img,.hero-bg .sl video{width:100%;height:100%;object-fit:cover;object-position:65% center}
.hero-bg .sl.on img{animation:kb 9s ease-out both}
.hero-dots{position:absolute;right:max(20px,4vw);bottom:clamp(56px,7vw,96px);z-index:3;display:flex;gap:8px}
.hero-dots button{width:28px;height:3px;border:0;background:rgba(255,255,255,.35);cursor:pointer;padding:0}
.hero-dots button.on{background:var(--honey)}
@media (max-width:560px){.terms{grid-template-columns:1fr 1fr!important}.term{border-bottom:1px solid rgba(255,255,255,.18)!important}.who{gap:24px!important}.hero-dots{bottom:20px}}

@media (max-width:860px){.two,.pd{grid-template-columns:1fr}.side-card{position:static}.cards3{grid-template-columns:1fr 1fr}.adv{grid-template-columns:1fr 1fr}}
@media (max-width:560px){.cards3,.adv{grid-template-columns:1fr}.tbl{font-size:14px}.tbl th,.tbl td{padding:11px 10px}}
'''

NAV = [('브랜드','brand/'),('메뉴','menu/'),('자동화 시스템','automation/'),('매장','stores/'),('창업안내','startup/'),('창업가이드','guide/')]

def rel(depth): return '../' * depth

def head(title, desc, path, depth, noindex=False, extra=''):
    canon = BASE_URL + '/' + path
    r = rel(depth)
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{BASE_URL}/img/hero.jpg"><meta property="og:url" content="{canon}">
{'<meta name="robots" content="noindex,nofollow">' if noindex else ''}
<link rel="icon" href="{r}img/logo-mark.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="{r}assets/site.css">
{extra}
</head>'''

def header(depth, active=''):
    r = rel(depth)
    items = ''.join(f'<li><a href="{r}{u}"{" class=on" if active==u else ""}>{n}</a></li>' for n,u in NAV)
    return f'''<header id="hd">
  <div class="wrap nav">
    <a href="{r}" class="brand" aria-label="호호호떡 홈"><span class="mk"><img src="{r}img/logo-mark.png" alt=""></span><span>호호호떡<small>HOHO HOTTEOK</small></span></a>
    <ul id="menu">{items}</ul>
    <a href="{r}contact/" class="btn btn-honey">창업 상담</a>
    <button class="burger" id="burger" aria-label="메뉴 열기" aria-expanded="false"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 7h18M3 12h18M3 17h18"/></svg></button>
  </div>
</header>'''

def footer(depth):
    r = rel(depth)
    regs = ' · '.join(f'<a href="{r}guide/region/{x["slug"]}/">{x["name"]}</a>' for x in REGIONS)
    return f'''<footer>
  <div class="wrap">
    <div class="f-row">
      <div class="brand"><span class="mk"><img src="{r}img/logo-mark.png" alt=""></span><span>호호호떡<small>HOHO HOTTEOK</small></span></div>
      <div style="display:flex;gap:18px;flex-wrap:wrap"><a href="{r}startup/">창업안내</a><a href="{r}startup/faq/">FAQ</a><a href="{r}contact/">창업 상담</a><a href="{r}privacy/">개인정보처리방침</a><a href="{r}partner/">파트너 제안서</a></div>
    </div>
    <p style="margin-top:22px;font-size:13px;line-height:1.8">지역별 창업 가이드: {regs}<br>운영 주식회사 고래등 · 부산광역시 · 호호호떡은 허그호떡을 운영하는 같은 회사의 별도 브랜드입니다.<br>© 2026 HOHO HOTTEOK</p>
  </div>
</footer>
<a href="{r}contact/" class="btn btn-honey float-cta">창업 문의</a>
<script src="{r}assets/main.js"></script>'''

def cta(depth, t='호호호떡의 다음 매장을 함께 만들어 주세요', s='어떤 매장 형태가 맞는지 몰라도 괜찮습니다. 이름과 연락처만 남겨 주세요.'):
    return f'<section class="cta-band"><div class="wrap"><div><h2>{t}</h2><p>{s}</p></div><a href="{rel(depth)}contact/" class="btn">창업 상담 신청 →</a></div></section>'

def page_hero(depth, crumbs, title, lead, img):
    r = rel(depth)
    cr = '<a href="'+r+'">홈</a>' + ''.join(f' <span>›</span> <a href="{r}{u}">{n}</a>' if u else f' <span>›</span> <span>{n}</span>' for n,u in crumbs)
    return f'<section class="page-hero"><div class="bg"><img src="{r}img/{img}" alt=""></div><div class="wrap"><div class="crumb">{cr}</div><h1>{title}</h1><p>{lead}</p></div></section>'

def subnav(depth, items, cur):
    r = rel(depth)
    return '<nav class="subnav"><div class="wrap">' + ''.join(f'<a href="{r}{u}"{" class=on" if u==cur else ""}>{n}</a>' for n,u in items) + '</div></nav>'

def jsonld(obj): return '<script type="application/ld+json">'+json.dumps(obj, ensure_ascii=False)+'</script>'

def crumb_ld(items):
    return jsonld({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE_URL+'/'+u} for i,(n,u) in enumerate(items)]})


def why_section(depth, head=True):
    items=''.join(f'<div class="rv"><i>{i+1:02d}</i><b>{e(a)}</b><p>{e(b)}</p></div>' for i,(a,b) in enumerate(STRENGTHS))
    return f'''<section class="why" id="why"><div class="wrap"><div class="why-head rv"><h2 class="title">호호호떡으로 창업해야 하는<br>열 가지 이유</h2><p>호떡 기계를 만드는 회사가, 기계와 재료를 대고 매출이 날 때만 나눕니다. 사장님이 짊어질 위험을 본사가 먼저 나눠 지는 구조입니다.</p></div><div class="why-list">{items}</div>
<div class="why-proof rv"><div><b>0원</b><span>가맹비 · 교육비 · 로열티</span></div><div><b>0원</b><span>성형기 · 그리들 구매비</span></div><div><b>3~5평</b><span>전면 3m면 시작</span></div><div><b>7 : 3</b><span>월세·인건비 뺀 뒤 배분</span></div></div>
<p class="note">매출과 이익은 자리와 운영에 따라 다르며, 본사는 특정 매출이나 수익을 약속하지 않습니다. 장비 보증금 500만원은 별도(반납 시 반환)입니다.</p></div></section>'''

PAGES = []
def write(path, title, desc, body, depth, active='', noindex=False, extra='', home=False):
    full = os.path.join(OUT, path, 'index.html') if path else os.path.join(OUT, 'index.html')
    os.makedirs(os.path.dirname(full), exist_ok=True)
    cls = '' if home else ' class="sub"'
    doc = head(title, desc, path, depth, noindex, extra) + f'\n<body{cls}>\n' + header(depth, active) + '\n' + body + '\n' + footer(depth) + '\n</body>\n</html>\n'
    open(full, 'w', encoding='utf-8').write(doc)
    if not noindex: PAGES.append(path)

def menu_card(m, depth):
    r = rel(depth)
    soon = '<span class="soon">2차 출시</span>' if m['launch']=='2차' else ''
    return f'<a class="lcard rv" href="{r}menu/{m["slug"]}/"><div class="ph">{soon}<img src="{r}img/{m["img"]}" alt="{e(m["name"])}" loading="lazy"></div><div class="tx"><span class="tag">{won(m["price"])} · 민속촌 {won(m["kfv"])}</span><h3>{e(m["name"])}</h3><p>{e(m["desc"])}</p></div></a>'

def faq_html(items):
    return ''.join(f'<details{" open" if i==0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i,(q,a) in enumerate(items))

def faq_ld(items):
    return jsonld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]})

def calc_card(full=False):
    extra = '''<div class="f2" style="margin-top:6px"><div class="fi"><label for="cd">월 영업일 (선택)</label><input id="cd" data-k="d" type="number" min="0" max="31" placeholder="예) 26"></div><div class="fi"><label for="cp">평균 객단가 (선택, 원)</label><input id="cp" data-k="p" type="number" min="0" step="100" placeholder="예) 6000"></div></div><p class="note" data-o="extra"></p>''' if full else ''
    return f'''<div class="calc-card rv">
      <div class="field"><label for="cs">월 매출 <output data-o="s"></output></label><input type="range" id="cs" data-k="s" min="500" max="6000" step="50" value="2000"></div>
      <div class="field"><label for="cr">월세 <output data-o="r"></output></label><input type="range" id="cr" data-k="r" min="0" max="800" step="10" value="200"></div>
      <div class="fixed"><span>인건비 공제 (고정 기준)</span><b>250만원</b></div>
      {extra}
      <div class="result">
        <div class="row"><span>배분 기준액</span><b data-o="base">-</b></div>
        <div class="row hq"><span>본사 배분 30% (기계·재료 포함)<em class="pct" data-o="hqp"></em></span><b data-o="hq">-</b></div>
        <div class="row big"><span>사장님 배분 70%<em class="pct" data-o="ownp"></em></span><b data-o="own">-</b></div>
        <p class="pct-note" data-o="msg"></p>
      </div>
    </div>'''

def build():
    if os.path.exists(os.path.join(OUT,'assets')): shutil.rmtree(os.path.join(OUT,'assets'))
    for d in ['brand','menu','automation','stores','startup','guide','contact','admin','privacy']:
        p=os.path.join(OUT,d)
        if os.path.exists(p): shutil.rmtree(p)
    os.makedirs(os.path.join(OUT,'assets'), exist_ok=True)
    open(os.path.join(OUT,'assets','site.css'),'w',encoding='utf-8').write(BASE_CSS+EXTRA_CSS+MERIT_CSS+(GREEN_CSS if GREEN else ''))
    shutil.copy(os.path.join(SRC,'main.js'), os.path.join(OUT,'assets','main.js'))
    shutil.copy(os.path.join(SRC,'admin.js'), os.path.join(OUT,'assets','admin.js'))
    os.makedirs(os.path.join(OUT,'data'), exist_ok=True)
    json.dump(dict(menu=MENU,regions=[{k:v for k,v in r.items() if k in('slug','name','title','theme')} for r in REGIONS],guides=[{k:v for k,v in g.items() if k in('slug','grp','title','kw')} for g in GUIDES],conditions=dict(deposit=5000000,labor_deduction=2500000,owner_rate=0.7,hq_rate=0.3)),open(os.path.join(OUT,'data','site.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)

    # ---------- HOME ----------
    hb = open(os.path.join(SRC,'home_body.html'),encoding='utf-8').read()
    hb = re.sub(r'<header id="hd">.*?</header>', '', hb, flags=re.S)
    hb = re.sub(r'<footer>.*?</footer>', '', hb, flags=re.S)
    hb = re.sub(r'<a href="#contact" class="btn btn-honey float-cta">.*?</a>', '', hb, flags=re.S)
    slides=[('v','video/hero.mp4','img/hero.jpg'),('i','img/kitchen.jpg',''),('v','video/customers.mp4','img/brand.jpg'),('i','img/store-c.jpg',''),('v','video/machine.mp4','img/machine-conveyor.jpg'),('i','img/m-ice-vanilla.jpg',''),('i','img/store-a.jpg','')]
    sl=''.join((f'<div class="sl{" on" if i==0 else ""}"><video {"autoplay " if i==0 else ""}muted playsinline preload="{"auto" if i==0 else "none"}" poster="{p}" data-hs="{u}"></video></div>' if t=='v' else f'<div class="sl"><img src="{u}" alt="" loading="lazy"></div>') for i,(t,u,p) in enumerate(slides))
    hb = hb.replace('<div class="hero-bg"><img src="img/hero.jpg" alt="철판 위에서 노릇하게 구워지는 호떡"></div>','<div class="hero-bg" id="hs">'+sl+'</div><div class="hero-dots" id="hd2"></div>')
    hb = hb.replace('<video id="mv" muted loop playsinline preload="none" poster="img/machine.jpg"></video>','<video muted loop playsinline preload="none" poster="img/machine.jpg" data-src="video/machine.mp4" style="display:none"></video>')
    hb = hb.replace('href="#cost" class="btn btn-honey">창업 안내 →','href="startup/" class="btn btn-honey">창업 안내 →')
    hb = hb.replace('href="#auto" class="btn btn-line">','href="automation/" class="btn btn-line">')
    # 홈 계산기 id → data 속성
    hb = hb.replace('<input type="range" id="s" min="500" max="6000" step="50" value="2000">','<input type="range" id="s" data-k="s" min="500" max="6000" step="50" value="2000">')
    hb = hb.replace('<input type="range" id="r" min="0" max="800" step="10" value="150">','<input type="range" id="r" data-k="r" min="0" max="800" step="10" value="200">')
    for a,b in [('id="o-s"','data-o="s"'),('id="o-r"','data-o="r"'),('id="base"','data-o="base"'),('id="hq"','data-o="hq"'),('id="own"','data-o="own"')]: hb=hb.replace(a,b)
    hb = hb.replace('<button class="btn btn-honey" type="submit">창업 상담 신청하기</button>','<button class="btn btn-honey" type="submit">창업 상담 신청하기</button><p class="note" id="cal-note"></p>')
    # 홈 하단 지역 링크
    regs = ''.join(f'<a href="guide/region/{x["slug"]}/">{x["name"]} 호떡 창업</a>' for x in REGIONS)
    guides = ''.join(f'<a href="guide/{g["grp"]}/{g["slug"]}/">{e(g["kw"])}</a>' for g in GUIDES[:6])
    hb = hb.replace('<section id="process" style="padding-top:0">', f'<section style="padding-top:0"><div class="wrap"><div class="rv"><span class="eyebrow">Guide</span><h2 class="title" style="font-size:clamp(26px,3vw,38px)">지역·매장 형태별 창업 가이드</h2></div><div class="reg-list rv">{regs}{guides}</div></div></section>\n<section id="process" style="padding-top:0">')
    hb = hb.replace('<section class="dark auto" id="auto">', (merit3(0) if GREEN else merit_section(0)+why_section(0))+'\n<section class="dark auto" id="auto">',1)
    org = jsonld({"@context":"https://schema.org","@type":"Organization","name":"호호호떡 HOHO HOTTEOK","url":BASE_URL+'/',"logo":BASE_URL+'/img/logo-mark.png',"parentOrganization":{"@type":"Organization","name":"주식회사 고래등"}})
    write('', '호호호떡 HOHO HOTTEOK · 자동화 호떡 창업', '호호 불어야 제맛. 자동 반죽 성형기로 만드는 호떡 전문점 호호호떡. 부산 해운대·용인 한국민속촌 1호점 오픈 예정, 창업 파트너 모집.', hb+org, 0, home=True)

    # ---------- BRAND ----------
    bsub = [('브랜드 스토리','brand/'),('매장 콘셉트','brand/concept/')]
    body = page_hero(1,[('브랜드','')],'대한민국 대표 길거리 간식의<br><em>새로운 변신</em>','갓 구운 호떡은 누구나 \'호호\' 불어 먹습니다. 호호호떡은 그 즐거운 순간을 브랜드로 만들었습니다.','brand.jpg')+subnav(1,bsub,'brand/')
    body += f'''<section><div class="wrap two"><div class="prose rv">
<h2>왜 호호호떡인가</h2><p>호떡은 설명이 필요 없는 간식입니다. 호호호떡은 여기에 두 가지를 더했습니다. 반죽이 기계에서 자동으로 나오는 <b>자동화</b>, 그리고 꿀·씨앗·치즈부터 인절미·흑임자까지 고르는 <b>다양한 맛</b>입니다.</p>
<h2>같은 회사, 다른 브랜드</h2><p>호호호떡은 허그호떡을 운영하는 같은 회사가 만든 별도 브랜드입니다. 레시피 교육, HACCP 인증 공장 재료, 정기 물류 같은 운영 기반은 함께 쓰고, 호호호떡은 자동화 매장·관광 상권·매장 타입에 집중합니다.</p>
<h2>세 가지 약속</h2><ul><li><b>맛</b> · 실제 판매하는 그대로의 속 양과 사진</li><li><b>재미</b> · 반죽이 떨어지는 쇼키친</li><li><b>자동화</b> · 기계를 만든 본사가 직접 설치·수리</li></ul>
</div><div class="side-card rv"><div class="ph" style="border-radius:16px;aspect-ratio:1/1;margin-bottom:18px;background:#fff"><img src="../img/logo-mark.png" alt="호호호떡 심볼" style="object-fit:contain"></div><h3>호호호떡 · HOHO HOTTEOK</h3><p>슬로건 · 호호 불어야 제맛<br>운영 · 주식회사 고래등</p><a class="btn btn-honey" href="../brand/concept/" style="width:100%">매장 콘셉트 보기</a></div></div></section>'''+cta(1)
    write('brand/','브랜드 스토리 · 호호호떡','호호호떡 브랜드 이야기. 자동화와 다양한 맛으로 새로워진 호떡 전문점, 허그호떡과 같은 회사의 별도 브랜드.',body,1,'brand/')

    bi = re.search(r'<section class="bi" id="bi">.*?</section>', hb, flags=re.S).group(0).replace('src="img/','src="../../img/')
    body = page_hero(2,[('브랜드','brand/'),('매장 콘셉트','')],'하나의 브랜드,<br><em>세 가지 매장 타입</em>','상권에 따라 매장의 옷을 바꿉니다. 레시피·성형기·운영 시스템은 같고 간판·컬러·패키지만 다릅니다.','store-c.jpg')+subnav(2,bsub,'brand/concept/')+bi
    body += '<section style="padding-top:0"><div class="wrap"><div class="scroll rv"><table class="tbl"><tr><th>타입</th><th>컬러</th><th>어울리는 상권</th><th>첫 매장</th></tr><tr><td>TYPE 1 · 시그니처</td><td>캐러멜 브라운 · 꿀 앰버 · 크림</td><td>로드숍 · 전통시장 · 역세권 · 숍인숍</td><td>-</td></tr><tr><td>TYPE 2 · 헤리티지</td><td>한지 백색 · 먹색 · 쑥녹색 · 적동</td><td>관광지 · 한옥마을 · 백화점 식품관</td><td>한국민속촌점(준비 중)</td></tr><tr><td>TYPE 3 · 팩토리</td><td>딥 네이비 · 캐러멜 · 스테인리스</td><td>해변 관광 상권 · 쇼핑몰 · 휴게소</td><td>해운대점(준비 중)</td></tr></table></div><p class="note">※ 브랜드 보드는 콘셉트 시안입니다. 최종 로고·간판은 벡터 원본으로 정리해 제작합니다.</p></div></section>'+cta(2)
    write('brand/concept/','매장 콘셉트 3타입 · 호호호떡','호호호떡 매장 타입 세 가지: 시그니처, 헤리티지, 팩토리. 상권별 간판·컬러·패키지 콘셉트.',body,2,'brand/')

    # ---------- MENU ----------
    msub = [('전체 메뉴','menu/'),('사계절 호떡','menu/hotteok/'),('아이스크림 호떡','menu/icecream/'),('호호 여름주막','menu/summer/'),('세트 메뉴','menu/set/')]
    allc = ''.join(f'<section style="padding:60px 0 0"><div class="wrap"><h2 class="title" style="font-size:clamp(24px,3vw,36px)">{CATS[c][0]}</h2><div class="cards3">'+''.join(menu_card(m,1) for m in MENU if m['cat']==c)+'</div></div></section>' for c in CATS)
    body = page_hero(1,[('메뉴','')],'매일 먹어도 새로운 호떡,<br><em>골라 먹는 맛</em>','손님이 보는 메뉴는 다양하게, 매장이 만드는 공정은 단순하게. 반죽은 하나, 속재료만 바꿉니다.','m-seed.jpg')+subnav(1,msub,'menu/')+allc+'<section style="padding-top:40px"><div class="wrap"><p class="note">※ 큰 가격은 일반·해운대, 작은 가격은 한국민속촌(특별 상권) 가격입니다. 2차 출시 메뉴는 제조 테스트 후 판매합니다. 가격은 매장 조건에 따라 조정될 수 있습니다.</p></div></section>'+cta(1)
    write('menu/','메뉴 · 호호호떡','호호호떡 전체 메뉴와 가격. 사계절 호떡 8종, 아이스크림 호떡 3종, 호호 여름주막 세트, 삼총사·가족세트.',body,1,'menu/')
    intros={'hotteok':'꿀·씨앗·치즈·인절미·흑임자 5종으로 시작하고, 단팥·고구마·불고기는 2차로 출시합니다.','icecream':'갓 구운 호떡을 반으로 접어 컵에 세우고 소프트아이스크림을 넣은 여름 메뉴입니다.','summer':'여름밤 호떡과 맥주 한 잔. 주류 판매가 가능한 매장에서만 운영합니다.','set':'가족·커플 손님이 많은 관광지에서 객단가를 높이는 세트입니다.'}
    imgs={'hotteok':'m-honey.jpg','icecream':'m-ice-vanilla.jpg','summer':'jumak.jpg','set':'m-set3.jpg'}
    for c,(nm,u) in CATS.items():
        cards=''.join(menu_card(m,2) for m in MENU if m['cat']==c)
        body = page_hero(2,[('메뉴','menu/'),(nm,'')],nm,intros[c],imgs[c])+subnav(2,msub,u.strip('/')+'/')+f'<section><div class="wrap"><div class="cards3">{cards}</div><p class="note">※ 큰 가격 일반·해운대 / 민속촌 가격 별도 표기.</p></div></section>'+cta(2)
        write(u.strip('/')+'/',f'{nm} · 호호호떡 메뉴',f'호호호떡 {nm}: {intros[c]}',body,2,'menu/')
    for m in MENU:
        cn,cu = CATS[m['cat']]
        others=''.join(menu_card(x,2) for x in MENU if x['cat']==m['cat'] and x['slug']!=m['slug'])[:99999]
        launch = {'1차':'우선 출시','2차':'2차 출시 예정 (제조 테스트 후)','여름':'여름 시즌 메뉴'}[m['launch']]
        body = page_hero(2,[('메뉴','menu/'),(cn,cu.strip('/')+'/'),(m['short'],'')],e(m['name']),e(m['desc']),m['img'])
        body += f'''<section><div class="wrap pd"><div class="ph rv"><img src="../../img/{m["img"]}" alt="{e(m["name"])}"></div><div class="rv"><span class="eyebrow">{e(m.get("sig") or cn)}</span><h2 class="title" style="font-size:clamp(28px,3.4vw,44px)">{e(m["name"])}</h2><p class="lead">{e(m["detail"])}</p>
<div class="price-box"><div><b>{won(m["price"])}</b><span>일반·해운대</span></div><div><b>{won(m["kfv"])}</b><span>한국민속촌</span></div></div>
<div class="chips"><span>{launch}</span>{''.join(f"<span>{e(t)}</span>" for t in m["tags"])}</div>
<p class="note">사진은 실제 판매 기준의 속 양으로 촬영한 연출 이미지입니다. 매장 조건에 따라 가격이 조정될 수 있습니다.</p></div></div></section>'''
        if others: body += f'<section style="padding-top:0"><div class="wrap"><h2 class="title" style="font-size:clamp(22px,2.6vw,30px)">같이 보는 메뉴</h2><div class="cards3">{others}</div></div></section>'
        body += cta(2,'이 메뉴로 매장을 열고 싶다면','호호호떡 창업 조건과 매장 타입을 상담해 드립니다.')
        ld = jsonld({"@context":"https://schema.org","@type":"MenuItem","name":m['name'],"description":m['detail'],"image":BASE_URL+'/img/'+m['img'],"offers":{"@type":"Offer","price":m['price'],"priceCurrency":"KRW"}})
        write(f'menu/{m["slug"]}/',f'{m["name"]} {won(m["price"])} · 호호호떡',f'{m["name"]}: {m["desc"]} 일반 {won(m["price"])}, 한국민속촌 {won(m["kfv"])}.',body+ld,2,'menu/')

    # ---------- AUTOMATION ----------
    asub=[('자동화 소개','automation/'),('자동 반죽 성형기','automation/machine/'),('쇼키친','automation/show-kitchen/'),('매장 운영 시스템','automation/operation/')]
    auto = re.search(r'<section class="dark auto" id="auto">.*?</section>', hb, flags=re.S).group(0).replace('src="img/','src="../img/').replace('poster="img/','poster="../img/').replace('data-src="video/','data-src="../video/')
    body = page_hero(1,[('자동화 시스템','')],'반죽은 기계가,<br><em>굽기는 사람이</em>','호호호떡의 핵심 경쟁력은 본사가 직접 만드는 자동 반죽 성형기입니다.','machine.jpg')+subnav(1,asub,'automation/')+auto
    body += '<section><div class="wrap"><div class="rv"><span class="eyebrow">Why</span><h2 class="title">자동화가 바꾸는 호떡집</h2></div><div class="adv">'+''.join(f'<div class="rv"><b>{e(a)}</b><span>{e(b)}</span></div>' for a,b in ADVANTAGES[:8])+'</div></div></section>'+cta(1)
    write('automation/','자동화 호떡 시스템 · 호호호떡','자동 반죽 성형기로 반죽을 빚고 사람은 굽기만. 호호호떡 자동화 매장 시스템과 쇼키친, 운영 시스템 소개.',body,1,'automation/')
    spec_rows=[('기계 외형·크기','실측 확인 후 공개'),('전력 소비량','실제 사양 확인 후 공개'),('시간당 성형량','생산 테스트 완료 후 공개'),('반죽 중량 설정','지원 범위 확인 후 공개'),('속재료 교체 방법','작동 영상으로 공개 예정'),('세척·관리','운영 매뉴얼로 제공'),('설치·A/S','본사 직접 · 세부 조건은 계약서')]
    body = page_hero(2,[('자동화 시스템','automation/'),('자동 반죽 성형기','')],'자동으로 성형되는<br><em>호떡 반죽</em>','속을 채운 둥근 반죽이 같은 크기로 자동 배출됩니다. 기계를 만든 회사가 직접 설치하고 고칩니다.','machine-drop.jpg')+subnav(2,asub,'automation/machine/')
    body += f'''<section><div class="wrap two"><div class="rv"><div class="ph" style="border-radius:24px;aspect-ratio:16/10"><img src="../../img/machine.jpg" alt="자동 반죽 성형기"><video muted loop playsinline preload="none" poster="../../img/machine.jpg" data-src="../../video/machine.mp4" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:none"></video></div>
<div class="prose" style="margin-top:30px"><h2>작동 순서</h2><ul><li>본사 전용 믹스로 반죽한 뒤 성형기 호퍼에 넣습니다.</li><li>속재료를 넣으면 기계가 반죽으로 감싸 같은 크기로 빚습니다.</li><li>둥근 반죽이 컨베이어로 떨어지면 전기 그리들에서 눌러 굽습니다.</li></ul><h2>장비 사양</h2><p>확인되지 않은 수치는 공개하지 않습니다. 아래 항목은 실측·테스트 후 순서대로 공개합니다.</p></div>
<div class="scroll"><table class="tbl">{''.join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a,b in spec_rows)}</table></div></div>
<div class="side-card rv"><div class="ph" style="border-radius:16px;aspect-ratio:3/4;margin-bottom:18px"><img src="../../img/machine-drop.jpg" alt="반죽이 떨어지는 순간"></div><h3>장비는 본사 소유</h3><p>장비 구매비 없이 본사가 설치하고, 계약 종료 시 반납합니다. 장비 보증금 500만원(반납 시 반환).</p><a class="btn btn-honey" href="../../startup/cost/" style="width:100%">창업 비용 보기</a></div></div></section>'''+cta(2)
    write('automation/machine/','호떡 자동 반죽 성형기 · 호호호떡','호떡 반죽을 자동으로 빚는 성형기. 작동 순서, 장비 사양 공개 기준, 설치·A/S. 호호호떡 자동화 시스템.',body,2,'automation/')
    show = re.search(r'<section id="show">.*?</section>', hb, flags=re.S).group(0).replace('src="img/','src="../../img/')
    body = page_hero(2,[('자동화 시스템','automation/'),('쇼키친','')],'손님이 직접 보는<br><em>호떡 제조 과정</em>','성형기를 유리창 앞에 둡니다. 반죽이 떨어지는 장면이 곧 매장 홍보가 됩니다.','showkitchen.jpg')+subnav(2,asub,'automation/show-kitchen/')+show+cta(2)
    write('automation/show-kitchen/','쇼키친 매장 · 호호호떡','유리창 앞 자동 성형기로 제조 과정을 보여주는 호호호떡 쇼키친 매장 운영 방식.',body,2,'automation/')
    body = page_hero(2,[('자동화 시스템','automation/'),('매장 운영 시스템','')],'제조부터 주문과 정산까지<br><em>연결합니다</em>','키오스크·POS·재료 발주·매출 정산을 본사 시스템으로 지원합니다.','store-a2.jpg')+subnav(2,asub,'automation/operation/')
    body += '<section><div class="wrap"><div class="scroll rv"><table class="tbl"><tr><th>기능</th><th>내용</th><th>상태</th></tr><tr><td>무인 키오스크</td><td>주문·결제, 외국어 메뉴</td><td>제공 예정</td></tr><tr><td>POS</td><td>매출 기록, 메뉴별 판매</td><td>제공 예정</td></tr><tr><td>재료 발주</td><td>믹스·속재료·포장재 정기 발주</td><td>본사 물류와 연동 예정</td></tr><tr><td>매출 정산</td><td>월별 7:3 배분 정산 자료</td><td>계약 확정 후 제공</td></tr></table></div><p class="note">※ 고래등의 자체 개발 역량으로 구축하며, 제공 중인 기능과 예정 기능을 구분해 안내합니다.</p></div></section>'+cta(2)
    write('automation/operation/','매장 운영 시스템 · 호호호떡','호호호떡 키오스크·POS·재료 발주·매출 정산 지원 계획.',body,2,'automation/')

    # ---------- STORES ----------
    first = re.search(r'<section class="first" id="first">.*?</section>', hb, flags=re.S).group(0).replace('src="img/','src="../img/')
    body = page_hero(1,[('매장','')],'호호호떡을<br><em>만나는 곳</em>','부산 해운대와 용인 한국민속촌에서 1호점을 준비하고 있습니다.','store-c.jpg')+first
    body += '<section style="padding-top:0"><div class="wrap"><div class="cards3"><a class="lcard rv" href="haeundae/"><div class="ph"><img src="../img/store-c.jpg" alt=""></div><div class="tx"><span class="tag">오픈 준비</span><h3>해운대점</h3><p>TYPE 3 팩토리 · 쇼키친</p></div></a><a class="lcard rv" href="korean-folk-village/"><div class="ph"><img src="../img/store-a.jpg" alt=""></div><div class="tx"><span class="tag">오픈 준비</span><h3>한국민속촌점</h3><p>TYPE 2 헤리티지 · 목재 부스</p></div></a><a class="lcard rv" href="../contact/"><div class="ph"><img src="../img/store-a2.jpg" alt=""></div><div class="tx"><span class="tag">모집 중</span><h3>다음 매장</h3><p>창업 상담 신청</p></div></a></div></div></section>'+cta(1)
    write('stores/','매장 안내 · 호호호떡','호호호떡 매장 안내. 부산 해운대점, 용인 한국민속촌점 오픈 준비 중.',body,1,'stores/')
    for slug,nm,t,typ,img,lead,menu in [('haeundae','해운대점','해운대에서 만나는<br><em>새로운 호떡</em>','TYPE 3 · 팩토리','store-c.jpg','유리 쇼키친 속 자동 성형기가 보이는 플래그십 매장을 준비하고 있습니다.','일반 가격 · 사계절 호떡, 여름 아이스크림 호떡'),('korean-folk-village','한국민속촌점','한국의 멋과 맛을<br><em>한 입에</em>','TYPE 2 · 헤리티지','store-a.jpg','한옥 마을 속 목재형 부스에서 가족·외국인 관광객을 맞을 준비를 하고 있습니다.','특별 상권 가격 · 삼총사·가족세트 중심')]:
        body = page_hero(2,[('매장','stores/'),(nm,'')],t,lead,img)
        body += f'<section><div class="wrap two"><div class="ph rv" style="border-radius:24px;aspect-ratio:4/3"><img src="../../img/{img}" alt="{nm} 콘셉트"></div><div class="rv"><div class="scroll"><table class="tbl"><tr><th>운영 상태</th><td>오픈 준비 중</td></tr><tr><th>매장 타입</th><td>{typ}</td></tr><tr><th>메뉴·가격</th><td>{menu}</td></tr><tr><th>주소·영업시간</th><td>확정되면 공개합니다</td></tr><tr><th>오픈일</th><td>확정되면 공개합니다</td></tr></table></div><p class="note">※ 이미지는 매장 콘셉트 시안이며 실제 매장 사진이 아닙니다. 가상의 주소·영업시간·리뷰는 표시하지 않습니다.</p></div></div></section>'+cta(2)
        write(f'stores/{slug}/',f'{nm} (오픈 준비) · 호호호떡',f'호호호떡 {nm} 오픈 준비 안내. {typ} 매장.',body,2,'stores/')

    from partner import page as _pp
    os.makedirs(os.path.join(OUT,'partner'),exist_ok=True)
    open(os.path.join(OUT,'partner','index.html'),'w',encoding='utf-8').write(_pp(1))
    # ---------- STARTUP ----------
    ssub=[('창업안내','startup/'),('창업조건','startup/conditions/'),('창업비용','startup/cost/'),('배분 계산기','startup/calculator/'),('매장 타입','startup/store-types/'),('창업 절차','startup/process/'),('FAQ','startup/faq/')]
    cost_sec = re.search(r'<section class="dark cost" id="cost">.*?</section>', hb, flags=re.S).group(0)
    body = page_hero(1,[('창업안내','')],*(('기계 값 0원, 가맹비 0원.<br>못 벌면 본사도 0원.','기계와 재료는 본사가 대고, 월세·인건비를 뺀 금액에서만 7:3으로 나눕니다. 사장님은 자리와 운영만 준비하면 됩니다.') if V2 else ('호떡 창업,<br><em>본사와 함께</em> 시작하세요','장소와 운영은 사장님이, 기계와 재료는 본사가. 월세·인건비를 뺀 뒤 7:3으로 나눕니다.')),'store-a2.jpg')+subnav(1,ssub,'startup/')+merit_section(1)+why_section(1)+cost_sec
    body += '<section><div class="wrap"><div class="rv"><span class="eyebrow">Advantages</span><h2 class="title">호호호떡으로 시작하면</h2></div><div class="adv">'+''.join(f'<div class="rv"><b>{e(a)}</b><span>{e(b)}</span></div>' for a,b in ADVANTAGES)+'</div><p class="note">매출과 이익은 자리와 운영에 따라 다르며, 본사는 특정 매출이나 수익을 약속하지 않습니다.</p></div></section>'
    body += f'<section style="padding-top:0"><div class="wrap calc-grid"><div class="rv"><span class="eyebrow">Revenue Split</span><h2 class="title">배분 계산기</h2><p class="lead">월 매출과 월세를 넣으면 배분액이 바로 계산됩니다.</p><p class="note">※ 순이익이 아닌 배분 계산 예시입니다.</p><a class="btn btn-honey" href="calculator/" style="margin-top:20px">상세 계산기 →</a></div>{calc_card()}</div></section>'+cta(1)
    write('startup/','호떡 창업 안내 · 호호호떡','호호호떡 창업 안내: 기계·재료 본사 공급, 월세·인건비 공제 후 7:3 배분, 장비 보증금 500만원. 창업 조건·비용·절차.',body,1,'startup/')
    roles=[('자동 반죽 성형기','공급·설치·A/S','사용·관리'),('조리 장비(그리들 등)','공급 범위 계약서 확정','사용·관리'),('호떡 반죽·믹스','공급','보관·조리'),('속재료','공급','보관·조리'),('레시피·교육','제공','표준 레시피 준수'),('브랜드 디자인','간판·메뉴판·포장 디자인 제공','매장 적용'),('매장 임대','-','부담'),('인테리어','디자인 가이드 제공','비용 부담(협의)'),('직원','교육 지원','채용·운영'),('마케팅','브랜드 홍보','지역 매장 홍보'),('매출 정산','배분 관리','매출 기록'),('포장재·아이스크림·주류','공급 범위 계약서 확정','계약조건에 따름')]
    body = page_hero(2,[('창업안내','startup/'),('창업조건','')],'장소와 운영은 사장님이,<br><em>기계와 재료는 본사가</em>','역할을 나누고, 남은 금액을 7:3으로 나눕니다.','kitchen.jpg')+subnav(2,ssub,'startup/conditions/')
    body += '<section><div class="wrap"><div class="scroll rv"><table class="tbl"><tr><th>항목</th><th>본사</th><th>사장님</th></tr>'+''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in roles)+'</table></div><div class="prose rv" style="margin-top:40px"><h2>배분 기준</h2><p>배분 기준액 = 월 전체 매출 − 월세 − 인건비 공제 250만원. 이 금액의 70%는 사장님, 30%는 본사 몫입니다. 본사 30% 안에 기계 사용과 원재료 공급이 포함됩니다.</p><p>인건비 공제 250만원은 계산 기준입니다. 실제 지급 인건비와는 다를 수 있고, 처리 기준은 계약서에서 정합니다.</p></div></div></section>'+cta(2)
    write('startup/conditions/','창업 조건 · 호호호떡','호호호떡 본사와 점주의 역할 분담, 7:3 배분 기준, 인건비 공제 기준.',body,2,'startup/')
    costs=[('장비 보증금','500만원 (계약 종료 후 정상 반납 시 반환)'),('기술이전료','대안 검토 중'),('자동 성형기 구매비','없음 (본사 소유 장비 설치)'),('가맹비·교육비·로열티','없음'),('점포 임차보증금','별도'),('권리금','해당 시 별도'),('인테리어','매장 타입·현장에 따라 별도'),('간판·전기·급배수','현장 조건에 따라 별도'),('기타 집기','공급 범위에 따라 별도')]
    body = page_hero(2,[('창업안내','startup/'),('창업비용','')],'장비 구매 부담을 줄인<br><em>창업 모델</em>','성형기는 본사 소유로 설치합니다. 장비 보증금 500만원은 전체 창업비용이 아닙니다.','machine.jpg')+subnav(2,ssub,'startup/cost/')
    body += '<section><div class="wrap two"><div class="rv"><div class="scroll"><table class="tbl"><tr><th>비용 항목</th><th>금액·정책</th></tr>'+''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in costs)+'</table></div></div><div class="side-card rv"><h3>"500만원 창업"이 아닙니다</h3><p>500만원은 장비에 대한 보증금입니다. 점포·인테리어·간판 비용은 현장마다 다르며 상담 때 함께 계산합니다.</p><a class="btn btn-honey" href="../../contact/" style="width:100%">비용 상담 신청</a></div></div></section>'+cta(2)
    write('startup/cost/','호떡 창업 비용 · 호호호떡','호호호떡 창업 비용: 장비 보증금 500만원(반환), 가맹비·로열티 없음, 점포·인테리어 별도.',body,2,'startup/')
    examples=[1000,1500,2000,2500,3000,4000,5000]
    ex = ''.join(f'<tr><td class="num">{s:,}만</td><td class="num">{s-200-250:,}만</td><td class="num">{round((s-450)*0.7):,}만</td><td class="num">{round((s-450)*0.3):,}만</td></tr>' for s in examples)
    body = page_hero(2,[('창업안내','startup/'),('배분 계산기','')],'내 매장의 배분액을<br><em>직접 계산</em>해 보세요','월 매출과 월세를 넣으면 사장님·본사 배분액이 계산됩니다.','store-a2.jpg')+subnav(2,ssub,'startup/calculator/')
    body += f'<section><div class="wrap calc-grid"><div class="rv"><div class="formula"><small>배분 기준액</small><p>월 매출 − 월세 − 인건비 250만원</p><p style="font-size:16px;font-weight:700;margin-top:10px;color:rgba(255,255,255,.75)">사장님 <i>70%</i> · 본사 <i>30%</i></p></div><h3 style="margin:34px 0 8px">계산 예시 (월세 200만원 가정)</h3><div class="scroll"><table class="tbl"><tr><th>월 매출</th><th>기준액</th><th>사장님 70%</th><th>본사 30%</th></tr>{ex}</table></div><p class="note">※ 이해를 돕기 위한 가정 수치이며 실제 매장 매출·수익 전망이 아닙니다. 전기료·카드수수료·세금·추가 인건비는 포함되지 않았습니다. 기준액이 0 이하인 경우의 정산 기준은 계약 확정 시 안내합니다.</p></div>{calc_card(True)}</div></section>'+cta(2,'계산한 조건으로 상담받기','계산기 입력값을 상담 신청서에 함께 보낼 수 있습니다.')
    write('startup/calculator/','배분 계산기 · 호호호떡','호호호떡 7:3 배분 계산기. 월 매출·월세 입력으로 사장님·본사 배분액 계산.',body,2,'startup/')
    types = re.search(r'<section id="types">.*?</section>', hb, flags=re.S).group(0).replace('src="img/','src="../../img/')
    body = page_hero(2,[('창업안내','startup/'),('매장 타입','')],'내 공간에 맞는<br><em>호호호떡</em>','시그니처·헤리티지·팩토리, 그리고 숍인숍과 부스형까지.','store-b.jpg')+subnav(2,ssub,'startup/store-types/')+types
    body += '<section style="padding-top:0"><div class="wrap"><div class="scroll rv"><table class="tbl"><tr><th>형태</th><th>권장 공간</th><th>확인할 조건</th></tr><tr><td>단독 매장 (TYPE 1)</td><td>3~5평 · 전면 3m 이상</td><td>전기 용량, 급배수, 간판 위치</td></tr><tr><td>관광지·부스 (TYPE 2)</td><td>이동식 모듈</td><td>시설 규정, 비바람 대비, 운영시간</td></tr><tr><td>플래그십 (TYPE 3)</td><td>5평 이상 · 전면 유리</td><td>쇼키친 동선, 환기</td></tr><tr><td>숍인숍</td><td>성형기+그리들+작업대 공간</td><td>기존 매장 동선, 전기</td></tr></table></div></div></section>'+cta(2)
    write('startup/store-types/','매장 타입·공간 조건 · 호호호떡','호호호떡 매장 형태별 권장 공간과 설치 조건: 단독 매장, 관광지 부스, 플래그십, 숍인숍.',body,2,'startup/')
    steps=[('상담 신청','희망 지역·자리를 알려 주세요.'),('상권 검토','유동인구·경쟁·임대 조건을 함께 봅니다.'),('현장 방문','본사가 직접 자리와 공간을 확인합니다.'),('계약','조건을 계약서에 그대로 적고 장비 보증금을 예치합니다.'),('설치','성형기·그리들·간판을 설치합니다.'),('교육','개점 전 실습 교육과 운영 매뉴얼.'),('오픈','문을 열고 매월 정산합니다.')]
    body = page_hero(2,[('창업안내','startup/'),('창업 절차','')],'함께 준비하는<br><em>매장 오픈</em>','상담부터 오픈까지 일곱 단계.','kitchen.jpg')+subnav(2,ssub,'startup/process/')
    body += '<section><div class="wrap two"><div class="timeline rv">'+''.join(f'<div><b>{i+1}. {a}</b><p>{b}</p></div>' for i,(a,b) in enumerate(steps))+'</div><div class="side-card rv"><h3>영업신고·사업자등록</h3><p>절차를 본사가 안내해 드립니다. 세무·회계도 지원합니다.</p><a class="btn btn-honey" href="../../contact/" style="width:100%">상담 신청</a></div></div></section>'+cta(2)
    write('startup/process/','창업 절차 · 호호호떡','호호호떡 창업 절차 7단계: 상담, 상권 검토, 현장 방문, 계약, 설치, 교육, 오픈.',body,2,'startup/')
    body = page_hero(2,[('창업안내','startup/'),('FAQ','')],'창업 전<br><em>궁금한 것</em>','비용·장비·재료·운영·계약·정산.','m-set3.jpg')+subnav(2,ssub,'startup/faq/')+f'<section class="faq"><div class="wrap" style="max-width:860px">{faq_html(FAQ)}</div></section>'+cta(2)+faq_ld(FAQ)
    write('startup/faq/','창업 FAQ · 호호호떡','호호호떡 창업 자주 묻는 질문: 재료비, 보증금, 7:3 배분, 인건비 공제, 장비 A/S, 교육, 허그호떡과의 관계.',body,2,'startup/')

    # ---------- GUIDE (PSEO) ----------
    gl = ''.join(f'<a class="lcard rv" href="region/{r["slug"]}/"><div class="ph"><img src="../img/{r["img"]}" alt="" loading="lazy"></div><div class="tx"><span class="tag">지역</span><h3>{r["title"]}</h3><p>{r["theme"]}</p></div></a>' for r in REGIONS)
    gt = ''.join(f'<a class="lcard rv" href="{g["grp"]}/{g["slug"]}/"><div class="ph"><img src="../img/{g["img"]}" alt="" loading="lazy"></div><div class="tx"><span class="tag">{"매장 형태" if g["grp"]=="type" else "운영"}</span><h3>{e(g["title"])}</h3><p>{e(g["lead"][:46])}…</p></div></a>' for g in GUIDES)
    body = page_hero(1,[('창업가이드','')],'지역·매장 형태별<br><em>호떡 창업 가이드</em>','자동화 매장, 관광 상권, 매장 타입, 지역별로 정리했습니다.','store-b.jpg')+f'<section><div class="wrap"><h2 class="title" style="font-size:clamp(24px,3vw,36px)">지역별 가이드</h2><div class="cards3">{gl}</div><h2 class="title" style="font-size:clamp(24px,3vw,36px);margin-top:70px">매장 형태·운영 가이드</h2><div class="cards3">{gt}</div></div></section>'+cta(1)
    write('guide/','호떡 창업 가이드 · 호호호떡','지역별·매장 형태별 호떡 창업 가이드. 자동화 간식 매장, 쇼키친, 관광지 디저트, 숍인숍, 부산·용인·서울·인천·전주·제주.',body,1,'guide/')
    for r in REGIONS:
        others=''.join(f'<a href="../{x["slug"]}/">{x["name"]}</a>' for x in REGIONS if x['slug']!=r['slug'])
        body = page_hero(3,[('창업가이드','guide/'),(r['title'],'')],f'{r["name"]}에서 시작하는<br><em>자동화 호떡 매장</em>',r['intro'],r['img'])
        body += f'''<section><div class="wrap two"><div class="prose rv">
<h2>{r["name"]} 상권과 어울리는 매장</h2><p>{e(r["theme"])} 상권을 중심으로, 공간과 손님 흐름에 맞는 매장 타입을 고릅니다.</p>
<div class="scroll"><table class="tbl"><tr><th>매장 형태</th><th>설명</th></tr>{"".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a,b in r["fits"])}</table></div>
<h2>{r["name"]}에서 창업할 때 확인할 것</h2><ul>{"".join(f"<li>{e(p)}</li>" for p in r["points"])}</ul>
<h2>창업 조건은 전국 동일</h2><p>기계와 재료는 본사가 공급하고, 월세·인건비 공제 250만원을 뺀 금액을 사장님 70%, 본사 30%로 나눕니다. 장비 보증금은 500만원이며 계약 종료 후 장비를 정상 반납하면 반환합니다.</p>
<h2>자주 묻는 질문</h2></div><div class="side-card rv"><h3>{r["name"]} 창업 상담</h3><p>희망 동네와 자리를 남겨 주시면 본사가 현장을 함께 봅니다.</p><a class="btn btn-honey" href="../../../contact/?area={r["name"]}" style="width:100%">{r["name"]} 상담 신청</a></div></div>
<div class="wrap faq" style="background:none;margin-top:10px;max-width:1200px"><div style="max-width:760px">{faq_html(r["faq"])}</div><p class="note">※ 이 페이지는 {r["name"]} 지역 창업을 검토하는 분을 위한 안내입니다. 호호호떡이 이 지역에 매장을 운영하거나 입점 계약을 맺었다는 뜻이 아닙니다(별도 표기 매장 제외).</p>
<div class="reg-list">{others}</div></div></section>'''+cta(3)+faq_ld(r['faq'])+crumb_ld([('홈',''),('창업가이드','guide/'),(r['title'],f'guide/region/{r["slug"]}/')])
        write(f'guide/region/{r["slug"]}/',f'{r["title"]} · 자동화 호떡 매장 | 호호호떡',f'{r["title"]} 가이드: {r["theme"]}. 호호호떡 매장 타입, 확인할 것, 창업 조건(기계·재료 본사 공급, 7:3 배분).',body,3,'guide/')
    for g in GUIDES:
        rel_g=''.join(f'<a href="../../{x["grp"]}/{x["slug"]}/">{e(x["kw"])}</a>' for x in GUIDES if x['slug']!=g['slug'])
        secs=''.join(f'<h2>{e(a)}</h2><p>{e(b)}</p>' for a,b in g['body'])
        note=f'<p class="note">※ {e(g["note"])}</p>' if g.get('note') else ''
        body = page_hero(3,[('창업가이드','guide/'),(g['title'],'')],e(g['title']),e(g['lead']),g['img'])
        body += f'<section><div class="wrap two"><div class="prose rv">{secs}<h2>창업 조건</h2><p>기계·재료 본사 공급, 월세·인건비 공제 250만원 후 7:3 배분, 장비 보증금 500만원(반납 시 반환). 매출은 보장하지 않습니다.</p>{note}</div><div class="side-card rv"><div class="ph" style="border-radius:16px;aspect-ratio:4/3;margin-bottom:18px"><img src="../../../img/{g["img"]}" alt=""></div><h3>{e(g["kw"])} 상담</h3><p>공간 조건을 알려주시면 맞는 매장 타입을 함께 봅니다.</p><a class="btn btn-honey" href="../../../contact/" style="width:100%">상담 신청</a></div></div><div class="wrap"><div class="reg-list">{rel_g}</div></div></section>'+cta(3)+crumb_ld([('홈',''),('창업가이드','guide/'),(g['title'],f'guide/{g["grp"]}/{g["slug"]}/')])
        write(f'guide/{g["grp"]}/{g["slug"]}/',f'{g["kw"]} · {g["title"]} | 호호호떡',f'{g["title"]}: {g["lead"]}',body,3,'guide/')

    # ---------- CONTACT ----------
    body = page_hero(1,[('창업 상담','')],'창업 상담<br><em>신청</em>','회원가입 없이 이름과 연락처만 남겨 주세요. 담당자가 확인 후 연락드립니다.','store-a2.jpg')
    body += '''<section><div class="wrap c-grid" style="align-items:start"><div class="rv"><div class="prose"><h2>상담 전에 알아두세요</h2><ul><li>기계·재료는 본사 공급, 월세·인건비 공제 후 7:3 배분</li><li>장비 보증금 500만원은 전체 창업비용이 아닙니다</li><li>본사가 현장을 직접 방문해 자리를 확인합니다</li><li>매출·수익을 약속하지 않습니다</li></ul></div><div class="ph" style="border-radius:24px;aspect-ratio:16/10;margin-top:28px"><img src="../img/kitchen.jpg" alt=""></div></div>
<form id="f" class="rv" novalidate style="border:1px solid var(--line)"><div id="fbody">
<div class="demo-note">현재 데모 운영 중입니다. 접수 내용은 이 브라우저에만 저장되며, 정식 접수 시스템은 연결 예정입니다.</div>
<div class="f2"><div class="fi" id="fi-n"><label for="n">이름 *</label><input id="n" autocomplete="name" placeholder="홍길동"><span class="err">이름을 입력해 주세요</span></div><div class="fi" id="fi-p"><label for="p">연락처 *</label><input id="p" type="tel" autocomplete="tel" inputmode="tel" placeholder="010-0000-0000"><span class="err">연락처를 확인해 주세요</span></div></div>
<div class="f2"><div class="fi"><label for="a">희망 지역</label><input id="a" placeholder="예) 부산 해운대구"></div><div class="fi"><label for="t">희망 매장 형태</label><select id="t"><option>아직 모름</option><option>TYPE 1 시그니처(단독)</option><option>TYPE 2 헤리티지(관광지)</option><option>TYPE 3 팩토리(플래그십)</option><option>숍인숍</option><option>쇼핑몰·휴게소</option></select></div></div>
<div class="f2"><div class="fi"><label for="sp">매장 확보 여부</label><select id="sp"><option>아직 없음</option><option>확보함</option><option>운영 중인 매장 있음</option><option>건물주</option></select></div><div class="fi"><label for="bg">예상 투자 규모</label><select id="bg"><option>상담 후 결정</option><option>3천만원 이하</option><option>3천~5천만원</option><option>5천만원 이상</option></select></div></div>
<div class="fi"><label for="m">문의 내용</label><textarea id="m" rows="4" placeholder="자리 평수, 궁금한 점을 적어 주세요"></textarea></div>
<label class="agree"><input type="checkbox" id="withcalc"> <span>배분 계산기 입력값도 함께 보냅니다. <span id="cal-note"></span></span></label>
<label class="agree" id="ag-l"><input type="checkbox" id="ag"> <span>[필수] 상담을 위한 개인정보(이름·연락처·지역·문의내용) 수집·이용에 동의합니다. 상담 종료 후 1년 보관 후 파기하며, 요청 시 바로 삭제합니다. <a href="../privacy/" style="text-decoration:underline">개인정보처리방침</a></span></label>
<button class="btn btn-honey" type="submit">창업 상담 신청하기</button></div>
<div class="ok" id="ok"><div class="mk" style="width:84px;height:84px;margin:0 auto 18px"><img src="../img/logo-mark.png" alt=""></div><b>신청이 접수되었습니다</b><p style="color:var(--mute)">담당자가 확인 후 연락드리겠습니다.</p></div></form></div></section>
<script>try{var q=new URLSearchParams(location.search).get('area');if(q)document.getElementById('a').value=q}catch(_){}</script>'''
    write('contact/','창업 상담 신청 · 호호호떡','호호호떡 창업 상담 신청. 회원가입 없이 이름·연락처·희망 지역만 남기면 담당자가 연락드립니다.',body,1,'contact/')

    body = page_hero(1,[('개인정보처리방침','')],'개인정보<br><em>처리방침</em>','창업 상담 신청 시 수집하는 개인정보에 관한 안내입니다.','store-a2.jpg')+'<section><div class="wrap prose"><h2>수집 항목</h2><p>이름, 연락처, 희망 지역, 매장 형태, 매장 확보 여부, 투자 규모, 문의 내용</p><h2>수집 목적</h2><p>창업 상담 신청 확인과 연락</p><h2>보유 기간</h2><p>상담 종료 후 1년. 신청자가 삭제를 요청하면 바로 삭제합니다.</p><h2>운영</h2><p>주식회사 고래등 · 부산광역시</p><p class="note">※ 정식 오픈 전 개인정보 보호책임자와 연락처를 추가합니다.</p></div></section>'
    write('privacy/','개인정보처리방침 · 호호호떡','호호호떡 창업 상담 개인정보처리방침.',body,1)

    # ---------- ADMIN ----------
    admin = open(os.path.join(SRC,'admin.html'),encoding='utf-8').read()
    os.makedirs(os.path.join(OUT,'admin'),exist_ok=True)
    open(os.path.join(OUT,'admin','index.html'),'w',encoding='utf-8').write(admin)

    # ---------- 404, sitemap, robots ----------
    open(os.path.join(OUT,'404.html'),'w',encoding='utf-8').write(head('페이지를 찾을 수 없습니다 · 호호호떡','',  '404.html', 0, True).replace('href="assets/','href="/hohohotteok/assets/').replace('href="img/','href="/hohohotteok/img/')+'<body class="sub">'+header(0).replace('href="','href="/hohohotteok/').replace('src="img','src="/hohohotteok/img').replace('/hohohotteok/#','#')+'<section><div class="wrap" style="text-align:center;padding:80px 0"><h1 class="title">페이지를 찾을 수 없습니다</h1><p class="lead" style="margin:0 auto 30px">주소가 바뀌었거나 없는 페이지입니다.</p><a class="btn btn-honey" href="/hohohotteok/">홈으로</a></div></section><script src="/hohohotteok/assets/main.js"></script></body></html>')
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{BASE_URL}/{p}</loc></url>\n' for p in PAGES) + '</urlset>\n'
    open(os.path.join(OUT,'sitemap.xml'),'w',encoding='utf-8').write(sm)
    open(os.path.join(OUT,'robots.txt'),'w',encoding='utf-8').write(f'User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /partner/\nDisallow: /v2/\nDisallow: /v3/\nSitemap: {BASE_URL}/sitemap.xml\n')
    print('pages:',len(PAGES))

if __name__=='__main__': build()
