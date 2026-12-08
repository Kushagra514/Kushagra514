"""Generate the profile README visuals as self-contained SVG (no third-party image services).

    python scripts/make_assets.py          # writes assets/*.svg
The language chart reads live data with the GitHub CLI (`gh`), everything else is static text.
"""
import html
import json
import math
import subprocess
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"
BG, CARD, LINE, TX, MU = "#0d1117", "#161b22", "#30363d", "#e6edf3", "#8b949e"
BLUE, RED, GREEN, AMBER, PURPLE, TEAL, PINK = "#58a6ff", "#ff6b57", "#3fb950", "#f0b73f", "#bc8cff", "#2dd4bf", "#f778ba"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
e = html.escape


def svg(w, h, body, defs="", style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">'
            f'<style>{style}</style><defs>{defs}</defs>{body}</svg>')


def t(x, y, s, size=14, fill=TX, weight=400, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{e(s)}</text>'


def pill(x, y, label, color, size=13, h=30, filled=False):
    w = 7.4 * len(label) + 26
    fill_op = 0.22 if filled else 0.12
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="{h / 2}" fill="{color}" fill-opacity="{fill_op}" stroke="{color}" stroke-opacity="0.8"/>'
            + t(x + w / 2, y + h / 2 + size * 0.36, label, size, color, 600, "middle")), w


def banner():
    w, h = 1280, 380
    defs = (f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b0f17"/><stop offset="1" stop-color="#16213e"/></linearGradient>'
            f'<linearGradient id="t" x1="0" x2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset="0.55" stop-color="{PURPLE}"/><stop offset="1" stop-color="{RED}"/></linearGradient>'
            f'<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>'
            f'<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="{RED}"/></marker>')
    b = [f'<rect width="{w}" height="{h}" rx="20" fill="url(#bg)" stroke="{LINE}"/>']
    for gx in range(24, w, 36):
        for gy in range(24, h, 36):
            b.append(f'<circle cx="{gx}" cy="{gy}" r="1.1" fill="#fff" opacity="0.06"/>')
    # animated network on the right
    cx, cy, r = 1010, 190, 92
    ring = [(cx + r * math.cos(math.radians(-90 + i * 60)), cy + r * math.sin(math.radians(-90 + i * 60))) for i in range(6)]
    sat = [(cx - 230, cy - 130), (cx - 255, cy - 20), (cx - 215, cy + 95), (cx + 20, cy - 175), (cx + 200, cy - 120), (cx + 230, cy + 10), (cx + 190, cy + 130), (cx - 30, cy + 165)]
    for i, (sx, sy) in enumerate(sat):
        tx_, ty_ = ring[i % 6]
        dx, dy = tx_ - sx, ty_ - sy
        d = math.hypot(dx, dy)
        b.append(f'<line x1="{sx + dx / d * 10:.1f}" y1="{sy + dy / d * 10:.1f}" x2="{tx_ - dx / d * 18:.1f}" y2="{ty_ - dy / d * 18:.1f}" stroke="{BLUE}" stroke-width="1.6" opacity="0.7" stroke-dasharray="5 5">'
                 f'<animate attributeName="stroke-dashoffset" from="0" to="-20" dur="{1.4 + i * 0.15:.2f}s" repeatCount="indefinite"/></line>')
        b.append(f'<circle cx="{sx}" cy="{sy}" r="8" fill="{BLUE}"><animate attributeName="opacity" values="0.55;1;0.55" dur="{2 + i * 0.3:.1f}s" repeatCount="indefinite"/></circle>')
    for i, (x, y) in enumerate(ring):
        nx, ny = ring[(i + 1) % 6]
        dx, dy = nx - x, ny - y
        d = math.hypot(dx, dy)
        b.append(f'<line x1="{x + dx / d * 16:.1f}" y1="{y + dy / d * 16:.1f}" x2="{nx - dx / d * 19:.1f}" y2="{ny - dy / d * 19:.1f}" stroke="{RED}" stroke-width="3" stroke-dasharray="9 6" marker-end="url(#ar)">'
                 f'<animate attributeName="stroke-dashoffset" from="0" to="-30" dur="1.1s" repeatCount="indefinite"/></line>')
    for i, (x, y) in enumerate(ring):
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="20" fill="{RED}" opacity="0.4" filter="url(#glow)"><animate attributeName="opacity" values="0.15;0.55;0.15" dur="2.4s" begin="{i * 0.4:.1f}s" repeatCount="indefinite"/></circle>')
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="{AMBER}" stroke="{BG}" stroke-width="3"/>')
    b.append(t(70, 98, "HI, I'M", 17, MU, 700, extra='letter-spacing="4"'))
    b.append(t(66, 178, "Kushagra Tewari", 76, "url(#t)", 800))
    b.append(t(70, 226, "I build ML systems end to end: the data, the model, the serving", 23, TX, 500))
    b.append(t(70, 258, "path, and the tools people use to act on its output.", 23, TX, 500))
    x = 70
    for label, color, filled in [("ML systems", BLUE, False), ("LLM security", PURPLE, False), ("Robotics · ROS 2", AMBER, False), ("open to AI/ML internships", GREEN, True)]:
        p, pw = pill(x, 292, label, color, 14, 34, filled)
        b.append(p)
        x += pw + 12
    return svg(w, h, "".join(b), defs)


