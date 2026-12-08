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
from datetime import datetime, timedelta, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"
LOGIN = "Kushagra514"
BG, CARD, LINE, TX, MU = "#07090d", "#0f141b", "#243040", "#e8eef5", "#93a1b3"
GOLD, RED, CYAN, GREEN, PURPLE, PINK, ORANGE = "#ffc233", "#e63946", "#4de1ff", "#3ddc97", "#b794f6", "#f472b6", "#ff7a2f"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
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
    i = inset
    pts = [(i, i, 1, 1), (w - i, i, -1, 1), (i, h - i, 1, -1), (w - i, h - i, -1, -1)]
    return "".join(f'<path d="M{x} {y + dy * n} L{x} {y} L{x + dx * n} {y}" fill="none" stroke="{color}" stroke-width="{sw}"/>' for x, y, dx, dy in pts)


HEX = (f'<pattern id="hex" width="28" height="49" patternUnits="userSpaceOnUse"><path fill="{GOLD}" fill-opacity="0.055" fill-rule="evenodd" '
       'd="M13.99 9.25l13 7.5v15l-13 7.5L1 31.75v-15l12.99-7.5zM3 17.9v12.7l10.99 6.34 11-6.35V17.9l-11-6.34L3 17.9zM0 15l12.98-7.5V0h-2v6.35L0 12.69v2.3zm0 18.5L12.98 41v8h-2v-6.85L0 35.81v-2.3zM15 0v7.5L27.99 15H28v-2.3l-10.99-6.35V0h-2zm0 49v-8l12.99-7.5H28v2.31l-11 6.35V49h-2z"/></pattern>')
GRAD_ARMOUR = f'<linearGradient id="arm" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset="0.55" stop-color="{ORANGE}"/><stop offset="1" stop-color="{RED}"/></linearGradient>'
GLOW = '<filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="6"/></filter>'


def pill(x, y, label, color, size=13.5, h=32, filled=True, mono=False):
    w = (size * 0.62 if mono else size * 0.56) * len(label) + 28
    return (f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="{h / 2}" fill="{color}" fill-opacity="{0.2 if filled else 0.1}" stroke="{color}" stroke-opacity="0.85"/>'
            + t(x + w / 2, y + h / 2 + size * 0.35, label, size, color, 700, "middle", mono)), w


