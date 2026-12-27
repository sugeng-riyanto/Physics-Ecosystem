#!/usr/bin/env python3
"""Contextual Physics-Driven Cross-Spread Silhouette Ribbons & Chapter Opener Watermarks (v4.0, OUP/MCE edition).

Each panoramic ribbon is authored on a continuous 1600 x 52 canvas:
- Left (verso) page renders viewBox="0 0 800 52" (flowing into the right/inner gutter at x=800)
- Right (recto) page renders viewBox="800 0 800 52" (emerging seamlessly from the left/inner gutter at x=800)
When opened as a 2-page facing spread, the physics silhouette connects continuously across the spine!

OUP / Marshall Cavendish Education edition:
- A continuous dual-tone baseline ribbon (navy -> lab blue -> cyan -> teal -> amber -> violet) runs across the
  whole spread, so the two facing pages are unmistakably joined in colour AND in 8-bit grayscale print.
- Rich dual-tone physics motifs with bold 1.8-2.6 px strokes, layered filled silhouettes and opacity 0.38-0.58.
- Footer text and page pill sit on clean white backdrops so they stay crisp above the ribbon.
"""
import base64
import math
import re


def _b64_svg(svg_str: str) -> str:
    return "data:image/svg+xml;base64," + base64.b64encode(svg_str.encode("utf-8")).decode("ascii")


NAVY = "#061A2D"
BLUE = "#1D4ED8"
LAB = "#0284C7"
CYAN = "#06B6D4"
AMBER = "#D97706"
GOLD = "#F59E0B"
TEAL = "#0D9488"
VIOLET = "#6D28D9"


def _sine_pts(x0: float, x1: float, y_mid: float, amp: float, cycles: float, steps: int = 160, phase0: float = 0.0):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        x = x0 + t * (x1 - x0)
        y = y_mid - amp * math.sin(2 * math.pi * cycles * t + phase0)
        pts.append((x, y))
    return pts


def _path(pts) -> str:
    return " ".join(f"{'M' if i == 0 else 'L'} {x:.1f} {y:.1f}" for i, (x, y) in enumerate(pts))


def _sine_path(x0: float, x1: float, y_mid: float, amp: float, cycles: float, steps: int = 160) -> str:
    return _path(_sine_pts(x0, x1, y_mid, amp, cycles, steps))


def _band(pts, base_y: float) -> str:
    """Filled area between a curve and a horizontal baseline."""
    d = _path(pts)
    return f"{d} L {pts[-1][0]:.1f} {base_y:.1f} L {pts[0][0]:.1f} {base_y:.1f} Z"


def _redshift_pts(x0: float, x1: float, y_mid: float, amp: float, steps: int = 220):
    """Continuous wave whose wavelength stretches smoothly from left to right (cosmological redshift)."""
    pts = []
    phase = 0.0
    for i in range(steps + 1):
        t = i / steps
        x = x0 + t * (x1 - x0)
        freq = 9.0 * (1.0 - 0.65 * t)
        if i > 0:
            phase += 2 * math.pi * freq * (1.0 / steps)
        y = y_mid - amp * math.sin(phase)
        pts.append((x, y))
    return pts


def _base_ribbon(uid: str) -> str:
    """Continuous publication ribbon crossing the spine: gradient band + bold baseline + fine accent line."""
    return (
        f'<defs><linearGradient id="rib{uid}" x1="0" y1="0" x2="1600" y2="0" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{NAVY}"/><stop offset="0.22" stop-color="{BLUE}"/>'
        f'<stop offset="0.40" stop-color="{CYAN}"/><stop offset="0.56" stop-color="{TEAL}"/>'
        f'<stop offset="0.76" stop-color="{GOLD}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>'
        f'<linearGradient id="fade{uid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0.0"/></linearGradient>'
        f'</defs>'
        f'<rect x="0" y="45.5" width="1600" height="6.5" fill="url(#rib{uid})" opacity="0.55"/>'
        f'<path d="{_sine_path(0, 1600, 43.5, 1.8, 5.0)}" fill="none" stroke="url(#rib{uid})" stroke-width="2.4" opacity="0.95"/>'
        f'<line x1="0" y1="51.2" x2="1600" y2="51.2" stroke="{NAVY}" stroke-width="1.2" opacity="0.45"/>'
    )


