# -*- coding: utf-8 -*-
"""Redesigns of the three designer statics (same copy), in the Pencl brand system.
usage: python redesigns.py [R1 R2 R3]
"""
import math, random, subprocess, shutil, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from social import CSS, A, brand, acc, pencil, doc, CREAM, SAND, GREEN, DARK, INK, COPPER, COPPER2, LCOPPER, ORANGE, RED  # noqa

OUT = HERE.parent / "Designer_Redesigns"
TMP = HERE / "html"

EXTRA = """
.bar{position:absolute;left:84px;right:84px;bottom:66px;display:flex;align-items:center;justify-content:space-between;z-index:6}
.bar .url{font-weight:800;color:#1F4F49;letter-spacing:.02em;font-size:28px}
.lt .bar .url{color:#E3B67F}
.cta{display:inline-flex;align-items:center;gap:18px;border-radius:999px;font-weight:800;font-size:30px;letter-spacing:.01em;padding:14px 14px 14px 36px;background:#E2912F;color:#fff;box-shadow:0 18px 34px -16px rgba(156,102,49,.7)}
.cta .ar{width:58px;height:58px;border-radius:50%;background:#fff;color:#E2912F;display:flex;align-items:center;justify-content:center;font-size:32px}
.hl{color:#E2912F}
"""


def page(inner, cls=""):
    return doc(inner, cls).replace("</style>", EXTRA + "</style>", 1)


def bar(cta, url="penclit.com", arrow="→"):
    return f'<div class="bar"><span class="cta">{cta}<span class="ar">{arrow}</span></span><span class="url">{url}</span></div>'


# ───────────────────────── R1 · Before purchasing acres of land, check these 4 things ─────────────────────────
PARCEL = [(150, 120), (700, 90), (770, 520), (570, 665), (118, 645)]


def inside(p, poly=PARCEL):
    x, y = p
    c = False
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % len(poly)]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def creek(x):
    return 40 + 0.00075 * x * x


