#!/usr/bin/env python3
"""Generate the text-free figures of cd411.

Run from the repository root:

    python3 img/_fuentes/generar_figuras.py

The script uses only the Python standard library and writes SVG files
under img/02, img/03 and img/10. It does not modify notebooks or the
Cloudevel cover logo. All labels live in the markdown next to each
figure (see the notebooks), not inside the images.
"""

from __future__ import annotations

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = {
    "02": ROOT / "img" / "02",
    "03": ROOT / "img" / "03",
    "10": ROOT / "img" / "10",
}

# Palette
C_STROKE = "#2c3e50"
C_ARROW = "#2c3e50"
C_WORK = "#d6e6f5"
C_STAGE = "#e4f0d8"
C_HEAD = "#f3f4c8"
C_PREV = "#f8efd4"
C_PANEL_EDGE = "#7f8c8d"

# File-shape colors (notebook 02)
PURPLE = "#6b5e9b"
ORANGE = "#ff972f"
HEX_BLUE = "#2a6099"
TRI_MOD = "#b5d18a"
DIA_MOD = "#f0ee8a"
CIRCLE_NEW = "#b8c9dc"
SQUARE_NEW = "#7ba3d0"
DASHED = "#8a8070"

# Commit / branch colors
COMMIT_1 = "#1f4e79"   # primer commit
COMMIT_2 = "#4f81bd"   # segundo commit
COMMIT_4 = "#8fb3d9"   # cuarto commit
COMMIT_5 = "#c6d9f1"   # quinto commit
COMMIT_S = "#f6e58d"   # primer commit de segunda
COMMIT_M = "#d4a017"   # commit fusionado (gold)
PILL_MAIN = "#1f4e79"
PILL_SEC = "#d68910"   # nueva-rama / segunda
PILL_RES = "#1a7a6d"   # restituida
DETACHED = "#c0392b"

# Workflow colors (notebook 11)
WF_MAIN = "#2c3e80"
WF_MAIN_MID = "#6c5ce7"
WF_MAIN_END = "#8b1e3f"
WF_FEAT1 = "#7f8c8d"
WF_FEAT2 = "#e74c3c"
WF_LINE = "#95a5a6"
GF_FEATURE = "#1e8449"
GF_DEVELOP = "#f1c40f"
GF_RELEASE = "#e67e22"
GF_HOTFIX = "#c0392b"
GF_MAIN = "#1f4e79"
GF_LANE = "#b0b7bd"


def _esc(n: float) -> str:
    return f"{n:.2f}".rstrip("0").rstrip(".")