def stat_strip():
    cards = [("3", "hackathon builds", "ASHA · NEXEN · TraceProof", BLUE), ("3", "roles", "Spaceborn · Vyavahaar · LettrBlack", PURPLE),
             ("1,200+", "problems solved", "LeetCode · CodeChef · Codeforces · GfG", AMBER), ("53", "contests", "competitive programming", GREEN)]
    w, h, gap = 1280, 128, 16
    cw = (w - 3 * gap) / 4
    b = []
    for i, (big, label, sub, c) in enumerate(cards):
        x = i * (cw + gap)
        b.append(f'<rect x="{x}" y="0" width="{cw}" height="{h}" rx="14" fill="{CARD}" stroke="{LINE}"/><rect x="{x}" y="0" width="{cw}" height="4" rx="2" fill="{c}"/>')
        b.append(t(x + 26, 68, big, 44, c, 800))
        b.append(t(x + 28, 94, label, 16, TX, 600))
        b.append(t(x + 28, 114, sub, 12, MU))
    return svg(w, h, "".join(b))


def wrap(lines, x, y, size, fill, lh, weight=400):
    return "".join(t(x, y + i * lh, s, size, fill, weight) for i, s in enumerate(lines))


def project_card(name, tagline, chips, tags, badge, color, w=626, h=262, status_color=None):
    b = [f'<rect width="{w}" height="{h}" rx="16" fill="{CARD}" stroke="{LINE}"/>',
         f'<rect width="{w}" height="5" rx="2.5" fill="{color}"/>',
         f'<circle cx="{w - 40}" cy="46" r="90" fill="{color}" opacity="0.07"/>']
    b.append(t(28, 50, name, 26, TX, 800))
    pb, pw = pill(w - 28 - (7.4 * len(badge) + 26), 28, badge, status_color or color, 12, 26)
    b.append(pb)
    b.append(wrap(tagline, 28, 84, 15, "#c9d1d9", 22))
    y = 84 + 22 * len(tagline) + 14
    x = 28
    for c in chips:
        p, cw = pill(x, y, c, color, 12.5, 28, True)
        b.append(p)
        x += cw + 8
    y2 = h - 34
    x = 28
    for tag in tags:
        tw = 6.9 * len(tag) + 18
        b.append(f'<rect x="{x}" y="{y2 - 17}" width="{tw:.0f}" height="24" rx="6" fill="#21262d"/>' + t(x + tw / 2, y2, tag, 12, MU, 500, "middle"))
        x += tw + 6
    return svg(w, h, "".join(b))


