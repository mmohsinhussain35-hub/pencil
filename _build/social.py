# -*- coding: utf-8 -*-
"""Pencl brand-page organic statics: one 1080x1350 (4:5) design per post, used on LinkedIn, Facebook and Instagram.
usage: python social.py            -> render all
       python social.py P1 P4      -> render some
"""
import random, subprocess, shutil, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
A = (ROOT / "_assets").as_uri()
OUT = ROOT
TMP = HERE / "html"

# brand palette (penclit.com)
CREAM, SAND, GREEN, DARK, INK = "#F7F4EC", "#EFE9DC", "#1F4F49", "#163B37", "#1A1A18"
COPPER, COPPER2, LCOPPER, ORANGE, RED = "#9C6631", "#C4884F", "#E3B67F", "#E2912F", "#B5452F"

CSS = """
@font-face{font-family:Urbanist;src:url('{A}/urbanist.woff2') format('woff2');font-weight:100 900}
@font-face{font-family:Newsreader;font-style:italic;src:url('{A}/newsreader-italic.woff2') format('woff2')}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;background:#F7F4EC;overflow:hidden}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Urbanist,'Segoe UI',sans-serif;color:#1A1A18;background:#F7F4EC}
.s.lt{color:#F7F4EC}.s.green{background:#1F4F49;color:#F7F4EC}.s.dark{background:#163B37;color:#F7F4EC}.s.sand{background:#EFE9DC}
.abs{position:absolute}
.acc{font-family:Newsreader,Georgia,serif;font-style:italic;font-weight:400;color:#9C6631;letter-spacing:-.005em}
.lt .acc{color:#E3B67F}
.brand{position:absolute;top:66px;left:84px;display:flex;align-items:flex-end;font-weight:700;font-size:46px;letter-spacing:-.03em;line-height:1;z-index:5}
.brand svg{height:54px;width:auto;margin-left:1px;margin-bottom:-2px}
.eyebrow{font-size:25px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:#9C6631;display:flex;align-items:center;gap:14px}
.eyebrow:before{content:'';width:12px;height:12px;border-radius:50%;background:#E2912F;display:inline-block}
.lt .eyebrow{color:#E3B67F}
h1{font-weight:800;letter-spacing:-.03em;line-height:1.0}
.foot{position:absolute;left:84px;right:84px;bottom:58px;display:flex;align-items:center;justify-content:space-between;border-top:2px solid rgba(26,26,24,.12);padding-top:26px;font-size:25px;z-index:5}
.lt .foot{border-top-color:rgba(247,244,236,.2)}
.foot .tag{font-family:Newsreader,Georgia,serif;font-style:italic;font-size:30px;color:#57524A}
.lt .foot .tag{color:rgba(247,244,236,.75)}
.foot .url{font-weight:800;color:#1F4F49;letter-spacing:.02em;font-size:26px}
.lt .foot .url{color:#E3B67F}
.btn{display:inline-flex;align-items:center;gap:16px;border-radius:999px;font-weight:800;font-size:32px;padding:22px 38px;background:#1F4F49;color:#F7F4EC}
.btn.cu{background:#E3B67F;color:#163B37}
.pill{display:inline-flex;align-items:center;gap:10px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;border-radius:12px}
.go{background:#DCEFE6;color:#1B6B4A}.nogo{background:#F6DCD5;color:#A3392A}
.card{background:#fff;border-radius:26px;box-shadow:0 2px 0 rgba(26,26,24,.04),0 30px 60px -34px rgba(26,26,24,.45)}
.hand{font-family:Newsreader,Georgia,serif;font-style:italic;color:#E2912F}
"""

GLYPH = ('<svg viewBox="44 12 32 138"><polygon points="52,20 60,20 60,86 52,86" fill="{a}"/>'
         '<polygon points="60,20 68,20 68,86 60,86" fill="{b}"/><rect x="52" y="20" width="16" height="5" fill="#C4884F"/>'
         '<polygon points="52,86 60,86 60,118 57.3,118" fill="#DBA06A"/><polygon points="60,86 68,86 62.7,118 60,118" fill="#C4884F"/>'
         '<polygon points="57.3,118 62.7,118 60,131" fill="{a}"/><circle cx="60" cy="143" r="5" fill="#E2912F"/></svg>')


def brand(light=False):
    g = GLYPH.format(a="#E9E3D6", b="#CFC8B8") if light else GLYPH.format(a="#2E343D", b="#1A1E25")
    return f'<div class="brand" style="color:{CREAM if light else INK}">penc{g}</div>'