def _build_panoramic_bodies() -> dict:
    navy, cyan = NAVY, LAB

    # 1. Measurement & Motion (Ch 01-02): precision ruler ticks -> continuous motion trajectory
    ticks = []
    for x in range(16, 760, 14):
        h = 20 if (x - 16) % 70 == 0 else (13 if (x - 16) % 28 == 0 else 8)
        col = NAVY if (x - 16) % 70 == 0 else BLUE
        ticks.append(f'<line x1="{x}" y1="40" x2="{x}" y2="{40-h}" stroke="{col}" stroke-width="{2.2 if (x-16)%70==0 else 1.6}"/>')
    traj = _sine_pts(620, 1580, 22, 11, 2.2)
    motion_body = (
        f'<rect x="12" y="6" width="740" height="34" fill="{LAB}" opacity="0.10"/>'
        f'<line x1="12" y1="40" x2="1588" y2="40" stroke="{NAVY}" stroke-width="2.2"/>'
        + "".join(ticks)
        + f'<path d="{_band(traj, 40)}" fill="{CYAN}" opacity="0.30"/>'
        + f'<path d="M 620 40 C 720 40, 760 10, 860 10 C 960 10, 1020 36, 1140 18 C 1260 2, 1380 32, 1580 12" fill="none" stroke="{CYAN}" stroke-width="2.6"/>'
        + f'<path d="M 660 40 C 750 40, 790 20, 890 20 C 990 20, 1080 38, 1220 26 C 1340 14, 1460 34, 1580 22" fill="none" stroke="{AMBER}" stroke-width="2.0" stroke-dasharray="7 5"/>'
        + "".join(f'<circle cx="{cx}" cy="{cy}" r="4" fill="{VIOLET}" stroke="#FFFFFF" stroke-width="1.2"/>' for cx, cy in [(740, 26), (860, 10), (1010, 26), (1180, 14), (1380, 24)])
    )

    # 2. Forces, Moments, Momentum, Energy, Pressure (Ch 03-08): pendulum arc & lever -> force wave
    fw = _sine_pts(560, 1580, 24, 12, 3.4)
    forces_body = (
        f'<path d="M 60 8 Q 220 54 380 8" fill="none" stroke="{NAVY}" stroke-width="1.8" stroke-dasharray="5 4"/>'
        f'<line x1="220" y1="2" x2="155" y2="30" stroke="{NAVY}" stroke-width="2.0"/>'
        f'<circle cx="155" cy="30" r="7" fill="{NAVY}"/>'
        f'<line x1="220" y1="2" x2="285" y2="30" stroke="{BLUE}" stroke-width="2.0"/>'
        f'<circle cx="285" cy="30" r="7" fill="{BLUE}"/>'
        f'<polygon points="480,40 500,22 520,40" fill="{AMBER}" stroke="{NAVY}" stroke-width="1.2"/>'
        f'<line x1="415" y1="26" x2="585" y2="22" stroke="{NAVY}" stroke-width="2.6"/>'
        f'<rect x="415" y="22" width="170" height="5" fill="{NAVY}" opacity="0.25"/>'
        f'<path d="{_band(fw, 40)}" fill="{TEAL}" opacity="0.26"/>'
        f'<path d="{_path(fw)}" fill="none" stroke="{LAB}" stroke-width="2.6"/>'
        f'<path d="{_sine_path(600, 1580, 30, 8, 3.4)}" fill="none" stroke="{VIOLET}" stroke-width="1.9" stroke-dasharray="7 5"/>'
    )

    # 3. Thermal Physics (Ch 09-11): ordered solid lattice -> flowing liquid -> dispersed gas + convection wave
    solid_dots = "".join(
        f'<circle cx="{40 + c*24}" cy="{12 + r*13}" r="4.0" fill="{NAVY if (c+r) % 2 == 0 else BLUE}"/>'
        for c in range(11) for r in range(3)
    )
    liq_dots = "".join(
        f'<circle cx="{340 + i*34}" cy="{14 + ((i*11)%24)}" r="3.8" fill="{TEAL}"/>'
        for i in range(13)
    )
    gas_dots = "".join(
        f'<circle cx="{860 + i*58}" cy="{8 + ((i*17)%30)}" r="3.4" fill="{AMBER}"/>'
        for i in range(12)
    )
    thermal_body = (
        solid_dots + liq_dots + gas_dots
        + f'<path d="{_band(_sine_pts(320, 1580, 26, 12, 4.5), 40)}" fill="{GOLD}" opacity="0.28"/>'
        + f'<path d="{_sine_path(320, 1580, 26, 12, 4.5)}" fill="none" stroke="{AMBER}" stroke-width="2.4"/>'
        + f'<path d="{_sine_path(580, 1580, 32, 8, 3.5)}" fill="none" stroke="{VIOLET}" stroke-width="1.9" stroke-dasharray="6 4"/>'
    )

    # 4. Waves & Sound (Ch 12, 14): continuous sinusoidal wavelength train -> longitudinal compressions
    comp_lines = []
    for k in range(3):
        base = 960 + k * 210
        for dx in (-26, -18, -11, -5, 0, 5, 11, 18, 26):
            comp_lines.append(f'<line x1="{base+dx}" y1="8" x2="{base+dx}" y2="38" stroke="{VIOLET}" stroke-width="1.8"/>')
    wpts = _sine_pts(16, 1584, 24, 16, 6.0)
    waves_body = (
        f'<path d="{_band(wpts, 40)}" fill="{CYAN}" opacity="0.24"/>'
        f'<line x1="16" y1="24" x2="1584" y2="24" stroke="{NAVY}" stroke-width="1.4" stroke-dasharray="5 4"/>'
        f'<path d="{_path(wpts)}" fill="none" stroke="{LAB}" stroke-width="2.6"/>'
        f'<path d="{_sine_path(16, 1584, 24, 10, 6.0)}" fill="none" stroke="{NAVY}" stroke-width="1.8" stroke-dasharray="4 4"/>'
        + "".join(comp_lines)
    )

    # 5. Light & Optics (Ch 13): incident ray -> triangular prism -> continuous spectrum fanning across the spine
    spectrum = [("#DC2626", 7), ("#F97316", 12), ("#F59E0B", 17), ("#16A34A", 22), ("#0284C7", 27), ("#1D4ED8", 32), ("#6D28D9", 38)]
    optics_body = (
        f'<line x1="16" y1="30" x2="362" y2="24" stroke="{NAVY}" stroke-width="2.6"/>'
        f'<polygon points="340,38 392,3 444,38" fill="{CYAN}" fill-opacity="0.30" stroke="{NAVY}" stroke-width="2.4" stroke-linejoin="round"/>'
        f'<line x1="360" y1="24" x2="418" y2="22" stroke="{LAB}" stroke-width="2.2"/>'
        + "".join(f'<line x1="418" y1="22" x2="1584" y2="{yy}" stroke="{col}" stroke-width="2.3"/>' for col, yy in spectrum)
        + f'<polygon points="418,22 1584,7 1584,38" fill="{GOLD}" opacity="0.12"/>'
        + f'<ellipse cx="1180" cy="23" rx="11" ry="20" fill="#FFFFFF" fill-opacity="0.35" stroke="{TEAL}" stroke-width="2.2"/>'
    )

    # 6. Electricity & Magnetism (Ch 15-18): circuit trace -> AC sine wave + solenoid magnetic field loops
    coils = "".join(f'<ellipse cx="{1140 + i*22}" cy="24" rx="9" ry="15" fill="{GOLD}" fill-opacity="0.22" stroke="{AMBER}" stroke-width="2.2"/>' for i in range(9))
    ac = _sine_pts(414, 1130, 24, 15, 4.5)
    em_body = (
        f'<polyline points="20,24 120,24 135,12 150,36 165,12 180,36 195,24 360,24" fill="none" stroke="{NAVY}" stroke-width="2.4"/>'
        f'<circle cx="400" cy="24" r="14" fill="{GOLD}" fill-opacity="0.35" stroke="{NAVY}" stroke-width="2.2"/>'
        f'<line x1="391" y1="15" x2="409" y2="33" stroke="{NAVY}" stroke-width="1.9"/>'
        f'<line x1="409" y1="15" x2="391" y2="33" stroke="{NAVY}" stroke-width="1.9"/>'
        f'<path d="{_band(ac, 40)}" fill="{BLUE}" opacity="0.20"/>'
        f'<path d="{_path(ac)}" fill="none" stroke="{BLUE}" stroke-width="2.6"/>'
        + coils
        + f'<ellipse cx="1228" cy="24" rx="165" ry="21" fill="none" stroke="{TEAL}" stroke-width="2.0" stroke-dasharray="6 4"/>'
        + f'<line x1="1325" y1="24" x2="1584" y2="24" stroke="{NAVY}" stroke-width="2.2"/>'
    )

    # 7. Nuclear Physics (Ch 19): atomic orbital shells -> exponential half-life decay curve
    decay_pts = []
    for i in range(120):
        t = i / 119.0
        x = 620 + t * 960
        y = 40 - 34 * math.exp(-3.2 * t)
        decay_pts.append((x, y))
    nuclear_body = (
        f'<circle cx="240" cy="24" r="7" fill="{AMBER}" stroke="{NAVY}" stroke-width="1.2"/>'
        f'<ellipse cx="240" cy="24" rx="54" ry="18" fill="none" stroke="{LAB}" stroke-width="2.2" transform="rotate(-20 240 24)"/>'
        f'<ellipse cx="240" cy="24" rx="54" ry="18" fill="none" stroke="{NAVY}" stroke-width="2.0" transform="rotate(20 240 24)"/>'
        f'<ellipse cx="240" cy="24" rx="54" ry="18" fill="none" stroke="{VIOLET}" stroke-width="1.9" transform="rotate(60 240 24)"/>'
        f'<circle cx="196" cy="10" r="3.6" fill="{BLUE}"/><circle cx="284" cy="38" r="3.6" fill="{BLUE}"/>'
        f'<line x1="620" y1="40" x2="1580" y2="40" stroke="{NAVY}" stroke-width="1.8"/>'
        f'<path d="{_band(decay_pts, 40)}" fill="{TEAL}" opacity="0.26"/>'
        f'<path d="{_path(decay_pts)}" fill="none" stroke="{TEAL}" stroke-width="2.6"/>'
        + "".join(f'<line x1="{620+k*210}" y1="40" x2="{620+k*210}" y2="{40-34*(0.5**k):.1f}" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="4 3"/>' for k in (1, 2, 3))
    )

    # 8. Space Physics (Ch 20): elliptical planetary orbits -> stretched cosmic redshift wave
    rz = _redshift_pts(580, 1584, 24, 15)
    space_body = (
        f'<circle cx="150" cy="24" r="12" fill="{GOLD}" stroke="{AMBER}" stroke-width="1.6"/>'
        f'<ellipse cx="240" cy="24" rx="145" ry="20" fill="none" stroke="{NAVY}" stroke-width="2.0"/>'
        f'<ellipse cx="300" cy="24" rx="235" ry="23" fill="none" stroke="{LAB}" stroke-width="2.0" stroke-dasharray="6 4"/>'
        f'<circle cx="385" cy="24" r="5" fill="{BLUE}"/>'
        f'<circle cx="535" cy="24" r="6.5" fill="{VIOLET}"/>'
        f'<ellipse cx="535" cy="24" rx="14" ry="4.5" fill="none" stroke="{TEAL}" stroke-width="1.8" transform="rotate(-15 535 24)"/>'
        f'<path d="{_band(rz, 40)}" fill="{VIOLET}" opacity="0.20"/>'
        f'<path d="{_path(rz)}" fill="none" stroke="{VIOLET}" stroke-width="2.6"/>'
    )

    # 9. Practical Skills (Appendix A): 10x10 grid + ruler ticks -> best-fit line & gradient triangle
    grid = "".join(f'<line x1="{x}" y1="4" x2="{x}" y2="40" stroke="{LAB}" stroke-width="0.9"/>' for x in range(40, 760, 20))
    grid += "".join(f'<line x1="40" y1="{y}" x2="760" y2="{y}" stroke="{LAB}" stroke-width="0.9"/>' for y in (8, 18, 29, 40))
    practical_body = (
        f'<rect x="40" y="4" width="720" height="36" fill="{CYAN}" opacity="0.10"/>'
        + grid
        + f'<line x1="680" y1="40" x2="1540" y2="6" stroke="{BLUE}" stroke-width="2.6"/>'
        + f'<polygon points="860,34 1380,34 1380,12" fill="{GOLD}" opacity="0.28"/>'
        + f'<polyline points="860,34 1380,34 1380,12" fill="none" stroke="{AMBER}" stroke-width="2.0" stroke-dasharray="6 4"/>'
        + "".join(f'<circle cx="{cx}" cy="{cy}" r="4" fill="{NAVY}" stroke="#FFFFFF" stroke-width="1.1"/>' for cx, cy in [(780, 36), (940, 30), (1120, 23), (1290, 16), (1460, 10)])
    )

    bodies = {
        "measurement_motion": motion_body,
        "forces_energy": forces_body,
        "thermal": thermal_body,
        "waves_sound": waves_body,
        "light_optics": optics_body,
        "electricity_magnetism": em_body,
        "nuclear": nuclear_body,
        "space": space_body,
        "practical": practical_body,
    }
    out = {}
    for k, v in bodies.items():
        out[k] = _base_ribbon(k) + f'<g opacity="0.86">{v}</g>'
    return out