def ring_hero():
    w, h = 1280, 300
    defs = f'<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{RED}"/><stop offset="1" stop-color="{AMBER}"/></linearGradient>'
    b = [f'<rect width="{w}" height="{h}" rx="18" fill="{CARD}" stroke="{LINE}"/><rect width="{w}" height="6" rx="3" fill="url(#g)"/>']
    b.append(t(40, 62, "RingBreaker", 40, TX, 800))
    pb, _ = pill(292, 36, "flagship · public", GREEN, 13, 30)
    b.append(pb)
    b.append(wrap(["Real-time mule-account and money-laundering-ring detection on streaming payment graphs.",
                   "Point-in-time features, a causal temporal GNN, a Kafka → Redis → LightGBM service that is",
                   "bit-identical to the offline pipeline, ring mining with cycle search, TreeSHAP reasons, a web console."], 40, 100, 16, "#c9d1d9", 25))
    x = 40
    for label, c in [("bit-exact train/serve parity", GREEN), ("~10K txn/s", BLUE), ("1,137 alerts → 151 rings", RED)]:
        p, pw = pill(x, 196, label, c, 13.5, 32, True)
        b.append(p)
        x += pw + 10
    x = 40
    for tag in ["PyTorch", "LightGBM", "Redpanda (Kafka API)", "Redis + Lua", "FastAPI", "Docker Compose", "polars"]:
        tw = 6.9 * len(tag) + 18
        b.append(f'<rect x="{x}" y="244" width="{tw:.0f}" height="26" rx="6" fill="#21262d"/>' + t(x + tw / 2, 262, tag, 12.5, MU, 500, "middle"))
        x += tw + 6
    # mini F1 chart
    bars = [("rules", 0.018, "#6e7681"), ("velocity", 0.488, BLUE), ("+ graph", 0.664, BLUE), ("+ rings", 0.717, RED)]
    cx0, cy0, cw_ = 850, 70, 380
    b.append(t(cx0, 52, "Minority-class F1, HI-Small test", 14, MU, 600))
    for i, (lab, v, c) in enumerate(bars):
        y = cy0 + 18 + i * 48
        b.append(t(cx0, y + 18, lab, 13, MU, 500))
        b.append(f'<rect x="{cx0 + 78}" y="{y}" width="{max(v / 0.8 * (cw_ - 130), 3):.0f}" height="26" rx="6" fill="{c}"><animate attributeName="width" from="0" to="{max(v / 0.8 * (cw_ - 130), 3):.0f}" dur="1.2s" fill="freeze"/></rect>')
        b.append(t(cx0 + 78 + v / 0.8 * (cw_ - 130) + 10, y + 19, f"{v:.3f}", 14, TX, 700))
    return svg(w, h, "".join(b), defs)


def roadmap():
    w, h = 1280, 330
    cols = [("RingBreaker", "built · hardening", GREEN, "01", ["Laundering-ring detection", "on payment graphs", "features · causal GNN · streaming", "service · ring mining · console"]),
            ("Downshift", "planned", AMBER, "02", ["LLM quality at small-model cost", "distil a large model, then a", "conformal cascade that defers to", "the big model only when unsure"]),
            ("Encore", "planned", PURPLE, "03", ["Recommendation at scale", "retrieval → ranking → re-ranking", "plus a generative Semantic-ID", "recommender on Yandex Yambda"])]
    cw, gap = 410, 25
    b = [f'<line x1="60" y1="64" x2="{w - 60}" y2="64" stroke="{LINE}" stroke-width="3" stroke-dasharray="3 8"/>']
    for i, (name, status, c, num, lines) in enumerate(cols):
        x = i * (cw + gap)
        b.append(f'<rect x="{x}" y="96" width="{cw}" height="214" rx="16" fill="{CARD}" stroke="{c if i == 0 else LINE}" stroke-width="{1.8 if i == 0 else 1}"/>')
        b.append(f'<circle cx="{x + 50}" cy="64" r="26" fill="{BG}" stroke="{c}" stroke-width="3"/>' + t(x + 50, 71, num, 20, c, 800, "middle"))
        if i == 0:
            b.append(f'<circle cx="{x + 50}" cy="64" r="34" fill="none" stroke="{c}" stroke-opacity="0.5"><animate attributeName="r" values="30;40;30" dur="2.4s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values="0.6;0;0.6" dur="2.4s" repeatCount="indefinite"/></circle>')
        b.append(t(x + 28, 140, name, 28, TX, 800))
        pb, _ = pill(x + 28, 156, status, c, 12.5, 26, i == 0)
        b.append(pb)
        b.append(wrap(lines, x + 28, 214, 14.5, "#c9d1d9", 24))
    return svg(w, h, "".join(b))