def foot(tag="Put a pencil to it.", url="penclit.com"):
    return f'<div class="foot"><span class="tag">{tag}</span><span class="url">{url}</span></div>'


def acc(t):
    return f'<span class="acc">{t}</span>'


def pencil(w=560, rot=0, style=""):
    """Horizontal brand pencil (green body, copper wood, graphite tip, orange eraser)."""
    return (f'<svg class="abs" style="width:{w}px;transform:rotate({rot}deg);{style}" viewBox="0 0 600 64">'
            '<defs><filter id="ps" x="-10%" y="-60%" width="120%" height="260%"><feDropShadow dx="0" dy="10" stdDeviation="9" flood-color="#1A1A18" flood-opacity=".28"/></filter></defs>'
            '<g filter="url(#ps)">'
            '<rect x="0" y="10" width="56" height="44" rx="10" fill="#E2912F"/>'
            '<rect x="44" y="8" width="44" height="48" fill="#C9C3B6"/><rect x="52" y="8" width="5" height="48" fill="#A9A396"/><rect x="74" y="8" width="5" height="48" fill="#A9A396"/>'
            '<rect x="88" y="10" width="380" height="44" fill="#1F4F49"/><rect x="88" y="10" width="380" height="14" fill="#2A6A62"/><rect x="88" y="40" width="380" height="14" fill="#163B37"/>'
            '<polygon points="468,10 560,28 560,36 468,54" fill="#DBA06A"/><polygon points="468,32 560,32 560,36 468,54" fill="#C4884F"/>'
            '<polygon points="540,24 596,32 540,40" fill="#2E343D"/></g></svg>')


def doc(inner, cls=""):
    return ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>' + CSS.replace("{A}", A) +
            f'</style></head><body><section class="s {cls}">{inner}</section></body></html>')


