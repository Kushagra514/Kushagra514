"""Generate the profile visuals as self-contained SVG (no third-party image services).

    python scripts/make_assets.py            # static visuals + live GitHub graphs (needs `gh`)
    python scripts/make_assets.py --static   # static visuals only

Theme: Stark-style HUD (steel black, armour gold and red, arc-reactor cyan). Everything is drawn at the
width GitHub actually shows a README (900 px) so type renders at its true size instead of shrinking.
"""
import html
import json
import math
import subprocess
import sys
import textwrap
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"
LOGIN = "Kushagra514"
BG, CARD, LINE, TX, MU = "#0d1117", "#161b22", "#30363d", "#e6edf3", "#8b949e"
GOLD, RED, CYAN, GREEN, PURPLE, PINK, ORANGE = "#58a6ff", "#f85149", "#bc8cff", "#3fb950", "#8b949e", "#c9d1d9", "#f0883e"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
DISPLAY = SANS
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
W = 900
e = html.escape


def svg(w, h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{SANS}">'
            f'<defs>{defs}</defs>{body}</svg>')


def t(x, y, s, size=16, fill=TX, weight=400, anchor="start", mono=False, ls=0):
    fam = f' font-family="{MONO}"' if mono else ""
    spacing = f' letter-spacing="{ls}"' if ls else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}"{fam}{spacing}>{e(s)}</text>'


def brackets(w, h, color=GOLD, n=16, sw=2.2, inset=0):
    return ""


def _unused_brackets(w, h, color=GOLD, n=16, sw=2.2, inset=0):
    i = inset
    pts = [(i, i, 1, 1), (w - i, i, -1, 1), (i, h - i, 1, -1), (w - i, h - i, -1, -1)]
    return "".join(f'<path d="M{x} {y + dy * n} L{x} {y} L{x + dx * n} {y}" fill="none" stroke="{color}" stroke-width="{sw}"/>' for x, y, dx, dy in pts)


HEX = '<pattern id="hex" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><line x1="0" y1="0" x2="0" y2="9" stroke="#ffffff" stroke-opacity="0.035" stroke-width="1.2"/></pattern>'
GRAD_ARMOUR = '<linearGradient id="arm" x1="0" x2="1"><stop offset="0" stop-color="#58a6ff"/><stop offset="0.55" stop-color="#bc8cff"/><stop offset="1" stop-color="#f778ba"/></linearGradient>'
GLOW = '<filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="6"/></filter>'


def pill(x, y, label, color, size=13.5, h=32, filled=True, mono=False):
    w = (size * 0.62 if mono else size * 0.56) * len(label) + 28
    return (f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="{h / 2}" fill="{color}" fill-opacity="{0.2 if filled else 0.1}" stroke="{color}" stroke-opacity="0.85"/>'
            + t(x + w / 2, y + h / 2 + size * 0.35, label, size, color, 700, "middle", mono)), w


# --------------------------------------------------------------------------------------- helpers v2
def wrap(text, size, maxw, factor=0.55):
    return textwrap.wrap(text, max(8, int(maxw / (size * factor))))


def pill(x, y, label, color, size=15, h=34, filled=True, mono=False):
    w = (size * 0.64 if mono else size * 0.58) * len(label) + 30
    return (f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="{h / 2}" fill="{color}" fill-opacity="{0.2 if filled else 0.1}" stroke="{color}" stroke-opacity="0.85"/>'
            + t(x + w / 2, y + h / 2 + size * 0.35, label, size, color, 700, "middle", mono)), w


def pill_rows(items, x0, y, maxx, size=15, h=34, gap=8, mono=False):
    out, x, row = [], x0, 0
    for label, color in items:
        w = (size * 0.64 if mono else size * 0.58) * len(label) + 30
        if x + w > maxx:
            x, row = x0, row + 1
        p, _ = pill(x, y + row * (h + gap), label, color, size, h, True, mono)
        out.append(p)
        x += w + gap
    return "".join(out), (row + 1) * (h + gap) - gap


# --------------------------------------------------------------------------------------- banner
def bat(cx, cy, w, fill, extra=""):
    k = w / 200
    half = "M0,-30 L7,-34 L10,-50 L16,-33 C34,-40 66,-38 100,-14 C88,-14 80,-8 76,6 C70,0 60,2 55,14 C48,8 38,10 33,22 C27,17 19,20 12,34 C9,29 5,27 0,38 Z"
    return (f'<g transform="translate({cx},{cy}) scale({k})" fill="{fill}" {extra}><path d="{half}"/><path d="{half}" transform="scale(-1,1)"/></g>')


def banner():
    h = 360
    sx, sy = 702, 122
    b = [f'<clipPath id="bc"><rect width="{W}" height="{h}" rx="16"/></clipPath>',
         f'<rect width="{W}" height="{h}" rx="16" fill="url(#sky)"/><g clip-path="url(#bc)">']
    for i, (x, y, rx, ry, op, dur) in enumerate([(560, 60, 190, 40, 0.20, 40), (820, 150, 160, 34, 0.16, 55), (430, 150, 210, 30, 0.12, 48)]):
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#6b7686" opacity="{op}" filter="url(#fog)"><animateTransform attributeName="transform" type="translate" values="-30,0;30,0;-30,0" dur="{dur}s" repeatCount="indefinite"/></ellipse>')
    b.append(f'<polygon points="636,{h} 668,{h} {sx + 108},{sy + 20} {sx - 108},{sy + 20}" fill="url(#beam)"/>')
    b.append(f'<ellipse cx="{sx}" cy="{sy}" rx="140" ry="92" fill="{GOLD}" opacity="0.22" filter="url(#fog)"><animate attributeName="opacity" values="0.16;0.3;0.16" dur="4s" repeatCount="indefinite"/></ellipse>')
    b.append(f'<ellipse cx="{sx}" cy="{sy}" rx="116" ry="76" fill="url(#spot)"/>')
    b.append(bat(sx, sy + 2, 150, "#0a0b0e"))
    for i in range(46):
        x = (i * 97) % (W + 60) - 20
        y0 = (i * 53) % h
        d = 0.8 + (i % 5) * 0.12
        b.append(f'<line x1="{x}" y1="{y0 - 30}" x2="{x - 5}" y2="{y0}" stroke="#aeb9c9" stroke-width="1.1" opacity="0.28"><animateTransform attributeName="transform" type="translate" values="0,-40;-10,{h + 40}" dur="{d:.2f}s" begin="-{(i * 0.17) % d:.2f}s" repeatCount="indefinite"/></line>')
    far = [(430, 70), (470, 96), (510, 60), (545, 112), (585, 78), (630, 54), (668, 104), (712, 66), (752, 120), (796, 80), (836, 58), (872, 90)]
    near = [(0, 24), (52, 38), (100, 22), (150, 44), (206, 28), (260, 36), (330, 30), (392, 62), (452, 40), (500, 84), (556, 46), (604, 70), (660, 38), (712, 92), (764, 50), (818, 72), (866, 44)]
    for i, (x, hh) in enumerate(far):
        b.append(f'<rect x="{x}" y="{h - hh - 20}" width="{34 + (i % 3) * 6}" height="{hh + 20}" fill="#10141b"/>')
    b.append(f'<path d="M742,{h - 140} L752,{h - 178} L762,{h - 140} Z M778,{h - 100} L786,{h - 134} L794,{h - 100} Z" fill="#10141b"/>')
    for i, (x, hh) in enumerate(near):
        w = 50 + (i * 7) % 18
        b.append(f'<rect x="{x}" y="{h - hh}" width="{w}" height="{hh}" fill="#07080b"/>')
        if hh > 60:
            b.append(f'<path d="M{x + w / 2 - 6},{h - hh} L{x + w / 2},{h - hh - 26} L{x + w / 2 + 6},{h - hh} Z" fill="#07080b"/>')
    for i, (x, y) in enumerate([(512, 292), (516, 306), (720, 280), (726, 296), (607, 296), (770, 318), (822, 300), (460, 320)]):
        b.append(f'<rect x="{x}" y="{y}" width="4" height="5" fill="{GOLD}" opacity="0.7"><animate attributeName="opacity" values="0.7;0.1;0.7" dur="{3 + i % 4}s" begin="{i * 0.7:.1f}s" repeatCount="indefinite"/></rect>')
    b.append(f'<rect width="{W}" height="{h}" fill="#dfe8ff" opacity="0"><animate attributeName="opacity" values="0;0;0;0.14;0;0.07;0;0;0;0;0" dur="9s" repeatCount="indefinite"/></rect></g>')
    b.append(f'<rect width="{W}" height="{h}" rx="16" fill="none" stroke="{LINE}"/>')
    b.append(t(40, 66, "Hi, I'm", 18, GOLD, 700))
    b.append(f'<text x="38" y="138" font-family="{DISPLAY}" font-size="76" fill="#f4f6fa" textLength="520" lengthAdjust="spacingAndGlyphs" font-weight="900">KUSHAGRA TEWARI</text>')
    b.append(f'<rect x="40" y="154" width="150" height="6" fill="{GOLD}"/>')
    b.append(t(40, 200, "I build ML systems end to end: the data, the model,", 22, "#d6dde8", 500))
    b.append(t(40, 230, "the serving path, and the tools people use.", 22, "#d6dde8", 500))
    pills, _ = pill_rows([("ML systems", PINK), ("AI security", PINK), ("Robotics", PINK)], 40, 256, 560, 16, 38, 8)
    b.append(pills)
    p2, _ = pill(40, 304, "Open to AI/ML internships", GOLD, 16, 38, True)
    b.append(p2)
    defs = (f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151a24"/><stop offset="0.6" stop-color="#0b0e14"/><stop offset="1" stop-color="#07080b"/></linearGradient>'
            f'<radialGradient id="spot"><stop offset="0" stop-color="#fffbe0"/><stop offset="0.55" stop-color="{GOLD}"/><stop offset="1" stop-color="#c58f00"/></radialGradient>'
            f'<linearGradient id="beam" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0.34"/></linearGradient>'
            f'<filter id="fog" x="-60%" y="-120%" width="220%" height="340%"><feGaussianBlur stdDeviation="14"/></filter>')
    return svg(W, h, "".join(b), defs)