def languages():
    try:
        repos = json.loads(subprocess.run(["gh", "repo", "list", "Kushagra514", "--limit", "100", "--no-archived", "--source", "--json", "primaryLanguage,visibility"],
                                          capture_output=True, text=True, check=True).stdout)
        counts = Counter(r["primaryLanguage"]["name"] for r in repos if r["visibility"] == "PUBLIC" and r["primaryLanguage"])
    except Exception:
        counts = Counter({"Python": 14, "Jupyter Notebook": 2})
    top = counts.most_common(6)
    total = sum(counts.values())
    palette = [BLUE, PURPLE, AMBER, GREEN, RED, TEAL]
    w, h = 626, 262
    b = [f'<rect width="{w}" height="{h}" rx="16" fill="{CARD}" stroke="{LINE}"/>', t(28, 44, "Languages across my public repos", 18, TX, 700),
         t(28, 66, "primary language per non-fork repo", 12, MU)]
    mx = top[0][1]
    for i, (lang, n) in enumerate(top):
        y = 88 + i * 27
        b.append(t(28, y + 15, lang, 13.5, TX, 500))
        bw = max(n / mx * 300, 4)
        b.append(f'<rect x="170" y="{y}" width="{bw:.0f}" height="18" rx="5" fill="{palette[i]}"><animate attributeName="width" from="0" to="{bw:.0f}" dur="1s" fill="freeze"/></rect>')
        b.append(t(170 + bw + 10, y + 14, f"{n} repo{'s' if n != 1 else ''} ({n / total:.0%})", 12.5, MU))
    return svg(w, h, "".join(b))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    files = {
        "banner": banner(), "stats": stat_strip(), "roadmap": roadmap(), "ringbreaker": ring_hero(), "languages": languages(),
        "asha": project_card("ASHA Voice Copilot", ["Voice-first assistant for ASHA health workers recording", "pregnancy home visits in 5 languages. A rule engine, not", "an AI, flags each visit Normal, Refer or Urgent."],
                             ["5 languages", "offline-first", "334 tests"], ["TypeScript", "Docker", "Supabase", "Sarvam AI"], "team · top contributor", BLUE, status_color=GREEN),
        "traceproof": project_card("TraceProof", ["AI incident investigation for Kubernetes. Gemini proposes", "causes, plain code verifies them against traces, logs and", "events, and a human approves any fix. I own the backend."],
                                   ["CODERED'26", "12 injected faults", "human-approved fixes"], ["Python", "Gemini", "Kubernetes", "Jaeger"], "team · private", PURPLE, status_color=AMBER),
        "nexen": project_card("Team NEXEN", ["Rainfall post-processing for Smart India Hackathon 2026:", "classify the day's weather regime, then route each forecast", "to a matching bias-correction model."],
                              ["109 districts", "928K+ grid-days", "92.87% regime accuracy"], ["Python", "LightGBM"], "SIH 2026 · team", TEAL, status_color=AMBER),
        "mechai": project_card("MECH-AI", ["Describe a part in plain English, get an STL model and", "an FEA-style stress simulation, with ML models trained on", "manufacturing data. Built with a teammate."],
                               ["text → CAD", "stress simulation", "ML predictions"], ["Python", "build123d", "Ollama", "Gradio"], "team · public", PINK, status_color=GREEN),
    }
    for name, content in files.items():
        (OUT / f"{name}.svg").write_text(content)
        print("wrote", name)
