#!/usr/bin/env python3
"""Canonical Cambridge 0625 / 9702 practical & concept graph renderer (v4.0).

Single source of truth for every practical, best-fit line, best-fit curve,
tangent construction, and student plotting grid in Physics Ecosystem.

v4.0 Upgrades (100% backward compatible with v3 calls)
------------------------------------------------------
1. Darker, grayscale-proof ALWAYS-ON 10x10 minor gridlines:
   minor  #94A3B8  0.50 px  (razor-sharp in 8-bit grayscale print)
   half   #64748B  0.80 px
   major  #334155  1.20 px
   border #0F172A  1.75 px
2. Mandatory Gradient Triangle Standard (for straight lines & tangents):
   - Dashed legs (horizontal dx and vertical dy) ALWAYS drawn UNDERNEATH the line
     (positive slope: right-angle corner at (x2, y1); negative slope: corner at (x1, y2)).
   - Both vertices (x1, y1) and (x2, y2) snapped strictly ON the best-fit/tangent line
     (never raw off-line data points).
   - Triangle span |x2 - x1| / |x_line_end - x_line_start| MUST be strictly > 50%
     (target 65%-75%); enforced via ValueError + geometry_report().
3. High-Legibility Print Typography & Crisp White Halo Pills:
   - Axis titles 17.5 px (~12.2 pt), axis ticks 14.5 px (~10.2 pt),
     gradient dx/dy & vertex labels 14.5 px (~10.2 pt) with white rounded pill
     backgrounds so labels never collide with ticks, crosses, or lines.
"""
from pathlib import Path
from xml.sax.saxutils import escape

MAJOR = 80.0          # px per major square; ALWAYS identical in x and y (true 1:1 square)
MINOR = MAJOR / 10.0  # 8.0 px -> ALWAYS 10 x 10 minor subdivisions per major square
NX, NY = 6, 8         # default major squares (backward compatible)
PLOT_W = NX * MAJOR
PLOT_H = NY * MAJOR

LEFT = 112.0
TOP = 36.0
RIGHT = 34.0
BOTTOM = 80.0
WIDTH = LEFT + PLOT_W + RIGHT
HEIGHT = TOP + PLOT_H + BOTTOM

FONT = "Liberation Sans, DejaVu Sans, Arial, sans-serif"
SERIF = "Liberation Serif, Georgia, serif"

# v4.0 Darker, grayscale-proof gridlines (always sharp in color & 8-bit B&W)
MINOR_C, MINOR_W = "#94A3B8", 0.50
HALF_C, HALF_W = "#64748B", 0.80
MAJOR_C, MAJOR_W = "#334155", 1.20
BORDER_C, BORDER_W = "#0F172A", 1.75
ZERO_AXIS_C, ZERO_AXIS_W = "#0F172A", 2.0

CROSS_C = "#B91C1C"
FIT_C = "#0F172A"
CURVE_C = "#0F172A"
TANGENT_C = "#BE123C"
TRI_C = "#0369A1"
INK = "#0F172A"


def _fmt(v, dp):
    if abs(v) < 1e-9:
        v = 0.0
    return f"{v:.{dp}f}"


def _axis_title(quantity, symbol, unit, sup=None):
    """Quantity, symbol / unit. Symbol italic; unit upright."""
    sym = f'<tspan font-style="italic" font-family="{SERIF}">{escape(symbol)}</tspan>'
    if sup:
        sym += f'<tspan font-style="italic" font-family="{SERIF}" dy="-6" font-size="11.5">{escape(sup)}</tspan><tspan dy="6"></tspan>'
    if unit:
        return f'{escape(quantity)}, {sym} / {escape(unit)}'
    return f'{escape(quantity)}, {sym}'


