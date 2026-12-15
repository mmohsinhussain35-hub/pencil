# -*- coding: utf-8 -*-
"""Builds Pencl_Social_Preview.html in the folder root: every post and reel as it will look on Facebook, Instagram and LinkedIn.
usage: python preview.py
"""
import json
from datetime import date
from pathlib import Path
from urllib.parse import quote
from preview_data import POSTS

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "Pencl_Social_Preview.html"

items = []
for p in POSTS:
    d = date.fromisoformat(p["date"])
    it = dict(p)
    it["id"] = "p" + p["date"].replace("-", "")
    it["dow"] = d.strftime("%a")
    it["day"] = d.day
    it["mon"] = d.strftime("%b")
    it["long"] = d.strftime("%B ") + str(d.day)
    c = p["creative"]
    if isinstance(c, tuple):
        it["kind"] = "reel"
        it["vers"] = [dict(label=l, src="Reels/" + quote(m)) for l, m in c[1]]
        it["src"] = it["vers"][0]["src"]
        it["poster"] = f"_preview/posters/{c[2]}.jpg"
        it["dur"] = c[3]
        it["thumb"] = it["poster"]
    elif c:
        it["kind"] = "static"
        it["src"] = quote(c)
        it["thumb"] = it["src"]
    else:
        it["kind"] = "pending"
    del it["creative"]
    items.append(it)

GLYPH = ('<svg viewBox="44 12 32 138" class="gl"><polygon points="52,20 60,20 60,86 52,86" fill="#2E343D"/>'
         '<polygon points="60,20 68,20 68,86 60,86" fill="#1A1E25"/><rect x="52" y="20" width="16" height="5" fill="#C4884F"/>'
         '<polygon points="52,86 60,86 60,118 57.3,118" fill="#DBA06A"/><polygon points="60,86 68,86 62.7,118 60,118" fill="#C4884F"/>'
         '<polygon points="57.3,118 62.7,118 60,131" fill="#2E343D"/><circle cx="60" cy="143" r="5" fill="#E2912F"/></svg>')

HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pencl · Organic social preview</title>
<style>
@font-face{font-family:Urbanist;src:url('_assets/urbanist.woff2') format('woff2');font-weight:100 900}
@font-face{font-family:Newsreader;font-style:italic;src:url('_assets/newsreader-italic.woff2') format('woff2')}
:root{--cream:#F7F4EC;--sand:#EFE9DC;--green:#1F4F49;--dark:#163B37;--ink:#1A1A18;--copper:#9C6631;--lc:#E3B67F;--orange:#E2912F;--muted:#6F6A60}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:Urbanist,'Segoe UI',sans-serif;background:var(--sand);color:var(--ink)}
button{font:inherit;cursor:pointer;border:0;background:none;color:inherit}
.gl{height:1.15em;width:auto;vertical-align:-.12em;margin-left:.02em}
/* ── top bar ── */
.top{position:sticky;top:0;z-index:50;background:rgba(247,244,236,.92);backdrop-filter:blur(10px);border-bottom:1px solid rgba(26,26,24,.08)}
.top .in{max-width:1320px;margin:0 auto;padding:14px 32px;display:flex;align-items:center;gap:22px;flex-wrap:wrap}
.logo{font-weight:800;font-size:30px;letter-spacing:-.03em;display:flex;align-items:flex-end}
.ttl{font-weight:700;font-size:16px;color:var(--muted);border-left:1px solid rgba(26,26,24,.15);padding-left:18px;line-height:1.25}
.ttl b{display:block;color:var(--ink);font-size:18px}
.sp{flex:1}
.seg{display:flex;background:#fff;border-radius:999px;padding:4px;box-shadow:0 1px 0 rgba(0,0,0,.04),0 6px 18px -10px rgba(22,59,55,.35)}
.seg button{padding:8px 16px;border-radius:999px;font-weight:700;font-size:14px;color:var(--muted);display:flex;align-items:center;gap:7px;white-space:nowrap}
.seg button.on{background:var(--green);color:var(--cream)}
.dot{width:9px;height:9px;border-radius:50%;display:inline-block}
.d-fb{background:#0866FF}.d-ig{background:linear-gradient(45deg,#F58529,#DD2A7B,#8134AF)}.d-li{background:#0A66C2}
.pbtn{background:var(--orange);color:#fff;font-weight:800;font-size:14px;padding:11px 20px;border-radius:999px;box-shadow:0 10px 20px -12px rgba(156,102,49,.8)}
/* ── hero + calendar ── */
.wrap{max-width:1320px;margin:0 auto;padding:0 32px}
.hero{padding:56px 0 26px;display:flex;justify-content:space-between;align-items:flex-end;gap:30px;flex-wrap:wrap}
.hero h1{font-size:64px;font-weight:800;letter-spacing:-.035em;line-height:1;color:var(--green)}
.hero h1 .acc{font-family:Newsreader,Georgia,serif;font-style:italic;font-weight:400;color:var(--copper)}
.hero p{font-size:19px;color:var(--muted);margin-top:14px;max-width:640px;line-height:1.45;font-weight:500}
.stats{display:flex;gap:12px}
.stat{background:#fff;border-radius:18px;padding:14px 20px;min-width:110px}
.stat b{display:block;font-size:32px;font-weight:800;color:var(--green);letter-spacing:-.02em}
.stat span{font-size:13px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
.cal{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:10px 0 40px}
.wk{background:rgba(255,255,255,.55);border-radius:22px;padding:14px}
.wk h3{font-size:13px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--copper);margin:2px 4px 10px;display:flex;align-items:center;gap:8px}
.wk h3:before{content:'';width:8px;height:8px;border-radius:50%;background:var(--orange)}
.ci{display:flex;gap:11px;align-items:center;padding:8px;border-radius:14px;text-decoration:none;color:inherit;transition:background .15s}
.ci:hover{background:#fff}
.ci .th{width:44px;height:55px;border-radius:8px;background:#ddd center/cover;flex:none;position:relative;overflow:hidden}
.ci .th.rth{height:62px;width:36px;margin:0 4px}
.ci .th.pend{background:repeating-linear-gradient(-45deg,#EFE9DC 0 6px,#E6DFCF 6px 12px);border:1.5px dashed #CBBFA6}
.ci .dt{font-size:12px;font-weight:800;color:var(--muted);letter-spacing:.04em;text-transform:uppercase}
.ci .tm{font-size:14px;font-weight:700;line-height:1.2;margin-top:2px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.ci.k-pending{opacity:.62}
/* ── post sections ── */
.post{padding:30px 0 56px;border-top:1px solid rgba(26,26,24,.08);scroll-margin-top:84px}
.ph{display:flex;align-items:flex-start;gap:22px;margin-bottom:26px}
.date{background:var(--green);color:var(--cream);border-radius:18px;width:84px;padding:10px 0 12px;text-align:center;flex:none}
.date small{display:block;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--lc)}
.date b{display:block;font-size:34px;font-weight:800;line-height:1.05}
.date i{font-style:normal;font-size:13px;font-weight:700;opacity:.8}
.ph h2{font-size:32px;font-weight:800;letter-spacing:-.02em;line-height:1.1;margin-top:4px}
.chips{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}
.chip{font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;padding:6px 11px;border-radius:999px;background:#fff;color:var(--muted)}
.chip.t-Reel{background:#1F4F49;color:var(--lc)}.chip.t-Static{background:#FBEBD3;color:var(--copper)}.chip.t-Carousel{background:#E7E1D3}
.row{display:flex;gap:34px;justify-content:center;align-items:flex-start;flex-wrap:wrap}
.col{width:375px;flex:none}
.plab{display:flex;align-items:center;gap:8px;font-weight:800;font-size:14px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:0 0 12px 6px}
.plab em{font-style:normal;font-weight:600;text-transform:none;letter-spacing:0;color:#9A9488}
body[data-plat=fb] .col:not(.fb),body[data-plat=ig] .col:not(.ig),body[data-plat=li] .col:not(.li){display:none}
body[data-type=Static] .post:not([data-type=Static]),body[data-type=Reel] .post:not([data-type=Reel]){display:none}
body[data-type=Static] .ci:not([data-type=Static]),body[data-type=Reel] .ci:not([data-type=Reel]){opacity:.25}
.ph>div:nth-child(2){flex:1}
.vers{display:flex;flex-direction:column;align-items:flex-end;gap:10px;max-width:330px;margin-top:6px}
.vseg button{padding:8px 22px}
.vnote{background:#FBEBD3;color:var(--copper);font-weight:700;font-size:14px;line-height:1.35;padding:10px 14px;border-radius:14px;text-align:right}
.chip.t-ver{background:#FBEBD3;color:var(--copper)}
.pend-box{max-width:760px;margin:0 auto;border:2px dashed #CBBFA6;border-radius:24px;padding:34px;text-align:center;color:var(--muted);font-size:18px;font-weight:600;background:rgba(255,255,255,.4)}
.pend-box b{display:block;color:var(--ink);font-size:20px;margin-bottom:6px}
/* ── shared platform look ── */
.card{background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 1px 0 rgba(0,0,0,.05),0 30px 60px -36px rgba(22,59,55,.55);font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;text-align:left}
.av{border-radius:50%;background:#F7F4EC;border:1px solid rgba(0,0,0,.08);display:flex;align-items:center;justify-content:center;font-family:Urbanist,sans-serif;font-weight:800;color:#1A1A18;letter-spacing:-.04em;flex:none}
.media img,.media video{display:block;width:100%;height:auto}
.cap{position:relative;white-space:pre-wrap;word-wrap:break-word}
.cap.clamp{display:-webkit-box;-webkit-box-orient:vertical;overflow:hidden}
.more{position:absolute;right:0;bottom:0;padding-left:34px;background:linear-gradient(90deg,rgba(255,255,255,0),#fff 30px)}
.ic{width:24px;height:24px;flex:none}
/* Facebook */
.fbc{color:#050505;font-size:15px}
.fbc .hd{display:flex;align-items:center;gap:10px;padding:12px 12px 8px}
.fbc .nm{font-weight:600;font-size:15px}
.fbc .mt{font-size:13px;color:#65676B;display:flex;align-items:center;gap:4px}
.fbc .cap{margin:0 12px 12px;line-height:1.34}
.fbc .cap.clamp{display:block;max-height:60px}
.fbc .more{color:#65676B;font-weight:600}
.fbc .tag,.fbc .lnk{color:#0064D1}
.fbc .bar{display:flex;justify-content:space-around;border-top:1px solid #CED0D4;margin:0 12px;padding:6px 0 8px;color:#65676B;font-weight:600;font-size:14px}
.fbc .bar span{display:flex;align-items:center;gap:7px;padding:6px 8px}
.fbc .bar .ic{width:20px;height:20px}
/* Instagram */
.igc{color:#000;font-size:14px}
.igc .hd{display:flex;align-items:center;gap:10px;padding:10px 12px}
.igc .nm{font-weight:600}
.igc .fl{color:#0095F6;font-weight:600}
.igc .acts{display:flex;align-items:center;gap:16px;padding:10px 14px 6px}
.igc .cap{margin:2px 14px 0;line-height:1.36}
.igc .cap.clamp{display:block;max-height:38px}
.igc .more{color:#737373}
.igc .tag{color:#00376B}
.igc .when{font-size:12px;color:#737373;padding:8px 14px 14px}
/* LinkedIn */
.lic{color:rgba(0,0,0,.9);font-size:14px}
.lic .hd{display:flex;align-items:flex-start;gap:10px;padding:12px 14px 8px}
.lic .lg{width:48px;height:48px;border-radius:6px;background:#F7F4EC;border:1px solid rgba(0,0,0,.08);display:flex;align-items:center;justify-content:center;font-family:Urbanist,sans-serif;font-weight:800;font-size:15px;letter-spacing:-.04em;flex:none}
.lic .nm{font-weight:600;font-size:14px}
.lic .sub{font-size:12px;color:rgba(0,0,0,.6);line-height:1.35}
.lic .fol{color:#0A66C2;font-weight:600;font-size:15px;margin-left:auto;white-space:nowrap}
.lic .cap{margin:0 14px 10px;line-height:1.42}
.lic .cap.clamp{display:block;max-height:60px}
.lic .more{color:rgba(0,0,0,.6)}
.lic .tag,.lic .lnk{color:#0A66C2;font-weight:600}
.lic .bar{display:flex;justify-content:space-around;border-top:1px solid #E8E8E8;margin:6px 0 0;padding:8px 4px 10px;color:rgba(0,0,0,.6);font-size:12px;font-weight:600}
.lic .bar span{display:flex;flex-direction:column;align-items:center;gap:4px}
.lic .bar .ic{width:22px;height:22px}
.lic .vwrap{position:relative;aspect-ratio:4/5;background:#000;overflow:hidden}
.lic .vwrap video{width:100%;height:100%;object-fit:cover}
.lic .dur{position:absolute;left:10px;bottom:10px;background:rgba(0,0,0,.65);color:#fff;font-size:12px;font-weight:600;padding:3px 7px;border-radius:4px}
/* Reels (IG + FB) */
.reel{position:relative;aspect-ratio:9/16;background:#000;border-radius:26px;overflow:hidden;color:#fff;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;font-size:14px;box-shadow:0 30px 60px -30px rgba(22,59,55,.7),0 0 0 7px #10201E}
.reel video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.reel .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0,rgba(0,0,0,0) 14%,rgba(0,0,0,0) 62%,rgba(0,0,0,.6) 100%);pointer-events:none}
.reel .tb{position:absolute;left:16px;right:16px;top:16px;display:flex;align-items:center;justify-content:space-between;font-weight:700;font-size:21px;text-shadow:0 1px 4px rgba(0,0,0,.4)}
.reel .rail{position:absolute;right:10px;bottom:22px;display:flex;flex-direction:column;align-items:center;gap:18px;font-size:12px;font-weight:600;text-shadow:0 1px 3px rgba(0,0,0,.5)}
.reel .rail span{display:flex;flex-direction:column;align-items:center;gap:4px}
.reel .rail .ic{width:27px;height:27px;filter:drop-shadow(0 1px 2px rgba(0,0,0,.4))}
.reel .aud{width:28px;height:28px;border-radius:7px;border:2px solid #fff;background:#F7F4EC;color:#1A1A18;display:flex;align-items:center;justify-content:center;font-family:Urbanist;font-weight:800;font-size:9px}
.reel .bot{position:absolute;left:14px;right:62px;bottom:20px;text-shadow:0 1px 3px rgba(0,0,0,.5)}
.reel .who{display:flex;align-items:center;gap:9px;font-weight:600;font-size:14px}
.reel .fbtn{border:1.5px solid rgba(255,255,255,.85);border-radius:8px;padding:3px 10px;font-size:13px;font-weight:600}
.reel .cap{margin-top:9px;line-height:1.34;max-height:9.5em;overflow:auto}
.reel .cap.clamp{-webkit-line-clamp:1;overflow:hidden}
.reel.fbr .cap.clamp{-webkit-line-clamp:2}
.reel .more{display:none}.reel .cap.clamp{cursor:pointer}
.reel .cap.clamp+.more{display:inline}
.reel .song{margin-top:9px;font-size:13px;display:flex;align-items:center;gap:6px;opacity:.95}
.reel .tag,.reel .lnk{font-weight:600}
.snd{position:absolute;right:14px;top:56px;width:34px;height:34px;border-radius:50%;background:rgba(0,0,0,.45);display:flex;align-items:center;justify-content:center;z-index:3}
.snd svg{width:18px;height:18px}
.reel .tap{position:absolute;inset:0;z-index:1}
.reel .bot,.reel .rail,.reel .tb{z-index:2}
/* ── present mode ── */
body.present .top .in>*:not(.seg):not(.pbtn):not(.logo){display:none}
body.present .hero,body.present .cal,body.present footer{display:none}
body.present{background:#E9E2D2}
body.present .post{height:calc(100vh - 66px);scroll-margin-top:66px;display:flex;flex-direction:column;justify-content:center;padding:24px 0 30px;border:0;scroll-snap-align:start}
html.snap{scroll-snap-type:y mandatory;scroll-padding-top:66px}
body.present .ph{margin-bottom:18px}
body.present .row{gap:40px}
.hint{transition:opacity .6s;display:none;position:fixed;bottom:18px;left:50%;transform:translateX(-50%);background:var(--green);color:var(--cream);font-weight:700;font-size:13px;padding:9px 16px;border-radius:999px;z-index:60;opacity:.9}
body.present .hint{display:block}
footer{padding:30px 0 60px;color:var(--muted);font-size:14px;font-weight:600;text-align:center}
@media (max-width:900px){.cal{grid-template-columns:1fr 1fr}.hero h1{font-size:44px}}
</style></head>
<body data-plat="all" data-type="all">
<div class="top"><div class="in">
  <div class="logo">penc__GLYPH__</div>
  <div class="ttl"><b>Organic social preview</b>Facebook · Instagram · LinkedIn</div>
  <div class="sp"></div>
  <div class="seg" id="plat">
    <button data-v="all" class="on">All 3</button>
    <button data-v="fb"><span class="dot d-fb"></span>Facebook</button>
    <button data-v="ig"><span class="dot d-ig"></span>Instagram</button>
    <button data-v="li"><span class="dot d-li"></span>LinkedIn</button>
  </div>
  <div class="seg" id="type">
    <button data-v="all" class="on">All</button><button data-v="Static">Posts</button><button data-v="Reel">Reels</button>
  </div>
  <button class="pbtn" id="present">▶ Present</button>
</div></div>

<div class="wrap">
  <div class="hero">
    <div><h1>Pencl social, <span class="acc">as it will post.</span></h1></div>
    <div class="stats"><div class="stat"><b>__NSTAT__</b><span>Posts</span></div><div class="stat"><b>__NREEL__</b><span>Reels</span></div><div class="stat"><b>3</b><span>Platforms</span></div></div>
  </div>

  <div id="posts"></div>
  <footer>Pencl · penclit.com · Preview only. Feed layouts are simplified, and real feeds may differ slightly by device and app version.</footer>
</div>
<div class="hint">← → or ↑ ↓ to move between posts · Esc to exit</div>

<script>
const DATA = __DATA__;
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
function fmt(t, links){
  let h = esc(t).replace(/(^|\s)(#[A-Za-z0-9_]+)/g,'$1<span class="tag">$2</span>');
  if(links) h = h.replace(/(https?:\/\/[^\s<]+|\bpenclit\.com\b)(?![^<]*<\/span>)/g,'<span class="lnk">$1</span>');
  return h;
}
const I = {
 globe:'<svg viewBox="0 0 16 16" width="12" height="12"><circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M1.5 8h13M8 1.5c2 2 2 11 0 13M8 1.5c-2 2-2 11 0 13" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>',
 dots:'<svg viewBox="0 0 24 24" class="ic" style="width:20px;height:20px"><circle cx="5" cy="12" r="1.8" fill="currentColor"/><circle cx="12" cy="12" r="1.8" fill="currentColor"/><circle cx="19" cy="12" r="1.8" fill="currentColor"/></svg>',
 thumb:'<svg viewBox="0 0 24 24" class="ic"><path d="M7 10v10H4V10h3zm2 10h8.2a2 2 0 0 0 2-1.6l1.3-6.4A2 2 0 0 0 18.5 9.6H14l.8-3.9A1.7 1.7 0 0 0 13.1 3.7L9 10z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>',
 cmt:'<svg viewBox="0 0 24 24" class="ic"><path d="M12 3.5c-4.8 0-8.5 3.4-8.5 7.6 0 2.3 1.1 4.4 3 5.8V21l3.6-2.2c.6.1 1.2.2 1.9.2 4.8 0 8.5-3.4 8.5-7.6S16.8 3.5 12 3.5z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>',
 share:'<svg viewBox="0 0 24 24" class="ic"><path d="M13.5 5v4C7 9.5 4 13.5 3.5 19c2-3 5-4.5 10-4.5V19l7-7-7-7z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>',
 heart:'<svg viewBox="0 0 24 24" class="ic"><path d="M12 20.5s-8-4.7-8-10.6A4.6 4.6 0 0 1 12 6.8a4.6 4.6 0 0 1 8 3.1c0 5.9-8 10.6-8 10.6z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></svg>',
 plane:'<svg viewBox="0 0 24 24" class="ic"><path d="M21.5 3 10.2 13.8M21.5 3l-7.2 18-4.1-7.2L3 9.7 21.5 3z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></svg>',
 save:'<svg viewBox="0 0 24 24" class="ic"><path d="M6 3.5h12v17l-6-5.2-6 5.2z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></svg>',
 bubble:'<svg viewBox="0 0 24 24" class="ic"><path d="M20.6 16.4A9 9 0 1 0 17 20l4 1.2-.4-4.8z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></svg>',
 repost:'<svg viewBox="0 0 24 24" class="ic"><path d="M17 3.5l3 3-3 3M20 6.5H8a4 4 0 0 0-4 4V12M7 20.5l-3-3 3-3M4 17.5h12a4 4 0 0 0 4-4V12" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 send:'<svg viewBox="0 0 24 24" class="ic"><path d="M21 3 3 10.5l7 3 3 7.5L21 3zM10 13.5 21 3" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>',
 cam:'<svg viewBox="0 0 24 24" class="ic"><rect x="3" y="6.5" width="18" height="13" rx="3.5" fill="none" stroke="currentColor" stroke-width="1.9"/><circle cx="12" cy="13" r="3.6" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M8.5 6.5 10 4h4l1.5 2.5" fill="none" stroke="currentColor" stroke-width="1.9"/></svg>',
 search:'<svg viewBox="0 0 24 24" class="ic"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
 note:'<svg viewBox="0 0 24 24" width="13" height="13"><path d="M9 18V5l11-2v13" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="6.5" cy="18" r="2.5" fill="currentColor"/><circle cx="17.5" cy="16" r="2.5" fill="currentColor"/></svg>',
 mute:'<svg viewBox="0 0 24 24"><path d="M4 9h4l5-4v14l-5-4H4z" fill="#fff"/><path d="M17 9l5 6M22 9l-5 6" stroke="#fff" stroke-width="2" stroke-linecap="round"/></svg>',
 loud:'<svg viewBox="0 0 24 24"><path d="M4 9h4l5-4v14l-5-4H4z" fill="#fff"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/></svg>'
};
const AV = (s,f) => `<div class="av" style="width:${s}px;height:${s}px;font-size:${f}px">penc<span style="color:#E2912F">!</span></div>`;
const cap = (cls, html, moreTxt) => `<div class="cap clamp ${cls}">${html}<button class="more">${moreTxt}</button></div>`;
const vid = (p, extra='') => `<video src="${p.src}" poster="${p.poster}" muted loop playsinline preload="none" ${extra}></video>`;

function fb(p){
  const media = p.kind==='reel' ? null : `<div class="media"><img src="${p.src}" loading="lazy" alt=""></div>`;
  if(p.kind==='reel') return `<div class="reel fbr">${vid(p)}<div class="tap"></div><div class="shade"></div>
    <div class="tb"><span>Reels</span><span style="display:flex;gap:16px">${I.search}${I.cam}</span></div>
    <button class="snd">${I.mute}</button>
    <div class="rail"><span>${I.thumb}Like</span><span>${I.cmt}Comment</span><span>${I.share}Share</span><span>${I.dots}</span></div>
    <div class="bot"><div class="who">${AV(32,10)}<span>Pencl</span><span>·</span><span>Follow</span></div>
      ${cap('', fmt(p.caption,true), 'See more')}
      <div class="song">${I.note}<span>Pencl · Original audio</span></div></div></div>`;
  return `<div class="card fbc"><div class="hd">${AV(40,12)}<div style="flex:1"><div class="nm">Pencl</div><div class="mt">${p.long} · ${I.globe}</div></div>
    <span style="color:#65676B;display:flex;gap:14px;align-items:center">${I.dots}<span style="font-size:20px">✕</span></span></div>
    ${cap('', fmt(p.caption,true), '… See more')}${media}
    <div class="bar"><span>${I.thumb}Like</span><span>${I.cmt}Comment</span><span>${I.share}Share</span></div></div>`;
}
function ig(p){
  if(p.kind==='reel') return `<div class="reel igr">${vid(p)}<div class="tap"></div><div class="shade"></div>
    <div class="tb"><span>Reels</span><span>${I.cam}</span></div>
    <button class="snd">${I.mute}</button>
    <div class="rail"><span>${I.heart}</span><span>${I.bubble}</span><span>${I.plane}</span><span>${I.dots}</span><span class="aud">penc!</span></div>
    <div class="bot"><div class="who">${AV(32,10)}<span>getpencl</span><span class="fbtn">Follow</span></div>
      ${cap('', fmt(p.caption,false), '… more')}
      <div class="song">${I.note}<span>getpencl · Original audio</span></div></div></div>`;
  return `<div class="card igc"><div class="hd">${AV(34,10)}<div style="flex:1;display:flex;gap:6px;align-items:center"><span class="nm">getpencl</span><span style="color:#737373">•</span><span class="fl">Follow</span></div>${I.dots}</div>
    <div class="media"><img src="${p.src}" loading="lazy" alt=""></div>
    <div class="acts">${I.heart}${I.bubble}${I.plane}<span style="flex:1"></span>${I.save}</div>
    ${cap('', '<b>getpencl</b> '+fmt(p.caption,false), '… more')}
    <div class="when">${p.long}</div></div>`;
}
function li(p){
  const media = p.kind==='reel'
    ? `<div class="vwrap">${vid(p)}<div class="tap" style="position:absolute;inset:0"></div><button class="snd" style="top:12px">${I.mute}</button><span class="dur">${p.dur}</span></div>`
    : `<div class="media"><img src="${p.src}" loading="lazy" alt=""></div>`;
  return `<div class="card lic"><div class="hd"><div class="lg">penc<span style="color:#E2912F">!</span></div>
    <div><div class="nm">Pencl</div><div class="sub">The Developer's Feasibility Engine</div><div class="sub" style="display:flex;align-items:center;gap:4px">1h • ${I.globe}</div></div>
    <span class="fol">+ Follow</span></div>
    ${cap('', fmt(p.caption,true), '…more')}${media}
    <div class="bar"><span>${I.thumb}Like</span><span>${I.cmt}Comment</span><span>${I.repost}Repost</span><span>${I.send}Send</span></div></div>`;
}

const posts = document.getElementById('posts');
const vers = p => p.vers && p.vers.length > 1 ? `<div class="vers"><div class="seg vseg">${p.vers.map((v,k) => `<button data-src="${v.src}" class="${k?'':'on'}">${v.label}</button>`).join('')}</div>${p.note?`<div class="vnote">${p.note}</div>`:''}</div>` : '';

posts.innerHTML = DATA.filter(p=>p.kind!=='pending').map(p => `
<section class="post" id="${p.id}" data-type="${p.type}">
  <div class="ph"><div class="date"><small>${p.dow}</small><b>${p.day}</b><i>${p.mon}</i></div>
    <div><h2>${p.theme}</h2><div class="chips"><span class="chip t-${p.type}">${p.type==='Reel'?'Reel · '+p.dur:'Static post · 4:5'}</span><span class="chip">${p.funnel}</span>${p.vers&&p.vers.length>1?'<span class="chip t-ver">2 versions · music only</span>':''}</div></div>${vers(p)}</div>
  <div class="row">
    <div class="col fb"><div class="plab"><span class="dot d-fb"></span>Facebook <em>${p.kind==='reel'?'Reels':'Feed'}</em></div>${fb(p)}</div>
    <div class="col ig"><div class="plab"><span class="dot d-ig"></span>Instagram <em>${p.kind==='reel'?'Reels':'Feed'}</em></div>${ig(p)}</div>
    <div class="col li"><div class="plab"><span class="dot d-li"></span>LinkedIn <em>Feed</em></div>${li(p)}</div>
  </div>
</section>`).join('');

/* captions: hide "more" when the text fits, expand on click */
function fitMore(){ document.querySelectorAll('.cap').forEach(c => {
  const m = c.querySelector('.more'); if(!m || !c.classList.contains('clamp')) return;
  m.style.display = c.scrollHeight > c.clientHeight + 2 ? '' : 'none';
});}
document.addEventListener('click', e => {
  const vb = e.target.closest('.vseg button'); if(vb){ const sec = vb.closest('.post');
    vb.parentElement.querySelectorAll('button').forEach(x => x.classList.toggle('on', x===vb));
    sec.querySelectorAll('video').forEach(v => { const play = !v.paused; v.src = vb.dataset.src; v.load(); if(play) v.play().catch(()=>{}); });
    return; }
  const m = e.target.closest('.more'); if(m){ const c = m.parentElement; c.classList.remove('clamp'); m.remove(); e.stopPropagation(); return; }
  const rc = e.target.closest('.reel .cap.clamp'); if(rc){ rc.classList.remove('clamp'); return; }
  const t = e.target.closest('.tap,.snd'); if(t){
    const box = t.closest('.reel,.vwrap'), v = box.querySelector('video'), s = box.querySelector('.snd');
    document.querySelectorAll('video').forEach(o => { if(o!==v){ o.muted = true; const ss=o.parentElement.querySelector('.snd'); if(ss) ss.innerHTML = I.mute; }});
    v.muted = !v.muted; if(v.paused) v.play(); s.innerHTML = v.muted ? I.mute : I.loud;
  }
});
/* play reels only while on screen */
const io = new IntersectionObserver(es => es.forEach(e => { const v = e.target;
  if(e.isIntersecting){ v.preload='auto'; v.play().catch(()=>{}); } else { v.pause(); } }), {threshold:.45});
document.querySelectorAll('video').forEach(v => io.observe(v));
/* toggles */
function seg(id, attr){ const s = document.getElementById(id); s.addEventListener('click', e => { const b = e.target.closest('button'); if(!b) return;
  s.querySelectorAll('button').forEach(x => x.classList.toggle('on', x===b)); document.body.dataset[attr] = b.dataset.v; setTimeout(fitMore, 30); }); }
seg('plat','plat'); seg('type','type');
/* present mode */
const pb = document.getElementById('present');
function fit(on){ document.querySelectorAll('.post').forEach(s => { const r = s.querySelector('.row'); r.style.zoom = 1; if(!on) return;
  const avail = innerHeight - 66 - s.querySelector('.ph').offsetHeight - 70; r.style.zoom = Math.min(1, avail / r.offsetHeight).toFixed(3); }); }
let hintT; function present(on){ document.body.classList.toggle('present', on); fit(on); const h = document.querySelector('.hint'); h.style.opacity = .9; clearTimeout(hintT); hintT = setTimeout(() => h.style.opacity = 0, 3500);  pb.textContent = on ? '✕ Exit' : '▶ Present';
  if(on){ const f = [...document.querySelectorAll('.post')].find(x => x.offsetParent && x.getBoundingClientRect().bottom > 120); f && window.scrollTo({top: f.offsetTop - 66}); } setTimeout(fitMore, 50); }
pb.onclick = () => present(!document.body.classList.contains('present'));
document.addEventListener('keydown', e => {
  if(!document.body.classList.contains('present')) return;
  if(e.key==='Escape') return present(false);
  const dir = ['ArrowRight','ArrowDown','PageDown',' '].includes(e.key) ? 1 : ['ArrowLeft','ArrowUp','PageUp'].includes(e.key) ? -1 : 0; if(!dir) return;
  e.preventDefault();
  const vis = [...document.querySelectorAll('.post')].filter(x => x.offsetParent);
  let i = vis.reduce((b, x, k) => Math.abs(x.offsetTop - 66 - scrollY) < Math.abs(vis[b].offsetTop - 66 - scrollY) ? k : b, 0);
  i = Math.min(vis.length - 1, Math.max(0, i + dir)); window.scrollTo({top: vis[i].offsetTop - 66, behavior: 'smooth'});
});
window.addEventListener('resize', () => fit(document.body.classList.contains('present')));
window.addEventListener('load', () => { fitMore(); if(location.hash){ const t = document.querySelector(location.hash); t && t.scrollIntoView(); } }); fitMore();
</script>
</body></html>"""


html = (HTML.replace("__GLYPH__", GLYPH)
        .replace("__DATA__", json.dumps(items, ensure_ascii=False))

        .replace("__NSTAT__", str(sum(i["kind"] == "static" for i in items)))
        .replace("__NREEL__", str(sum(i["kind"] == "reel" for i in items))))
OUT.write_text(html, encoding="utf-8")
print("wrote", OUT, f"({len(items)} calendar rows, {sum(i['kind']!='pending' for i in items)} previews)")