# --------------------------------------------------------------------------------------- banner
def banner():
    h = 330
    cx, cy = 765, 142
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="url(#bg)" stroke="{LINE}"/><rect width="{W}" height="{h}" rx="16" fill="url(#hex)"/>']
    # scan line
    b.append(f'<rect x="0" y="0" width="{W}" height="2" fill="{CYAN}" opacity="0.35"><animate attributeName="y" from="8" to="{h - 8}" dur="5s" repeatCount="indefinite"/></rect>')
    # arc reactor
    b.append(f'<circle cx="{cx}" cy="{cy}" r="96" fill="{CYAN}" opacity="0.18" filter="url(#glow)"><animate attributeName="opacity" values="0.1;0.28;0.1" dur="3s" repeatCount="indefinite"/></circle>')
    for r, dash, col, dur, rev in [(104, "4 12", GOLD, 24, False), (86, "34 10", RED, 16, True), (68, "2 7", CYAN, 10, False)]:
        a, c = ("360", "0") if rev else ("0", "360")
        b.append(f'<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="{dash}" opacity="0.9"/>'
                 f'<animateTransform attributeName="transform" type="rotate" from="{a} {cx} {cy}" to="{c} {cx} {cy}" dur="{dur}s" repeatCount="indefinite"/></g>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="52" fill="#0a1a22" stroke="{CYAN}" stroke-width="2"/>')
    for k in range(10):  # coil segments
        a = math.radians(k * 36)
        b.append(f'<line x1="{cx + 40 * math.cos(a):.1f}" y1="{cy + 40 * math.sin(a):.1f}" x2="{cx + 50 * math.cos(a):.1f}" y2="{cy + 50 * math.sin(a):.1f}" stroke="{CYAN}" stroke-width="5" stroke-linecap="round" opacity="0.8"/>')
    tri = " ".join(f"{cx + 30 * math.cos(math.radians(-90 + i * 120)):.1f},{cy + 30 * math.sin(math.radians(-90 + i * 120)):.1f}" for i in range(3))
    b.append(f'<polygon points="{tri}" fill="#d9fbff" opacity="0.95"><animate attributeName="opacity" values="0.7;1;0.7" dur="2s" repeatCount="indefinite"/></polygon>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="12" fill="#ffffff"/>')
    # text
    b.append(t(40, 56, "J.A.R.V.I.S.  //  PROFILE ONLINE", 13, GOLD, 700, mono=True, ls=3))
    b.append(f'<circle cx="26" cy="51" r="4" fill="{GREEN}"><animate attributeName="opacity" values="1;0.2;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    b.append(t(38, 126, "Kushagra Tewari", 56, "url(#arm)", 800))
    b.append(t(40, 170, "I build ML systems end to end: the data, the model,", 20, TX, 500))
    b.append(t(40, 198, "the serving path, and the tools people use to act on it.", 20, TX, 500))
    x = 40
    for label, color in [("ML SYSTEMS", GOLD), ("LLM SECURITY", RED), ("ROBOTICS · ROS 2", CYAN), ("OPEN TO AI/ML INTERNSHIPS", GREEN)]:
        p, pw = pill(x, 262, label, color, 13.5, 36, True, True)
        b.append(p)
        x += pw + 10
        if x > 760 and label != "OPEN TO AI/ML INTERNSHIPS":
            pass
    b.append(brackets(W, h, GOLD, 22, 2.6, 8))
    defs = (f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#05070a"/><stop offset="1" stop-color="#141c2b"/></linearGradient>{HEX}{GRAD_ARMOUR}{GLOW}')
    return svg(W, h, "".join(b), defs)


def divider(label=""):
    h = 34
    b = [f'<line x1="0" y1="17" x2="{W}" y2="17" stroke="{LINE}" stroke-width="2"/>',
         f'<line x1="0" y1="17" x2="{W}" y2="17" stroke="{GOLD}" stroke-width="2" stroke-dasharray="40 {W}"><animate attributeName="stroke-dashoffset" from="0" to="-{W + 40}" dur="4.5s" repeatCount="indefinite"/></line>',
         f'<polygon points="{W / 2},6 {W / 2 + 11},17 {W / 2},28 {W / 2 - 11},17" fill="{BG}" stroke="{GOLD}" stroke-width="2"/><circle cx="{W / 2}" cy="17" r="3" fill="{RED}"/>']
    return svg(W, h, "".join(b))


# --------------------------------------------------------------------------------------- tiles
def tiles(items, h=128, name="tiles"):
    gap = 14
    cw = (W - gap * (len(items) - 1)) / len(items)
    b = []
    for i, (big, label, sub, c) in enumerate(items):
        x = i * (cw + gap)
        b.append(f'<rect x="{x:.1f}" y="0" width="{cw:.1f}" height="{h}" rx="12" fill="{CARD}" stroke="{LINE}"/><rect x="{x:.1f}" y="0" width="{cw:.1f}" height="4" rx="2" fill="{c}"/>')
        b.append(brackets(cw, h, c, 9, 1.6, 7).replace('d="M', f'transform="translate({x:.1f},0)" d="M'))
        b.append(t(x + 20, 56, big, 38, c, 800))
        b.append(t(x + 20, 82, label, 16, TX, 700))
        for j, line in enumerate(textwrap.wrap(sub, 28)[:2]):
            b.append(t(x + 20, 102 + j * 15, line, 12.5, MU))
    return svg(W, h, "".join(b))


# --------------------------------------------------------------------------------------- cards
def chips_rows(chips, x0, y, maxw, color, size=13, h=30):
    out, x, row = [], x0, 0
    for c in chips:
        w = size * 0.56 * len(c) + 28
        if x + w > x0 + maxw:
            x, row = x0, row + 1
        p, _ = pill(x, y + row * (h + 8), c, color, size, h, True)
        out.append(p)
        x += w + 8
    return "".join(out), row + 1


def project_card(name, tagline, chips, tags, badge, color, badge_color=None, w=440, h=340):
    b = [f'<rect width="{w}" height="{h}" rx="14" fill="{CARD}" stroke="{LINE}"/>',
         f'<rect width="{w}" height="5" rx="2.5" fill="{color}"/>',
         f'<circle cx="{w - 20}" cy="30" r="120" fill="{color}" opacity="0.06"/>', brackets(w, h, color, 14, 1.8, 8)]
    b.append(t(24, 54, name, 26, TX, 800))
    pb, _ = pill(24, 68, badge, badge_color or color, 12.5, 26, False)
    b.append(pb)
    lines = textwrap.wrap(tagline, 44)
    for i, ln in enumerate(lines):
        b.append(t(24, 124 + i * 23, ln, 16, "#cdd6e2"))
    y = 124 + len(lines) * 23 + 12
    cs, rows = chips_rows(chips, 24, y, w - 48, color)
    b.append(cs)
    # tags pinned to bottom
    x, ty = 24, h - 40
    for tag in tags:
        tw = 7.4 * len(tag) + 20
        b.append(f'<rect x="{x}" y="{ty}" width="{tw:.0f}" height="26" rx="6" fill="#1b2330"/>' + t(x + tw / 2, ty + 18, tag, 13, MU, 600, "middle"))
        x += tw + 6
    return svg(w, h, "".join(b))


def flagship():
    h = 446
    b = [f'<rect width="{W}" height="{h}" rx="16" fill="{CARD}" stroke="{LINE}"/><rect width="{W}" height="{h}" rx="16" fill="url(#hex)"/><rect width="{W}" height="6" rx="3" fill="url(#arm)"/>',
         brackets(W, h, GOLD, 20, 2.4, 8), t(32, 66, "RingBreaker", 42, TX, 800)]
    pb, _ = pill(300, 38, "FLAGSHIP · PUBLIC", GREEN, 13, 30, True, True)
    b.append(pb)
    for i, ln in enumerate(textwrap.wrap("Real-time mule-account and money-laundering-ring detection on streaming payment graphs: leakage-free features, a causal temporal GNN, a Kafka → Redis → LightGBM service that scores bit-identically to the offline pipeline, ring mining with cycle search, TreeSHAP reasons and a web console.", 84)):
        b.append(t(32, 104 + i * 25, ln, 17, "#cdd6e2"))
    x = 32
    for label, c in [("bit-exact train/serve parity", GREEN), ("~10K txn/s", CYAN), ("1,137 alerts → 151 rings", RED)]:
        p, pw = pill(x, 206, label, c, 14, 34, True)
        b.append(p)
        x += pw + 10
    x = 32
    for tag in ["PyTorch", "LightGBM", "Redpanda (Kafka API)", "Redis + Lua", "FastAPI", "Docker Compose", "polars"]:
        tw = 7.4 * len(tag) + 20
        b.append(f'<rect x="{x}" y="254" width="{tw:.0f}" height="26" rx="6" fill="#1b2330"/>' + t(x + tw / 2, 272, tag, 13, MU, 600, "middle"))
        x += tw + 6
    b.append(t(32, 326, "MINORITY-CLASS F1 · IBM AMLworld HI-Small · temporal test split", 12.5, GOLD, 700, mono=True, ls=1))
    bars = [("rules", 0.018, "#5b6676"), ("velocity features", 0.488, CYAN), ("+ graph features", 0.664, GOLD), ("+ ring mining", 0.717, RED)]
    for i, (lab, v, c) in enumerate(bars):
        y = 344 + i * 22
        b.append(t(32, y + 12, lab, 13, MU, 600))
        bw = max(v / 0.8 * 560, 3)
        b.append(f'<rect x="200" y="{y}" width="{bw:.0f}" height="14" rx="4" fill="{c}"><animate attributeName="width" from="0" to="{bw:.0f}" dur="1.3s" fill="freeze"/></rect>')
        b.append(t(200 + bw + 10, y + 12, f"{v:.3f}", 13.5, TX, 700))
    return svg(W, h, "".join(b), f"{HEX}{GRAD_ARMOUR}")


def roadmap():
    h = 320
    cols = [("RingBreaker", "BUILT · HARDENING", GREEN, "01", "Laundering-ring detection on payment graphs: features, causal GNN, streaming service, ring mining, console."),
            ("Downshift", "PLANNED", GOLD, "02", "LLM quality at small-model cost: distil a large model, then a conformal cascade that defers to it only when unsure."),
            ("Encore", "PLANNED", PURPLE, "03", "Recommendation at scale: retrieval, ranking and re-ranking plus a generative Semantic-ID recommender on Yandex Yambda.")]
    cw, gap = 284, 24
    b = [f'<line x1="40" y1="42" x2="{W - 40}" y2="42" stroke="{LINE}" stroke-width="3" stroke-dasharray="3 9"/>']
    for i, (name, status, c, num, desc) in enumerate(cols):
        x = i * (cw + gap)
        b.append(f'<rect x="{x}" y="84" width="{cw}" height="226" rx="14" fill="{CARD}" stroke="{c if i == 0 else LINE}" stroke-width="{1.8 if i == 0 else 1}"/>')
        b.append(brackets(cw, 226, c, 12, 1.6, 7).replace('d="M', f'transform="translate({x},84)" d="M'))
        b.append(f'<circle cx="{x + 40}" cy="42" r="26" fill="{BG}" stroke="{c}" stroke-width="3"/>' + t(x + 40, 50, num, 22, c, 800, "middle"))
        if i == 0:
            b.append(f'<circle cx="{x + 40}" cy="42" r="32" fill="none" stroke="{c}"><animate attributeName="r" values="28;40;28" dur="2.4s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values="0.7;0;0.7" dur="2.4s" repeatCount="indefinite"/></circle>')
        b.append(t(x + 20, 126, name, 27, TX, 800))
        pb, _ = pill(x + 20, 140, status, c, 12, 26, i == 0, True)
        b.append(pb)
        for j, ln in enumerate(textwrap.wrap(desc, 30)):
            b.append(t(x + 20, 198 + j * 22, ln, 15.5, "#cdd6e2"))
    return svg(W, h, "".join(b))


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
        return "#151b24"
    q = n / max(mx, 1)
    return "#7a2029" if q < 0.15 else "#b32a35" if q < 0.4 else RED if q < 0.7 else ORANGE if q < 0.9 else GOLD


def heatmap(cc):
    weeks = cc["contributionCalendar"]["weeks"]
    days = [d for wk in weeks for d in wk["contributionDays"]]
    mx = max(d["contributionCount"] for d in days)
    cell, step, left, top = 12.4, 15.5, 38, 70
    h = 216
    b = [f'<rect width="{W}" height="{h}" rx="14" fill="{CARD}" stroke="{LINE}"/>', brackets(W, h, GOLD, 16, 2, 8),
         t(24, 36, "CONTRIBUTION MATRIX", 14, GOLD, 700, mono=True, ls=2), t(W - 24, 36, f"{cc['contributionCalendar']['totalContributions']:,} contributions · last 12 months", 14, MU, 500, "end")]
    last_month = None
    for wi, wk in enumerate(weeks):
        x = left + wi * step
        first = wk["contributionDays"][0]["date"]
        m = first[5:7]
        if m != last_month and wi < len(weeks) - 2:
            b.append(t(x, top - 10, datetime.strptime(first, "%Y-%m-%d").strftime("%b"), 11.5, MU))
            last_month = m
        for d in wk["contributionDays"]:
            dow = datetime.strptime(d["date"], "%Y-%m-%d").weekday()  # Mon=0
            dow = (dow + 1) % 7  # GitHub grid starts on Sunday
            n = d["contributionCount"]
            b.append(f'<rect x="{x:.1f}" y="{top + dow * step:.1f}" width="{cell}" height="{cell}" rx="3" fill="{level_color(n, mx)}"><title>{d["date"]}: {n}</title></rect>')
    for dow, lab in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        b.append(t(8, top + dow * step + 10.5, lab, 10.5, MU))
    lx = W - 24 - 5 * 18 - 70
    b.append(t(lx - 8, h - 16, "less", 11.5, MU, 400, "end"))
    for i, c in enumerate(["#151b24", "#7a2029", "#b32a35", ORANGE, GOLD]):
        b.append(f'<rect x="{lx + i * 18}" y="{h - 28}" width="13" height="13" rx="3" fill="{c}"/>')
    b.append(t(lx + 5 * 18 + 4, h - 16, "more", 11.5, MU))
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
    defs = (f'<linearGradient id="af" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0.55"/><stop offset="1" stop-color="{RED}" stop-opacity="0.02"/></linearGradient>'
            f'<linearGradient id="al" x1="0" x2="1"><stop offset="0" stop-color="{RED}"/><stop offset="0.6" stop-color="{ORANGE}"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>{GLOW}')
    b = [f'<rect width="{W}" height="{h}" rx="14" fill="{CARD}" stroke="{LINE}"/>', brackets(W, h, GOLD, 16, 2, 8),
         t(24, 36, "ACTIVITY SIGNAL", 14, GOLD, 700, mono=True, ls=2), t(W - 24, 36, "weekly contributions", 14, MU, 500, "end")]
    for g in (0, 0.5, 1):
        y = top + ph - g * ph
        b.append(f'<line x1="{left}" y1="{y:.1f}" x2="{W - right}" y2="{y:.1f}" stroke="{LINE}" stroke-dasharray="3 6"/>' + t(left - 8, y + 4, f"{mx * g:.0f}", 11, MU, 400, "end"))
    b.append(f'<path d="{area}" fill="url(#af)"/><path d="{path}" fill="none" stroke="url(#al)" stroke-width="3" stroke-linecap="round"/>')
    b.append(f'<path d="{path}" fill="none" stroke="{GOLD}" stroke-width="6" opacity="0.25" filter="url(#glow)"/>')
    b.append(f'<circle cx="{xs[peak]:.1f}" cy="{ys[peak]:.1f}" r="6" fill="{BG}" stroke="{GOLD}" stroke-width="3"><animate attributeName="r" values="5;9;5" dur="2s" repeatCount="indefinite"/></circle>')
    lab_x = min(max(xs[peak], left + 60), W - right - 60)
    b.append(t(lab_x, ys[peak] - 14, f"peak {vals[peak]}", 13, GOLD, 700, "middle"))
    for i in range(0, len(weeks), 8):
        d = datetime.strptime(weeks[i]["contributionDays"][0]["date"], "%Y-%m-%d")
        b.append(t(xs[i], h - 14, d.strftime("%b %y"), 11.5, MU, 400, "middle"))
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
                  (f"{best}", "longest streak", "days in a row, last 12 months", RED), (f"{busiest['contributionCount']}", "best day", datetime.strptime(busiest["date"], "%Y-%m-%d").strftime("%d %b %Y"), GREEN)], 128)


