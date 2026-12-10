"""Generate every hand-made SVG used by the profile README.

Run:  python scripts/build_svgs.py        (writes into ../assets)
Edit the CONTENT section below to change any text, then re-run.
"""
import random
from pathlib import Path

from svgtext import (DISPLAY, DISPLAY_SEMI, KANJI, MONO, MONO_BOLD, SANS, SANS_BOLD,
                     SANS_REG, flush_glyph_defs, text)

OUT = Path(__file__).resolve().parent.parent / "assets"

# ───────────────────────── palette ─────────────────────────
BG = "#0b090a"
PANEL = "#0f0b0c"
LINE = "#2b0b0e"
LINE2 = "#3d0a0f"
MAROON = "#660708"
BLOOD = "#a4161a"
RED = "#ba181b"
CRIMSON = "#e5383b"
TEXT = "#f5f3f4"
SOFT = "#d3d3d3"
MUTED = "#b1a7a6"
DIM = "#6c6c6c"

# ───────────────────────── content ─────────────────────────
NAME = "ARANYAK DUTTA"
HANDLE = "ryecabbage"
TAGLINES = [
    "research intern @ iit kharagpur",
    "teaching cnns to read malware",
    "rag that says \"i don't know\"",
    "b.tech cst @ iiest shibpur",
]
QUOTE = "just when the caterpillar thought the world was ending, he turned into a butterfly."
LINKS = [  # (platform, handle shown, url, iconify icon)
    ("linkedin", "in/aranyak-dutta", "https://www.linkedin.com/in/aranyak-dutta/", "ri/linkedin-box-fill"),
    ("x", "@arnykkx", "https://x.com/arnykkx", "ri/twitter-x-fill"),
    ("discord", "theknight.007", "https://discord.com/users/1373977954912043130", "ri/discord-fill"),
    ("mail", "aranyakdutta.work@gmail.com", "mailto:aranyakdutta.work@gmail.com", "ri/mail-fill"),
]

def _noise_tile(size=64, alpha=16, seed=3):
    import base64, io
    from PIL import Image
    rng = random.Random(seed)
    img = Image.new("LA", (size, size))
    img.putdata([(255, rng.randint(0, alpha)) for _ in range(size * size)])
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


NOISE = _noise_tile()

REDUCED_MOTION = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def svg(w, h, body, label, style="", defs=""):
    css = f"<style>{style}{REDUCED_MOTION}</style>" if style else f"<style>{REDUCED_MOTION}</style>"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{label}"><title>{label}</title>{css}<defs>{flush_glyph_defs()}{defs}</defs>{body}</svg>')


def kt(times, total):
    return ";".join(f"{min(max(t / total, 0), 1):.4f}" for t in times)


def save(name, content):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(content, encoding="utf-8")
    print(f"  {name:24s} {len(content) / 1024:6.1f} KB")


def common_defs(uid):
    return (
        f'<pattern id="grid{uid}" width="32" height="32" patternUnits="userSpaceOnUse">'
        f'<path d="M32 0H0V32" fill="none" stroke="#ffffff" stroke-opacity="0.035" stroke-width="1"/></pattern>'
        f'<pattern id="scan{uid}" width="4" height="4" patternUnits="userSpaceOnUse">'
        f'<rect width="4" height="1" fill="#ffffff" fill-opacity="0.022"/></pattern>'
        f'<pattern id="grain{uid}" width="64" height="64" patternUnits="userSpaceOnUse">'
        f'<image width="64" height="64" href="data:image/png;base64,{NOISE}"/></pattern>'
        f'<filter id="glow{uid}" x="-50%" y="-50%" width="200%" height="200%">'
        f'<feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
    )


def panel(w, h, uid, glow_xy=(0.85, 0.0), glow_op=0.28, r=14):
    gx, gy = glow_xy
    return (
        f'<radialGradient id="rg{uid}" cx="{gx}" cy="{gy}" r="0.75">'
        f'<stop offset="0" stop-color="{BLOOD}" stop-opacity="{glow_op}"/>'
        f'<stop offset="1" stop-color="{BLOOD}" stop-opacity="0"/></radialGradient>'
        f'<clipPath id="pc{uid}"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>',
        f'<g clip-path="url(#pc{uid})"><rect width="{w}" height="{h}" fill="{PANEL}"/>'
        f'<rect width="{w}" height="{h}" fill="url(#grid{uid})"/>'
        f'<rect width="{w}" height="{h}" fill="url(#rg{uid})"/>'
        f'<rect width="{w}" height="{h}" fill="url(#grain{uid})" opacity="0.6"/></g>'
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{r}" fill="none" stroke="{LINE2}"/>',
    )


def corner_brackets(w, h, inset=14, size=14, color=MAROON):
    i, s = inset, size
    d = (f"M{i} {i + s}V{i}H{i + s} M{w - i - s} {i}H{w - i}V{i + s} "
         f"M{w - i} {h - i - s}V{h - i}H{w - i - s} M{i + s} {h - i}H{i}V{h - i - s}")
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.5"/>'


def dot(cx, cy, r, fill, extra=""):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" {extra}/>'


def butterfly(cx, cy, s=1.0):
    """Small original butterfly that drifts and flaps beside the quote."""
    up = "M0 0C-6-14-26-22-30-12C-33-4-20 2 0 2Z"
    lo = "M0 1C-12 3-22 12-17 18C-12 22-4 12 0 3Z"
    wing = (f'<path d="{up}" fill="{CRIMSON}" fill-opacity="0.9"/>'
            f'<path d="{lo}" fill="{BLOOD}"/>'
            f'<circle cx="-20" cy="-10" r="2.6" fill="{BG}" fill-opacity="0.75"/>')
    flap = ('<animateTransform attributeName="transform" type="scale" values="1 1;0.25 1;1 1" '
            'dur="0.42s" repeatCount="indefinite"/>')
    body = (f'<g><g>{wing}{flap}</g><g transform="scale(-1 1)"><g>{wing}{flap}</g></g>'
            f'<rect x="-1.3" y="-9" width="2.6" height="22" rx="1.3" fill="{TEXT}"/>'
            f'<path d="M-1-9Q-5-18-8-20M1-9Q5-18 8-20" stroke="{TEXT}" stroke-width="1" fill="none"/></g>')
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s}) rotate(18)">'
            f'<animateTransform attributeName="transform" type="translate" additive="sum" '
            f'values="0 0;3 -4;-2 -7;0 0" dur="3.2s" repeatCount="indefinite"/>{body}</g>')