def site_map():
    W, H = 900, 800
    rnd = random.Random(4)
    s = [f'<svg id="map" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="display:block;overflow:visible">']
    s.append('<defs><pattern id="hatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             '<rect width="14" height="14" fill="#BFD6DC"/><line x1="0" y1="0" x2="0" y2="14" stroke="#7FA9B6" stroke-width="5"/></pattern>'
             f'<clipPath id="pc"><polygon points="{" ".join(f"{x},{y}" for x, y in PARCEL)}"/></clipPath>'
             '<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="16" stdDeviation="16" flood-color="#163B37" flood-opacity=".28"/></filter></defs>')
    # ground
    s.append(f'<rect x="-60" y="-60" width="{W+120}" height="{H+120}" rx="40" fill="#EAE4D3"/>')
    for x, y, w, h, c in [(-40, 300, 150, 380, "#DDE3CF"), (-40, -40, 170, 140, "#E2DFC9"), (800, 40, 140, 230, "#DDE3CF"),
                          (810, 560, 130, 200, "#E2DFC9"), (600, 740, 260, 80, "#DDE3CF"), (40, 740, 340, 80, "#E2DFC9")]:
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{c}"/>')
    # roads: county road (bottom) + side road (right)
    s.append(f'<rect x="-60" y="704" width="{W+120}" height="34" fill="#CFC8B8"/>'
             f'<line x1="-60" y1="721" x2="{W+60}" y2="721" stroke="#F7F4EC" stroke-width="3" stroke-dasharray="18 14"/>'
             '<rect x="840" y="-60" width="26" height="764" fill="#D8D1C2"/>')
    # flood band + creek (everywhere, faint)
    pts = " ".join(f"{x},{creek(x):.1f}" for x in range(-60, 961, 20))
    s.append(f'<polyline points="{pts}" fill="none" stroke="#CFE0E4" stroke-width="170" stroke-linejoin="round" opacity=".75"/>')
    # parcel
    poly = " ".join(f"{x},{y}" for x, y in PARCEL)
    s.append(f'<polygon points="{poly}" fill="#F4EEDF" filter="url(#sh)"/>')
    s.append(f'<g clip-path="url(#pc)"><polyline points="{pts}" fill="none" stroke="url(#hatch)" stroke-width="170" stroke-linejoin="round" opacity=".95"/></g>')
    s.append(f'<polyline points="{pts}" fill="none" stroke="#5E8FA8" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>')
    # internal streets
    streets = [330, 460, 590]
    g = []
    for y in streets:
        x0 = 150 - 32 * (y - 120) / 525 + 18
        xe = min(math.sqrt(max(0, (y - 92 - 40) / 0.00075)), 760)
        g.append(f'<rect x="{x0:.0f}" y="{y-11}" width="{xe-x0:.0f}" height="22" rx="11" fill="#9A9385"/>')
    g.append('<rect x="409" y="262" width="22" height="476" fill="#9A9385"/><circle cx="420" cy="262" r="24" fill="#9A9385"/>')
    s.append(f'<g clip-path="url(#pc)">{"".join(g)}</g><rect x="409" y="640" width="22" height="70" fill="#9A9385"/>')
    # lots
    lots = 0
    L = []
    for y in streets:
        for y0 in (y - 11 - 50, y + 13):
            for x0 in range(110, 800, 30):
                if abs(x0 + 13 - 420) < 28:
                    continue
                cs = [(x0, y0), (x0 + 26, y0), (x0, y0 + 46), (x0 + 26, y0 + 46)]
                if not all(inside((cx, cy)) for cx, cy in [(cx + (6 if cx == x0 else -6), cy + (6 if cy == y0 else -6)) for cx, cy in cs]):
                    continue
                if any(cy < creek(cx) + 95 for cx, cy in cs):
                    continue
                if 560 <= x0 <= 650 and 400 <= y0 <= 450:
                    continue
                lots += 1
                L.append(f'<rect x="{x0}" y="{y0}" width="26" height="46" rx="3" fill="#F2D7AE" stroke="#C4884F" stroke-width="2"/>')
    s.extend(L)
    # park, pond, trees
    s.append('<rect x="562" y="398" width="112" height="51" rx="8" fill="#A9C79B"/>'
             '<ellipse cx="330" cy="214" rx="64" ry="34" fill="#9CC3CF" stroke="#5E8FA8" stroke-width="3"/>')
    for _ in range(70):
        x, y = rnd.randint(-40, 940), rnd.randint(-40, 840)
        if inside((x, y), [(p[0] + (0 if True else 0), p[1]) for p in PARCEL]) or 690 < y < 750 or 830 < x < 880:
            continue
        r = rnd.choice([10, 13, 16])
        s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{rnd.choice(["#7FA57A", "#94B38A", "#6E9670"])}" opacity=".85"/>')
    # parcel outline + zoning tag
    s.append(f'<polygon points="{poly}" fill="none" stroke="#9C6631" stroke-width="6" stroke-linejoin="round"/>')
    s.append('<g transform="translate(150,222)"><rect width="128" height="40" rx="8" fill="#1F4F49"/>'
             '<text x="64" y="28" text-anchor="middle" font-family="Urbanist" font-weight="800" font-size="22" fill="#E3B67F" letter-spacing="2">ZONE R-1</text></g>')
    # anchors (invisible) for 2D callouts
    for i, (x, y) in enumerate([(214, 196), (640, 236), (330, 525), (420, 721)], 1):
        s.append(f'<circle id="a{i}" cx="{x}" cy="{y}" r="1" fill="none"/>')
    s.append('</svg>')
    return "".join(s), lots