def languages_and_repos(cc):
    repos = json.loads(subprocess.run(["gh", "repo", "list", LOGIN, "--limit", "100", "--no-archived", "--source", "--json", "primaryLanguage,visibility"],
                                      capture_output=True, text=True, check=True).stdout)
    counts = Counter(r["primaryLanguage"]["name"] for r in repos if r["visibility"] == "PUBLIC" and r["primaryLanguage"])
    top = counts.most_common(5)
    total = sum(counts.values())
    palette = [GOLD, RED, CYAN, GREEN, PURPLE]
    w, h = 440, 300
    # donut
    b = [f'<rect width="{w}" height="{h}" rx="14" fill="{CARD}" stroke="{LINE}"/>', brackets(w, h, GOLD, 14, 1.8, 8), t(22, 36, "LANGUAGE MIX", 14, GOLD, 700, mono=True, ls=2),
         t(w - 22, 36, "public, non-fork repos", 12.5, MU, 500, "end")]
    cx, cy, r, sw = 118, 168, 70, 26
    circ = 2 * math.pi * r
    off = 0
    for (lang, n), col in zip(top, palette):
        frac = n / total
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-dasharray="{frac * circ - 2:.1f} {circ:.1f}" stroke-dashoffset="{-off * circ:.1f}" transform="rotate(-90 {cx} {cy})"/>')
        off += frac
    b.append(t(cx, cy + 2, f"{total}", 30, TX, 800, "middle") + t(cx, cy + 22, "repos", 13, MU, 500, "middle"))
    for i, ((lang, n), col) in enumerate(zip(top, palette)):
        y = 96 + i * 36
        b.append(f'<rect x="222" y="{y - 12}" width="14" height="14" rx="4" fill="{col}"/>' + t(244, y, lang if len(lang) < 17 else lang[:15] + "…", 15, TX, 600) + t(w - 22, y, f"{n / total:.0%}", 15, MU, 600, "end"))
    langs = svg(w, h, "".join(b))
    # commits by public repo
    repo_rows = [(r["repository"]["nameWithOwner"], r["contributions"]["totalCount"]) for r in cc["commitContributionsByRepository"] if not r["repository"]["isPrivate"]][:6]
    b = [f'<rect width="{w}" height="{h}" rx="14" fill="{CARD}" stroke="{LINE}"/>', brackets(w, h, GOLD, 14, 1.8, 8), t(22, 36, "WHERE THE COMMITS GO", 14, GOLD, 700, mono=True, ls=2),
         t(w - 22, 36, "public repos, 12 mo", 12.5, MU, 500, "end")]
    mx = max(n for _, n in repo_rows) if repo_rows else 1
    for i, (name, n) in enumerate(repo_rows):
        y = 70 + i * 38
        short = name.split("/")[1]
        short = short if len(short) <= 30 else short[:28] + "…"
        b.append(t(22, y + 10, short, 13.5, TX, 600) + t(w - 22, y + 10, str(n), 13.5, MU, 700, "end"))
        bw = max(n / mx * (w - 44), 4)
        b.append(f'<rect x="22" y="{y + 16}" width="{bw:.0f}" height="8" rx="4" fill="url(#rb)"><animate attributeName="width" from="0" to="{bw:.0f}" dur="1.1s" fill="freeze"/></rect>')
    repos_svg = svg(w, h, "".join(b), f'<linearGradient id="rb" x1="0" x2="1"><stop offset="0" stop-color="{RED}"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>')
    return langs, repos_svg