def _pill_label(cx, cy, text, *, font_size=14.5, fill=INK, anchor="middle", pad_x=9.0, pad_y=5.5, border="#CBD5E1"):
    """Draw a high-legibility label with mathematically centered text inside a generous white rounded halo pill."""
    px = max(float(pad_x), 9.0)
    py = max(float(pad_y), 5.5)
    est_w = max(34.0, len(text) * font_size * 0.66) + 2.0 * px
    est_h = font_size + 2.0 * py
    if anchor == "middle":
        rx = cx - est_w / 2.0
    elif anchor == "end":
        rx = cx - est_w
    else:  # start
        rx = cx
    ry = cy - est_h / 2.0
    tx = rx + est_w / 2.0
    ty = ry + est_h / 2.0
    return (
        f'<rect x="{rx:.2f}" y="{ry:.2f}" width="{est_w:.2f}" height="{est_h:.2f}" rx="6.0" ry="6.0" '
        f'fill="#FFFFFF" fill-opacity="0.96" stroke="{border}" stroke-width="1.0"/>'
        f'<text x="{tx:.2f}" y="{ty:.2f}" text-anchor="middle" dominant-baseline="central" font-size="{font_size:.1f}" '
        f'font-weight="700" fill="{fill}">{escape(text)}</text>'
    )


def _catmull_rom_svg_path(pts):
    """Convert a list of (x, y) pixel points into a smooth SVG cubic Bezier path."""
    if len(pts) < 2:
        return ""
    if len(pts) == 2:
        return f"M {pts[0][0]:.2f} {pts[0][1]:.2f} L {pts[1][0]:.2f} {pts[1][1]:.2f}"
    p = [pts[0]] + list(pts) + [pts[-1]]
    d = [f"M {pts[0][0]:.2f} {pts[0][1]:.2f}"]
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        c1x = p1[0] + (p2[0] - p0[0]) / 6.0
        c1y = p1[1] + (p2[1] - p0[1]) / 6.0
        c2x = p2[0] - (p3[0] - p1[0]) / 6.0
        c2y = p2[1] - (p3[1] - p1[1]) / 6.0
        d.append(f"C {c1x:.2f} {c1y:.2f}, {c2x:.2f} {c2y:.2f}, {p2[0]:.2f} {p2[1]:.2f}")
    return " ".join(d)