def R1():
    svg, lots = site_map()
    labels = [("1", "Zoning", "l", 520), ("2", "Flood zones", "r", 470), ("3", "Lot count", "l", 960), ("4", "Road access", "r", 1010)]
    pills = "".join(
        f'<div id="p{n}" class="abs" style="{"left:60px" if side=="l" else "right:60px"};top:{top}px;display:flex;align-items:center;gap:14px;'
        f'background:#fff;border-radius:999px;padding:10px 30px 10px 10px;box-shadow:0 18px 40px -22px rgba(22,59,55,.55);z-index:4">'
        f'<span style="width:52px;height:52px;border-radius:50%;background:#1F4F49;color:#E3B67F;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:26px">{n}</span>'
        f'<span style="font-weight:800;font-size:32px;color:#1F4F49;letter-spacing:-.01em">{t}</span></div>'
        for n, t, side, top in labels)
    js = """
<script>
(function(){
 const ov=document.getElementById('ov'); let o='';
 for(let i=1;i<=4;i++){
  const a=document.getElementById('a'+i).getBoundingClientRect(), p=document.getElementById('p'+i).getBoundingClientRect();
  const ax=a.left+a.width/2, ay=a.top+a.height/2;
  const left=p.left<540; const px=left?p.right-4:p.left+4, py=p.top+p.height/2;
  o+=`<path d="M${px} ${py} L${px+(left?40:-40)} ${py} L${ax} ${ay}" fill="none" stroke="#1F4F49" stroke-width="3.5" stroke-dasharray="2 9" stroke-linecap="round"/>`;
  o+=`<circle cx="${ax}" cy="${ay}" r="30" fill="#E2912F" opacity=".22"/><circle cx="${ax}" cy="${ay}" r="17" fill="#fff"/>`;
  o+=`<circle cx="${ax}" cy="${ay}" r="13" fill="#E2912F"/><text x="${ax}" y="${ay+6}" text-anchor="middle" font-family="Urbanist" font-weight="800" font-size="17" fill="#fff">${i}</text>`;
 }
 ov.innerHTML=o;
})();
</script>"""
    inner = ('<div class="abs" style="inset:0;background:radial-gradient(ellipse 80% 60% at 50% 62%,#FBF8F1 0,#F7F4EC 55%,#EFE9DC 100%)"></div>'
             + brand() +
             '<div class="abs" style="left:84px;right:84px;top:170px">'
             '<div style="font-size:46px;font-weight:700;color:#1F4F49;letter-spacing:-.02em">Before purchasing acres of land,</div>'
             f'<h1 style="font-size:90px;margin-top:6px;color:#1F4F49;white-space:nowrap">Check these <span class="hl">4 things.</span></h1></div>'
             '<div class="abs" style="left:90px;top:330px;width:900px;height:800px;transform:perspective(2400px) rotateX(52deg) rotateZ(-32deg) scale(.98);transform-origin:50% 50%">'
             + svg + '</div>'
             '<svg id="ov" class="abs" style="left:0;top:0;z-index:3;overflow:visible" width="1080" height="1350"></svg>'
             + pills + bar("Put the pencil to it") + js)
    return page(inner)