# ───────────────────────── 01 · Check Your Math (MOFU) ─────────────────────────
def P1():
    rows = [("Land", "$1,250,000", "ok"), ("Site work, horizontal", "$2,840,000", "ok"),
            ("Engineering & survey", "$70,500", "ok"), ("Interest carry", "—", "q"),
            ("Contingency", "$142,000", "ok"), ("Net profit", "$812,400", "tot")]
    tick = ('<svg width="40" height="30" viewBox="0 0 40 30"><path d="M3 16 L14 26 L37 3" fill="none" stroke="#9C6631" '
            'stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    body = ""
    for i, (k, v, t) in enumerate(rows, 2):
        bold = "font-weight:800;border-top:3px solid #1A1A18" if t == "tot" else ""
        mark = tick if t == "ok" else ('<span class="hand" style="font-size:64px;line-height:1;font-weight:600;transform:rotate(10deg);display:inline-block">?</span>' if t == "tot" else "")
        circ = ('<svg style="position:absolute;right:-6px;top:-14px;width:170px;height:84px;overflow:visible" viewBox="0 0 170 84">'
                '<path d="M22 46 C 16 12, 146 4, 160 36 C 172 66, 90 82, 36 74 C 6 68, 6 36, 46 18" fill="none" stroke="#E2912F" stroke-width="5" stroke-linecap="round"/></svg>'
                '<span class="hand" style="position:absolute;right:186px;top:2px;font-size:40px;white-space:nowrap;transform:rotate(-4deg)">missing? →</span>') if t == "q" else ""
        body += (f'<div style="display:grid;grid-template-columns:56px 1fr 250px 64px;align-items:center;height:62px;border-bottom:1px solid #E6E0D2;font-size:28px;{bold}">'
                 f'<span style="color:#A9A396;font-size:20px;text-align:center;background:#F4F1EA;height:100%;display:flex;align-items:center;justify-content:center;border-right:1px solid #E6E0D2">{i}</span>'
                 f'<span style="padding-left:22px;font-weight:{800 if t=="tot" else 600}">{k}</span>'
                 f'<span style="position:relative;text-align:right;padding-right:22px;font-variant-numeric:tabular-nums;font-weight:{800 if t=="tot" else 600}">{v}{circ}</span>'
                 f'<span style="display:flex;justify-content:center">{mark}</span></div>')
    head = ('<div style="display:grid;grid-template-columns:56px 1fr 250px 64px;height:40px;font-size:19px;font-weight:700;color:#A9A396;background:#F4F1EA;border-bottom:1px solid #E6E0D2">'
            '<span></span><span style="padding-left:22px;align-self:center">A</span><span style="text-align:right;padding-right:22px;align-self:center">B</span><span></span></div>')
    sheet = (f'<div class="card abs" style="left:96px;width:888px;top:520px;transform:rotate(-2deg);overflow:hidden;border-radius:22px">'
             '<div style="display:flex;align-items:center;gap:14px;padding:16px 24px;background:#1F4F49;color:#F7F4EC;font-size:22px;font-weight:700">'
             '<span style="background:#E3B67F;color:#163B37;border-radius:6px;padding:3px 10px;font-size:17px;font-weight:800;letter-spacing:.08em">XLSX</span>'
             'pro_forma_FINAL_v3.xlsx<span style="margin-left:auto;opacity:.6;font-weight:600">Sheet 1 of 3</span></div>'
             f'{head}{body}</div>')
    # hand-drawn circle round the missing interest + note; scribble ? on net profit
    marks = ""
    inner = (brand() +
             '<div class="abs" style="left:84px;right:84px;top:178px">'
             '<div class="eyebrow">Pro forma audit</div>'
             f'<h1 style="font-size:98px;margin-top:22px">Are you sure your pro forma {acc("checks out?")}</h1></div>'
             + sheet + marks + pencil(470, -14, "left:520px;top:1000px") +
             '<div class="abs" style="left:84px;top:1112px"><div class="btn">Check Your Math <span style="font-size:36px">→</span></div></div>'
             + foot("Free · your file is read on your device"))
    return doc(inner)


# ───────────────────────── 02 · Merry Christmas (TOFU) ─────────────────────────
def plat_tree():
    """A Christmas tree drawn as a subdivision plat: lots either side of a centre street, star on top, detention pond as the trunk."""
    lw, lh, g, st = 46, 46, 6, 30
    rows, cx, top = 6, 340, 96
    out, k = [], 0
    filled = {3, 7, 12, 16, 22, 27, 31, 38, 44, 49, 53, 60, 66}
    orn = {1, 9, 14, 20, 25, 34, 41, 47, 56, 63, 70}
    for r in range(rows):
        n = r + 1
        y = top + r * (lh + g)
        for side in (-1, 1):
            for j in range(n):
                x = cx + st / 2 + j * (lw + g) if side == 1 else cx - st / 2 - (j + 1) * (lw + g) + g
                fill = GREEN if k in filled else CREAM
                out.append(f'<rect x="{x}" y="{y}" width="{lw}" height="{lh}" rx="5" fill="{fill}" stroke="{GREEN}" stroke-width="3"/>')
                if k in orn:
                    col = ORANGE if k % 2 else RED
                    out.append(f'<circle cx="{x+lw/2}" cy="{y+lh/2}" r="9" fill="{col}"/>')
                k += 1
    bottom = top + rows * (lh + g) - g
    out.append(f'<line x1="{cx}" y1="{top-6}" x2="{cx}" y2="{bottom}" stroke="{COPPER2}" stroke-width="3" stroke-dasharray="10 9"/>')
    # star
    rays = "".join(f'<line x1="{cx}" y1="{top-44}" x2="{cx+30*__import__("math").cos(a)}" y2="{top-44+30*__import__("math").sin(a)}" stroke="{ORANGE}" stroke-width="4" stroke-linecap="round"/>'
                   for a in [i * 3.14159 / 4 for i in range(8)])
    out.append(rays + f'<circle cx="{cx}" cy="{top-44}" r="15" fill="{ORANGE}"/><circle cx="{cx}" cy="{top-44}" r="6" fill="{CREAM}"/>')
    # trunk = detention pond
    ty = bottom + 14
    out.append(f'<rect x="{cx-52}" y="{ty}" width="104" height="62" rx="14" fill="#CFE0E4" stroke="{GREEN}" stroke-width="3"/>'
               f'<path d="M{cx-34} {ty+24} q 11 -8 22 0 t 22 0 t 22 0" fill="none" stroke="#5E8FA8" stroke-width="3" stroke-linecap="round"/>'
               f'<path d="M{cx-34} {ty+42} q 11 -8 22 0 t 22 0 t 22 0" fill="none" stroke="#5E8FA8" stroke-width="3" stroke-linecap="round"/>')
    return f'<svg class="abs" style="left:200px;top:150px" width="680" height="520" viewBox="0 0 680 520">{"".join(out)}</svg>'


def P2():
    rnd = random.Random(7)
    snow = "".join(f'<circle cx="{rnd.randint(20,1060)}" cy="{rnd.randint(140,700)}" r="{rnd.choice([3,4,5,6])}" fill="{rnd.choice([COPPER2, LCOPPER, ORANGE])}" opacity="{rnd.choice([.25,.35,.5])}"/>'
                   for _ in range(46))
    inner = ('<div class="abs" style="inset:0;background:radial-gradient(ellipse 70% 45% at 50% 30%,#FFFDF7 0,#F7F4EC 60%,#EFE9DC 100%)"></div>'
             f'<svg class="abs" style="left:0;top:0" width="1080" height="760">{snow}</svg>'
             + brand() + plat_tree() +
             '<div class="abs" style="left:84px;right:84px;top:700px;text-align:center">'
             '<div class="acc" style="font-size:118px;line-height:1">Merry Christmas,</div>'
             '<h1 style="font-size:84px;margin-top:30px;line-height:1.04">We wish you a deal<br>that <span style="position:relative;display:inline-block">pencils.'
             '<svg class="abs" style="left:-6px;right:0;bottom:-26px;width:104%;height:28px" viewBox="0 0 300 28" preserveAspectRatio="none"><path d="M4 18 C 70 6, 170 4, 296 12" fill="none" stroke="#E2912F" stroke-width="7" stroke-linecap="round"/></svg></span></h1>'
             '<div style="margin-top:56px;font-size:32px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#1F4F49">— Team Pencl</div></div>'
             + foot("Happy holidays from all of us."))
    return doc(inner)


# ───────────────────────── 03 · Happy New Year (TOFU) ─────────────────────────
def burst(cx, cy, r, col, n=18, dot=True):
    import math
    s = ""
    for i in range(n):
        a = i * 2 * math.pi / n
        x1, y1 = cx + r * .32 * math.cos(a), cy + r * .32 * math.sin(a)
        x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a)
        s += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="4" stroke-linecap="round" opacity=".9"/>'
        if dot:
            s += f'<circle cx="{cx + (r+16)*math.cos(a):.1f}" cy="{cy + (r+16)*math.sin(a):.1f}" r="4.5" fill="{col}"/>'
    return s