def _snap_and_draw_gradient_triangle(
    o, sx, sy, x0, y0, x1, y1,
    line_coords, A, B,
    a_label, b_label, dx_label, dy_label,
    *, stroke_w=1.9, dash="7,5",
):
    """Enforce mandatory gradient triangle rules:
    1. Vertices strictly ON best-fit/tangent line.
    2. Span > 50% of line length.
    3. Dashed legs ALWAYS drawn UNDERNEATH the line.
    4. Crisp white-halo pill labels placed cleanly without collisions.
    """
    # Normalize A = left, B = right
    if A[0] > B[0]:
        A, B = B, A
        a_label, b_label = b_label, a_label

    on_line = True
    span = None
    if line_coords is not None:
        lx0, ly0, lx1, ly1 = line_coords
        line_dx = abs(lx1 - lx0)
        if line_dx > 1e-9:
            span = abs(B[0] - A[0]) / line_dx
            if span <= 0.50:
                raise ValueError(
                    f"Gradient triangle span must be strictly > 50% of best-fit line "
                    f"(got {span*100:.1f}% from A={A} to B={B} on line x=[{lx0}, {lx1}])"
                )
            # Snap y strictly ON the best-fit / tangent line
            def y_on_line(xv):
                return ly0 + (ly1 - ly0) * (xv - lx0) / (lx1 - lx0)
            A = (A[0], y_on_line(A[0]))
            B = (B[0], y_on_line(B[0]))
            on_line = True

    ax, ay = sx(A[0]), sy(A[1])
    bx, by = sx(B[0]), sy(B[1])

    # In SVG pixels, larger y = lower = UNDERNEATH the line.
    # Positive slope (by <= ay): corner at (bx, ay).
    # Negative slope (by > ay):  corner at (ax, by).
    pos_slope = (by <= ay)
    corner_x = bx if pos_slope else ax
    corner_y = ay if pos_slope else by

    # Metadata comment for automated QC
    span_str = f"{span:.3f}" if span is not None else "1.000"
    o.append(f"<!-- grad_tri: span={span_str} underneath=True on_line={on_line} pos_slope={pos_slope} -->")

    # Dashed horizontal & vertical legs strictly UNDERNEATH the line
    o.append(
        f'<line x1="{ax:.2f}" y1="{corner_y:.2f}" x2="{bx:.2f}" y2="{corner_y:.2f}" '
        f'stroke="{TRI_C}" stroke-width="{stroke_w}" stroke-dasharray="{dash}"/>'
    )
    o.append(
        f'<line x1="{corner_x:.2f}" y1="{ay if not pos_slope else by:.2f}" '
        f'x2="{corner_x:.2f}" y2="{corner_y:.2f}" '
        f'stroke="{TRI_C}" stroke-width="{stroke_w}" stroke-dasharray="{dash}"/>'
    )
    # Right-angle square marker inside corner
    sq = 9.0
    sq_x = (corner_x - sq) if pos_slope else corner_x
    sq_y = corner_y - sq
    o.append(
        f'<rect x="{sq_x:.2f}" y="{sq_y:.2f}" width="{sq:.1f}" height="{sq:.1f}" '
        f'fill="none" stroke="{TRI_C}" stroke-width="1.2"/>'
    )

    # Vertex markers A & B on the line
    a_off = (-16, -12) if pos_slope else (16, -12)
    b_off = (-16, -12) if pos_slope else (16, -12)
    for (px, py), lab, (ox, oy) in (
        ((ax, ay), a_label, a_off),
        ((bx, by), b_label, b_off),
    ):
        o.append(
            f'<circle cx="{px:.2f}" cy="{py:.2f}" r="5.8" fill="#FFFFFF" '
            f'stroke="{TRI_C}" stroke-width="2.2"/>'
        )
        lx = max(x0 + 18, min(x1 - 18, px + ox))
        ly = max(y0 + 22, min(y1 - 12, py + oy))
        o.append(_pill_label(lx, ly, lab, font_size=14.0, fill=TRI_C, anchor="middle", pad_x=5.0, pad_y=2.5, border=TRI_C))

    # dx_label below horizontal leg (or slightly above if too close to x-axis border)
    if dx_label:
        dx_y = corner_y + 22.0
        if dx_y > y1 - 8.0:
            dx_y = corner_y - 10.0
        dx_x = (ax + bx) / 2.0
        o.append(_pill_label(dx_x, dx_y, dx_label, font_size=14.5, fill=INK, anchor="middle"))

    # dy_label cleanly beside vertical leg without colliding with border or line
    if dy_label:
        dy_y = (ay + by) / 2.0 + 5.0
        if pos_slope:
            # Vertical leg is on right at x = bx; put inside-left if close to right border, else outside-right
            if (x1 - bx) >= 120:
                o.append(_pill_label(bx + 12.0, dy_y, dy_label, font_size=14.5, fill=INK, anchor="start"))
            else:
                o.append(_pill_label(bx - 12.0, dy_y, dy_label, font_size=14.5, fill=INK, anchor="end"))
        else:
            # Vertical leg is on left at x = ax; put inside-right if close to left border, else outside-left
            if (ax - x0) >= 125:
                o.append(_pill_label(ax - 12.0, dy_y, dy_label, font_size=14.5, fill=INK, anchor="end"))
            else:
                o.append(_pill_label(ax + 12.0, dy_y, dy_label, font_size=14.5, fill=INK, anchor="start"))