class SVG:
    def __init__(self, width: float, height: float, padding: float = 16):
        self.width = width
        self.height = height
        self.padding = padding
        self.parts: list[str] = []

    def add(self, fragment: str) -> None:
        self.parts.append(fragment)

    def rect(self, x, y, w, h, fill, stroke=None, sw=1.2, radius=0, dashed=False):
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        st = f' stroke="{stroke}" stroke-width="{sw}"{dash}' if stroke else ' stroke="none"'
        rx = f' rx="{_esc(radius)}" ry="{_esc(radius)}"' if radius else ""
        self.add(
            f'<rect x="{_esc(x)}" y="{_esc(y)}" width="{_esc(w)}" height="{_esc(h)}" '
            f'fill="{fill}"{st}{rx}/>'
        )

    def circle(self, cx, cy, r, fill, stroke=C_STROKE, sw=1.6, dashed=False):
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        self.add(
            f'<circle cx="{_esc(cx)}" cy="{_esc(cy)}" r="{_esc(r)}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{dash}/>'
        )

    def donut(self, cx, cy, r, fill, stroke=DETACHED, sw=4):
        self.circle(cx, cy, r, fill, stroke=stroke, sw=sw)

    def polygon(self, points, fill, stroke=C_STROKE, sw=1.4, dashed=False):
        pts = " ".join(f"{_esc(x)},{_esc(y)}" for x, y in points)
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        self.add(
            f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}"{dash}/>'
        )

    def triangle(self, cx, cy, size, fill, **kw):
        h = size * math.sqrt(3) / 2
        self.polygon(
            [(cx, cy - 2 * h / 3), (cx - size / 2, cy + h / 3), (cx + size / 2, cy + h / 3)],
            fill,
            **kw,
        )

    def diamond(self, cx, cy, size, fill, **kw):
        s = size / 2
        self.polygon([(cx, cy - s), (cx + s, cy), (cx, cy + s), (cx - s, cy)], fill, **kw)

    def hexagon(self, cx, cy, size, fill, **kw):
        pts = []
        for i in range(6):
            a = math.radians(60 * i - 30)
            pts.append((cx + size * math.cos(a), cy + size * math.sin(a)))
        self.polygon(pts, fill, **kw)

    def square(self, cx, cy, size, fill, **kw):
        self.rect(cx - size / 2, cy - size / 2, size, size, fill, stroke=kw.get("stroke", C_STROKE),
                  sw=kw.get("sw", 1.4), radius=2, dashed=kw.get("dashed", False))

    def line(self, x1, y1, x2, y2, stroke=C_ARROW, sw=1.8, dashed=False):
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        self.add(
            f'<line x1="{_esc(x1)}" y1="{_esc(y1)}" x2="{_esc(x2)}" y2="{_esc(y2)}" '
            f'stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"{dash}/>'
        )

    def arrow(self, x1, y1, x2, y2, stroke=C_ARROW, sw=1.8, dashed=False,
              shorten_start=0, shorten_end=0, shorten=None):
        if shorten is not None:
            shorten_end = shorten
        dx, dy = x2 - x1, y2 - y1
        length = math.hypot(dx, dy) or 1
        ux, uy = dx / length, dy / length
        x1 = x1 + ux * shorten_start
        y1 = y1 + uy * shorten_start
        x2 = x2 - ux * shorten_end
        y2 = y2 - uy * shorten_end
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        self.add(
            f'<line x1="{_esc(x1)}" y1="{_esc(y1)}" x2="{_esc(x2)}" y2="{_esc(y2)}" '
            f'stroke="{stroke}" stroke-width="{sw}" stroke-linecap="butt" '
            f'marker-end="url(#arrow)"{dash}/>'
        )

    def pill(self, x, y, w, h, fill):
        self.rect(x, y, w, h, fill, stroke=C_STROKE, sw=1.2, radius=h / 2)

    def write(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        body = "\n  ".join(self.parts)
        svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{_esc(self.width)}" height="{_esc(self.height)}"
     viewBox="0 0 {_esc(self.width)} {_esc(self.height)}" role="img">
  <defs>
    <marker id="arrow" markerUnits="strokeWidth" markerWidth="8" markerHeight="7"
            refX="7" refY="3.5" orient="auto">
      <path d="M 0 0 L 8 3.5 L 0 7 Z" fill="{C_ARROW}"/>
    </marker>
  </defs>
  <rect width="100%" height="100%" fill="#ffffff"/>
  {body}
</svg>
'''
        path.write_text(svg, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")


# ---------------------------------------------------------------------------
# Notebook 02: working tree / staging / HEAD
# ---------------------------------------------------------------------------

def _panel(svg: SVG, x, y, w, h, fill):
    svg.rect(x, y, w, h, fill, stroke=C_PANEL_EDGE, sw=2, radius=6)


def _file_shapes(svg: SVG, cx, items, muted=False):
    """items: list of ('tri'|'dia'|'hex'|'cir'|'sq', color) from top to bottom."""
    gap = 52
    top = items and 0
    total = (len(items) - 1) * gap
    y0 = top  # caller passes cy of first; we'll use explicit y in items
    for (kind, color, cy) in items:
        kw = {"dashed": muted, "sw": 1.6}
        if muted:
            # slightly transparent fill already chosen by caller
            kw["stroke"] = DASHED
        if kind == "tri":
            svg.triangle(cx, cy, 36, color, **kw)
        elif kind == "dia":
            svg.diamond(cx, cy, 36, color, **kw)
        elif kind == "hex":
            svg.hexagon(cx, cy, 20, color, **kw)
        elif kind == "cir":
            svg.circle(cx, cy, 16, color, stroke=kw.get("stroke", C_STROKE), sw=1.6, dashed=muted)
        elif kind == "sq":
            svg.square(cx, cy, 30, color, **kw)


def fig_sync(path: Path):
    W, H = 720, 420
    svg = SVG(W, H)
    col_w, col_h = 220, 360
    ys, xs = 30, 20
    gap = 10
    _panel(svg, xs, ys, col_w, col_h, C_WORK)
    _panel(svg, xs + col_w + gap, ys, col_w, col_h, C_STAGE)
    _panel(svg, xs + 2 * (col_w + gap), ys, col_w, col_h, C_HEAD)
    y_shapes = [120, 200, 280]
    left = xs + col_w / 2
    right = xs + 2 * (col_w + gap) + col_w / 2
    files = [("tri", PURPLE), ("dia", ORANGE), ("hex", HEX_BLUE)]
    _file_shapes(svg, left, [(k, c, y) for (k, c), y in zip(files, y_shapes)])
    _file_shapes(svg, right, [(k, c, y) for (k, c), y in zip(files, y_shapes)])
    svg.write(path)


def fig_modified(path: Path):
    W, H = 720, 520
    svg = SVG(W, H)
    col_w, col_h = 220, 470
    ys, xs, gap = 30, 20, 10
    _panel(svg, xs, ys, col_w, col_h, C_WORK)
    _panel(svg, xs + col_w + gap, ys, col_w, col_h, C_STAGE)
    _panel(svg, xs + 2 * (col_w + gap), ys, col_w, col_h, C_HEAD)
    y_wd = [100, 175, 250, 325, 400]
    y_hd = [100, 175, 250]
    left = xs + col_w / 2
    right = xs + 2 * (col_w + gap) + col_w / 2
    _file_shapes(
        svg,
        left,
        [
            ("tri", TRI_MOD, y_wd[0]),
            ("dia", DIA_MOD, y_wd[1]),
            ("hex", HEX_BLUE, y_wd[2]),
            ("cir", CIRCLE_NEW, y_wd[3]),
            ("sq", SQUARE_NEW, y_wd[4]),
        ],
    )
    _file_shapes(
        svg,
        right,
        [
            ("tri", PURPLE, y_hd[0]),
            ("dia", ORANGE, y_hd[1]),
            ("hex", HEX_BLUE, y_hd[2]),
        ],
    )
    svg.write(path)


def fig_staging(path: Path):
    W, H = 720, 520
    svg = SVG(W, H)
    col_w, col_h = 220, 470
    ys, xs, gap = 30, 20, 10
    _panel(svg, xs, ys, col_w, col_h, C_WORK)
    _panel(svg, xs + col_w + gap, ys, col_w, col_h, C_STAGE)
    _panel(svg, xs + 2 * (col_w + gap), ys, col_w, col_h, C_HEAD)
    y_wd = [100, 175, 250, 325, 400]
    y_hd = [100, 175, 250]
    left = xs + col_w / 2
    mid = xs + col_w + gap + col_w / 2
    right = xs + 2 * (col_w + gap) + col_w / 2
    _file_shapes(
        svg,
        left,
        [
            ("tri", TRI_MOD, y_wd[0]),
            ("dia", DIA_MOD, y_wd[1]),
            ("hex", HEX_BLUE, y_wd[2]),
            ("cir", CIRCLE_NEW, y_wd[3]),
            ("sq", SQUARE_NEW, y_wd[4]),
        ],
    )
    _file_shapes(
        svg,
        mid,
        [
            ("tri", TRI_MOD, y_wd[0]),
            ("sq", SQUARE_NEW, y_wd[4]),
        ],
    )
    _file_shapes(
        svg,
        right,
        [
            ("tri", PURPLE, y_hd[0]),
            ("dia", ORANGE, y_hd[1]),
            ("hex", HEX_BLUE, y_hd[2]),
        ],
    )
    svg.write(path)


def fig_new_commit(path: Path):
    W, H = 720, 700
    svg = SVG(W, H)
    col_w = 220
    top_h = 430
    prev_h = 210
    ys, xs, gap = 20, 20, 10
    _panel(svg, xs, ys, col_w, top_h, C_WORK)
    _panel(svg, xs + col_w + gap, ys, col_w, top_h, C_STAGE)
    _panel(svg, xs + 2 * (col_w + gap), ys, col_w, top_h, C_HEAD)
    prev_x = xs + 2 * (col_w + gap)
    prev_y = ys + top_h + 16
    _panel(svg, prev_x, prev_y, col_w, prev_h, C_PREV)

    y_wd = [90, 160, 230, 300, 370]
    left = xs + col_w / 2
    right = xs + 2 * (col_w + gap) + col_w / 2
    _file_shapes(
        svg,
        left,
        [
            ("tri", TRI_MOD, y_wd[0]),
            ("dia", DIA_MOD, y_wd[1]),
            ("hex", HEX_BLUE, y_wd[2]),
            ("cir", CIRCLE_NEW, y_wd[3]),
            ("sq", SQUARE_NEW, y_wd[4]),
        ],
    )
    _file_shapes(
        svg,
        right,
        [
            ("tri", TRI_MOD, y_wd[0]),
            ("dia", ORANGE, y_wd[1]),
            ("hex", HEX_BLUE, y_wd[2]),
            ("sq", SQUARE_NEW, y_wd[4]),
        ],
    )
    y_prev = [prev_y + 50, prev_y + 105, prev_y + 160]
    _file_shapes(
        svg,
        right,
        [
            ("tri", "#c5bdd9", y_prev[0]),
            ("dia", "#f5c89a", y_prev[1]),
            ("hex", "#8aa7c4", y_prev[2]),
        ],
        muted=True,
    )
    svg.write(path)


# ---------------------------------------------------------------------------
# Commit graphs (notebooks 02 and 03)
# ---------------------------------------------------------------------------

R = 22  # commit radius


def _commit(svg: SVG, x, y, fill, r=R, ring=None, ring_w=4):
    if ring:
        svg.circle(x, y, r + 5, "#ffffff", stroke=ring, sw=ring_w)
    svg.circle(x, y, r, fill, stroke=C_STROKE, sw=1.8)


def _edge(svg: SVG, x1, y1, x2, y2, dashed=False, r=R):
    svg.arrow(x1, y1, x2, y2, shorten_start=r + 1, shorten_end=r + 2, dashed=dashed, sw=2)


def _pill_at(svg: SVG, x, y, fill, side="left"):
    w, h = 34, 16
    if side == "left":
        svg.pill(x - R - 14 - w, y - h / 2, w, h, fill)
        svg.line(x - R - 14, y, x - R, y, sw=2)
    elif side == "right":
        svg.pill(x + R + 14, y - h / 2, w, h, fill)
        svg.line(x + R, y, x + R + 14, y, sw=2)
    elif side == "below":
        svg.pill(x - w / 2, y + R + 14, w, h, fill)
        svg.line(x, y + R, x, y + R + 14, sw=2)
    elif side == "above":
        svg.pill(x - w / 2, y - R - 14 - h, w, h, fill)
        svg.line(x, y - R - 14, x, y - R, sw=2)


def _linear_positions(n, x0=90, y=60, step=110):
    return [(x0 + i * step, y) for i in range(n)]


def fig_primer(path: Path):
    svg = SVG(200, 140)
    x, y = 100, 70
    _commit(svg, x, y, COMMIT_1)
    svg.write(path)


def fig_segundo(path: Path):
    svg = SVG(320, 140)
    (x1, y), (x2, _) = _linear_positions(2, x0=80, y=70, step=160)
    _commit(svg, x1, y, COMMIT_1)
    _commit(svg, x2, y, COMMIT_2)
    _edge(svg, x1, y, x2, y)
    svg.write(path)


def fig_cuarto(path: Path):
    svg = SVG(440, 140)
    pts = _linear_positions(3, x0=70, y=70, step=140)
    fills = [COMMIT_1, COMMIT_2, COMMIT_4]
    for (x, y), f in zip(pts, fills):
        _commit(svg, x, y, f)
    _edge(svg, pts[0][0], pts[0][1], pts[1][0], pts[1][1])
    _edge(svg, pts[1][0], pts[1][1], pts[2][0], pts[2][1])
    svg.write(path)


def fig_main(path: Path):
    svg = SVG(500, 140)
    pts = _linear_positions(3, x0=80, y=70, step=140)
    fills = [COMMIT_1, COMMIT_2, COMMIT_4]
    for (x, y), f in zip(pts, fills):
        _commit(svg, x, y, f)
    _edge(svg, pts[0][0], pts[0][1], pts[1][0], pts[1][1])
    _edge(svg, pts[1][0], pts[1][1], pts[2][0], pts[2][1])
    _pill_at(svg, pts[2][0], pts[2][1], PILL_MAIN, "right")
    svg.write(path)


def fig_branch_at_tip(path: Path, extra_pill=PILL_SEC):
    """main and a second branch both point at the last commit (no new node)."""
    svg = SVG(520, 200)
    pts = _linear_positions(3, x0=80, y=70, step=140)
    fills = [COMMIT_1, COMMIT_2, COMMIT_4]
    for (x, y), f in zip(pts, fills):
        _commit(svg, x, y, f)
    _edge(svg, pts[0][0], pts[0][1], pts[1][0], pts[1][1])
    _edge(svg, pts[1][0], pts[1][1], pts[2][0], pts[2][1])
    _pill_at(svg, pts[2][0], pts[2][1], PILL_MAIN, "right")
    _pill_at(svg, pts[2][0], pts[2][1], extra_pill, "below")
    svg.write(path)


def _branch_base(svg, include_s1=False, include_c5=False, include_merge=False,
                 detached=False, restituida=False):
    """Shared layout for the later chapter-03 graphs.

    Coordinates (x to the right, y down):
      C1, C2, C4, [C5], [M] on the main row
      S1 under C4, slightly to the right
    """
    y_main, y_sec = 80, 180
    x1, x2, x4, x5, xm = 70, 200, 330, 460, 590
    xs1 = 330
    if include_c5 or include_merge:
        xs1 = 330  # S1 stays under C4 vertically, maybe a bit right
        xs1 = 430
        y_sec = 190

    nodes = {
        "c1": (x1, y_main, COMMIT_1),
        "c2": (x2, y_main, COMMIT_2),
        "c4": (x4, y_main, COMMIT_4),
    }
    if include_s1:
        nodes["s1"] = (xs1, y_sec, COMMIT_S)
    if include_c5:
        nodes["c5"] = (x5, y_main, COMMIT_5)
    if include_merge:
        nodes["m"] = (xm, y_main, COMMIT_M)

    # edges
    _edge(svg, x1, y_main, x2, y_main)
    _edge(svg, x2, y_main, x4, y_main)
    if include_c5:
        _edge(svg, x4, y_main, x5, y_main)
    if include_s1:
        _edge(svg, x4, y_main, xs1, y_sec)
    if include_merge:
        _edge(svg, x5, y_main, xm, y_main)
        _edge(svg, xs1, y_sec, xm, y_main)

    for key, (x, y, fill) in nodes.items():
        ring = DETACHED if (detached and key == "c4" and not restituida) else None
        _commit(svg, x, y, fill, ring=ring)

    # pills: main at current tip
    if include_merge:
        _pill_at(svg, xm, y_main, PILL_MAIN, "right")
    elif include_c5:
        _pill_at(svg, x5, y_main, PILL_MAIN, "right")
    else:
        _pill_at(svg, x4, y_main, PILL_MAIN, "right")

    if include_s1:
        _pill_at(svg, xs1, y_sec, PILL_SEC, "below")
    if restituida:
        _pill_at(svg, x4, y_main, PILL_RES, "above")

    width = (xm if include_merge else (x5 if include_c5 else x4)) + 80
    height = 250 if include_s1 else 160
    if restituida or detached:
        height = max(height, 280)
    return width, height


def fig_s1(path: Path):
    svg = SVG(560, 260)
    # temporarily draw on this canvas; _branch_base uses fixed coords
    _branch_base(svg, include_s1=True)
    # main still at C4
    svg.write(path)


def fig_quinto(path: Path):
    svg = SVG(640, 270)
    _branch_base(svg, include_s1=True, include_c5=True)
    svg.write(path)


def fig_fusionado(path: Path):
    svg = SVG(740, 270)
    _branch_base(svg, include_s1=True, include_c5=True, include_merge=True)
    svg.write(path)


def fig_detached(path: Path):
    svg = SVG(740, 280)
    _branch_base(svg, include_s1=True, include_c5=True, include_merge=True, detached=True)
    svg.write(path)


def fig_restituida(path: Path):
    svg = SVG(740, 280)
    _branch_base(svg, include_s1=True, include_c5=True, include_merge=True, restituida=True)
    svg.write(path)


# ---------------------------------------------------------------------------
# Workflow diagrams (notebook 11)
# ---------------------------------------------------------------------------

def fig_centralizado(path: Path):
    svg = SVG(720, 140)
    n = 8
    x0, y, step = 50, 70, 70
    xs = [x0 + i * step for i in range(n)]
    for i, x in enumerate(xs):
        fill = "#5dade2" if i < 5 else "#6c3483"
        _commit(svg, x, y, fill, r=18)
        if i:
            _edge(svg, xs[i - 1], y, x, y)
    # central repository: rounded square after the line
    cx, cy, s = xs[-1] + 80, y, 36
    svg.arrow(xs[-1], y, cx, cy, shorten_start=18, shorten_end=s / 2 + 2, sw=2)
    svg.rect(cx - s / 2, cy - s / 2, s, s, "#2c3e50", stroke=C_STROKE, sw=1.8, radius=6)
    svg.write(path)


def fig_feature(path: Path):
    """Feature-branch workflow: main in the middle, two features that merge back."""
    W, H = 860, 300
    svg = SVG(W, H)
    y_main, y_f1, y_f2 = 150, 50, 250
    # main nodes x positions
    mx = [60, 140, 220, 300, 380, 500, 580, 700]
    # main fills evolve
    mfill = ["#5dade2", "#aed6f1", "#5dade2", WF_MAIN, "#5dade2", WF_MAIN_MID, WF_MAIN_MID, WF_MAIN_END]
    for x, f in zip(mx, mfill):
        _commit(svg, x, y_main, f, r=18)
    for a, b in zip(mx, mx[1:]):
        _edge(svg, a, y_main, b, y_main)

    # feature 1 branches from mx[1], nodes, merges into mx[5]
    f1x = [140, 220, 300, 380]
    for x in f1x:
        _commit(svg, x, y_f1, WF_FEAT1, r=18)
    svg.arrow(mx[1], y_main, f1x[0], y_f1, sw=2, dashed=True, shorten_start=19, shorten_end=19)
    for a, b in zip(f1x, f1x[1:]):
        _edge(svg, a, y_f1, b, y_f1)
    svg.arrow(f1x[-1], y_f1, mx[5], y_main, sw=2, shorten_start=19, shorten_end=19)

    # feature 2 branches from mx[3], merges into last main
    f2x = [300, 420, 500, 580]
    for x in f2x:
        _commit(svg, x, y_f2, WF_FEAT2, r=18)
    svg.arrow(mx[3], y_main, f2x[0], y_f2, sw=2, dashed=True, shorten_start=19, shorten_end=19)
    for a, b in zip(f2x, f2x[1:]):
        _edge(svg, a, y_f2, b, y_f2)
    svg.arrow(f2x[-1], y_f2, mx[-1], y_main, sw=2, shorten_start=19, shorten_end=19)

    _pill_at(svg, mx[-1], y_main, PILL_MAIN, "right")
    svg.write(path)


def fig_gitflow(path: Path):
    """Classic Gitflow lanes, top to bottom: feature, develop, release, hotfix, main."""
    W, H = 920, 360
    svg = SVG(W, H)
    lanes = {
        "feature": 50,
        "develop": 120,
        "release": 190,
        "hotfix": 260,
        "main": 320,
    }
    x0, x1 = 40, 880
    for y in lanes.values():
        svg.line(x0, y, x1, y, stroke=GF_LANE, sw=6)

    r = 14

    def node(x, lane, fill):
        _commit(svg, x, lanes[lane], fill, r=r)
        return x, lanes[lane]

    def conn(a, b, dashed=False):
        svg.arrow(a[0], a[1], b[0], b[1], sw=1.8, dashed=dashed,
                  shorten_start=r + 1, shorten_end=r + 2)

    # main
    m0 = node(70, "main", GF_MAIN)
    m1 = node(520, "main", GF_MAIN)
    m2 = node(640, "main", GF_MAIN)
    m3 = node(860, "main", GF_MAIN)
    # develop
    d = [
        node(140, "develop", GF_DEVELOP),
        node(220, "develop", GF_DEVELOP),
        node(300, "develop", GF_DEVELOP),
        node(380, "develop", GF_DEVELOP),
        node(440, "develop", GF_DEVELOP),
        node(520, "develop", GF_DEVELOP),
        node(620, "develop", GF_DEVELOP),
        node(700, "develop", GF_DEVELOP),
        node(760, "develop", GF_DEVELOP),
    ]
    conn(m0, d[0])
    for a, b in zip(d, d[1:]):
        conn(a, b)

    # first release from early develop, back to develop and later to main
    rel1 = node(280, "release", GF_RELEASE)
    conn(d[1], rel1)
    conn(rel1, d[3])

    # feature branch
    f = [
        node(300, "feature", GF_FEATURE),
        node(380, "feature", GF_FEATURE),
        node(500, "feature", GF_FEATURE),
        node(580, "feature", GF_FEATURE),
        node(660, "feature", GF_FEATURE),
    ]
    conn(d[2], f[0])
    for a, b in zip(f, f[1:]):
        conn(a, b)
    conn(f[-1], d[8])

    # second release: develop -> release -> main, and release -> develop
    rel2 = node(500, "release", GF_RELEASE)
    conn(d[4], rel2)
    conn(rel2, m1)
    # develop continues

    # hotfix from main back to main and develop
    h = node(600, "hotfix", GF_HOTFIX)
    conn(m1, h)
    conn(h, m2)
    conn(h, d[6])

    # last release
    rel3 = node(820, "release", GF_RELEASE)
    conn(d[8], rel3)
    conn(rel3, m3)

    # lane pills on the left, color-only
    pill_w, pill_h = 28, 14
    colors = {
        "feature": GF_FEATURE,
        "develop": GF_DEVELOP,
        "release": GF_RELEASE,
        "hotfix": GF_HOTFIX,
        "main": GF_MAIN,
    }
    for name, y in lanes.items():
        svg.pill(8, y - pill_h / 2, pill_w, pill_h, colors[name])

    svg.write(path)


def main() -> None:
    for p in OUT.values():
        p.mkdir(parents=True, exist_ok=True)

    fig_sync(OUT["02"] / "primer_commit_sincronizado.svg")
    fig_modified(OUT["02"] / "repositorio_modificado.svg")
    fig_staging(OUT["02"] / "registro_en_staging_area.svg")
    fig_new_commit(OUT["02"] / "nuevo_commit.svg")
    fig_primer(OUT["02"] / "primer_commit.svg")
    fig_segundo(OUT["02"] / "segundo_commit.svg")
    fig_cuarto(OUT["02"] / "cuarto_commit.svg")

    fig_main(OUT["03"] / "main.svg")
    fig_branch_at_tip(OUT["03"] / "nueva-rama.svg")
    fig_branch_at_tip(OUT["03"] / "segunda.svg")
    fig_s1(OUT["03"] / "primer_commit_de_segunda.svg")
    fig_quinto(OUT["03"] / "quinto_commit.svg")
    fig_fusionado(OUT["03"] / "commit_fusionado.svg")
    fig_detached(OUT["03"] / "detached_head.svg")
    fig_restituida(OUT["03"] / "restituida.svg")

    fig_centralizado(OUT["10"] / "centralizado.svg")
    fig_feature(OUT["10"] / "feature.svg")
    fig_gitflow(OUT["10"] / "gitflow.svg")


if __name__ == "__main__":
    main()