def static_assets():
    return {
        "banner": banner(), "divider": divider(),
        "stats": tiles([("4", "hackathon builds", "ASHA · NEXEN · TraceProof · MECH-AI", GOLD), ("3", "roles", "Spaceborn · Vyavahaar · LettrBlack", RED),
                        ("1,200+", "problems solved", "LeetCode · CodeChef · Codeforces · GfG", CYAN), ("53", "contests", "competitive programming", GREEN)]),
        "flagship": flagship(), "roadmap": roadmap(),
        "asha": project_card("ASHA Voice Copilot", "Voice-first assistant for ASHA health workers recording pregnancy home visits in five languages. A rule engine, not an AI, flags each visit Normal, Refer or Urgent.",
                             ["5 languages", "offline-first", "334 tests"], ["TypeScript", "Docker", "Supabase", "Sarvam"], "HACKATHON · TOP CONTRIBUTOR", GOLD, GREEN),
        "traceproof": project_card("TraceProof", "AI incident investigation for Kubernetes. Gemini proposes causes, plain code verifies them against traces, logs and events, and a human approves any fix. I own the backend.",
                                   ["CODERED'26", "12 injected faults", "human-approved fixes"], ["Python", "Gemini", "Kubernetes", "Jaeger"], "HACKATHON · PRIVATE", PURPLE, GOLD),
        "nexen": project_card("Team NEXEN", "Rainfall post-processing for Smart India Hackathon 2026: classify the day's weather regime, then route each forecast to a matching bias-correction model.",
                              ["109 districts", "928K+ grid-days", "92.87% regime accuracy"], ["Python", "LightGBM"], "SIH 2026 · PRIVATE", CYAN, GOLD),
        "mechai": project_card("MECH-AI", "Describe a part in plain English, get an STL model and an FEA-style stress simulation, with ML models trained on manufacturing data.",
                               ["text → CAD", "stress simulation", "ML predictions"], ["Python", "build123d", "Ollama", "Gradio"], "HACKATHON · PUBLIC", PINK, GREEN),
        "dadi": project_card("Dadi", "A practice call for scam awareness: one person plays a suspicious caller, a multilingual grandmother decoy answers, and a human decides what happens next.",
                             ["6 language routes", "live demo", "human decides"], ["Python", "Gradio", "Gnani", "Sarvam"], "TEAM · PUBLIC", ORANGE, GREEN),
        "monarch": project_card("Monarch (Unitree H1)", "Simulation of the H1 humanoid doing pick-and-place and sorting, with natural walking and obstacle avoidance. Part of my Spaceborn internship.",
                                ["pick and place", "walking", "obstacle avoidance"], ["ROS", "Simulation", "Python"], "SPACEBORN · PUBLIC", GREEN, GREEN),
    }


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    files = static_assets()
    if "--static" not in sys.argv:
        try:
            cc = fetch_stats()
            files["heatmap"] = heatmap(cc)
            files["activity"] = activity(cc)
            files["streaks"] = streaks(cc)
            files["languages"], files["repos"] = languages_and_repos(cc)
        except Exception as ex:  # keep the previous graphs rather than fail the whole run
            print("live graphs skipped:", ex)
    for name, content in files.items():
        (OUT / f"{name}.svg").write_text(content)
        print("wrote", name)