# ───────────────────────── header ─────────────────────────
def build_header():
    W, H = 1000, 300
    defs = common_defs("h")
    defs += (
        f'<radialGradient id="hglow" cx="0.88" cy="0.45" r="0.6">'
        f'<stop offset="0" stop-color="{BLOOD}" stop-opacity="0.45"/><stop offset="1" stop-color="{BLOOD}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="hglow2" cx="0.05" cy="1" r="0.6">'
        f'<stop offset="0" stop-color="{MAROON}" stop-opacity="0.5"/><stop offset="1" stop-color="{MAROON}" stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="gridfade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.25"/>'
        f'<stop offset="0.6" stop-color="#fff" stop-opacity="0.9"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>'
        f'<mask id="gmask"><rect width="{W}" height="{H}" fill="url(#gridfade)"/></mask>'
        f'<linearGradient id="sweepband" x1="0" x2="1"><stop offset="0" stop-color="{CRIMSON}" stop-opacity="0"/>'
        f'<stop offset="0.5" stop-color="{CRIMSON}" stop-opacity="0.07"/><stop offset="1" stop-color="{CRIMSON}" stop-opacity="0"/></linearGradient>'
        f'<linearGradient id="wedge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CRIMSON}" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="{CRIMSON}" stop-opacity="0.55"/></linearGradient>'
        f'<filter id="bleed" x="-10%" y="-40%" width="120%" height="180%"><feGaussianBlur stdDeviation="9"/></filter>'
        f'<clipPath id="hclip"><rect width="{W}" height="{H}" rx="16"/></clipPath>'
    )
    b = [f'<g clip-path="url(#hclip)">',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         f'<rect width="{W}" height="{H}" fill="url(#gridh)" mask="url(#gmask)"/>',
         f'<rect width="{W}" height="{H}" fill="url(#hglow)"/>',
         f'<rect width="{W}" height="{H}" fill="url(#hglow2)"/>',
         f'<rect width="{W}" height="{H}" fill="url(#scanh)"/>',
         f'<rect width="{W}" height="{H}" fill="url(#grainh)" opacity="0.7"/>',
         # slow light sweep
         f'<rect x="-300" width="300" height="{H}" fill="url(#sweepband)">'
         f'<animate attributeName="x" values="-300;{W};{W}" keyTimes="0;0.55;1" dur="9s" repeatCount="indefinite"/></rect>']

    # radar
    cx, cy, R = 868, 150, 100
    radar = [f'<g opacity="0.95">']
    for r in (R, R * 0.72, R * 0.44, R * 0.16):
        radar.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{LINE2}" stroke-width="1"/>')
    radar.append(f'<path d="M{cx - R} {cy}H{cx + R}M{cx} {cy - R}V{cy + R}" stroke="{LINE2}" stroke-width="1"/>')
    ticks = []
    for i in range(72):
        import math
        a = math.radians(i * 5)
        r1 = R + 4
        r2 = R + (11 if i % 6 == 0 else 7)
        ticks.append(f"M{cx + r1 * math.cos(a):.1f} {cy + r1 * math.sin(a):.1f}L{cx + r2 * math.cos(a):.1f} {cy + r2 * math.sin(a):.1f}")
    radar.append(f'<path d="{"".join(ticks)}" stroke="{MAROON}" stroke-width="1"/>')
    # sweep wedge (leading edge on +x, rotates clockwise)
    import math
    a0 = math.radians(-40)
    wedge = (f"M{cx} {cy}L{cx + R * math.cos(a0):.1f} {cy + R * math.sin(a0):.1f}"
             f"A{R} {R} 0 0 1 {cx + R} {cy}Z")
    radar.append(f'<g><path d="{wedge}" fill="url(#wedge)"/>'
                 f'<line x1="{cx}" y1="{cy}" x2="{cx + R}" y2="{cy}" stroke="{CRIMSON}" stroke-width="1.5" stroke-opacity="0.9"/>'
                 f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="4s" repeatCount="indefinite"/></g>')
    blips = [(35, 0.55, "PI"), (140, 0.78, "JB"), (250, 0.35, "TOX"), (305, 0.85, "")]
    for ang, rr, lab in blips:
        a = math.radians(ang)
        bx, by = cx + R * rr * math.cos(a), cy + R * rr * math.sin(a)
        t_hit = ang / 360 * 4
        radar.append(
            f'<g opacity="0"><circle cx="{bx:.1f}" cy="{by:.1f}" r="3.2" fill="{CRIMSON}" filter="url(#glowh)"/>'
            f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="3" fill="none" stroke="{CRIMSON}">'
            f'<animate attributeName="r" values="3;14" dur="4s" begin="{t_hit:.2f}s" keyTimes="0;1" repeatCount="indefinite" calcMode="spline" keySplines="0.2 0.6 0.3 1"/>'
            f'<animate attributeName="stroke-opacity" values="0.8;0" dur="4s" begin="{t_hit:.2f}s" repeatCount="indefinite"/></circle>'
            + (text(MONO, lab, bx + 7, by - 6, 9, MUTED) if lab else "") +
            f'<animate attributeName="opacity" values="1;0.08;0.08" keyTimes="0;0.7;1" dur="4s" begin="{t_hit:.2f}s" repeatCount="indefinite"/></g>')
    radar.append(dot(cx, cy, 3, CRIMSON))
    radar.append("</g>")
    b += radar

    # top HUD
    b.append(dot(58, 44, 4, CRIMSON, 'filter="url(#glowh)"'))
    b.append(f'<circle cx="58" cy="44" r="4" fill="none" stroke="{CRIMSON}"><animate attributeName="r" values="4;10" dur="2s" repeatCount="indefinite"/>'
             f'<animate attributeName="stroke-opacity" values="0.8;0" dur="2s" repeatCount="indefinite"/></circle>')
    b.append(text(MONO_BOLD, "online", 72, 48, 11.5, CRIMSON, ls=0.5))
    b.append(text(MONO, "//  ml, retrieval, security", 128, 48, 11.5, DIM, ls=0.3))
    b.append(text(MONO, "signal: strong", 742, 48, 11.5, DIM, anchor="end", ls=0.3))

    # name + glitch
    nx, ny, ns = 52, 140, 80
    name_d = DISPLAY.path(HANDLE, nx, ny, ns, ls=-1)
    nw = DISPLAY.width(HANDLE, ns, ls=-1)
    defs += f'<path id="nm" d="{name_d}"/>'
    b.append(f'<use href="#nm" fill="{RED}" filter="url(#bleed)" opacity="0.55"/>')
    glitch = []
    for i, (col, dx) in enumerate(((CRIMSON, -5), ("#5c0a0f", 5))):
        slices_y = [";".join(str(v) for v in ys) for ys in (
            [0, 98, 126, 110, 140, 0, 0], [0, 134, 92, 146, 116, 0, 0])]
        slices_h = ["0;12;8;16;6;0;0", "0;6;14;5;12;0;0"]
        tx = [f"{dx * k} 0" for k in (0, 1, -0.6, 0.8, -1.2, 0, 0)]
        glitch.append(
            f'<clipPath id="sl{i}"><rect x="0" width="{W}" y="0" height="0">'
            f'<animate attributeName="y" values="{slices_y[i]}" keyTimes="0;0.84;0.87;0.9;0.93;0.96;1" calcMode="discrete" dur="6s" repeatCount="indefinite"/>'
            f'<animate attributeName="height" values="{slices_h[i]}" keyTimes="0;0.84;0.87;0.9;0.93;0.96;1" calcMode="discrete" dur="6s" repeatCount="indefinite"/></rect></clipPath>'
            f'<g clip-path="url(#sl{i})"><use href="#nm" fill="{col}">'
            f'<animateTransform attributeName="transform" type="translate" values="{";".join(tx)}" keyTimes="0;0.84;0.87;0.9;0.93;0.96;1" calcMode="discrete" dur="6s" repeatCount="indefinite"/></use></g>')
    b.append(f'<use href="#nm" fill="{TEXT}">'
             f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;-2 0;2 0;0 0;0 0" keyTimes="0;0.86;0.88;0.92;0.95;1" calcMode="discrete" dur="6s" repeatCount="indefinite"/></use>')
    b += glitch
    # accent rule
    nx = 56
    b.append(f'<rect x="{nx}" y="174" width="34" height="4" fill="{CRIMSON}"/>')
    b.append(text(MONO_BOLD, NAME, nx + 46, 181, 14, SOFT, ls=5.5))
    lx = nx + 46 + MONO_BOLD.width(NAME, 14, ls=5.5) + 18
    b.append(f'<rect x="{lx:.0f}" y="175.5" width="{nx + nw - lx:.0f}" height="1" fill="{LINE2}"/>')
    b.append(f'<rect x="{lx:.0f}" y="175" width="30" height="2" fill="{CRIMSON}" opacity="0.8">'
             f'<animate attributeName="x" values="{lx:.0f};{nx + nw - 30:.0f};{lx:.0f}" dur="7s" repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/></rect>')

    # typing taglines (cycle)
    ty, ts = 226, 20
    b.append(text(MONO_BOLD, "$", nx, ty, ts, CRIMSON))
    tx0 = nx + MONO.width("$ ", ts)
    type_t, del_t, hold, gap = 0.055, 0.022, 2.0, 0.35
    segs, t = [], 0.4
    for line in TAGLINES:
        n = len(line)
        segs.append((line, t))
        t += n * type_t + hold + n * del_t + gap
    total = t
    cursor_events = [(0, tx0)]
    for idx, (line, start) in enumerate(segs):
        xs = MONO.positions(line, tx0, ts)
        n = len(line)
        times, widths = [0], [0]
        for k in range(1, n + 1):
            times.append(start + k * type_t)
            widths.append(xs[k] - tx0)
            cursor_events.append((start + k * type_t, xs[k]))
        hold_end = start + n * type_t + hold
        for k in range(1, n + 1):
            times.append(hold_end + k * del_t)
            widths.append(xs[n - k] - tx0)
            cursor_events.append((hold_end + k * del_t, xs[n - k]))
        b.append(
            f'<clipPath id="tc{idx}"><rect x="{tx0}" y="{ty - 22}" height="30" width="0">'
            f'<animate attributeName="width" values="{";".join(f"{w:.1f}" for w in widths)}" keyTimes="{kt(times, total)}" '
            f'calcMode="discrete" dur="{total:.2f}s" repeatCount="indefinite"/></rect></clipPath>'
            f'<g clip-path="url(#tc{idx})">{text(MONO, line, tx0, ty, ts, SOFT)}</g>')
    cursor_events.sort()
    ct = [e[0] for e in cursor_events]
    cx_vals = [f"{e[1] + 2:.1f}" for e in cursor_events]
    b.append(f'<rect x="{tx0}" y="{ty - 17}" width="11" height="21" fill="{CRIMSON}">'
             f'<animate attributeName="x" values="{";".join(cx_vals)}" keyTimes="{kt(ct, total)}" calcMode="discrete" dur="{total:.2f}s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="1;0.15;1" dur="1s" repeatCount="indefinite"/></rect>')

    # bottom HUD
    b.append(text(MONO, QUOTE, nx, 272, 11.5, MUTED))
    qx = nx + MONO.width(QUOTE, 11.5) + 22
    b.append(butterfly(qx, 266, 0.62))
    b.append(corner_brackets(W, H, inset=16, size=16, color=MAROON))
    b.append("</g>")
    b.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="{LINE2}"/>')
    save("header.svg", svg(W, H, "".join(b), f"{HANDLE} ({NAME.title()}): machine learning, retrieval and security", defs=defs))


# ───────────────────────── terminal / whoami ─────────────────────────
def build_terminal():
    W, H = 1000, 308
    uid = "t"
    defs = common_defs(uid)
    pdefs, pbody = panel(W, H, uid, glow_xy=(1.0, 1.0), glow_op=0.22)
    defs += pdefs
    b = [pbody]
    b.append(f'<path d="M1 37H{W - 1}" stroke="{LINE2}"/>')
    for i, c in enumerate((MAROON, BLOOD, CRIMSON)):
        b.append(dot(24 + i * 20, 19, 6, c))
    b.append(text(MONO, f"{HANDLE}@torana: ~", W / 2, 23, 11.5, DIM, anchor="middle"))

    fs, lh, x0, y0 = 14.5, 25, 30, 74
    cw = MONO.width("a", fs)
    lines = [
        ("cmd", "whoami"),
        ("out", [(SOFT, "aranyak dutta. "), (MUTED, "second-year b.tech, computer science and technology, iiest shibpur.")]),
        ("cmd", "cat now.txt"),
        ("out", [(CRIMSON, "-> "), (TEXT, "research intern  "), (MUTED, "iit kharagpur. retrieval-augmented generation and information retrieval")]),
        ("out", [(CRIMSON, "-> "), (TEXT, "learning         "), (MUTED, "deep learning, generative modeling, cybersecurity")]),
        ("cmd", "cat about.txt"),
        ("out", [(CRIMSON, "-> "), (MUTED, "into machine learning, and usually halfway through learning something new.")]),
        ("out", [(CRIMSON, "-> "), (MUTED, "looking to learn from experienced teams and pull my weight on real work.")]),
    ]
    prompt = [(CRIMSON, HANDLE), (DIM, ":"), (BLOOD, "~"), (DIM, "$ ")]
    pw = MONO.width("".join(p[1] for p in prompt), fs)
    t, ctype = 0.5, 0.06
    for i, (kind, content) in enumerate(lines):
        y = y0 + i * lh
        if kind == "cmd":
            cx = x0
            parts = []
            for col, s in prompt:
                parts.append(text(MONO_BOLD if col == CRIMSON else MONO, s, cx, y, fs, col))
                cx += MONO.width(s, fs)
            n = len(content)
            xs = MONO.positions(content, cx, fs, liga=False)
            times = [t + k * ctype for k in range(n + 1)]
            widths = [xs[k] - cx for k in range(n + 1)]
            end = t + n * ctype
            b.append(f'<g opacity="0"><set attributeName="opacity" to="1" begin="{t:.2f}s" fill="freeze"/>{"".join(parts)}</g>')
            b.append(f'<clipPath id="tl{i}"><rect x="{cx}" y="{y - 16}" height="22" width="0">'
                     f'<animate attributeName="width" values="{";".join(f"{w:.1f}" for w in widths)}" '
                     f'keyTimes="{kt([tt - t for tt in times], end - t)}" calcMode="discrete" begin="{t:.2f}s" dur="{end - t:.2f}s" fill="freeze"/></rect></clipPath>'
                     f'<g clip-path="url(#tl{i})">{text(MONO, content, cx, y, fs, TEXT, liga=False)}</g>')
            b.append(f'<rect x="{cx}" y="{y - 13}" width="{cw:.1f}" height="17" fill="{CRIMSON}" opacity="0">'
                     f'<set attributeName="opacity" to="1" begin="{t:.2f}s"/>'
                     f'<animate attributeName="x" values="{";".join(f"{v:.1f}" for v in xs)}" keyTimes="{kt([tt - t for tt in times], end - t)}" '
                     f'calcMode="discrete" begin="{t:.2f}s" dur="{end - t:.2f}s" fill="freeze"/>'
                     f'<set attributeName="opacity" to="0" begin="{end + 0.25:.2f}s"/></rect>')
            t = end + 0.35
        else:
            cx = x0
            parts = []
            for col, s in content:
                f = MONO_BOLD if col == TEXT else MONO
                parts.append(text(f, s, cx, y, fs, col))
                cx += MONO.width(s, fs)
            b.append(f'<g opacity="0"><set attributeName="opacity" to="1" begin="{t:.2f}s" fill="freeze"/>{"".join(parts)}</g>')
            t += 0.14
        if kind == "out" and (i + 1 < len(lines) and lines[i + 1][0] == "cmd"):
            t += 0.35
    # final prompt with blinking cursor
    y = y0 + len(lines) * lh
    cx = x0
    parts = []
    for col, s in prompt:
        parts.append(text(MONO_BOLD if col == CRIMSON else MONO, s, cx, y, fs, col))
        cx += MONO.width(s, fs)
    b.append(f'<g opacity="0"><set attributeName="opacity" to="1" begin="{t + 0.2:.2f}s" fill="freeze"/>{"".join(parts)}'
             f'<rect x="{cx}" y="{y - 13}" width="{cw:.1f}" height="17" fill="{CRIMSON}">'
             f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.05s" repeatCount="indefinite"/></rect></g>')
    save("whoami.svg", svg(W, H, "".join(b),
                           "Terminal: Aranyak Dutta, second-year B.Tech in computer science and technology at IIEST Shibpur. "
                           "Research intern at IIT Kharagpur working on retrieval-augmented generation and information retrieval. "
                           "Learning deep learning, generative modeling and cybersecurity.", defs=defs))


# ───────────────────────── project cards ─────────────────────────
def chip(x, y, label, color=CRIMSON, fs=10.5):
    w = MONO_BOLD.width(label, fs, ls=0.6) + 34
    return (f'<rect x="{x}" y="{y}" width="{w:.1f}" height="24" rx="12" fill="#1a0a0c" stroke="{BLOOD}" stroke-opacity="0.8"/>'
            + dot(x + 12, y + 12, 3, color, f'filter="url(#glow{{uid}})"')
            + text(MONO_BOLD, label, x + 20, y + 16, fs, color, ls=0.6)), w


def metric(x, y, value, label, vsize=26, anchor="start"):
    return (text(DISPLAY_SEMI, value, x, y, vsize, CRIMSON, anchor=anchor)
            + text(MONO, label, x, y + 18, 10.5, MUTED, anchor=anchor, ls=0.4))


def node(x, y, w, h, title, sub=None, uid="", cls=""):
    cx = x + w / 2
    out = [f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#140c0d" stroke="{LINE2}" stroke-width="1.2"/>']
    if sub:
        out.append(text(MONO_BOLD, title, cx, y + h / 2 - 1, 11.5, TEXT, anchor="middle"))
        out.append(text(MONO, sub, cx, y + h / 2 + 13, 9.5, DIM, anchor="middle"))
    else:
        out.append(text(MONO_BOLD, title, cx, y + h / 2 + 4, 11.5, TEXT, anchor="middle"))
    out.append("</g>")
    return "".join(out)


def build_torana():
    W, H = 1000, 400
    uid = "p1"
    defs = common_defs(uid)
    pdefs, pbody = panel(W, H, uid, glow_xy=(0.95, 0.0), glow_op=0.32)
    defs += pdefs
    style = (".flow{stroke-dasharray:4 6;animation:dash 1.2s linear infinite}"
             "@keyframes dash{to{stroke-dashoffset:-20}}")
    b = [pbody]
    c, _ = chip(40, 34, "full-stack  /  live on render")
    b.append(c.replace("{uid}", uid))
    b.append(text(DISPLAY, "torana", 40, 112, 50, TEXT, ls=0))
    b.append(text(SANS, "LLM security gateway & observability proxy", 40, 146, 19, MUTED))
    b.append(text(MONO, "a real-time security layer in front of any LLM: scan the prompt, call the model, scan the reply.",
                  40, 172, 11.5, DIM))
    # metrics
    for i, (v, l) in enumerate((("3", "guardrail models"), ("2", "llm providers"), ("10/min", "rate limit per key"))):
        b.append(metric(596 + i * 126, 96, v, l, vsize=28))
    b.append(text(MONO, "threat model: OWASP Top 10 for LLM apps", 960, 148, 10.5, DIM, anchor="end"))

    # pipeline
    top, bot, mid = 214, 268, 258
    b.append(text(MONO, "parallel input scan", 186 + 114, 204, 9.5, DIM, anchor="middle", ls=0.5))
    conns = [
        f"M136 {mid}H160V{top + 21}H186", f"M160 {mid}V{bot + 21}H186",
        f"M414 {top + 21}H440V{mid}H464", f"M414 {bot + 21}H440V{mid}",
        f"M634 {mid}H684", f"M834 {mid}H884",
    ]
    for d in conns:
        b.append(f'<path d="{d}" fill="none" stroke="{MAROON}" stroke-width="1.5"/>')
        b.append(f'<path class="flow" d="{d}" fill="none" stroke="{CRIMSON}" stroke-opacity="0.55" stroke-width="1.5"/>')
    b.append(node(40, mid - 21, 96, 42, "prompt"))
    b.append(node(186, top, 228, 42, "injection scan", "deberta-v3 · protectai"))
    b.append(f'<g>{node(186, bot, 228, 42, "jailbreak scan", "prompt-guard-86m · meta")}'
             f'<rect x="186" y="{bot}" width="228" height="42" rx="8" fill="{CRIMSON}" fill-opacity="0" stroke="{CRIMSON}" stroke-opacity="0" stroke-width="1.5">'
             f'<animate attributeName="stroke-opacity" values="0;0;1;1;0;0" keyTimes="0;0.66;0.67;0.8;0.81;1" dur="6.4s" repeatCount="indefinite"/>'
             f'<animate attributeName="fill-opacity" values="0;0;0.12;0.12;0;0" keyTimes="0;0.66;0.67;0.8;0.81;1" dur="6.4s" repeatCount="indefinite"/></rect>'
             f'<g opacity="0">{text(MONO_BOLD, "blocked: 400", 300, bot + 58, 10.5, CRIMSON, anchor="middle", ls=0.5)}'
             f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.66;0.67;0.86;0.87;1" dur="6.4s" repeatCount="indefinite"/></g></g>')
    b.append(node(464, mid - 21, 170, 42, "llm provider", "gpt-4o-mini · gemini"))
    b.append(node(684, mid - 21, 150, 42, "output scan", "toxic-bert"))
    b.append(node(884, mid - 21, 76, 42, "reply"))
    # packets
    pa = f"M88 {mid}H160V{top + 21}H440V{mid}H922"
    pb = f"M88 {mid}H160V{bot + 21}H300"
    b.append(f'<circle r="4.5" fill="{TEXT}" filter="url(#glow{uid})">'
             f'<animateMotion path="{pa}" dur="6.4s" keyPoints="0;1;1" keyTimes="0;0.5;1" calcMode="linear" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="1;0" keyTimes="0;0.5" calcMode="discrete" dur="6.4s" repeatCount="indefinite"/></circle>')
    b.append(f'<circle r="4.5" fill="{CRIMSON}" filter="url(#glow{uid})">'
             f'<animateMotion path="{pb}" dur="6.4s" keyPoints="0;0;1;1" keyTimes="0;0.5;0.67;1" calcMode="linear" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="0;1;0" keyTimes="0;0.5;0.69" calcMode="discrete" dur="6.4s" repeatCount="indefinite"/></circle>')
    # audit rail
    ry = 336
    for x in (88, 300, 549, 759, 922):
        yy = mid + 21 if x not in (300,) else bot + 42
        if x == 300:
            continue
        b.append(f'<path d="M{x} {yy}V{ry}" stroke="{LINE2}" stroke-dasharray="2 4"/>')
    b.append(f'<path d="M88 {ry}H922" stroke="{MAROON}" stroke-width="1.5"/>')
    b.append(f'<rect x="88" y="{ry - 1.5}" width="60" height="3" fill="{CRIMSON}" opacity="0.8">'
             f'<animate attributeName="x" values="88;862" dur="3.2s" repeatCount="indefinite"/></rect>')
    b.append(text(MONO, "every request -> postgres audit log   (latency · tokens · cost · status)",
                  505, ry + 20, 10.5, MUTED, anchor="middle"))
    b.append(text(MONO, "django rest framework  ·  react 19 + vite  ·  postgresql (neon)  ·  hugging face inference  ·  recharts",
                  40, 384, 10.5, DIM))
    save("project-torana.svg", svg(W, H, "".join(b),
                                   "Torana: LLM security gateway. Parallel prompt-injection and jailbreak scans, "
                                   "multi-provider routing, toxic output moderation, full audit logging.", style=style, defs=defs))


def build_malware():
    W, H = 490, 440
    uid = "p2"
    defs = common_defs(uid)
    pdefs, pbody = panel(W, H, uid, glow_xy=(0.0, 0.0), glow_op=0.25)
    defs += pdefs
    rows, cols, cell = 11, 15, 8
    style = (".px{animation:px 6s infinite both}"
             "@keyframes px{0%{opacity:.2}8%{opacity:1}80%{opacity:1}92%{opacity:.2}100%{opacity:.2}}"
             ".hx{fill:#6c6c6c;animation:hx 6s infinite both}"
             "@keyframes hx{0%{fill:#6c6c6c}4%{fill:#e5383b}12%{fill:#6c6c6c}100%{fill:#6c6c6c}}"
             ".bar{transform-box:fill-box;transform-origin:bottom;animation:bar 6s infinite both}"
             "@keyframes bar{0%,45%{transform:scaleY(0.05)}60%,88%{transform:scaleY(1)}100%{transform:scaleY(0.05)}}")
    for r in range(rows):
        style += f".r{r}{{animation-delay:{r * 0.22:.2f}s}}"
    b = [pbody]
    c, _ = chip(28, 28, "computer vision  x  malware")
    b.append(c.replace("{uid}", uid))
    b.append(text(DISPLAY_SEMI, "malwareClassifier", 28, 96, 25, TEXT))
    b.append(text(SANS_REG, "reads raw binaries as grayscale images,", 28, 126, 15.5, MUTED))
    b.append(text(SANS_REG, "then a CNN names the malware family.", 28, 146, 15.5, MUTED))

    # visual: hex -> pixels -> conv -> softmax
    vy = 178
    rng = random.Random(7)
    hexrows = ["4D 5A 90 00", "03 00 00 00", "04 00 00 00", "FF FF 00 00", "B8 00 00 00", "40 00 00 00"]
    for i, h in enumerate(hexrows):
        y = vy + 14 + i * 15.5
        b.append(f'<g class="hx r{i * 2}">' + text(MONO, h, 28, y, 10, DIM).replace(f'fill="{DIM}"', "") + "</g>")
    b.append(text(MONO, "...", 28, vy + 14 + 6 * 15.5, 10, DIM))
    b.append(text(MONO, "->", 112, vy + 50, 12, CRIMSON))
    gx = 134
    px = []
    for r in range(rows):
        band = rng.random()
        for col in range(cols):
            v = band * 0.6 + rng.random() * 0.4
            if r in (3, 4) and col > 4:
                v = 0.92
            if r == 8:
                v = 0.15 + 0.1 * rng.random()
            g = int(18 + v * 200)
            px.append(f'<rect class="px r{r}" x="{gx + col * cell}" y="{vy + r * cell}" width="{cell - 1}" height="{cell - 1}" fill="rgb({g},{g},{g})"/>')
    b.append("".join(px))
    b.append(f'<rect x="{gx - 3}" y="{vy - 3}" width="{cols * cell + 5}" height="{rows * cell + 5}" fill="none" stroke="{LINE2}"/>')
    b.append(text(MONO, "1 byte = 1 px", gx + cols * cell / 2, vy + rows * cell + 18, 9.5, DIM, anchor="middle"))
    b.append(text(MONO, "->", 262, vy + 50, 12, CRIMSON))
    # conv stack
    for i, (h, lab) in enumerate(((70, "32"), (54, "64"), (38, "128"))):
        x = 288 + i * 26
        y = vy + (88 - h) / 2
        b.append(f'<rect x="{x}" y="{y}" width="18" height="{h}" rx="2" fill="#1a0a0c" stroke="{BLOOD}"/>')
        b.append(text(MONO, lab, x + 9, vy + 104, 8.5, DIM, anchor="middle"))
    b.append(text(MONO, "conv", 314, vy + 118, 8.5, DIM, anchor="middle"))
    b.append(text(MONO, "->", 372, vy + 50, 12, CRIMSON))
    # softmax bars
    heights = [10, 18, 8, 70, 14, 6, 22, 9]
    for i, h in enumerate(heights):
        x = 396 + i * 8.5
        col = CRIMSON if h == 70 else MAROON
        b.append(f'<rect class="bar" x="{x}" y="{vy + 82 - h}" width="6" height="{h}" fill="{col}"/>')
    b.append(f'<path d="M394 {vy + 83}H466" stroke="{LINE2}"/>')
    b.append(text(MONO, "58 families", 430, vy + 104, 8.5, DIM, anchor="middle"))

    # metrics
    my = 364
    for i, (v, l) in enumerate((("85.45%", "test acc"), ("92.95%", "top-3 acc"), ("83.77%", "macro f1"), ("58", "classes"))):
        b.append(metric(28 + i * 112, my, v, l, vsize=17))
    b.append(f'<path d="M28 {my - 32}H{W - 28}" stroke="{LINE}"/>')
    b.append(text(MONO, "tensorflow · keras · 128x128 grayscale · 3 conv blocks", 28, 418, 10, DIM))
    save("project-malwareclassifier.svg", svg(W, H, "".join(b),
                                              "malwareClassifier: CNN that classifies malware binaries rendered as grayscale images "
                                              "into 58 families. 85.45% test accuracy, 92.95% top-3, 83.77% macro F1.", style=style, defs=defs))


def build_medrag():
    W, H = 490, 440
    uid = "p3"
    defs = common_defs(uid)
    pdefs, pbody = panel(W, H, uid, glow_xy=(1.0, 0.0), glow_op=0.25)
    defs += pdefs
    style = (".sb{transform-box:fill-box;transform-origin:left;animation:sb 6s infinite both}"
             "@keyframes sb{0%,10%{transform:scaleX(0)}30%,85%{transform:scaleX(1)}100%{transform:scaleX(0)}}"
             ".s1{animation-delay:.0s}.s2{animation-delay:.25s}.s3{animation-delay:.5s}"
             ".ans{animation:ans 6s infinite both}"
             "@keyframes ans{0%,38%{opacity:0}46%,85%{opacity:1}95%,100%{opacity:0}}")
    b = [pbody]
    c, _ = chip(28, 28, "local rag  /  fully offline")
    b.append(c.replace("{uid}", uid))
    b.append(text(DISPLAY_SEMI, "MedRAG", 28, 96, 25, TEXT))
    b.append(text(SANS_REG, "answers medicine questions from drug labels,", 28, 126, 15.5, MUTED))
    b.append(text(SANS_REG, "cites its sources, and says when it doesn't know.", 28, 146, 15.5, MUTED))

    vy = 172
    b.append(f'<rect x="28" y="{vy}" width="{W - 56}" height="30" rx="6" fill="#140c0d" stroke="{LINE2}"/>')
    b.append(text(MONO_BOLD, "q", 40, vy + 19.5, 11, CRIMSON))
    b.append(text(MONO, "what is doxylamine succinate used for?", 54, vy + 19.5, 11, SOFT))
    b.append(text(MONO, "embed: bge-base-en-v1.5  ->  cosine over 776 chunks  ->  top 3", 28, vy + 50, 9.5, DIM))
    hits = [("doxylamine · indications", 0.85), ("doxylamine · warnings", 0.77), ("doxylamine · dosage", 0.74)]
    for i, (lab, s) in enumerate(hits):
        y = vy + 66 + i * 24
        b.append(text(MONO, lab, 28, y + 11, 10, MUTED))
        bw = (s - 0.5) / 0.5 * 150
        b.append(f'<rect x="226" y="{y + 2}" width="150" height="10" rx="2" fill="#1a0a0c"/>')
        b.append(f'<rect class="sb s{i + 1}" x="226" y="{y + 2}" width="{bw:.1f}" height="10" rx="2" fill="{CRIMSON if i == 0 else BLOOD}"/>')
        b.append(text(MONO_BOLD, f"{s:.2f}", W - 28, y + 11, 10, TEXT if i == 0 else MUTED, anchor="end"))
    ay = vy + 146
    b.append(f'<g class="ans">' + text(MONO, "->", 28, ay, 11, CRIMSON)
             + text(MONO, "qwen2.5:3b: \"used to help reduce difficulty in falling asleep\"", 50, ay, 10.5, SOFT) + "</g>")

    my = 364
    for i, (v, l) in enumerate((("776", "chunks"), ("290", "medicines"), ("top-3", "retrieval"), ("0", "cloud calls"))):
        b.append(metric(28 + i * 112, my, v, l, vsize=17))
    b.append(f'<path d="M28 {my - 32}H{W - 28}" stroke="{LINE}"/>')
    b.append(text(MONO, "python · ollama · numpy · bge-base-en-v1.5 · qwen2.5:3b", 28, 418, 10, DIM))
    save("project-medrag.svg", svg(W, H, "".join(b),
                                   "MedRAG: fully local retrieval-augmented chatbot over drug-label text. 776 chunks, 290 medicines, "
                                   "top-3 cosine retrieval with bge-base, answers by qwen2.5 3B via Ollama.", style=style, defs=defs))


# ───────────────────────── stack ─────────────────────────
STACK = [
    ("languages", ["Python", "C++", "C", "JavaScript"], {"Python", "C++"}),
    ("ml", ["PyTorch", "TensorFlow", "Keras", "scikit-learn", "pandas", "NumPy", "Matplotlib"], {"PyTorch", "TensorFlow"}),
    ("llm + rag", ["LangChain", "Hugging Face", "Ollama", "Embeddings", "Vector search", "RAG"], {"RAG"}),
    ("llm security", ["Prompt-injection detection", "Jailbreak detection", "Output moderation", "OWASP LLM Top 10"], {"Prompt-injection detection"}),
    ("web", ["Django REST", "React", "Node.js", "PostgreSQL", "MongoDB", "Vite", "Jest"], {"Django REST", "React"}),
    ("tooling", ["Git", "Linux / Bash", "Render", "Neon"], set()),
]


def build_stack():
    W = 1000
    row_h, top = 46, 22
    H = top * 2 + row_h * len(STACK) - 10
    uid = "s"
    defs = common_defs(uid)
    pdefs, pbody = panel(W, H, uid, glow_xy=(0.0, 0.5), glow_op=0.18)
    defs += pdefs
    style = ".ch{animation:ch .6s ease-out both}@keyframes ch{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}"
    b = [pbody]
    k = 0
    for i, (label, items, hot) in enumerate(STACK):
        y = top + i * row_h
        b.append(f'<rect x="32" y="{y + 11}" width="6" height="6" fill="{CRIMSON}"/>')
        b.append(text(MONO_BOLD, label, 48, y + 19, 12, SOFT, ls=0.3))
        x = 196
        for it in items:
            w = SANS.width(it, 13.5) + 26
            is_hot = it in hot
            b.append(f'<g class="ch" style="animation-delay:{0.15 + k * 0.04:.2f}s">'
                     f'<rect x="{x}" y="{y}" width="{w:.1f}" height="28" rx="6" fill="{"#1f0b0e" if is_hot else "#130d0e"}" '
                     f'stroke="{CRIMSON if is_hot else LINE2}" stroke-opacity="{0.9 if is_hot else 1}"/>'
                     + text(SANS, it, x + 13, y + 19, 13.5, TEXT if is_hot else SOFT) + "</g>")
            x += w + 8
            k += 1
        assert x < W - 20, (label, x)
        if i < len(STACK) - 1:
            b.append(f'<path d="M32 {y + row_h - 9}H{W - 32}" stroke="{LINE}" stroke-dasharray="2 5"/>')
    save("stack.svg", svg(W, H, "".join(b), "Tech stack: " + "; ".join(f"{l}: {', '.join(i)}" for l, i, _ in STACK),
                          style=style, defs=defs))


# ───────────────────────── section headers ─────────────────────────
SECTIONS = [  # (file slug, title, shell hint on the right)
    ("whoami", "whoami", "cat about.txt"),
    ("work", "work", "ls ./projects"),
    ("arsenal", "arsenal", "which --all"),
    ("telemetry", "telemetry", "git log --stat"),
    ("contact", "contact", "ping ryecabbage"),
]


def build_sections():
    W, H = 1000, 56
    for slug, title, hint in SECTIONS:
        b = [f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="10" fill="{PANEL}" stroke="{LINE2}"/>',
             f'<rect x="0" y="14" width="3" height="{H - 28}" fill="{CRIMSON}"/>']
        b.append(text(DISPLAY_SEMI, "~/", 22, 37, 19, CRIMSON))
        tx = 22 + DISPLAY_SEMI.width("~/", 19) + 4
        b.append(text(DISPLAY_SEMI, title, tx, 37, 19, TEXT))
        tw = tx + DISPLAY_SEMI.width(title, 19) + 20
        hw = MONO.width("$ " + hint, 11.5)
        x2 = W - hw - 40
        b.append(f'<path d="M{tw:.0f} 30H{x2:.0f}" stroke="{LINE2}"/>')
        b.append(f'<rect x="{tw:.0f}" y="29" width="48" height="2" fill="{CRIMSON}">'
                 f'<animate attributeName="x" values="{tw:.0f};{x2 - 48:.0f}" dur="5s" repeatCount="indefinite" calcMode="spline" keySplines="0.6 0 0.4 1"/>'
                 f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" dur="5s" repeatCount="indefinite"/></rect>')
        b.append(text(MONO, "$", W - 20 - hw, 34, 11.5, CRIMSON))
        b.append(text(MONO, hint, W - 20, 34, 11.5, DIM, anchor="end"))
        save(f"section-{slug}.svg", svg(W, H, "".join(b), f"~/{title}"))


# ───────────────────────── contact tiles ─────────────────────────
def build_contact():
    W, H = 245, 92
    for i, (name, handle, _url, _icon) in enumerate(LINKS):
        uid = f"c{i}"
        defs = common_defs(uid)
        pdefs, pbody = panel(W, H, uid, glow_xy=(1.0, 0.0), glow_op=0.22, r=12)
        defs += pdefs
        b = [pbody,
             f'<rect x="0" y="22" width="3" height="20" fill="{CRIMSON}"/>',
             text(DISPLAY_SEMI, name, 20, 40, 17, TEXT),
             text(MONO, handle, 20, 68, 11 if len(handle) < 24 else 10.2, MUTED),
             f'<rect x="{W - 26}" y="18" width="8" height="8" fill="{CRIMSON}">'
             f'<animate attributeName="opacity" values="1;0.2;1" dur="{1.6 + i * 0.35:.2f}s" repeatCount="indefinite"/></rect>']
        save(f"contact-{name}.svg", svg(W, H, "".join(b), f"{name}: {handle}", defs=defs))


# ───────────────────────── samurai footer ─────────────────────────
def build_samurai():
    W, H = 1000, 290
    uid = "f"
    defs = common_defs(uid)
    pdefs, pbody = panel(W, H, uid, glow_xy=(0.5, 0.45), glow_op=0.3, r=16)
    defs += pdefs
    cx, cy, r = 500, 122, 86
    defs += (
        f'<radialGradient id="sun" cx="0.42" cy="0.38" r="0.7"><stop offset="0" stop-color="#f0464a"/>'
        f'<stop offset="0.7" stop-color="{RED}"/><stop offset="1" stop-color="{BLOOD}"/></radialGradient>'
        f'<filter id="sunglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>'
        f'<linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2f2f2"/>'
        f'<stop offset="0.45" stop-color="#b9b9b9"/><stop offset="1" stop-color="#6f6f6f"/></linearGradient>'
        f'<linearGradient id="glint" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
        f'<stop offset="0.5" stop-color="#fff" stop-opacity="0.95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        f'<linearGradient id="ground" x1="0" x2="1"><stop offset="0" stop-color="{MAROON}" stop-opacity="0"/>'
        f'<stop offset="0.5" stop-color="{CRIMSON}"/><stop offset="1" stop-color="{MAROON}" stop-opacity="0"/></linearGradient>'
    )
    style = (".slash{stroke-dasharray:300;stroke-dashoffset:300;animation:slash .5s cubic-bezier(.7,0,.2,1) 1s forwards}"
             "@keyframes slash{to{stroke-dashoffset:0}}"
             ".cut{opacity:0;animation:cut 1.6s ease-out 1.3s forwards}@keyframes cut{to{opacity:.55}}"
             "@media (prefers-reduced-motion: reduce){.slash{stroke-dashoffset:0}.cut{opacity:.55}}")
    b = [pbody]
    # sun with the kanji for samurai
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r + 6}" fill="{RED}" opacity="0.45" filter="url(#sunglow)"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#sun)"/>')
    b.append(text(KANJI, "侍", cx, cy + 44, 124, BG, anchor="middle"))
    # one clean cut through the sun
    b.append(f'<path class="cut" d="M{cx - 120} {cy + 74}L{cx + 120} {cy - 66}" stroke="{BG}" stroke-width="3"/>')
    b.append(f'<path class="slash" d="M{cx - 120} {cy + 74}L{cx + 120} {cy - 66}" stroke="{TEXT}" stroke-width="2" '
             f'stroke-linecap="round" filter="url(#glow{uid})"/>')
    # katana
    ky = 236
    blade = (f"M378 {ky - 5}Q600 {ky - 5} 752 {ky - 15}L774 {ky - 18}L760 {ky - 10}Q600 {ky + 6} 378 {ky + 5}Z")
    defs += f'<clipPath id="bladeclip"><path d="{blade}"/></clipPath>'
    k = [f'<rect x="248" y="{ky - 6}" width="8" height="12" rx="2" fill="{BLOOD}"/>',
         f'<rect x="254" y="{ky - 6}" width="104" height="12" rx="3" fill="#160b0c" stroke="{MAROON}"/>']
    for i in range(8):
        x = 258 + i * 12.5
        k.append(f'<path d="M{x} {ky}L{x + 6.2} {ky - 4.5}L{x + 12.5} {ky}L{x + 6.2} {ky + 4.5}Z" fill="{CRIMSON}" fill-opacity="0.55"/>')
    k.append(f'<ellipse cx="364" cy="{ky}" rx="5" ry="15" fill="{BG}" stroke="{CRIMSON}" stroke-width="1.5"/>')
    k.append(f'<rect x="369" y="{ky - 5}" width="10" height="10" rx="1" fill="{BLOOD}"/>')
    k.append(f'<path d="{blade}" fill="url(#steel)"/>')
    k.append(f'<path d="M380 {ky + 1}q8-3 16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0t16 0" '
             f'fill="none" stroke="#ffffff" stroke-opacity="0.4" stroke-width="1"/>')
    k.append(f'<g clip-path="url(#bladeclip)"><rect x="300" y="{ky - 24}" width="70" height="40" fill="url(#glint)">'
             f'<animate attributeName="x" values="300;780;780" keyTimes="0;0.35;1" dur="5s" begin="1.6s" repeatCount="indefinite"/></rect></g>')
    b += k
    b.append(f'<path d="M40 {ky + 22}H{W - 40}" stroke="url(#ground)" stroke-width="1"/>')
    # side text
    b.append(text(DISPLAY_SEMI, "samurai", 48, 112, 24, TEXT))
    b.append(text(MONO, "from saburau: to serve.", 48, 138, 11.5, MUTED))
    b.append(text(MONO, "keep the blade sharp.", 48, 158, 11.5, DIM))
    b.append(text(DISPLAY_SEMI, HANDLE, W - 48, 112, 24, CRIMSON, anchor="end"))
    b.append(text(MONO, "thanks for stopping by.", W - 48, 138, 11.5, MUTED, anchor="end"))
    b.append(text(MONO, "come back soon.", W - 48, 158, 11.5, DIM, anchor="end"))
    save("footer-samurai.svg", svg(W, H, "".join(b),
                                   "A red sun with the kanji for samurai, cut by a single slash, above a katana. Thanks for stopping by.",
                                   style=style, defs=defs))


# ───────────────────────── placeholders for workflow output ─────────────────────────
def build_placeholders():
    """Stand-ins for profile/*.svg until the telemetry workflow runs once."""
    out = OUT.parent / "profile"
    out.mkdir(parents=True, exist_ok=True)
    for name, w, h in (("stats", 467, 195), ("streak", 495, 195), ("top-langs", 1000, 140), ("snake", 880, 192)):
        target = out / f"{name}.svg"
        if target.exists():
            continue
        b = [f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{BG}" stroke="{LINE2}"/>',
             text(MONO_BOLD, "TELEMETRY WARMING UP", w / 2, h / 2 - 4, 12, CRIMSON, anchor="middle", ls=1.5),
             text(MONO, "run the profile-telemetry workflow once", w / 2, h / 2 + 16, 10.5, DIM, anchor="middle")]
        target.write_text(svg(w, h, "".join(b), f"{name} card placeholder"), encoding="utf-8")
        print(f"  profile/{name}.svg (placeholder)")


if __name__ == "__main__":
    print(f"writing to {OUT}")
    build_header()
    build_terminal()
    build_torana()
    build_malware()
    build_medrag()
    build_stack()
    build_sections()
    build_contact()
    build_samurai()
    build_placeholders()