def divider():
    h = 40
    b = [f'<line x1="0" y1="20" x2="{W / 2 - 52}" y2="20" stroke="{LINE}" stroke-width="2"/><line x1="{W / 2 + 52}" y1="20" x2="{W}" y2="20" stroke="{LINE}" stroke-width="2"/>',
         bat(W / 2, 20, 70, GOLD)]
    return svg(W, h, "".join(b))


def tiles(items, h=164):
    gap = 14
    cw = (W - gap * (len(items) - 1)) / len(items)
    b = []
    for i, (big, label, sub, c) in enumerate(items):
        x = i * (cw + gap)
        b.append(f'<rect x="{x:.1f}" y="0" width="{cw:.1f}" height="{h}" rx="12" fill="{CARD}" stroke="{LINE}"/><rect x="{x:.1f}" y="0" width="{cw:.1f}" height="4" rx="2" fill="{c}"/>')
        b.append(brackets(cw, h, c, 9, 1.6, 7).replace('d="M', f'transform="translate({x:.1f},0)" d="M'))
        b.append(t(x + 20, 62, big, 46, c, 800))
        b.append(t(x + 20, 92, label, 18, TX, 700))
        for j, line in enumerate(wrap(sub, 14, cw - 36, 0.56)[:3]):
            b.append(t(x + 20, 116 + j * 18, line, 14, MU))
    return svg(W, h, "".join(b))


# --------------------------------------------------------------------------------------- project art
def art_asha(ox, c):
    o = [f'<path d="M{ox + 22},112 L{ox + 74},112 l12,-46 l16,92 l14,-70 l10,24 L{ox + 228},112" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" opacity="0.2"/>',
         f'<path d="M{ox + 22},112 L{ox + 74},112 l12,-46 l16,92 l14,-70 l10,24 L{ox + 228},112" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="0">'
         f'<animate attributeName="stroke-dashoffset" values="100;0;0" keyTimes="0;0.7;1" dur="3s" repeatCount="indefinite"/></path>']
    for i, (col, lab) in enumerate([(GREEN, "Normal"), (GOLD, "Refer"), (RED, "Urgent")]):
        x = ox + 52 + i * 73
        o.append(f'<circle cx="{x}" cy="205" r="20" fill="{col}" opacity="0.25"><animate attributeName="opacity" values="0.25;1;0.25" dur="3s" begin="{i}s" repeatCount="indefinite"/></circle>'
                 f'<circle cx="{x}" cy="205" r="20" fill="none" stroke="{col}" stroke-width="2"/>' + t(x, 250, lab, 14, col, 700, "middle"))
    return "".join(o)


def art_trace(ox, c):
    o = []
    spans = [(0, 190), (14, 120), (34, 60), (30, 96), (80, 54), (120, 60), (112, 40)]
    for i, (st, ln) in enumerate(spans):
        col = RED if i == 4 else c
        y = 46 + i * 27
        o.append(f'<rect x="{ox + 28 + st}" y="{y}" width="{ln}" height="16" rx="4" fill="{col}" opacity="0.85">' + ('<animate attributeName="opacity" values="0.4;1;0.4" dur="1.6s" repeatCount="indefinite"/>' if i == 4 else '') + '</rect>')
    o.append(f'<line x1="{ox + 28}" y1="36" x2="{ox + 28}" y2="240" stroke="{CYAN}" stroke-width="2" opacity="0.9"><animate attributeName="x1" values="{ox + 28};{ox + 222};{ox + 28}" dur="4s" repeatCount="indefinite"/><animate attributeName="x2" values="{ox + 28};{ox + 222};{ox + 28}" dur="4s" repeatCount="indefinite"/></line>')
    o.append(f'<circle cx="{ox + 100}" cy="250" r="0" fill="none"/>' + "")
    return "".join(o)


def art_nexen(ox, c):
    o = []
    for i in range(6):
        for j in range(6):
            v = (math.sin(i * 1.7 + j * 2.3) + math.cos(i * 0.9 - j * 1.3) + 2) / 4
            o.append(f'<rect x="{ox + 24 + i * 34}" y="{44 + j * 34}" width="30" height="30" rx="6" fill="{c}" opacity="{0.12 + 0.85 * v:.2f}"/>')
    for k in range(6):
        x = ox + 34 + k * 34
        o.append(f'<line x1="{x}" y1="30" x2="{x - 6}" y2="52" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" opacity="0">'
                 f'<animate attributeName="opacity" values="0;0.9;0" dur="1.4s" begin="{k * 0.23:.2f}s" repeatCount="indefinite"/>'
                 f'<animateTransform attributeName="transform" type="translate" values="0,0;-6,150" dur="1.4s" begin="{k * 0.23:.2f}s" repeatCount="indefinite"/></line>')
    o.append("")
    return "".join(o)


def art_mech(ox, c):
    cx, cy = ox + 125, 112
    teeth = "".join(f'<rect x="{cx - 8}" y="{cy - 64}" width="16" height="20" rx="3" fill="{c}" transform="rotate({k * 36} {cx} {cy})"/>' for k in range(10))
    o = [f'<g>{teeth}<circle cx="{cx}" cy="{cy}" r="46" fill="none" stroke="{c}" stroke-width="12"/><circle cx="{cx}" cy="{cy}" r="14" fill="{BG}" stroke="{c}" stroke-width="3"/>'
         f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="14s" repeatCount="indefinite"/></g>',
         f'<defs><linearGradient id="st" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="0.5" stop-color="{GOLD}"/><stop offset="1" stop-color="{RED}"/></linearGradient></defs>',
         f'<rect x="{ox + 30}" y="212" width="190" height="16" rx="8" fill="url(#st)"/>',
         f'<polygon points="{ox + 60},205 {ox + 70},205 {ox + 65},196" fill="#ffffff"><animateTransform attributeName="transform" type="translate" values="0,0;120,0;0,0" dur="5s" repeatCount="indefinite"/></polygon>',
         ""]
    return "".join(o)