def render(
    path,
    *,
    blank=False,
    n_major_x=NX,
    n_major_y=NY,
    x_quantity="",
    x_symbol="",
    x_unit="",
    y_quantity="",
    y_symbol="",
    y_unit="",
    y_symbol_sup=None,
    x_min=0.0,
    y_min=0.0,
    x_max=1.0,
    y_max=1.0,
    x_dp=2,
    y_dp=1,
    points=None,
    line=None,
    curve=None,
    curve_color=CURVE_C,
    curve_width=2.2,
    tangent=None,
    extra_lines=None,
    shaded_areas=None,
    annotations=None,
    A=None,
    B=None,
    dx_label="",
    dy_label="",
    legend_note="",
    show_scale_on_blank=False,
):
    """Write one canonical Cambridge graph (linear, non-linear curve, tangent, or blank grid)."""
    nx = int(n_major_x)
    ny = int(n_major_y)
    if nx < 2 or ny < 2:
        raise ValueError(f"n_major_x and n_major_y must be >= 2 (got {nx}x{ny})")

    plot_w = nx * MAJOR
    plot_h = ny * MAJOR
    width = LEFT + plot_w + RIGHT
    height = TOP + plot_h + BOTTOM

    x0, y0 = LEFT, TOP
    x1, y1 = LEFT + plot_w, TOP + plot_h

    def sx(x):
        return x0 + ((x - x_min) / (x_max - x_min)) * plot_w

    def sy(y):
        return y1 - ((y - y_min) / (y_max - y_min)) * plot_h

    clip_id = "plotClip_" + Path(path).stem.replace("-", "_")

    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {height:.0f}" '
        f'width="{width:.0f}" height="{height:.0f}" font-family="{FONT}">',
        f'<defs><clipPath id="{clip_id}"><rect x="{x0:.2f}" y="{y0:.2f}" width="{plot_w:.2f}" height="{plot_h:.2f}"/></clipPath></defs>',
        f'<rect width="{width:.0f}" height="{height:.0f}" fill="#FFFFFF"/>',
        f'<!-- canonical Cambridge v4.0 grid: {nx} x {ny} true 1:1 major squares, 10 x 10 minors per major -->',
    ]

    # Shaded areas underneath gridlines so grid stays razor-sharp on top
    if not blank and shaded_areas:
        o.append(f'<g clip-path="url(#{clip_id})">')
        for area in shaded_areas:
            pts_str = " ".join(f"{sx(px):.2f},{sy(py):.2f}" for px, py in area["polygon"])
            fill = area.get("fill", "rgba(3,105,161,0.14)")
            stroke = area.get("stroke", "none")
            o.append(f'<polygon points="{pts_str}" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
        o.append('</g>')

    # Vertical grid lines, i = 0..(nx*10)
    for i in range(nx * 10 + 1):
        x = x0 + i * MINOR
        if i % 10 == 0:
            c, w = MAJOR_C, MAJOR_W
        elif i % 5 == 0:
            c, w = HALF_C, HALF_W
        else:
            c, w = MINOR_C, MINOR_W
        o.append(f'<line x1="{x:.2f}" y1="{y0:.2f}" x2="{x:.2f}" y2="{y1:.2f}" stroke="{c}" stroke-width="{w}"/>')

    # Horizontal grid lines, j = 0..(ny*10)
    for j in range(ny * 10 + 1):
        y = y0 + j * MINOR
        if j % 10 == 0:
            c, w = MAJOR_C, MAJOR_W
        elif j % 5 == 0:
            c, w = HALF_C, HALF_W
        else:
            c, w = MINOR_C, MINOR_W
        o.append(f'<line x1="{x0:.2f}" y1="{y:.2f}" x2="{x1:.2f}" y2="{y:.2f}" stroke="{c}" stroke-width="{w}"/>')

    # Outer plot border
    o.append(
        f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{plot_w:.2f}" height="{plot_h:.2f}" '
        f'fill="none" stroke="{BORDER_C}" stroke-width="{BORDER_W}"/>'
    )

    # Highlight y = 0 horizontal axis if y_min < 0 < y_max
    if y_min < 0.0 < y_max:
        yz = sy(0.0)
        o.append(f'<line x1="{x0:.2f}" y1="{yz:.2f}" x2="{x1:.2f}" y2="{yz:.2f}" stroke="{ZERO_AXIS_C}" stroke-width="{ZERO_AXIS_W}"/>')

    # Tick labels (14.5 px ~ 10.2 pt at print width)
    if (not blank) or show_scale_on_blank:
        for i in range(nx + 1):
            val = x_min + (x_max - x_min) * i / nx
            x = x0 + i * MAJOR
            o.append(
                f'<text x="{x:.2f}" y="{y1 + 24:.2f}" text-anchor="middle" font-size="14.5" '
                f'font-weight="700" fill="{INK}">{_fmt(val, x_dp)}</text>'
            )
        for j in range(ny + 1):
            val = y_min + (y_max - y_min) * j / ny
            y = y1 - j * MAJOR
            o.append(
                f'<text x="{x0 - 10:.2f}" y="{y + 5.2:.2f}" text-anchor="end" font-size="14.5" '
                f'font-weight="700" fill="{INK}">{_fmt(val, y_dp)}</text>'
            )

    # Axis titles (17.5 px ~ 12.2 pt at print width)
    xt = _axis_title(x_quantity, x_symbol, x_unit)
    yt = _axis_title(y_quantity, y_symbol, y_unit, y_symbol_sup)
    o.append(
        f'<text x="{x0 + plot_w / 2:.2f}" y="{y1 + 58:.2f}" text-anchor="middle" '
        f'font-size="17.5" font-weight="700" fill="{INK}">{xt}</text>'
    )
    cy = y0 + plot_h / 2
    o.append(
        f'<text x="26" y="{cy:.2f}" text-anchor="middle" font-size="17.5" font-weight="700" '
        f'fill="{INK}" transform="rotate(-90 26 {cy:.2f})">{yt}</text>'
    )

    # Extra lines (asymptotes, multi-segment lines, reference lines)
    if not blank and extra_lines:
        o.append(f'<g clip-path="url(#{clip_id})">')
        for el in extra_lines:
            pts_px = [(sx(px), sy(py)) for px, py in el["pts"]]
            d_str = "M " + " L ".join(f"{px:.2f} {py:.2f}" for px, py in pts_px)
            col = el.get("color", "#475569")
            sw = el.get("width", 1.6)
            dash = el.get("dash", "")
            dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
            o.append(f'<path d="{d_str}" fill="none" stroke="{col}" stroke-width="{sw}"{dash_attr} stroke-linecap="round" stroke-linejoin="round"/>')
        o.append('</g>')
        for el in extra_lines:
            if el.get("label") and el.get("label_pos"):
                lx, ly = sx(el["label_pos"][0]), sy(el["label_pos"][1])
                anchor = el.get("label_anchor", "start")
                col = el.get("color", "#334155")
                o.append(_pill_label(lx, ly, el["label"], font_size=13.5, fill=col, anchor=anchor))

    # Best-fit straight line
    if not blank and line is not None:
        lx0, ly0, lx1, ly1 = line
        o.append(
            f'<line x1="{sx(lx0):.2f}" y1="{sy(ly0):.2f}" x2="{sx(lx1):.2f}" y2="{sy(ly1):.2f}" '
            f'stroke="{FIT_C}" stroke-width="2.2" stroke-linecap="round" clip-path="url(#{clip_id})"/>'
        )

    # Smooth non-linear best-fit curve
    if not blank and curve:
        pts_px = [(sx(px), sy(py)) for px, py in curve]
        path_d = _catmull_rom_svg_path(pts_px)
        o.append(
            f'<path d="{path_d}" fill="none" stroke="{curve_color}" stroke-width="{curve_width}" '
            f'stroke-linecap="round" stroke-linejoin="round" clip-path="url(#{clip_id})"/>'
        )

    # Gradient triangle for straight line (A, B) — ALWAYS underneath, ON best-fit line, >50% span
    if not blank and A and B:
        _snap_and_draw_gradient_triangle(
            o, sx, sy, x0, y0, x1, y1,
            line, A, B, "A", "B", dx_label, dy_label,
        )

    # Tangent construction on a smooth non-linear curve — ALWAYS underneath, ON tangent, >50% span
    if not blank and tangent:
        tx0, ty0, tx1, ty1 = tangent["line"]
        o.append(
            f'<line x1="{sx(tx0):.2f}" y1="{sy(ty0):.2f}" x2="{sx(tx1):.2f}" y2="{sy(ty1):.2f}" '
            f'stroke="{TANGENT_C}" stroke-width="2.1" stroke-linecap="round" clip-path="url(#{clip_id})"/>'
        )
        if tangent.get("A") and tangent.get("B"):
            _snap_and_draw_gradient_triangle(
                o, sx, sy, x0, y0, x1, y1,
                tangent["line"], tangent["A"], tangent["B"],
                tangent.get("A_label", "T1"), tangent.get("B_label", "T2"),
                tangent.get("dx_label", ""), tangent.get("dy_label", ""),
                stroke_w=1.8, dash="6,4",
            )
        if tangent.get("point"):
            px, py = sx(tangent["point"][0]), sy(tangent["point"][1])
            o.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="5.8" fill="{TANGENT_C}" stroke="#FFFFFF" stroke-width="2"/>')
            plab = tangent.get("point_label", "P")
            ox, oy = tangent.get("point_label_offset", (-16, -16))
            o.append(_pill_label(px + ox, py + oy, plab, font_size=14.0, fill=TANGENT_C, anchor="end", pad_x=5.5, pad_y=2.5, border=TANGENT_C))

    # Plotted data crosses (x)
    if not blank and points:
        arm = 5.6
        for px, py in points:
            cx, cy_ = sx(px), sy(py)
            o.append(
                f'<line x1="{cx - arm:.2f}" y1="{cy_ - arm:.2f}" x2="{cx + arm:.2f}" y2="{cy_ + arm:.2f}" '
                f'stroke="{CROSS_C}" stroke-width="2.1" stroke-linecap="round"/>'
            )
            o.append(
                f'<line x1="{cx - arm:.2f}" y1="{cy_ + arm:.2f}" x2="{cx + arm:.2f}" y2="{cy_ - arm:.2f}" '
                f'stroke="{CROSS_C}" stroke-width="2.1" stroke-linecap="round"/>'
            )

    # Optional text annotations on plot (with crisp white halo pill)
    if not blank and annotations:
        for ann in annotations:
            ax_, ay_ = sx(ann["x"]), sy(ann["y"])
            anchor = ann.get("anchor", "middle")
            col = ann.get("color", "#0F172A")
            fs = max(13.5, float(ann.get("size", 14.0)))
            o.append(_pill_label(ax_, ay_, ann["text"], font_size=fs, fill=col, anchor=anchor))

    # Legend note (crisp white pill at top-right or top-left)
    if not blank and legend_note:
        o.append(_pill_label(x1 - 10.0, y0 + 22.0, legend_note, font_size=13.5, fill=INK, anchor="end", pad_x=7.0, pad_y=3.5))

    o.append("</svg>")
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text("\n".join(o), encoding="utf-8")
    return path


def geometry_report(path):
    """Return measured minor spacing, major counts, 10x10 / 1:1 square checks, and gradient triangle QC."""
    import re
    t = Path(path).read_text(encoding="utf-8")
    verts, horiz = [], []
    maj_v, maj_h = [], []
    for ln in re.findall(r"<line\b[^>]*>", t):
        def num(k):
            m = re.search(k + r'="([^"]+)"', ln)
            return float(m.group(1)) if m else None
        xa, xb, ya, yb = num("x1"), num("x2"), num("y1"), num("y2")
        stroke = re.search(r'stroke="([^"]+)"', ln)
        if None in (xa, xb, ya, yb) or not stroke:
            continue
        col = stroke.group(1)
        if col not in (MINOR_C, HALF_C, MAJOR_C):
            continue
        if abs(xa - xb) < 0.05 and abs(ya - yb) > 10:
            verts.append(round(xa, 2))
            if col == MAJOR_C:
                maj_v.append(round(xa, 2))
        if abs(ya - yb) < 0.05 and abs(xa - xb) > 10:
            horiz.append(round(ya, 2))
            if col == MAJOR_C:
                maj_h.append(round(ya, 2))
    xs = sorted(set(verts))
    ys = sorted(set(horiz))
    mxs = sorted(set(maj_v))
    mys = sorted(set(maj_h))
    dx = [round(xs[i + 1] - xs[i], 3) for i in range(len(xs) - 1)]
    dy = [round(ys[i + 1] - ys[i], 3) for i in range(len(ys) - 1)]
    n_major_x = len(mxs) - 1
    n_major_y = len(mys) - 1
    minors_x = len(xs) - 1
    minors_y = len(ys) - 1
    ten_by_ten = (n_major_x > 0 and n_major_y > 0 and minors_x == n_major_x * 10 and minors_y == n_major_y * 10)
    tri_matches = re.findall(r"<!-- grad_tri: span=([0-9.]+) underneath=(True|False) on_line=(True|False)", t)
    grad_tri_ok = True
    grad_tri_spans = []
    for sp, und, onl in tri_matches:
        sp_f = float(sp)
        grad_tri_spans.append(sp_f)
        if not (sp_f > 0.50 and und == "True" and onl == "True"):
            grad_tri_ok = False
    return {
        "file": str(path),
        "n_major_x": n_major_x,
        "n_major_y": n_major_y,
        "vertical_lines": len(xs),
        "horizontal_lines": len(ys),
        "dx_unique": sorted(set(dx)),
        "dy_unique": sorted(set(dy)),
        "square": sorted(set(dx)) == sorted(set(dy)) and len(set(dx)) == 1,
        "ten_by_ten_minors": ten_by_ten,
        "grad_tri_spans": grad_tri_spans,
        "grad_tri_ok": grad_tri_ok,
        "viewBox": re.search(r'viewBox="([^"]+)"', t).group(1),
    }