def P3():
    fw = (burst(210, 300, 120, ORANGE) + burst(880, 250, 150, LCOPPER, 22) + burst(640, 140, 62, CREAM, 14) +
          burst(120, 640, 54, LCOPPER, 12) + burst(960, 600, 70, ORANGE, 14))
    rnd = random.Random(3)
    spark = "".join(f'<circle cx="{rnd.randint(0,1080)}" cy="{rnd.randint(120,760)}" r="{rnd.choice([2,2.5,3])}" fill="#F7F4EC" opacity="{rnd.choice([.3,.5,.7])}"/>' for _ in range(70))
    inner = ('<div class="abs" style="inset:0;background:radial-gradient(ellipse 80% 55% at 50% 32%,#1F4F49 0,#163B37 55%,#10302C 100%)"></div>'
             f'<svg class="abs" style="left:0;top:0;opacity:.95" width="1080" height="800">{spark}{fw}</svg>'
             + brand(True) +
             '<div class="abs" style="left:0;right:0;top:280px;text-align:center;font-size:330px;font-weight:800;letter-spacing:-.05em;line-height:1;color:#F7F4EC;text-shadow:0 30px 60px rgba(0,0,0,.25)">2027</div>'
             '<div class="abs" style="left:84px;right:84px;top:690px;text-align:center">'
             '<h1 style="font-size:96px;line-height:1.08">Here\'s to fewer<br>'
             '<span style="display:inline-block;position:relative;background:#B5452F;color:#F7F4EC;border-radius:22px;padding:4px 30px 10px;transform:rotate(-3deg);margin-top:14px">NO-GOs.</span></h1>'
             '<div class="acc" style="font-size:74px;margin-top:58px;color:#E3B67F;line-height:1">Happy New Year,</div>'
             '<div style="margin-top:22px;font-size:30px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:rgba(247,244,236,.85)">— Team Pencl</div></div>'
             + foot("Put a pencil to your next deal."))
    return doc(inner, "dark lt")


