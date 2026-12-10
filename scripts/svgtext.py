"""Turn text into SVG path data so the profile SVGs look identical everywhere.

GitHub serves README images through its camo proxy as <img>, which blocks web
fonts. Converting glyphs to paths keeps the typography exact on every device.
Shaping uses HarfBuzz, so kerning and JetBrains Mono ligatures (->, =>) apply.
"""
import io
from functools import lru_cache
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONT_DIR = Path(__file__).parent / "fonts"


def _num(v):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class Font:
    def __init__(self, filename):
        tt = TTFont(FONT_DIR / filename)
        tt.flavor = None
        buf = io.BytesIO()
        tt.save(buf)
        data = buf.getvalue()
        self.tt = TTFont(io.BytesIO(data))
        self.upem = self.tt["head"].unitsPerEm
        self.glyphset = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        self.cmap = self.tt.getBestCmap()
        self.hbfont = hb.Font(hb.Face(hb.Blob(data)))
        os2 = self.tt["OS/2"]
        self.cap = getattr(os2, "sCapHeight", 0) or self.upem * 0.7

    def missing(self, text):
        return sorted({c for c in text if ord(c) not in self.cmap and not c.isspace()})

    @lru_cache(maxsize=4096)
    def _shape(self, text, features):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hbfont, buf, dict(features))
        return [(i.codepoint, p.x_advance, p.x_offset, p.y_offset)
                for i, p in zip(buf.glyph_infos, buf.glyph_positions)]

    def shape(self, text, liga=True):
        feats = () if liga else (("liga", False), ("calt", False))
        return self._shape(text, feats)

    def width(self, text, size, ls=0.0, liga=True):
        g = self.shape(text, liga)
        s = size / self.upem
        return sum(a for _, a, _, _ in g) * s + ls * max(len(g) - 1, 0)

    def cap_height(self, size):
        return self.cap * size / self.upem

    def path(self, text, x, y, size, anchor="start", ls=0.0, liga=True):
        """Return path data for `text` with its baseline at y."""
        w = self.width(text, size, ls, liga)
        if anchor == "middle":
            x -= w / 2
        elif anchor == "end":
            x -= w
        s = size / self.upem
        pen = SVGPathPen(self.glyphset, ntos=_num)
        cx = x
        for gid, adv, xo, yo in self.shape(text, liga):
            name = self.order[gid]
            tp = TransformPen(pen, (s, 0, 0, -s, cx + xo * s, y - yo * s))
            self.glyphset[name].draw(tp)
            cx += adv * s + ls
        return pen.getCommands()

    def positions(self, text, x, size, ls=0.0, liga=True):
        """x position after each glyph cluster, used for typing reveals."""
        s = size / self.upem
        xs, cx = [x], x
        for _, adv, _, _ in self.shape(text, liga):
            cx += adv * s + ls
            xs.append(cx)
        return xs


DISPLAY = Font("unbounded-latin-800-normal.woff2")
DISPLAY_SEMI = Font("unbounded-latin-600-normal.woff2")
SANS = Font("space-grotesk-latin-500-normal.woff2")
SANS_REG = Font("space-grotesk-latin-400-normal.woff2")
SANS_BOLD = Font("space-grotesk-latin-700-normal.woff2")
MONO = Font("jetbrains-mono-latin-400-normal.woff2")
MONO_BOLD = Font("jetbrains-mono-latin-700-normal.woff2")
KANJI = Font("yuji-syuku-74-400-normal.woff2")  # one subset of Yuji Syuku, holds 侍
for _fid, _f in zip("DdSsBMmK", (DISPLAY, DISPLAY_SEMI, SANS, SANS_REG, SANS_BOLD, MONO, MONO_BOLD, KANJI)):
    _f.fid = _fid

# Each glyph is defined once per SVG (in font units) and reused with <use>.
_USED = {}


def _glyph_id(font, gid):
    key = f"{font.fid}{gid}"
    if key not in _USED:
        pen = SVGPathPen(font.glyphset, ntos=lambda v: str(round(v)))
        font.glyphset[font.order[gid]].draw(pen)
        _USED[key] = pen.getCommands()
    return key if _USED[key] else None


def flush_glyph_defs():
    out = "".join(f'<path id="{k}" d="{d}"/>' for k, d in _USED.items() if d)
    _USED.clear()
    return out


def text(font, s, x, y, size, fill, anchor="start", ls=0.0, extra="", liga=True):
    w = font.width(s, size, ls, liga)
    if anchor == "middle":
        x -= w / 2
    elif anchor == "end":
        x -= w
    sc = size / font.upem
    ls_u = ls / sc
    uses, cx = [], 0.0
    for gid, adv, xo, yo in font.shape(s, liga):
        gk = _glyph_id(font, gid)
        if gk:
            ya = f' y="{round(yo)}"' if yo else ""
            uses.append(f'<use href="#{gk}" x="{round(cx + xo)}"{ya}/>')
        cx += adv + ls_u
    return (f'<g fill="{fill}" transform="matrix({sc:.6g} 0 0 {-sc:.6g} {x:.1f} {y:.1f})"'
            f'{(" " + extra) if extra else ""}>{"".join(uses)}</g>')