# ───────────────────────── R2 · Things only land developers understand ─────────────────────────
def R2():
    tick = ('<svg width="58" height="50" viewBox="0 0 58 50" style="flex:none"><path d="M5 27 C 12 31, 17 38, 21 44 C 29 26, 40 13, 54 4" '
            'fill="none" stroke="#E2912F" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    items = ["Net developable acreage", "Loan carry", "Lot yield", "Contingency"]
    rows = "".join(
        f'<div style="height:92px;display:flex;align-items:flex-end;padding-bottom:12px;gap:26px;padding-left:34px">'
        f'{tick}<span style="font-size:48px;font-weight:700;color:#1F4F49;letter-spacing:-.015em;line-height:1">{t}</span></div>'
        for t in items)
    rows += ('<div style="height:92px;display:flex;align-items:flex-end;padding-bottom:12px;gap:26px;padding-left:34px">'
             '<span style="width:58px;height:50px;border:5px dashed #E2912F;border-radius:12px;flex:none;opacity:.8"></span>'
             '<span class="hand" style="font-size:48px;line-height:1">your turn…</span>'
             '<span style="display:inline-block;width:4px;height:52px;background:#1F4F49;margin-left:-8px"></span></div>')
    rings = "".join(f'<span style="width:30px;height:30px;border-radius:50%;background:#EFE9DC;box-shadow:inset 0 4px 0 rgba(0,0,0,.25)"></span>' for _ in range(11))
    pad = ('<div class="abs" style="left:110px;top:500px;width:860px;transform:rotate(-2.2deg);border-radius:24px;overflow:hidden;'
           'box-shadow:0 2px 0 rgba(26,26,24,.05),0 46px 80px -40px rgba(22,59,55,.6)">'
           f'<div style="height:78px;background:#1F4F49;display:flex;align-items:center;justify-content:space-evenly;padding:0 40px">{rings}</div>'
           '<div style="position:relative;background:#FFFDF8;padding:34px 40px 60px 70px;'
           'background-image:repeating-linear-gradient(180deg,transparent 0,transparent 125px,#D7E2DF 125px,#D7E2DF 127px,transparent 127px,transparent 219px);'
           'background-image:linear-gradient(90deg,transparent 98px,#E8B4A6 98px,#E8B4A6 101px,transparent 101px)">'
           '<div style="font-size:22px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:#9C6631;padding-left:34px;margin-bottom:4px">Field notes · the short list</div>'
           f'<div style="background:repeating-linear-gradient(180deg,transparent 0,transparent 90px,#D7E2DF 90px,#D7E2DF 92px)">{rows}</div></div></div>')
    inner = ('<div class="abs" style="inset:0;background:radial-gradient(ellipse 70% 50% at 80% 60%,#F6E3C6 0,#F7F4EC 55%,#F7F4EC 100%)"></div>'
             + brand() +
             '<div class="abs" style="left:84px;right:84px;top:170px">'
             f'<div class="acc" style="font-size:72px;line-height:1">Things only</div>'
             '<h1 style="font-size:100px;margin-top:10px;color:#1F4F49;line-height:.98">land developers<br><span class="hl">understand.</span></h1></div>'
             + pad + pencil(440, -24, "left:610px;top:1000px;z-index:4") +
             bar("Finish the list. We know you've got one", arrow="↓"))
    return page(inner)


# ───────────────────────── R3 · Maximum land offer ─────────────────────────
def R3():
    lo, hi, W = 1.30, 1.85, 812
    pos = lambda v: (v - lo) / (hi - lo) * W
    offer, mx = 1.5, 1.649478
    ticks = "".join(f'<div class="abs" style="left:{pos(v):.0f}px;top:74px;transform:translateX(-50%);font-size:20px;font-weight:700;color:#8A8578">${v:.1f}M</div>'
                    for v in (1.4, 1.6, 1.8))
    scale = (f'<div style="position:relative;height:104px;margin-top:30px">'
             f'<div class="abs" style="left:0;top:22px;width:{pos(mx):.0f}px;height:26px;border-radius:13px 0 0 13px;background:linear-gradient(90deg,#CFE3D6,#7FB79A)"></div>'
             f'<div class="abs" style="left:{pos(mx):.0f}px;top:22px;right:0;height:26px;border-radius:0 13px 13px 0;'
             'background:repeating-linear-gradient(-45deg,#F3D3C9 0,#F3D3C9 8px,#EAB7A8 8px,#EAB7A8 16px)"></div>'
             f'<div class="abs" style="left:{pos(mx)-3:.0f}px;top:6px;width:6px;height:58px;border-radius:3px;background:#E2912F"></div>'
             f'<div class="abs" style="left:{pos(offer)-20:.0f}px;top:15px;width:40px;height:40px;border-radius:50%;background:#1F4F49;border:6px solid #fff;box-shadow:0 6px 14px rgba(0,0,0,.25)"></div>'
             + ticks + '</div>'
             '<div style="display:flex;justify-content:space-between;font-size:22px;font-weight:700;margin-top:-6px">'
             '<span style="color:#1B6B4A">● Your offer · margin holds</span><span style="color:#A3392A">Past the max · margin erodes</span></div>')
    metric = lambda k, v, c="#F7F4EC": (f'<div style="flex:1;padding:0 22px;border-left:1px solid rgba(247,244,236,.16)">'
                                        f'<div style="font-size:30px;font-weight:800;color:{c};letter-spacing:-.01em">{v}</div>'
                                        f'<div style="font-size:18px;font-weight:600;color:rgba(247,244,236,.6);margin-top:4px">{k}</div></div>')
    app = ('<div class="abs" style="left:70px;right:70px;top:548px;border-radius:30px;overflow:hidden;background:#F7F4EC;color:#1A1A18;'
           'box-shadow:0 60px 90px -40px rgba(0,0,0,.6),0 0 0 10px rgba(247,244,236,.08)">'
           '<div style="background:#163B37;display:flex;align-items:center;padding:24px 18px 24px 28px">'
           '<div style="display:flex;align-items:center;gap:12px;padding-right:22px">'
           '<span class="pill" style="background:#2E7A5C;color:#E9FFF4;font-size:20px;padding:8px 12px">GO</span>'
           '<span style="font-size:42px;font-weight:800;color:#F7F4EC">90</span><span style="font-size:18px;color:rgba(247,244,236,.6);font-weight:600;margin-top:12px">of 100</span></div>'
           + metric("Net profit", "$1,424,125") + metric("Net margin", "11.4%", "#7FD3A8") + metric("Max land @ target", "$1,649,478", "#E3B67F") + '</div>'
           '<div style="padding:32px 50px 34px">'
           '<div style="display:flex;align-items:center;gap:16px"><span style="width:44px;height:44px;border-radius:50%;border:3px solid #9C6631;color:#9C6631;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px">1</span>'
           '<div><div style="font-size:30px;font-weight:800">Deal basics</div><div style="font-size:20px;color:#8A8578;font-weight:600">What you\'re buying and what it sells for</div></div></div>'
           '<div style="font-size:26px;font-weight:700;margin-top:26px;color:#57524A">Land acquisition ($)</div>'
           '<div style="margin-top:12px;background:#fff;border:3px solid #C4884F;border-radius:20px;padding:16px 30px;font-size:54px;font-weight:700;font-variant-numeric:tabular-nums;'
           'box-shadow:0 0 0 8px rgba(226,145,47,.14);display:flex;align-items:center">$1,500,000.00<span style="width:4px;height:56px;background:#E2912F;margin-left:8px"></span></div>'
           '<div style="font-size:30px;margin-top:22px;color:#9C6631;font-weight:600">Max recommended offer: <b style="font-weight:800">$1,649,478</b> <span style="color:#8A8578">(holds 10% margin)</span></div>'
           + scale + '</div></div>')
    grid = ('<div class="abs" style="inset:0;opacity:.07;background-image:linear-gradient(#F7F4EC 1px,transparent 1px),linear-gradient(90deg,#F7F4EC 1px,transparent 1px);'
            'background-size:60px 60px;-webkit-mask-image:radial-gradient(ellipse 70% 50% at 50% 30%,#000,transparent)"></div>')
    inner = ('<div class="abs" style="inset:0;background:radial-gradient(ellipse 90% 60% at 50% 15%,#2A6A62 0,#1F4F49 45%,#163B37 100%)"></div>' + grid
             + brand(True) +
             '<div class="abs" style="left:84px;right:84px;top:165px">'
             '<div style="font-size:44px;font-weight:700;color:#F7F4EC">How knowing your</div>'
             '<div style="margin-top:6px;font-family:Newsreader,Georgia,serif;font-style:italic;font-size:98px;line-height:1.02;white-space:nowrap;color:#E3B67F;letter-spacing:-.01em;position:relative;display:inline-block">'
             'Maximum Land Offer<svg class="abs" style="left:0;bottom:-14px;width:100%;height:22px" viewBox="0 0 600 22" preserveAspectRatio="none"><path d="M4 14 C 160 4, 380 4, 596 12" fill="none" stroke="#E2912F" stroke-width="7" stroke-linecap="round"/></svg></div>'
             '<div style="font-size:42px;font-weight:700;color:#F7F4EC;margin-top:30px;line-height:1.15">can prevent you from approaching<br>a project wrong.</div></div>'
             + app +
             '<div class="abs" style="left:84px;right:84px;bottom:62px;display:flex;align-items:center;justify-content:space-between;border-top:2px solid rgba(247,244,236,.18);padding-top:26px">'
             '<span style="font-size:28px;font-weight:600;color:rgba(247,244,236,.88)">Check your max land offer before you commit.</span>'
             '<span style="font-size:28px;font-weight:800;color:#E3B67F">penclit.com</span></div>')
    return page(inner, "lt")


POSTS = {
    "R1": ("R1_Before-Buying-Land_Check-These-4-Things", R1),
    "R2": ("R2_Things-Only-Land-Developers-Understand", R2),
    "R3": ("R3_Know-Your-Maximum-Land-Offer", R3),
}


def render(key):
    import tools
    name, fn = POSTS[key]
    TMP.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    h = TMP / f"{name}.html"
    h.write_text(fn(), encoding="utf-8")
    out = OUT / f"{name}.png"
    prof = TMP / f"prof_{key}"
    subprocess.run([tools.browser(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                    "--allow-file-access-from-files", f"--user-data-dir={prof}", "--virtual-time-budget=6000",
                    "--force-device-scale-factor=1", f"--screenshot={out}", "--window-size=1080,1350", h.as_uri()],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    shutil.rmtree(prof, ignore_errors=True)
    return out, out.exists()


if __name__ == "__main__":
    keys = sys.argv[1:] or list(POSTS)
    with ThreadPoolExecutor(3) as ex:
        for out, ok in ex.map(render, keys):
            print(("OK  " if ok else "FAIL") + " " + out.name)