# ───────────────────────── 04 · Every deal pencils at 9 PM (MOFU) ─────────────────────────
def mini_sheet(light, flagged):
    rows = [("Lot price", "$82,000", "Nudged up"), ("Interest carry", "$0", "Left out"),
            ("Sales pace", "12 lots / mo", "Too hopeful")]
    bg = "#FFFFFF" if light else "rgba(247,244,236,.07)"
    bd = "none" if light else "2px solid rgba(247,244,236,.16)"
    col = INK if light else CREAM
    line = "#EFE9DC" if light else "rgba(247,244,236,.12)"
    r = ""
    for k, v, f in rows:
        hl = "background:#FBEFD6;" if flagged else ""
        tag = (f'<span class="pill" style="background:#B5452F;color:#fff;font-size:17px;padding:6px 12px;margin-right:16px">{f}</span>' if flagged else "")
        r += (f'<div style="display:flex;align-items:center;justify-content:space-between;height:{52 if light else 58}px;padding:0 26px;border-bottom:2px solid {line};font-size:28px;font-weight:600;{hl}">'
              f'<span>{k}</span><span style="display:flex;align-items:center">{tag}<b style="font-variant-numeric:tabular-nums">{v}</b></span></div>')
    verdict = ('<span class="pill" style="background:#FBEBD3;color:#9C6631;font-size:22px;padding:8px 16px">Still a GO?</span>' if flagged
               else '<span class="pill" style="background:#2E7A5C;color:#E9FFF4;font-size:22px;padding:8px 16px">✓ GO</span>')
    r += (f'<div style="display:flex;align-items:center;justify-content:space-between;height:68px;padding:0 26px;font-size:30px;font-weight:800">'
          f'<span>Net profit</span><span style="display:flex;align-items:center;gap:18px"><span style="{"text-decoration:line-through;text-decoration-color:#B5452F;text-decoration-thickness:4px;opacity:.6" if flagged else ""}">$1,640,000</span>{verdict}</span></div>')
    sh = "box-shadow:0 30px 60px -34px rgba(26,26,24,.45);" if light else ""
    return f'<div style="background:{bg};border:{bd};border-radius:24px;overflow:hidden;color:{col};{sh}">{r}</div>'


def P4():
    rnd = random.Random(11)
    stars = "".join(f'<circle cx="{rnd.randint(0,1080)}" cy="{rnd.randint(10,640)}" r="{rnd.choice([1.5,2,2.5])}" fill="#F7F4EC" opacity="{rnd.choice([.25,.45,.7])}"/>' for _ in range(60))
    moon = ('<svg class="abs" style="right:90px;top:60px" width="120" height="120" viewBox="0 0 120 120">'
            '<defs><mask id="mm"><rect width="120" height="120" fill="#fff"/><circle cx="82" cy="46" r="40" fill="#000"/></mask></defs>'
            '<circle cx="60" cy="60" r="44" fill="#E3B67F" mask="url(#mm)"/></svg>')
    sun = ('<svg class="abs" style="right:70px;top:676px" width="170" height="100" viewBox="0 0 170 100">'
           + "".join(f'<line x1="{85+52*__import__("math").cos(a):.1f}" y1="{96-52*__import__("math").sin(a):.1f}" x2="{85+74*__import__("math").cos(a):.1f}" y2="{96-74*__import__("math").sin(a):.1f}" stroke="#E2912F" stroke-width="5" stroke-linecap="round"/>' for a in [i*3.14159/8 for i in range(1, 8)])
           + '<path d="M45 96 A40 40 0 0 1 125 96 Z" fill="#E2912F"/></svg>')
    clock = lambda t, c: f'<div class="pill" style="font-size:24px;padding:10px 18px;letter-spacing:.14em;background:{c[0]};color:{c[1]}">{t}</div>'
    inner = ('<div class="abs" style="left:0;right:0;top:0;height:690px;background:linear-gradient(180deg,#0E2724 0,#163B37 100%)"></div>'
             f'<svg class="abs" style="left:0;top:0" width="1080" height="690">{stars}</svg>' + moon +
             '<div class="abs" style="left:0;right:0;top:690px;bottom:0;background:linear-gradient(180deg,#FBE9CF 0,#F7F4EC 30%,#F7F4EC 100%)"></div>' + sun +
             '<div class="lt">' + brand(True) +
             '<div class="abs" style="left:84px;right:84px;top:176px;color:#F7F4EC">'
             + clock("9:00 PM", ("rgba(247,244,236,.1)", "#E3B67F")) +
             f'<h1 style="font-size:72px;margin-top:22px;color:#F7F4EC">Every deal pencils {acc("at 9 PM.")}</h1>'
             f'<div style="margin-top:34px">{mini_sheet(False, False)}</div></div></div>'
             '<div class="abs" style="left:84px;right:84px;top:722px">'
             + clock("7:00 AM · same sheet", ("#FBEBD3", "#9C6631")) +
             f'<h1 style="font-size:62px;margin-top:16px;line-height:1.02">But does it still pencil<br>{acc("in the morning?")}</h1>'
             f'<div style="margin-top:22px">{mini_sheet(True, True)}</div></div>'
             + foot("Check your math free.", "penclit.com"))
    return doc(inner)