_BODIES = _build_panoramic_bodies()

# Named aliases used across the 0625 / 9702 / 0893 series
THEME_ALIASES = {
    "mechanics": "measurement_motion",
    "measurement": "measurement_motion",
    "forces": "forces_energy",
    "energy": "forces_energy",
    "thermal": "thermal",
    "waves": "waves_sound",
    "waves_sound": "waves_sound",
    "optics": "light_optics",
    "light": "light_optics",
    "light_optics": "light_optics",
    "electricity": "electricity_magnetism",
    "magnetism": "electricity_magnetism",
    "electricity_magnetism": "electricity_magnetism",
    "nuclear": "nuclear",
    "astronomy": "space",
    "space": "space",
    "practical": "practical",
    "measurement_motion": "measurement_motion",
    "forces_energy": "forces_energy",
}


def resolve_theme(theme: str) -> str:
    return THEME_ALIASES.get(theme, "waves_sound")


def theme_for_filename(name: str) -> str:
    n = name.lower()
    if "appendix" in n:
        return "practical"
    m = re.search(r"ch(\d{2})", n)
    if not m:
        return "waves_sound"
    ch = int(m.group(1))
    if ch in (1, 2):
        return "measurement_motion"
    if ch in (3, 4, 5, 6, 7, 8):
        return "forces_energy"
    if ch in (9, 10, 11):
        return "thermal"
    if ch in (12, 14):
        return "waves_sound"
    if ch == 13:
        return "light_optics"
    if ch in (15, 16, 17, 18):
        return "electricity_magnetism"
    if ch == 19:
        return "nuclear"
    if ch == 20:
        return "space"
    return "waves_sound"