def art_dadi(ox, c):
    o = []
    hs = [26, 54, 84, 46, 100, 62, 36, 78, 50, 28, 14]
    for i, hh in enumerate(hs):
        x = ox + 24 + i * 19
        o.append(f'<rect x="{x}" y="{112 - hh / 2:.0f}" width="11" height="{hh}" rx="5.5" fill="{c}" opacity="0.9">'
                 f'<animate attributeName="height" values="{hh};{max(12, 112 - hh)};{hh}" dur="{1.1 + (i % 4) * 0.25:.2f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="{112 - hh / 2:.0f};{112 - max(12, 112 - hh) / 2:.0f};{112 - hh / 2:.0f}" dur="{1.1 + (i % 4) * 0.25:.2f}s" repeatCount="indefinite"/></rect>')
    o.append(f'<rect x="{ox + 22}" y="184" width="150" height="34" rx="12" fill="{RED}" opacity="0.22" stroke="{RED}"/>' + t(ox + 97, 207, "Caller", 15, RED, 700, "middle"))
    o.append(f'<rect x="{ox + 78}" y="226" width="150" height="34" rx="12" fill="{GREEN}" opacity="0.22" stroke="{GREEN}"/>' + t(ox + 153, 249, "Dadi", 15, GREEN, 700, "middle"))
    return "".join(o)


def wide_card(name, desc, chips, tech, badge, color, art, flip=False, badge_color=None, h=None):
    ax = W - 250 if flip else 0
    tx = 30 if flip else 282
    maxw = 590
    n_lines = len(wrap(desc, 18, maxw))
    chip_y = 136 + n_lines * 26 + 8
    h = max(300, chip_y + 34 + 56) if h is None else h
    b = [f'<clipPath id="cp"><rect width="{W}" height="{h}" rx="16"/></clipPath>',
         f'<rect width="{W}" height="{h}" rx="16" fill="{CARD}" stroke="{LINE}"/>',
         f'<g clip-path="url(#cp)"><rect x="{ax}" y="0" width="250" height="{h}" fill="{color}" opacity="0.1"/><rect x="{ax + (0 if flip else 249)}" y="0" width="1.5" height="{h}" fill="{color}" opacity="0.5"/>'
         f'<rect width="{W}" height="5" fill="{color}"/></g>', brackets(W, h, color, 16, 2, 8), art(ax, color)]
    b.append(t(tx, 60, name, 32, TX, 800))
    pb, _ = pill(tx, 74, badge, badge_color or color, 14, 30, False)
    b.append(pb)
    lines = wrap(desc, 18, maxw)
    for i, ln in enumerate(lines):
        b.append(t(tx, 136 + i * 26, ln, 18, "#d3dbe6"))
    y = chip_y
    cs, _ = pill_rows([(c_, color) for c_ in chips], tx, y, tx + maxw + 20, 15, 34, 8)
    b.append(cs)
    b.append(t(tx, h - 22, "  ·  ".join(tech), 16, MU, 600))
    return svg(W, h, "".join(b))


def flagship():
    h = 470
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{CARD}" stroke="{LINE}"/><rect width="{W}" height="{h}" rx="16" fill="url(#hex)"/><rect width="{W}" height="6" rx="3" fill="url(#arm)"/>',
         brackets(W, h, GOLD, 20, 2.4, 8), t(32, 70, "RingBreaker", 46, TX, 800)]
    pb, _ = pill(320, 40, "Flagship · public repo", GOLD, 15, 34, True)
    b.append(pb)
    lines = wrap("Real-time mule-account and money-laundering-ring detection on streaming payment graphs. A causal temporal GNN, and a Kafka to Redis to LightGBM service that scores exactly like the offline pipeline. Ring mining with cycle search, SHAP reasons, and a web console.", 19, 836)
    for i, ln in enumerate(lines):
        b.append(t(32, 116 + i * 28, ln, 19, "#d3dbe6"))
    y0 = 116 + len(lines) * 28 + 6
    pills, _ = pill_rows([("bit-exact train/serve parity", GOLD), ("~10K txn/s", PINK), ("1,137 alerts → 151 rings", PINK)], 32, y0, 880, 16, 38, 10)
    b.append(pills)
    b.append(t(32, y0 + 80, "Minority-class F1 on IBM AMLworld HI-Small, temporal test split", 16, GOLD, 700))
    bars = [("rules", 0.018, "#4a5362"), ("velocity features", 0.488, "#7a8699"), ("+ graph features", 0.664, "#b8c2d1"), ("+ ring mining", 0.717, GOLD)]
    for i, (lab, v, c) in enumerate(bars):
        y = y0 + 96 + i * 28
        b.append(t(32, y + 16, lab, 16, MU, 600))
        bw = max(v / 0.8 * 540, 3)
        b.append(f'<rect x="232" y="{y}" width="{bw:.0f}" height="20" rx="5" fill="{c}"><animate attributeName="width" from="0" to="{bw:.0f}" dur="1.3s" fill="freeze"/></rect>')
        b.append(t(232 + bw + 12, y + 16, f"{v:.3f}", 16, TX, 700))
    return svg(W, h, "".join(b), f"{HEX}{GRAD_ARMOUR}")


def roadmap():
    h = 360
    cols = [("RingBreaker", "Built, being hardened", GOLD, "01", "Real-time fraud-ring detection on payment graphs."),
            ("Downshift", "Planned", PURPLE, "02", "LLM quality at small-model cost."),
            ("Encore", "Planned", PURPLE, "03", "Recommendation systems at scale.")]
    cw, gap = 284, 24
    b = [f'<line x1="40" y1="42" x2="{W - 40}" y2="42" stroke="{LINE}" stroke-width="3" stroke-dasharray="3 9"/>']
    for i, (name, status, c, num, desc) in enumerate(cols):
        x = i * (cw + gap)
        b.append(f'<rect x="{x}" y="84" width="{cw}" height="{h - 94}" rx="14" fill="{CARD}" stroke="{c if i == 0 else LINE}" stroke-width="{1.8 if i == 0 else 1}"/>')
        b.append(brackets(cw, h - 94, c, 12, 1.6, 7).replace('d="M', f'transform="translate({x},84)" d="M'))
        b.append(f'<circle cx="{x + 40}" cy="42" r="26" fill="{BG}" stroke="{c}" stroke-width="3"/>' + t(x + 40, 50, num, 22, c, 800, "middle"))
        if i == 0:
            b.append(f'<circle cx="{x + 40}" cy="42" r="32" fill="none" stroke="{c}"><animate attributeName="r" values="28;40;28" dur="2.4s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values="0.7;0;0.7" dur="2.4s" repeatCount="indefinite"/></circle>')
        b.append(t(x + 20, 132, name, 30, TX, 800))
        pb, _ = pill(x + 20, 148, status, c, 14, 30, i == 0)
        b.append(pb)
        for j, ln in enumerate(wrap(desc, 17, cw - 40)):
            b.append(t(x + 20, 214 + j * 25, ln, 17, "#d3dbe6"))
    return svg(W, h, "".join(b))