# ───────────────────────── 05 · Rule of thumb (engagement, TOFU) ─────────────────────────
def P5():
    ticks = ""
    for i in range(0, 1301, 25):
        h = 58 if i % 100 == 0 else (38 if i % 50 == 0 else 24)
        ticks += f'<line x1="{i}" y1="0" x2="{i}" y2="{h}" stroke="#5A3A18" stroke-width="{3 if i % 100 == 0 else 2}"/>'
        if i % 100 == 0 and 0 < i < 1300:
            ticks += f'<text x="{i}" y="96" font-family="Urbanist" font-weight="800" font-size="30" fill="#5A3A18" text-anchor="middle">{i//100}</text>'
    ruler = (f'<div class="abs" style="left:-110px;top:610px;width:1300px;height:170px;transform:rotate(-6deg);border-radius:14px;'
             'background:linear-gradient(180deg,#EEC48D 0,#E3B67F 55%,#D29E62 100%);box-shadow:0 34px 60px -30px rgba(26,26,24,.55),inset 0 2px 0 rgba(255,255,255,.4)">'
             f'<svg width="1300" height="170" viewBox="0 0 1300 170">{ticks}'
             '<text x="760" y="150" font-family="Urbanist" font-weight="800" font-size="22" letter-spacing="4" fill="#5A3A18" opacity=".7">PENCL · RULE OF THUMB</text></svg></div>')
    comment = ('<div class="card abs" style="left:84px;right:84px;top:1010px;padding:24px 28px;display:flex;align-items:center;gap:22px;border-radius:999px">'
               '<div style="width:64px;height:64px;border-radius:50%;background:#1F4F49;color:#E3B67F;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:28px">you</div>'
               '<div style="font-size:31px;color:#8A8578;font-weight:600">My rule of thumb is…<span style="display:inline-block;width:3px;height:36px;background:#E2912F;vertical-align:middle;margin-left:4px"></span></div>'
               '<div style="margin-left:auto;background:#E2912F;color:#fff;font-weight:800;font-size:24px;border-radius:999px;padding:14px 26px">Post</div></div>')
    inner = ('<div class="abs" style="inset:0;background:#EFE9DC"></div>' + brand() +
             '<div class="abs" style="left:84px;right:84px;top:176px"><div class="eyebrow">Tell us in the comments</div>'
             f'<h1 style="font-size:90px;margin-top:22px;line-height:1.02">Every developer has one {acc("rule of thumb")} they swear by.</h1></div>'
             + ruler + pencil(430, 8, "left:560px;top:560px") +
             '<div class="abs" style="left:84px;top:860px;font-size:112px;font-weight:800;letter-spacing:-.035em;line-height:1">What\'s yours? <span style="font-size:96px">👇</span></div>'
             + comment + foot("Ours: put a pencil to it."))
    return doc(inner)


# ───────────────────────── 06 · Don't carry dead deals into 2027 (MOFU) ─────────────────────────
def parcel(name, ac, ok, score, rot=0, op=1, strike=False):
    v = ('<span class="pill go" style="font-size:20px;padding:7px 13px">GO</span>' if ok
         else '<span class="pill nogo" style="font-size:20px;padding:7px 13px">NO-GO</span>')
    st = "text-decoration:line-through;text-decoration-thickness:3px;text-decoration-color:rgba(181,69,47,.7);" if strike else ""
    return (f'<div style="background:{"#F7F4EC" if ok else "rgba(247,244,236,.10)"};color:{INK if ok else CREAM};border:{"none" if ok else "2px dashed rgba(247,244,236,.28)"};'
            f'border-radius:20px;padding:18px 24px;transform:rotate({rot}deg);opacity:{op};margin-bottom:14px;{"box-shadow:0 24px 50px -28px rgba(0,0,0,.6);" if ok else ""}">'
            f'<div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:19px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;opacity:.6">{ac} acres</span>{v}</div>'
            f'<div style="font-size:31px;font-weight:800;margin-top:10px;{st}">{name}</div>'
            f'<div style="display:flex;align-items:center;gap:12px;margin-top:12px"><div style="flex:1;height:10px;border-radius:9px;background:{"#E9E3D6" if ok else "rgba(247,244,236,.15)"}">'
            f'<div style="width:{score}%;height:100%;border-radius:9px;background:{"#1F4F49" if ok else "#B5452F"}"></div></div>'
            f'<b style="font-size:22px">{score}/100</b></div></div>')