FOOTER_BACKDROP_CSS = """
/* Crisp footer text over the silhouette ribbon */
.run-foot { z-index: 2; }
.run-foot > span:first-child {
  background: rgba(255, 255, 255, 0.90);
  padding: 1px 8px;
  border-radius: 99px;
  box-shadow: 0 0 0 1.5px rgba(255, 255, 255, 0.75);
}
.run-foot .pg-num { position: relative; z-index: 3; box-shadow: 0 0 0 1.5px rgba(255, 255, 255, 0.85); }
"""


def silhouette_css_for_theme(theme: str, group_opacity: float = 0.58) -> str:
    theme = resolve_theme(theme)
    body = _BODIES[theme]
    left_svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 52" preserveAspectRatio="none">'
        f'<g opacity="{group_opacity}">{body}</g></svg>'
    )
    right_svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="800 0 800 52" preserveAspectRatio="none">'
        f'<g opacity="{group_opacity}">{body}</g></svg>'
    )
    opener_body = body.replace(NAVY, "#FFFFFF").replace(LAB, "#38BDF8").replace(BLUE, "#7DD3FC")
    opener_svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 52" preserveAspectRatio="xMidYMid meet">'
        f'<g opacity="0.42">{opener_body}</g></svg>'
    )
    left_uri = _b64_svg(left_svg)
    right_uri = _b64_svg(right_svg)
    opener_uri = _b64_svg(opener_svg)
    return f"""
/* Contextual Physics-Driven Cross-Spread Silhouettes ({theme}) */
.page:nth-child(even)::before {{
  content: "";
  position: absolute;
  left: 0; right: 0; bottom: 0.2mm;
  height: 8.6mm;
  background-image: url("{left_uri}");
  background-size: 100% 100%;
  background-repeat: no-repeat;
  pointer-events: none;
  z-index: 0;
}}
.page:nth-child(odd):not(:first-child)::before {{
  content: "";
  position: absolute;
  left: 0; right: 0; bottom: 0.2mm;
  height: 8.6mm;
  background-image: url("{right_uri}");
  background-size: 100% 100%;
  background-repeat: no-repeat;
  pointer-events: none;
  z-index: 0;
}}
.opener-meta {{
  position: relative;
  overflow: hidden;
}}
.opener-meta::after {{
  content: "";
  position: absolute;
  left: 0; right: 0; bottom: 0;
  height: 11mm;
  background-image: url("{opener_uri}");
  background-size: 100% 100%;
  background-repeat: no-repeat;
  pointer-events: none;
}}
{FOOTER_BACKDROP_CSS}
"""


def silhouette_css_for_file(filename: str) -> str:
    """Return CSS rules injecting:
    - Seamless Left/Right cross-spread contextual silhouette ribbon at bottom edge
    - Translucent contextual silhouette watermark on Chapter Opener banner (.opener-meta::after)
    """
    return silhouette_css_for_theme(theme_for_filename(filename))