def ai_security():
    start = date(2026, 11, 16)
    week = min(52, max(1, (date.today() - start).days // 7 + 1))
    h = 540
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{CARD}" stroke="{LINE}"/><rect width="{W}" height="{h}" rx="16" fill="url(#hex)"/><rect width="{W}" height="6" rx="3" fill="url(#arm)"/>', brackets(W, h, RED, 20, 2.4, 8)]
    b.append(f'<circle cx="64" cy="80" r="46" fill="{GOLD}" opacity="0.14"><animate attributeName="opacity" values="0.1;0.24;0.1" dur="3.5s" repeatCount="indefinite"/></circle><ellipse cx="64" cy="80" rx="46" ry="34" fill="none" stroke="{GOLD}" stroke-width="2.5"/>' + '<path d="M64,56 L92,66 L92,90 C92,104 78,112 64,118 C50,112 36,104 36,90 L36,66 Z" fill="#58a6ff" fill-opacity="0.2" stroke="#58a6ff" stroke-width="3"/><path d="M52,88 L61,97 L78,76" fill="none" stroke="#3fb950" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    b.append(t(124, 54, "AI security study log", 16, GOLD, 700))
    b.append(t(124, 92, "How LLM apps get attacked, and defended", 30, TX, 800))
    b.append(t(124, 124, f"A 52-week plan I started on 16 Nov 2026. Reading first, then building.", 18, "#d3dbe6"))
    px, py, tw, tg = 32, 166, 12.4, 3.6
    for k in range(52):
        x = px + k * (tw + tg)
        if k + 1 < week:
            b.append(f'<rect x="{x:.1f}" y="{py}" width="{tw}" height="26" rx="3" fill="{GOLD}"/>')
        elif k + 1 == week:
            b.append(f'<rect x="{x:.1f}" y="{py}" width="{tw}" height="26" rx="3" fill="{CYAN}"><animate attributeName="opacity" values="1;0.35;1" dur="1.6s" repeatCount="indefinite"/></rect>')
        else:
            b.append(f'<rect x="{x:.1f}" y="{py}" width="{tw}" height="26" rx="3" fill="#1b2330"/>')
    b.append(t(32, py + 54, f"Week {week} of 52", 16, GOLD, 700) + t(W - 32, py + 54, "16 Nov 2026 to 14 Nov 2027", 15, MU, 600, "end"))
    cards = [("01", "PIPE", "Notes done", GREEN, "Prompt injection risk needs two things together: untrusted input and a model that can do something that matters."),
             ("02", "Indirect injection", "In progress", GOLD, "Greshake et al. show the payload can hide in pages, emails and documents the model reads, not only in chat."),
             ("03", "Pickle security", "In progress", GOLD, "Why loading a pickle can run code, and how Trail of Bits' fickling flags it. Studying it to contribute.")]
    cw, gap, top = 268, 16, 262
    for i, (n, title, status, col, desc) in enumerate(cards):
        x = 32 + i * (cw + gap)
        b.append(f'<rect x="{x + 0}" y="{top}" width="{cw}" height="{h - top - 18}" rx="12" fill="#0b1018" stroke="{LINE}"/>' + brackets(cw, h - top - 18, col, 10, 1.6, 7).replace('d="M', f'transform="translate({x},{top})" d="M'))
        b.append(t(x + 18, top + 46, title, 24, TX, 800))
        pb, _ = pill(x + 18, top + 62, status, col, 13.5, 28, False)
        b.append(pb)
        for j, ln in enumerate(wrap(desc, 16, cw - 32, 0.53)):
            b.append(t(x + 18, top + 126 + j * 22, ln, 16, "#d3dbe6"))
    return svg(W, h, "".join(b), f"{HEX}{GRAD_ARMOUR}")


def experience():
    roles = [("Oct 2026 to now", "ROS and Simulation Intern", "Spaceborn · remote", GOLD, "Simulation and ROS work on a Unitree H1 humanoid, plus evaluation pipelines for trajectory prediction."),
             ("Oct 2026 to now", "Founding Team Member", "Vyavahaar · remote", PINK, "Voice-first Android app and FastAPI backend for senior citizens."),
             ("Nov 2025 to Feb 2026", "AI/ML Intern", "LettrBlack · remote", PURPLE, "Early hands-on exposure to the team's AI/ML work.")]
    y, b = 0, []
    for date_, role, org, col, desc in roles:
        lines = wrap(desc, 17, 610)
        h = 28 + 34 + 26 + len(lines) * 25 + 22
        b.append(f'<rect x="0" y="{y}" width="{W}" height="{h}" rx="14" fill="{CARD}" stroke="{LINE}"/><rect x="0" y="{y}" width="5" height="{h}" rx="2.5" fill="{col}"/>' + brackets(W, h, col, 12, 1.6, 7).replace('d="M', f'transform="translate(0,{y})" d="M'))
        b.append(f'<circle cx="34" cy="{y + 40}" r="7" fill="{col}"><animate attributeName="r" values="6;9;6" dur="2.6s" repeatCount="indefinite"/></circle>')
        b.append(t(56, y + 46, date_, 15, col, 700))
        b.append(t(230, y + 46, role, 24, TX, 800))
        b.append(t(230, y + 74, org, 17, MU, 600))
        for j, ln in enumerate(lines):
            b.append(t(230, y + 106 + j * 25, ln, 17, "#d3dbe6"))
        y += h + 14
    return svg(W, y - 14, "".join(b))


def skills():
    rows = [("Languages", GOLD, ["Python", "C++", "Java", "C", "JavaScript", "TypeScript", "SQL"]),
            ("ML", PINK, ["PyTorch", "scikit-learn", "LightGBM", "Graph neural nets", "QLoRA / PEFT"]),
            ("GenAI", PURPLE, ["RAG", "FAISS", "Sentence Transformers", "RAGAS", "ROUGE · BERTScore"]),
            ("Systems", CYAN, ["FastAPI", "Docker", "Redis", "Redpanda (Kafka API)", "Prometheus", "Linux", "Git"]),
            ("Robotics", GREEN, ["ROS 2", "Simulation", "Unitree H1"]),
            ("Security", GOLD, ["Prompt injection", "Indirect injection", "Pickle security"])]
    y, b = 0, []
    for label, col, items in rows:
        pills, ph = pill_rows([(i, col) for i in items], 190, 0, W - 24, 16, 36, 8)
        h = max(ph, 36) + 28
        b.append(f'<rect x="0" y="{y}" width="{W}" height="{h}" rx="12" fill="{CARD}" stroke="{LINE}"/><rect x="0" y="{y}" width="5" height="{h}" rx="2.5" fill="{col}"/>')
        b.append(t(24, y + h / 2 + 7, label, 18, col, 800))
        b.append(f'<g transform="translate(0,{y + 14})">{pills}</g>')
        y += h + 10
    return svg(W, y - 10, "".join(b))


# --------------------------------------------------------------------------------------- live graphs
def fetch_stats():
    now = datetime.now(timezone.utc)
    q = ("query($l:String!,$f:DateTime!,$t:DateTime!){user(login:$l){contributionsCollection(from:$f,to:$t){totalCommitContributions "
         "totalPullRequestContributions contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}} "
         "commitContributionsByRepository(maxRepositories:10){repository{nameWithOwner isPrivate} contributions{totalCount}}}}}")
    out = subprocess.run(["gh", "api", "graphql", "-f", f"query={q}", "-f", f"l={LOGIN}", "-f", f"f={(now - timedelta(days=364)).strftime('%Y-%m-%dT00:00:00Z')}",
                          "-f", f"t={now.strftime('%Y-%m-%dT%H:%M:%SZ')}"], capture_output=True, text=True, check=True).stdout
    return json.loads(out)["data"]["user"]["contributionsCollection"]


def level_color(n, mx):
    if n == 0:
        return "#161b22"
    return "#0e4429" if n <= 2 else "#006d32" if n <= 6 else "#26a641" if n <= 14 else "#39d353" if n <= 60 else "#7ee787"


def heatmap(cc):
    weeks = cc["contributionCalendar"]["weeks"]
    days = [d for wk in weeks for d in wk["contributionDays"]]
    mx = max(d["contributionCount"] for d in days)
    cell, step, left, top = 12.4, 15.5, 38, 70
    h = 216
    b = [f'<rect width="{W}" height="{h}" rx="14" fill="{CARD}" stroke="{LINE}"/>', brackets(W, h, GOLD, 16, 2, 8),
         t(24, 36, "Contribution map", 18, GOLD, 700), t(W - 24, 36, f"{cc['contributionCalendar']['totalContributions']:,} contributions · last 12 months", 15, MU, 500, "end")]
    last_month = None
    for wi, wk in enumerate(weeks):
        x = left + wi * step
        first = wk["contributionDays"][0]["date"]
        m = first[5:7]
        if m != last_month and wi < len(weeks) - 2:
            b.append(t(x, top - 10, datetime.strptime(first, "%Y-%m-%d").strftime("%b"), 13, MU))
            last_month = m
        for d in wk["contributionDays"]:
            dow = datetime.strptime(d["date"], "%Y-%m-%d").weekday()  # Mon=0
            dow = (dow + 1) % 7  # GitHub grid starts on Sunday
            n = d["contributionCount"]
            b.append(f'<rect x="{x:.1f}" y="{top + dow * step:.1f}" width="{cell}" height="{cell}" rx="3" fill="{level_color(n, mx)}"><title>{d["date"]}: {n}</title></rect>')
    for dow, lab in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        b.append(t(8, top + dow * step + 10.5, lab, 12.5, MU))
    lx = W - 24 - 5 * 18 - 70
    b.append(t(lx - 8, h - 16, "less", 13, MU, 400, "end"))
    for i, c in enumerate(["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]):
        b.append(f'<rect x="{lx + i * 18}" y="{h - 28}" width="13" height="13" rx="3" fill="{c}"/>')
    b.append(t(lx + 5 * 18 + 4, h - 16, "more", 13, MU))
    return svg(W, h, "".join(b))


def activity(cc):
    weeks = cc["contributionCalendar"]["weeks"]
    vals = [sum(d["contributionCount"] for d in wk["contributionDays"]) for wk in weeks]
    h, left, right, top, bot = 230, 44, 30, 62, 40
    pw, ph = W - left - right, h - top - bot
    mx = max(vals) or 1
    xs = [left + i * pw / (len(vals) - 1) for i in range(len(vals))]
    ys = [top + ph - v / mx * ph for v in vals]
    path = f"M{xs[0]:.1f},{ys[0]:.1f}"
    for i in range(1, len(vals)):  # smooth
        mx_ = (xs[i - 1] + xs[i]) / 2
        path += f" C{mx_:.1f},{ys[i - 1]:.1f} {mx_:.1f},{ys[i]:.1f} {xs[i]:.1f},{ys[i]:.1f}"
    area = path + f" L{xs[-1]:.1f},{top + ph} L{xs[0]:.1f},{top + ph} Z"
    peak = max(range(len(vals)), key=lambda i: vals[i])
    defs = (f'<linearGradient id="af" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#58a6ff" stop-opacity="0.45"/><stop offset="1" stop-color="#bc8cff" stop-opacity="0.0"/></linearGradient>'
            f'<linearGradient id="al" x1="0" x2="1"><stop offset="0" stop-color="#bc8cff"/><stop offset="1" stop-color="#58a6ff"/></linearGradient>{GLOW}')
    b = [f'<rect width="{W}" height="{h}" rx="14" fill="{CARD}" stroke="{LINE}"/>', brackets(W, h, GOLD, 16, 2, 8),
         t(24, 36, "Weekly activity", 18, GOLD, 700), t(W - 24, 36, "weekly contributions", 15, MU, 500, "end")]
    for g in (0, 0.5, 1):
        y = top + ph - g * ph
        b.append(f'<line x1="{left}" y1="{y:.1f}" x2="{W - right}" y2="{y:.1f}" stroke="{LINE}" stroke-dasharray="3 6"/>' + t(left - 8, y + 4, f"{mx * g:.0f}", 13, MU, 400, "end"))
    b.append(f'<path d="{area}" fill="url(#af)"/><path d="{path}" fill="none" stroke="url(#al)" stroke-width="3" stroke-linecap="round"/>')
    b.append(f'<path d="{path}" fill="none" stroke="{GOLD}" stroke-width="6" opacity="0.25" filter="url(#glow)"/>')
    b.append(f'<circle cx="{xs[peak]:.1f}" cy="{ys[peak]:.1f}" r="6" fill="{BG}" stroke="{GOLD}" stroke-width="3"><animate attributeName="r" values="5;9;5" dur="2s" repeatCount="indefinite"/></circle>')
    lab_x = min(max(xs[peak], left + 60), W - right - 60)
    b.append(t(lab_x, ys[peak] - 14, f"peak {vals[peak]}", 15, GOLD, 700, "middle"))
    for i in range(0, len(weeks), 8):
        d = datetime.strptime(weeks[i]["contributionDays"][0]["date"], "%Y-%m-%d")
        b.append(t(xs[i], h - 14, d.strftime("%b %y"), 13, MU, 400, "middle"))
    return svg(W, h, "".join(b), defs)


def streaks(cc):
    days = [d for wk in cc["contributionCalendar"]["weeks"] for d in wk["contributionDays"]]
    counts = [d["contributionCount"] for d in days]
    best = cur = run = 0
    for n in counts:
        run = run + 1 if n else 0
        best = max(best, run)
    cur = 0
    for n in reversed(counts):
        if n:
            cur += 1
        elif cur or n == 0 and counts[-1] == 0 and cur == 0:
            if cur == 0 and n == 0 and counts.index(counts[-1]) == len(counts) - 1:
                continue  # today empty: do not break the streak yet
            break
    busiest = max(days, key=lambda d: d["contributionCount"])
    return tiles([(f"{cc['totalCommitContributions']:,}", "commits", "public + private, last 12 months", GOLD), (f"{cur}", "current streak", "consecutive days with activity", CYAN),
                  (f"{best}", "longest streak", "days in a row, last 12 months", PINK), (f"{busiest['contributionCount']}", "best day", datetime.strptime(busiest["date"], "%Y-%m-%d").strftime("%d %b %Y"), PURPLE)])


def languages_and_repos(cc):
    repos = json.loads(subprocess.run(["gh", "repo", "list", LOGIN, "--limit", "100", "--no-archived", "--source", "--json", "primaryLanguage,visibility"],
                                      capture_output=True, text=True, check=True).stdout)
    counts = Counter(r["primaryLanguage"]["name"] for r in repos if r["visibility"] == "PUBLIC" and r["primaryLanguage"])
    top = counts.most_common(5)
    total = sum(counts.values())
    palette = [GOLD, CYAN, GREEN, ORANGE, PINK]
    w, h = 440, 320
    # donut
    b = [f'<rect width="{w}" height="{h}" rx="14" fill="{CARD}" stroke="{LINE}"/>', brackets(w, h, GOLD, 14, 1.8, 8), t(22, 36, "Language mix", 18, GOLD, 700),
         t(w - 22, 36, "public, non-fork repos", 14, MU, 500, "end")]
    cx, cy, r, sw = 118, 168, 70, 26
    circ = 2 * math.pi * r
    off = 0
    for (lang, n), col in zip(top, palette):
        frac = n / total
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-dasharray="{frac * circ - 2:.1f} {circ:.1f}" stroke-dashoffset="{-off * circ:.1f}" transform="rotate(-90 {cx} {cy})"/>')
        off += frac
    b.append(t(cx, cy + 2, f"{total}", 34, TX, 800, "middle") + t(cx, cy + 22, "repos", 15, MU, 500, "middle"))
    for i, ((lang, n), col) in enumerate(zip(top, palette)):
        y = 100 + i * 38
        b.append(f'<rect x="222" y="{y - 12}" width="14" height="14" rx="4" fill="{col}"/>' + t(244, y, {"Jupyter Notebook": "Jupyter"}.get(lang, lang), 17, TX, 600) + t(w - 22, y, f"{n / total:.0%}", 17, MU, 600, "end"))
    langs = svg(w, h, "".join(b))
    # commits by public repo
    repo_rows = [(r["repository"]["nameWithOwner"], r["contributions"]["totalCount"]) for r in cc["commitContributionsByRepository"] if not r["repository"]["isPrivate"]][:6]
    b = [f'<rect width="{w}" height="{h}" rx="14" fill="{CARD}" stroke="{LINE}"/>', brackets(w, h, GOLD, 14, 1.8, 8), t(22, 36, "Where the commits go", 18, GOLD, 700),
         t(w - 22, 36, "public repos, 12 mo", 14, MU, 500, "end")]
    mx = max(n for _, n in repo_rows) if repo_rows else 1
    for i, (name, n) in enumerate(repo_rows):
        y = 72 + i * 41
        short = name.split("/")[1]
        short = short if len(short) <= 30 else short[:28] + "…"
        b.append(t(22, y + 10, short, 16, TX, 600) + t(w - 22, y + 10, str(n), 16, MU, 700, "end"))
        bw = max(n / mx * (w - 44), 4)
        b.append(f'<rect x="22" y="{y + 16}" width="{bw:.0f}" height="8" rx="4" fill="url(#rb)"><animate attributeName="width" from="0" to="{bw:.0f}" dur="1.1s" fill="freeze"/></rect>')
    repos_svg = svg(w, h, "".join(b), f'<linearGradient id="rb" x1="0" x2="1"><stop offset="0" stop-color="#a88700"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>')
    return langs, repos_svg


# --------------------------------------------------------------------------------------- profile-style widgets
def _wave(amp, wl, y0, phase=0.0, width=W):
    pts = []
    for x in range(-wl, int(width + wl) + 1, 10):
        pts.append(f"{x},{y0 + amp * math.sin((x / wl) * 2 * math.pi + phase):.1f}")
    return "M" + " L".join(pts)


def wave_header():
    h = 280
    b = [f'<clipPath id="c"><rect width="{W}" height="{h}" rx="16"/></clipPath><g clip-path="url(#c)">', f'<rect width="{W}" height="{h}" fill="url(#g)"/>']
    layers = [(600, [66, 122, 178]), (680, [44, 96, 148, 200]), (760, [52, 104, 156, 208]), (840, [82, 140])]
    pts = [[(x, y) for y in ys] for x, ys in layers]
    k = 0
    for li in range(len(pts) - 1):
        for (x1, y1) in pts[li]:
            for (x2, y2) in pts[li + 1]:
                b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#ffffff" stroke-opacity="0.22" stroke-width="1.2" stroke-dasharray="4 6"><animate attributeName="stroke-dashoffset" from="0" to="-20" dur="{1.6 + (k % 4) * 0.3:.1f}s" repeatCount="indefinite"/></line>')
                k += 1
    for li, layer in enumerate(pts):
        for j, (x, y) in enumerate(layer):
            col = ["#ffffff", "#e8f1ff", "#f3e8ff", "#ffffff"][li]
            b.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{col}" opacity="0.95"><animate attributeName="r" values="8;11;8" dur="{2.2 + ((li + j) % 3) * 0.5:.1f}s" repeatCount="indefinite"/></circle>')
    for amp, wl, y0, ph, op, dur in [(12, 300, 232, 0.0, 0.30, 11), (10, 240, 242, 1.7, 0.55, 8), (8, 200, 254, 3.1, 1.0, 6)]:
        b.append(f'<path d="{_wave(amp, wl, y0, ph)} L{W + wl},{h + 10} L{-wl},{h + 10} Z" fill="#0d1117" opacity="{op}"><animateTransform attributeName="transform" type="translate" from="0,0" to="{-wl},0" dur="{dur}s" repeatCount="indefinite"/></path>')
    b.append('</g>')
    b.append(f'<text x="42" y="118" font-family="{SANS}" font-size="62" fill="#ffffff" font-weight="800" textLength="500" lengthAdjust="spacingAndGlyphs">Kushagra Tewari</text>')
    b.append(t(44, 162, "ML systems  ·  AI security  ·  Robotics", 24, "#eef3fb", 600))
    b.append(t(44, 198, "B.E. Robotics & AI, Bengaluru", 18, "#c9d6ea", 500))
    defs = f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="0.6"><stop offset="0" stop-color="#0d1117"/><stop offset="0.35" stop-color="#0d2a52"/><stop offset="0.7" stop-color="#1f6feb"/><stop offset="1" stop-color="#8957e5"/></linearGradient>'
    return svg(W, h, "".join(b), defs)


def wave_footer():
    h = 150
    b = [f'<clipPath id="c"><rect width="{W}" height="{h}" rx="16"/></clipPath><g clip-path="url(#c)"><rect width="{W}" height="{h}" fill="url(#g)"/>']
    for amp, wl, y0, ph, op, dur in [(9, 260, 34, 0.5, 0.30, 12), (8, 220, 24, 2.2, 0.55, 9), (7, 180, 14, 4.0, 1.0, 7)]:
        b.append(f'<path d="{_wave(amp, wl, y0, ph)} L{W + wl},-10 L{-wl},-10 Z" fill="#0d1117" opacity="{op}"><animateTransform attributeName="transform" type="translate" from="0,0" to="{-wl},0" dur="{dur}s" repeatCount="indefinite"/></path>')
    b.append('</g>')
    b.append(t(W / 2, 98, "Thanks for stopping by", 26, "#ffffff", 700, "middle"))
    b.append(t(W / 2, 128, "Open to AI/ML and software internships", 17, "#e1e8f5", 500, "middle"))
    defs = '<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1f6feb"/><stop offset="1" stop-color="#8957e5"/></linearGradient>'
    return svg(W, h, "".join(b), defs)


LANG_COLORS = {"Python": "#3572A5", "TypeScript": "#3178c6", "Jupyter Notebook": "#DA5B0B", "Kotlin": "#A97BFF", "C++": "#f34b7d", "JavaScript": "#f1e05a"}


def repo_card(name, desc, lang, tags, w=440, h=184):
    b = [f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{CARD}" stroke="{LINE}"/>',
         f'<path d="M22,26 h12 a3,3 0 0 1 3,3 v14 h-15 a3,3 0 0 1 -3,-3 v-11 a3,3 0 0 1 3,-3 z M22,40 h15" fill="none" stroke="{GOLD}" stroke-width="2"/>',
         t(48, 42, name, 21, GOLD, 800)]
    for i, ln in enumerate(wrap(desc, 16, w - 48, 0.54)[:3]):
        b.append(t(24, 78 + i * 22, ln, 16, "#c9d1dc"))
    b.append(f'<circle cx="30" cy="{h - 28}" r="6.5" fill="{LANG_COLORS.get(lang, GOLD)}"/>' + t(44, h - 22, lang, 15, MU, 600))
    x = w - 20
    for tag, col in reversed(tags):
        pw = 15 * 0.58 * len(tag) + 22
        x -= pw
        b.append(f'<rect x="{x:.0f}" y="{h - 44}" width="{pw:.0f}" height="26" rx="13" fill="{col}" fill-opacity="0.14" stroke="{col}" stroke-opacity="0.7"/>' + t(x + pw / 2, h - 26, tag, 13.5, col, 700, "middle"))
        x -= 8
    return svg(w, h, "".join(b))


CUP = "M7 4h10v5a5 5 0 0 1-10 0V4z M7 6H4a3 3 0 0 0 3 4 M17 6h3a3 3 0 0 1-3 4 M12 14v4 M8 20h8"


def trophies(commits, best, repos):
    items = [(f"{commits}", "commits this year"), ("5", "hackathons"), ("53", "contests"),
             ("1,200+", "problems solved"), (f"{best}d", "longest streak"), (f"{repos}", "public repos")]
    W2, h = 1000, 120
    cw = W2 / 6
    b = [f'<rect x="0.5" y="0.5" width="{W2 - 1}" height="{h - 1}" rx="16" fill="{CARD}" stroke="{LINE}"/>']
    for i, (val, lab) in enumerate(items):
        x = i * cw
        if i:
            b.append(f'<line x1="{x:.1f}" y1="30" x2="{x:.1f}" y2="{h - 30}" stroke="{LINE}"/>')
        b.append(t(x + cw / 2, 62, val, 30, TX, 800, "middle"))
        b.append(t(x + cw / 2, 88, lab, 14, MU, 500, "middle"))
    return svg(W2, h, "".join(b))


def stats_card(cc, prof):
    w, h = 440, 320
    rows = [("Total contributions", f"{cc['contributionCalendar']['totalContributions']:,}"), ("Commits", f"{cc['totalCommitContributions']:,}"),
            ("Pull requests", f"{cc['totalPullRequestContributions']}"), ("Public repositories", f"{prof['public_repos']}")]
    if prof["stars"]:
        rows.append(("Stars earned", f"{prof['stars']}"))
    b = [f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{CARD}" stroke="{LINE}"/>', t(22, 40, "GitHub stats", 20, GOLD, 800), t(w - 22, 40, "last 12 months", 14, MU, 500, "end")]
    for i, (lab, val) in enumerate(rows):
        y = 84 + i * 46
        b.append(f'<circle cx="30" cy="{y - 6}" r="5" fill="{GOLD}"/>' + t(48, y, lab, 18, TX, 600) + t(w - 22, y, val, 22, GOLD, 800, "end"))
        b.append(f'<line x1="22" y1="{y + 16}" x2="{w - 22}" y2="{y + 16}" stroke="{LINE}"/>')
    return svg(w, h, "".join(b))


def fetch_profile():
    u = json.loads(subprocess.run(["gh", "api", f"users/{LOGIN}"], capture_output=True, text=True, check=True).stdout)
    repos = json.loads(subprocess.run(["gh", "repo", "list", LOGIN, "--limit", "100", "--no-archived", "--source", "--json", "stargazerCount,visibility"], capture_output=True, text=True, check=True).stdout)
    return {"public_repos": u["public_repos"], "stars": sum(r["stargazerCount"] for r in repos if r["visibility"] == "PUBLIC")}



def project_card(slug, title, kicker, tagline, metrics, stack, shot, accent, badge, fit="slice"):
    """A 1000x400 project card: text, three metrics and stack on the left; the embedded screenshot on the right."""
    import base64
    W2, H2 = 1000, 400
    raw = (OUT / shot).read_bytes()
    mime = {"jpg": "image/jpeg", "png": "image/png", "svg": "image/svg+xml"}[shot.rsplit(".", 1)[1]]
    uri = f"data:{mime};base64," + base64.b64encode(raw).decode()
    defs = (f'<clipPath id="shot-{slug}"><rect x="536" y="62" width="432" height="306" rx="0"/></clipPath>'
            f'<clipPath id="frame-{slug}"><rect x="536" y="36" width="432" height="332" rx="12"/></clipPath>'
            f'<linearGradient id="bar-{slug}" x1="0" x2="1"><stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="{accent}" stop-opacity="0.15"/></linearGradient>')
    b = [f'<rect x="0.5" y="0.5" width="{W2 - 1}" height="{H2 - 1}" rx="18" fill="{CARD}" stroke="{LINE}"/>',
         f'<rect x="1" y="1" width="{W2 - 2}" height="4" rx="2" fill="url(#bar-{slug})"/>',
         t(40, 62, kicker.upper(), 13, accent, 700, ls=1.6),
         t(40, 108, title, 38, TX, 800)]
    bw = 13 * 0.62 * len(badge) + 24
    bx = 40 + 38 * 0.6 * len(title) + 16
    bc = GREEN if badge == "Public" else MU
    b.append(f'<rect x="{bx:.0f}" y="82" width="{bw:.0f}" height="26" rx="13" fill="{bc}" fill-opacity="0.12" stroke="{bc}" stroke-opacity="0.6"/>' + t(bx + bw / 2, 100, badge, 13, bc, 700, "middle"))
    for i, ln in enumerate(wrap(tagline, 18, 460, 0.52)[:2]):
        b.append(t(40, 146 + i * 26, ln, 18, "#c9d1d9"))
    tw, tg, ty = 148, 12, 200
    for i, (num, label) in enumerate(metrics):
        x = 40 + i * (tw + tg)
        b.append(f'<rect x="{x}" y="{ty}" width="{tw}" height="112" rx="12" fill="{BG}" stroke="{LINE}"/>')
        b.append(t(x + 16, ty + 46, num, 30, accent, 800))
        for j, ln in enumerate(wrap(label, 13.5, tw - 26, 0.53)[:2]):
            b.append(t(x + 16, ty + 74 + j * 18, ln, 13.5, MU, 500))
    x = 40
    for tag in stack:
        w = 12.5 * 0.62 * len(tag) + 22
        if x + w > 500:
            break
        b.append(f'<rect x="{x:.0f}" y="334" width="{w:.0f}" height="28" rx="14" fill="none" stroke="{LINE}"/>' + t(x + w / 2, 353, tag, 12.5, "#c9d1d9", 600, "middle", mono=True))
        x += w + 8
    b.append(f'<g clip-path="url(#frame-{slug})"><rect x="536" y="36" width="432" height="332" fill="{BG}"/>'
             f'<rect x="536" y="36" width="432" height="26" fill="#21262d"/>'
             f'<circle cx="554" cy="49" r="5" fill="#f85149"/><circle cx="572" cy="49" r="5" fill="#d29922"/><circle cx="590" cy="49" r="5" fill="#3fb950"/>'
             f'<image href="{uri}" x="536" y="62" width="432" height="306" preserveAspectRatio="{"xMidYMin slice" if fit == "slice" else "xMidYMid meet"}" clip-path="url(#shot-{slug})"/></g>'
             f'<rect x="536.5" y="36.5" width="431" height="331" rx="12" fill="none" stroke="{LINE}"/>')
    return svg(W2, H2, "".join(b), defs)


PROJECTS = [
    ("ringbreaker", "RingBreaker", "Fraud · graphs · streaming", "Real-time money-laundering ring detection on a live stream of payments.",
     [("10K/s", "transactions scored per sec"), ("1.4 ms", "median latency"), ("7.5x", "fewer items to review")],
     ["LightGBM", "GNN", "Kafka", "Redis", "FastAPI"], "shot_ringbreaker.jpg", "#58a6ff", "Public", "slice"),
    ("downshift", "Downshift", "LLM serving · conformal", "A small model answers; a calibrated test sends only the risky queries to an LLM.",
     [("93.8%", "accuracy, teacher level"), ("11–19%", "queries sent to the LLM"), ("5–8x", "fewer LLM FLOPs")],
     ["Qwen2.5", "LoRA", "MiniLM", "CRC", "FastAPI"], "shot_downshift.png", "#bc8cff", "Public", "slice"),
    ("claimsight", "ClaimSight", "Document AI · insurance", "Cashless health-claim decisions within IRDAI's 1-hour rule, every rupee cited.",
     [("90%", "clean bills paid within 1%"), ("56%", "scanned bills within 1%"), ("24/24", "rules drafted right by a 7B LLM")],
     ["OCR", "Layout model", "SapBERT", "Rules"], "shot_claimsight.png", "#f0883e", "Private", "slice"),
    ("freshcast", "FreshCast", "Forecasting · operations", "Stock orders for 10-minute grocery stores when sell-outs hide true demand.",
     [("28.4%", "WAPE, vs 39.0% naive"), ("+57%", "profit vs heuristic"), ("35/35", "cost scenarios won")],
     ["LightGBM", "Chronos-2", "MIP", "Dagster"], "shot_freshcast.jpg", "#3fb950", "Public", "slice"),
    ("traceproof", "TraceProof", "Hackathon build", "Names the broken Kubernetes service and shows the trace, log or change that proves it.",
     [("96", "unseen faults, blind test"), ("0", "wrong services named"), ("1", "false alarm in total")],
     ["Gemini", "Kubernetes", "Jaeger", "React"], "shot_traceproof.jpg", "#f778ba", "Private", "slice"),
    ("encore", "Encore", "Recommender systems", "Next-track recommendation on 46M real listening events from Yandex Music.",
     [("0.137", "NDCG@10, our SASRec"), ("1.8x", "the paper's SASRec"), ("0.211", "simple replay, still best")],
     ["SASRec", "EASE", "ALS", "PyTorch"], "shot_encore.png", "#39c5cf", "Public", "slice"),
]


def hack_card(slug, title, desc, stack, shot, accent, event="Hackathon build"):
    """A 1000x330 hackathon card: text on the left, the app's frontend on the right."""
    import base64
    W2, H2 = 1000, 330
    uri = "data:image/jpeg;base64," + base64.b64encode((OUT / shot).read_bytes()).decode()
    defs = (f'<clipPath id="hs-{slug}"><rect x="536" y="62" width="432" height="236"/></clipPath>'
            f'<clipPath id="hf-{slug}"><rect x="536" y="36" width="432" height="262" rx="12"/></clipPath>')
    b = [f'<rect x="0.5" y="0.5" width="{W2 - 1}" height="{H2 - 1}" rx="18" fill="{CARD}" stroke="{LINE}"/>',
         f'<rect x="1" y="40" width="4" height="{H2 - 80}" rx="2" fill="{accent}"/>',
         t(40, 66, event.upper(), 13, accent, 700, ls=1.6), t(40, 112, title, 36, TX, 800)]
    for i, ln in enumerate(wrap(desc, 18, 450, 0.52)[:3]):
        b.append(t(40, 154 + i * 27, ln, 18, "#c9d1d9"))
    x = 40
    for tag in stack:
        w = 12.5 * 0.62 * len(tag) + 22
        b.append(f'<rect x="{x:.0f}" y="260" width="{w:.0f}" height="28" rx="14" fill="none" stroke="{LINE}"/>' + t(x + w / 2, 279, tag, 12.5, "#c9d1d9", 600, "middle", mono=True))
        x += w + 8
    b.append(f'<g clip-path="url(#hf-{slug})"><rect x="536" y="36" width="432" height="262" fill="{BG}"/>'
             f'<rect x="536" y="36" width="432" height="26" fill="#21262d"/>'
             f'<circle cx="554" cy="49" r="5" fill="#f85149"/><circle cx="572" cy="49" r="5" fill="#d29922"/><circle cx="590" cy="49" r="5" fill="#3fb950"/>'
             f'<image href="{uri}" x="536" y="62" width="432" height="236" preserveAspectRatio="xMinYMin slice" clip-path="url(#hs-{slug})"/></g>'
             f'<rect x="536.5" y="36.5" width="431" height="261" rx="12" fill="none" stroke="{LINE}"/>')
    return svg(W2, H2, "".join(b), defs)


HACKS = [
    ("asha", "ASHA Voice Copilot", "Voice-first assistant for ASHA health workers: speak a pregnancy home visit in five languages; urgent cases reach the nurse.",
     ["Next.js", "TypeScript", "Supabase"], "shot_asha.jpg", "#f778ba"),
    ("mechai", "MECH-AI", "Describe a part in plain English or upload a drawing: get parametric 3D CAD, then check stress and safety factor under load.",
     ["Python", "build123d", "Gradio", "CalculiX"], "shot_mechai.jpg", "#58a6ff"),
    ("dadi", "Dadi", "A scam-awareness practice call: a grandmother persona answers in Hindi and Hinglish and slows the caller down, while a human stays in control.",
     ["Python", "Speech AI", "Hinglish"], "shot_dadi.jpg", "#f0883e"),
]


def section(num, title, note=""):
    W2, h = 1000, 70
    b = [t(0, 44, num, 15, "#58a6ff", 700, mono=True), t(42, 46, title, 28, TX, 800)]
    lx = 42 + 28 * 0.58 * len(title) + 24
    b.append(f'<line x1="{lx:.0f}" y1="37" x2="{W2 if not note else W2 - 12 * 0.6 * len(note) - 20:.0f}" y2="37" stroke="{LINE}"/>')
    if note:
        b.append(t(W2, 42, note, 13, MU, 500, "end"))
    return svg(W2, h, "".join(b))


def link_button(label, accent):
    w, h = 176, 46
    b = [f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="23" fill="{CARD}" stroke="{LINE}"/>',
         f'<circle cx="26" cy="23" r="5" fill="{accent}"/>', t(42, 29, label, 16, TX, 600), t(w - 22, 29, "↗", 16, MU, 600, "end")]
    return svg(w, h, "".join(b))


def intro():
    W2, h = 1000, 230
    b = [f'<rect x="0.5" y="0.5" width="{W2 - 1}" height="{h - 1}" rx="18" fill="{CARD}" stroke="{LINE}"/>',
         t(44, 78, "I build ML systems end to end", 30, TX, 800),
         t(44, 118, "and measure them honestly: seeds, confidence intervals,", 20, "#c9d1d9"),
         t(44, 146, "and the negative results written down.", 20, "#c9d1d9"),
         t(44, 190, "B.E. Robotics & AI  ·  DSCE, Bengaluru  ·  2024–2028", 15, MU, 500)]
    rows = [("FOCUS", "AI security and generative AI (LLMs)"), ("SEEKING", "AI/ML and software internships")]
    b.append(f'<line x1="610" y1="40" x2="610" y2="{h - 40}" stroke="{LINE}"/>')
    for i, (k, v) in enumerate(rows):
        y = 92 + i * 64
        b.append(t(640, y, k, 12.5, "#58a6ff", 700, ls=1.6))
        b.append(t(640, y + 23, v, 16.5, TX, 500))
    return svg(W2, h, "".join(b))


TOOLKIT = [
    ("Modelling", "#58a6ff", ["PyTorch", "LightGBM", "Graph neural nets", "scikit-learn", "Conformal prediction"]),
    ("LLMs", "#bc8cff", ["Hugging Face", "LoRA / QLoRA", "Distillation", "RAG + FAISS", "Ollama"]),
    ("Systems", "#3fb950", ["FastAPI", "Kafka / Redpanda", "Redis", "Docker", "Kubernetes"]),
    ("Data & MLOps", "#f0883e", ["SQL", "Dagster", "MLflow", "Prometheus", "C++ · Java · TS"]),
]


def toolkit():
    W2, h = 1000, 250
    cw = W2 / 4
    b = [f'<rect x="0.5" y="0.5" width="{W2 - 1}" height="{h - 1}" rx="18" fill="{CARD}" stroke="{LINE}"/>']
    for i, (head, col, items) in enumerate(TOOLKIT):
        x = i * cw + 36
        if i:
            b.append(f'<line x1="{i * cw:.0f}" y1="32" x2="{i * cw:.0f}" y2="{h - 32}" stroke="{LINE}"/>')
        b.append(f'<rect x="{x}" y="38" width="22" height="4" rx="2" fill="{col}"/>')
        b.append(t(x, 72, head, 18, TX, 700))
        for j, it in enumerate(items):
            b.append(t(x, 110 + j * 27, it, 17, "#c9d1d9", 500))
    return svg(W2, h, "".join(b))

def static_assets():
    G, P = GOLD, PURPLE
    cards = {f"project_{p[0]}": project_card(*p) for p in PROJECTS}
    cards.update({f"hack_{h[0]}": hack_card(*h) for h in HACKS})
    cards.update({"intro": intro(), "toolkit": toolkit(),
                  "sec_work": section("01", "Selected work", "click a card for the repo"), "sec_hack": section("02", "Hackathons", "team builds"),
                  "sec_tools": section("03", "Toolkit"), "sec_github": section("04", "On GitHub", "updated daily"),
                  "btn_linkedin": link_button("LinkedIn", "#0a66c2"), "btn_email": link_button("Email", "#f85149"),
                  "btn_codolio": link_button("Codolio", "#f0883e")})
    return {
        **cards,
        "header": wave_header(), "footer": wave_footer(),

    }


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    files = static_assets()
    if "--static" not in sys.argv:
        try:
            cc = fetch_stats()
            files["heatmap"] = heatmap(cc)
            files["activity"] = activity(cc)
            prof = fetch_profile()
            files["languages"], _repos = languages_and_repos(cc)
            files["stats"] = stats_card(cc, prof)
            days = [d["contributionCount"] for wk in cc["contributionCalendar"]["weeks"] for d in wk["contributionDays"]]
            best = run = 0
            for n in days:
                run = run + 1 if n else 0
                best = max(best, run)
            files["trophies"] = trophies(cc["totalCommitContributions"], best, prof["public_repos"])
        except Exception as ex:  # keep the previous graphs rather than fail the whole run
            print("live graphs skipped:", ex)
    for name, content in files.items():
        (OUT / f"{name}.svg").write_text(content)
        print("wrote", name)
    # Fingerprint every asset link in the README so browsers and GitHub's cache fetch a changed image at once.
    import hashlib, re
    RAW = f"https://raw.githubusercontent.com/{LOGIN}/{LOGIN}/main/assets"
    readme = OUT.parent / "README.md"
    def _stamp(m):
        f = OUT / m.group(1)
        v = hashlib.sha1(f.read_bytes()).hexdigest()[:8] if f.exists() else None
        return f'src="{RAW}/{m.group(1)}' + (f'?v={v}"' if v else '"')
    readme.write_text(re.sub(r'src="(?:assets|' + re.escape(RAW) + r')/([\w.-]+)(?:\?v=\w+)?"', _stamp, readme.read_text()))