def P6():
    keep = parcel("North 40 tract", 40, True, 88, -1.5) + parcel("Creekside tract", 61, True, 81, 1)
    drop = (parcel("Hwy 80 frontage", 24, False, 42, 2, .85, True) + parcel("Old mill site", 55, False, 37, -3, .6, True)
            + parcel("Low-water 38", 38, False, 29, 4, .38, True))
    col = lambda title, ic, c: (f'<div style="display:flex;align-items:center;gap:14px;font-size:34px;font-weight:800;margin-bottom:22px;color:{c}">'
                                f'<span style="width:44px;height:44px;border-radius:50%;background:{c};color:#163B37;display:flex;align-items:center;justify-content:center;font-size:26px">{ic}</span>{title}</div>')
    inner = ('<div class="abs" style="inset:0;background:radial-gradient(ellipse 90% 60% at 20% 0%,#25594F 0,#1F4F49 50%,#163B37 100%)"></div>'
             + brand(True) +
             '<div class="abs" style="left:84px;right:84px;top:170px"><div class="eyebrow">Year-end desk clean-out</div>'
             f'<h1 style="font-size:92px;margin-top:20px">Don\'t carry {acc("dead deals")} into 2027.</h1>'
             '<div style="font-size:36px;margin-top:22px;color:rgba(247,244,236,.86);font-weight:600">Run every parcel through Pencl.</div></div>'
             '<div class="abs" style="left:84px;top:590px;width:440px">' + col("Keep the GOs.", "✓", "#E3B67F") + keep + '</div>'
             '<div class="abs" style="left:556px;top:590px;width:440px">' + col("Drop the NO-GOs.", "✕", "#E98C77") + drop + '</div>'
             '<div class="abs" style="left:84px;top:1112px"><div class="btn cu">Put a Pencl to it <span style="font-size:36px">→</span></div></div>'
             + foot("Start 2027 with a clean desk."))
    return doc(inner, "green lt")


# ───────────────────────── 07 · Lot sale vs build-to-sell (MOFU) ─────────────────────────
def lots_svg(houses):
    s = '<svg width="360" height="190" viewBox="0 0 360 190">'
    s += '<rect x="0" y="86" width="360" height="22" fill="#D8D1C2"/><line x1="0" y1="97" x2="360" y2="97" stroke="#F7F4EC" stroke-width="3" stroke-dasharray="14 10"/>'
    for row, y in ((0, 6), (1, 116)):
        for i in range(5):
            x = 6 + i * 70
            s += f'<rect x="{x}" y="{y}" width="62" height="68" rx="6" fill="#F7F4EC" stroke="#1F4F49" stroke-width="3"/>'
            if houses:
                hx, hy = x + 31, y + 34
                s += (f'<polygon points="{hx-18},{hy+2} {hx},{hy-16} {hx+18},{hy+2}" fill="#9C6631"/>'
                      f'<rect x="{hx-14}" y="{hy+1}" width="28" height="20" fill="#1F4F49"/><rect x="{hx-4}" y="{hy+9}" width="8" height="12" fill="#E3B67F"/>')
            else:
                for cx, cy in ((x + 6, y + 6), (x + 56, y + 6), (x + 6, y + 62), (x + 56, y + 62)):
                    s += f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="#E2912F"/>'
    return s + '</svg>'


def P7():
    card = lambda tag, q, svg, dark: (
        f'<div class="card" style="width:440px;padding:34px 36px 38px;{"background:#1F4F49;color:#F7F4EC;" if dark else ""}">'
        f'<div style="background:{"rgba(247,244,236,.08)" if dark else "#F4F1EA"};border-radius:18px;padding:18px 10px;display:flex;justify-content:center">{svg}</div>'
        f'<div style="font-size:20px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;margin-top:28px;color:{LCOPPER if dark else COPPER}">{tag}</div>'
        f'<div style="font-size:42px;font-weight:800;line-height:1.1;letter-spacing:-.02em;margin-top:12px">{q}</div></div>')
    metrics = "".join(
        f'<div style="flex:1;background:#fff;border-radius:20px;padding:26px 26px;box-shadow:0 18px 40px -30px rgba(26,26,24,.5)">'
        f'<div style="font-size:20px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#7A7466">{m}</div>'
        f'<div style="display:flex;justify-content:space-between;font-size:42px;font-weight:800;margin-top:10px"><span style="color:#9C6631">A ?</span><span style="color:#1F4F49">B ?</span></div></div>'
        for m in ("Profit", "Margin", "Cash return"))
    inner = ('<div class="abs" style="inset:0;background:linear-gradient(180deg,#F7F4EC 0,#EFE9DC 100%)"></div>' + brand() +
             '<div class="abs" style="right:84px;top:74px"><span class="pill" style="background:#1F4F49;color:#E3B67F;font-size:20px;padding:9px 16px;letter-spacing:.14em">2027 strategy</span></div>'
             '<div class="abs" style="left:84px;right:84px;top:176px;display:flex;justify-content:space-between;align-items:flex-start">'
             + card("A · Land Development", "Would you sell finished lots to a builder?", lots_svg(False), False)
             + card("B · Build-to-Sell", "Or build the homes yourself and then sell?", lots_svg(True), True) + '</div>'
             '<div class="abs" style="left:490px;top:272px;width:100px;height:100px;border-radius:50%;background:#E2912F;color:#fff;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:900;letter-spacing:-.02em;border:8px solid #F7F4EC;box-shadow:0 14px 30px -12px rgba(0,0,0,.4)">VS</div>'
             '<div class="abs" style="left:84px;right:84px;top:760px">'
             f'<h1 style="font-size:74px;line-height:1.04">Run both on Pencl.<br>{acc("See which pays more.")}</h1>'
             f'<div style="display:flex;gap:18px;margin-top:34px">{metrics}</div></div>'
             + foot("Compare before you sign anything."))
    return doc(inner)


# ───────────────────────── 08 · Tip Tuesdays: drive by when it rains (TOFU) ─────────────────────────
def P8():
    rnd = random.Random(5)
    rain = ""
    for _ in range(260):
        x, y, l = rnd.randint(-100, 1180), rnd.randint(-40, 1350), rnd.randint(26, 70)
        rain += f'<line x1="{x}" y1="{y}" x2="{x-l*.28:.0f}" y2="{y+l}" stroke="#F7F4EC" stroke-width="{rnd.choice([1.5,2,2.5])}" stroke-linecap="round" opacity="{rnd.choice([.18,.28,.4])}"/>'
    drop = ('<svg width="26" height="32" viewBox="0 0 26 32"><path d="M13 2 C 13 2, 2 15, 2 21 a 11 11 0 0 0 22 0 C 24 15, 13 2, 13 2 Z" fill="#163B37"/></svg>')
    inner = (f'<div class="abs" style="inset:0;background:url({A}/land.webp) 50% 100%/auto 100% no-repeat;filter:saturate(.55) brightness(.8)"></div>'
             '<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(16,48,44,.82) 0,rgba(22,59,55,.55) 38%,rgba(22,59,55,.78) 62%,rgba(16,48,44,.97) 100%)"></div>'
             f'<svg class="abs" style="left:0;top:0" width="1080" height="1350">{rain}</svg>'
             + brand(True) +
             f'<div class="abs" style="right:84px;top:66px"><span class="pill" style="background:#E3B67F;color:#163B37;font-size:22px;padding:12px 20px;letter-spacing:.16em">{drop} Pencl Tip Tuesdays</span></div>'
             '<div class="abs" style="left:84px;right:84px;top:780px">'
             f'<h1 style="font-size:112px;line-height:.98">Drive by the land {acc("when it rains.")}</h1>'
             '<div style="font-size:40px;margin-top:30px;color:rgba(247,244,236,.9);font-weight:600;line-height:1.3">The water will show you what the map won\'t.</div></div>'
             + foot("🔖 Save this for your next site visit."))
    return doc(inner, "lt")


POSTS = {
    "P1": ("01_Check-Your-Math_Pro-Forma-Audit", P1),
    "P2": ("02_Merry-Christmas_A-Deal-That-Pencils", P2),
    "P3": ("03_Happy-New-Year_Fewer-NO-GOs", P3),
    "P4": ("04_Every-Deal-Pencils-At-9PM", P4),
    "P5": ("05_Engagement_Your-Rule-Of-Thumb", P5),
    "P6": ("06_Year-End_Dont-Carry-Dead-Deals", P6),
    "P7": ("07_Lot-Sale-vs-Build-To-Sell", P7),
    "P8": ("08_Tip-Tuesday_Drive-By-When-It-Rains", P8),
}


def render(key):
    import tools
    name, fn = POSTS[key]
    TMP.mkdir(parents=True, exist_ok=True)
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
    sys.path.insert(0, str(HERE))
    keys = sys.argv[1:] or list(POSTS)
    with ThreadPoolExecutor(4) as ex:
        for out, ok in ex.map(render, keys):
            print(("OK  " if ok else "FAIL") + " " + out.name)
