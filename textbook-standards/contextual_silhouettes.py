#!/usr/bin/env python3
"""Contextual Physics-Driven Cross-Spread Silhouette Ribbons & Chapter Opener Watermarks (v4.0).

Each panoramic ribbon is authored on a continuous 1600 x 52 canvas:
- Left (verso) page renders viewBox="0 0 800 52" (flowing into the right/inner gutter at x=800)
- Right (recto) page renders viewBox="800 0 800 52" (emerging seamlessly from the left/inner gutter at x=800)
When opened as a 2-page facing spread, the physics silhouette connects continuously across the spine!
Opacity is kept subtle (10-12%) in Physics Navy / Cyan so it is ink-efficient and 100% grayscale-safe.
"""
import base64
import math
import re


def _b64_svg(svg_str: str) -> str:
    return "data:image/svg+xml;base64," + base64.b64encode(svg_str.encode("utf-8")).decode("ascii")


def _sine_path(x0: float, x1: float, y_mid: float, amp: float, cycles: float, steps: int = 120) -> str:
    pts = []
    for i in range(steps + 1):
        t = i / steps
        x = x0 + t * (x1 - x0)
        y = y_mid - amp * math.sin(2 * math.pi * cycles * t)
        pts.append(f"{'M' if i == 0 else 'L'} {x:.1f} {y:.1f}")
    return " ".join(pts)


def _redshift_path(x0: float, x1: float, y_mid: float, amp: float, steps: int = 160) -> str:
    """Continuous wave whose wavelength stretches smoothly from left to right (cosmological redshift)."""
    pts = []
    phase = 0.0
    for i in range(steps + 1):
        t = i / steps
        x = x0 + t * (x1 - x0)
        # Frequency decreases smoothly with t -> wavelength stretches!
        freq = 9.0 * (1.0 - 0.65 * t)
        if i > 0:
            phase += 2 * math.pi * freq * (1.0 / steps)
        y = y_mid - amp * math.sin(phase)
        pts.append(f"{'M' if i == 0 else 'L'} {x:.1f} {y:.1f}")
    return " ".join(pts)


def _build_panoramic_bodies() -> dict:
    navy = "#061A2D"
    cyan = "#0284C7"

    # 1. Measurement & Motion (Ch 01-02): precision vernier/ruler ticks -> continuous motion trajectory
    ticks = []
    for x in range(16, 760, 14):
        h = 16 if (x - 16) % 70 == 0 else (10 if (x - 16) % 28 == 0 else 6)
        ticks.append(f'<line x1="{x}" y1="44" x2="{x}" y2="{44-h}" stroke="{navy}" stroke-width="1.3"/>')
    motion_body = (
        f'<line x1="12" y1="44" x2="1588" y2="44" stroke="{navy}" stroke-width="1.2"/>'
        + "".join(ticks)
        + f'<path d="M 620 44 C 720 44, 760 12, 860 12 C 960 12, 1020 38, 1140 20 C 1260 4, 1380 34, 1580 14" fill="none" stroke="{cyan}" stroke-width="2.2"/>'
        + f'<path d="M 660 44 C 750 44, 790 22, 890 22 C 990 22, 1080 42, 1220 28 C 1340 16, 1460 36, 1580 24" fill="none" stroke="{navy}" stroke-width="1.2" stroke-dasharray="5 5"/>'
        + "".join(f'<circle cx="{cx}" cy="{cy}" r="3" fill="{cyan}"/>' for cx, cy in [(740, 26), (860, 12), (1010, 28), (1180, 16), (1380, 26)])
    )

    # 2. Forces, Moments, Momentum, Energy, Pressure (Ch 03-08): pendulum arc & lever -> parabolic force wave
    forces_body = (
        f'<path d="M 60 10 Q 220 52 380 10" fill="none" stroke="{navy}" stroke-width="1.5" stroke-dasharray="4 4"/>'
        f'<line x1="220" y1="2" x2="155" y2="30" stroke="{navy}" stroke-width="1.4"/>'
        f'<circle cx="155" cy="30" r="6" fill="{navy}"/>'
        f'<line x1="220" y1="2" x2="285" y2="30" stroke="{cyan}" stroke-width="1.4"/>'
        f'<circle cx="285" cy="30" r="6" fill="{cyan}"/>'
        f'<polygon points="480,44 500,26 520,44" fill="{navy}"/>'
        f'<line x1="415" y1="28" x2="585" y2="24" stroke="{navy}" stroke-width="2.2"/>'
        f'<path d="M 560 42 Q 680 4 800 28 T 1040 28 T 1280 28 T 1560 22" fill="none" stroke="{cyan}" stroke-width="2.2"/>'
        f'<path d="M 600 44 Q 720 14 840 34 T 1120 34 T 1420 26" fill="none" stroke="{navy}" stroke-width="1.3" stroke-dasharray="6 5"/>'
    )

    # 3. Thermal Physics (Ch 09-11): ordered solid lattice -> flowing liquid -> dispersed gas + convection wave
    solid_dots = "".join(
        f'<circle cx="{40 + c*24}" cy="{14 + r*13}" r="3.4" fill="{navy}"/>'
        for c in range(11) for r in range(3)
    )
    liq_dots = "".join(
        f'<circle cx="{340 + i*34}" cy="{16 + ((i*11)%24)}" r="3.2" fill="{cyan}"/>'
        for i in range(13)
    )
    gas_dots = "".join(
        f'<circle cx="{860 + i*58}" cy="{10 + ((i*17)%30)}" r="2.8" fill="{navy}"/>'
        for i in range(12)
    )
    thermal_body = (
        solid_dots + liq_dots + gas_dots
        + f'<path d="{_sine_path(320, 1580, 26, 12, 4.5)}" fill="none" stroke="{cyan}" stroke-width="1.9"/>'
        + f'<path d="{_sine_path(580, 1580, 32, 8, 3.5)}" fill="none" stroke="{navy}" stroke-width="1.2" stroke-dasharray="5 4"/>'
    )

    # 4. Waves & Sound (Ch 12, 14): continuous sinusoidal wavelength (lambda) train -> longitudinal compressions
    comp_lines = []
    for k in range(3):
        base = 960 + k * 210
        for dx in (-26, -18, -11, -5, 0, 5, 11, 18, 26):
            comp_lines.append(f'<line x1="{base+dx}" y1="10" x2="{base+dx}" y2="42" stroke="{navy}" stroke-width="1.3"/>')
    waves_body = (
        f'<line x1="16" y1="26" x2="1584" y2="26" stroke="{navy}" stroke-width="0.9" stroke-dasharray="4 4"/>'
        f'<path d="{_sine_path(16, 1584, 26, 16, 6.0)}" fill="none" stroke="{cyan}" stroke-width="2.3"/>'
        f'<path d="{_sine_path(16, 1100, 26, 10, 6.0)}" fill="none" stroke="{navy}" stroke-width="1.1" stroke-dasharray="3 4"/>'
        + "".join(comp_lines)
    )

    # 5. Light & Optics (Ch 13): incident ray -> triangular prism on left -> continuous fanning spectrum rays across spine
    optics_body = (
        f'<line x1="16" y1="30" x2="360" y2="24" stroke="{navy}" stroke-width="2.4"/>'
        f'<polygon points="340,46 392,6 444,46" fill="none" stroke="{navy}" stroke-width="2.2"/>'
        f'<line x1="360" y1="24" x2="418" y2="22" stroke="{cyan}" stroke-width="1.9"/>'
        f'<line x1="418" y1="22" x2="1584" y2="8" stroke="{navy}" stroke-width="1.5"/>'
        f'<line x1="418" y1="22" x2="1584" y2="17" stroke="{cyan}" stroke-width="1.8"/>'
        f'<line x1="418" y1="22" x2="1584" y2="26" stroke="{navy}" stroke-width="1.5"/>'
        f'<line x1="418" y1="22" x2="1584" y2="35" stroke="{cyan}" stroke-width="1.8"/>'
        f'<line x1="418" y1="22" x2="1584" y2="44" stroke="{navy}" stroke-width="1.5"/>'
        f'<ellipse cx="1180" cy="26" rx="10" ry="20" fill="none" stroke="{cyan}" stroke-width="1.8"/>'
    )

    # 6. Electricity & Magnetism (Ch 15-18): closed circuit trace -> AC sine wave + solenoid magnetic field loops
    coils = "".join(f'<ellipse cx="{1140 + i*22}" cy="26" rx="9" ry="15" fill="none" stroke="{navy}" stroke-width="1.7"/>' for i in range(9))
    em_body = (
        f'<polyline points="20,26 120,26 135,14 150,38 165,14 180,38 195,26 360,26" fill="none" stroke="{navy}" stroke-width="2.0"/>'
        f'<circle cx="400" cy="26" r="14" fill="none" stroke="{navy}" stroke-width="1.8"/>'
        f'<line x1="391" y1="17" x2="409" y2="35" stroke="{navy}" stroke-width="1.5"/>'
        f'<line x1="409" y1="17" x2="391" y2="35" stroke="{navy}" stroke-width="1.5"/>'
        f'<path d="{_sine_path(414, 1130, 26, 15, 4.5)}" fill="none" stroke="{cyan}" stroke-width="2.2"/>'
        + coils
        + f'<ellipse cx="1228" cy="26" rx="165" ry="21" fill="none" stroke="{cyan}" stroke-width="1.3" stroke-dasharray="5 4"/>'
        + f'<line x1="1325" y1="26" x2="1584" y2="26" stroke="{navy}" stroke-width="1.8"/>'
    )

    # 7. Nuclear Physics (Ch 19): atomic orbital shells on left -> smooth exponential half-life decay curve across right
    decay_pts = []
    for i in range(90):
        t = i / 89.0
        x = 620 + t * 960
        y = 44 - 36 * math.exp(-3.2 * t)
        decay_pts.append(f"{'M' if i == 0 else 'L'} {x:.1f} {y:.1f}")
    nuclear_body = (
        f'<circle cx="240" cy="26" r="6" fill="{navy}"/>'
        f'<ellipse cx="240" cy="26" rx="52" ry="18" fill="none" stroke="{cyan}" stroke-width="1.6" transform="rotate(-20 240 26)"/>'
        f'<ellipse cx="240" cy="26" rx="52" ry="18" fill="none" stroke="{navy}" stroke-width="1.5" transform="rotate(20 240 26)"/>'
        f'<ellipse cx="240" cy="26" rx="52" ry="18" fill="none" stroke="{cyan}" stroke-width="1.3" transform="rotate(60 240 26)"/>'
        f'<line x1="620" y1="44" x2="1580" y2="44" stroke="{navy}" stroke-width="1.1"/>'
        f'<path d="{" ".join(decay_pts)}" fill="none" stroke="{cyan}" stroke-width="2.3"/>'
        + "".join(f'<line x1="{620+k*210}" y1="44" x2="{620+k*210}" y2="{44-36*(0.5**k):.1f}" stroke="{navy}" stroke-width="1.1" stroke-dasharray="3 3"/>' for k in (1, 2, 3))
    )

    # 8. Space Physics (Ch 20): elliptical planetary orbits on left -> stretched cosmic redshift wave across right
    space_body = (
        f'<circle cx="150" cy="26" r="11" fill="{navy}"/>'
        f'<ellipse cx="240" cy="26" rx="145" ry="20" fill="none" stroke="{navy}" stroke-width="1.4"/>'
        f'<ellipse cx="300" cy="26" rx="235" ry="23" fill="none" stroke="{cyan}" stroke-width="1.4" stroke-dasharray="5 4"/>'
        f'<circle cx="385" cy="26" r="4.5" fill="{cyan}"/>'
        f'<circle cx="535" cy="26" r="6" fill="{navy}"/>'
        f'<ellipse cx="535" cy="26" rx="13" ry="4" fill="none" stroke="{cyan}" stroke-width="1.3" transform="rotate(-15 535 26)"/>'
        f'<path d="{_redshift_path(580, 1584, 26, 15)}" fill="none" stroke="{cyan}" stroke-width="2.2"/>'
    )

    # 9. Practical Skills (Appendix A): 10x10 grid + ruler ticks -> best-fit line & gradient triangle
    grid = "".join(f'<line x1="{x}" y1="6" x2="{x}" y2="46" stroke="{navy}" stroke-width="0.6"/>' for x in range(40, 760, 20))
    grid += "".join(f'<line x1="40" y1="{y}" x2="760" y2="{y}" stroke="{navy}" stroke-width="0.6"/>' for y in (10, 22, 34, 46))
    practical_body = (
        grid
        + f'<line x1="680" y1="44" x2="1540" y2="8" stroke="{cyan}" stroke-width="2.4"/>'
        + f'<polyline points="860,36.5 1380,36.5 1380,14.7" fill="none" stroke="{navy}" stroke-width="1.6" stroke-dasharray="5 4"/>'
        + "".join(f'<circle cx="{cx}" cy="{cy}" r="3.2" fill="{navy}"/>' for cx, cy in [(780, 39), (940, 33), (1120, 25), (1290, 18), (1460, 12)])
    )

    return {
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


_BODIES = _build_panoramic_bodies()


def theme_for_filename(name: str) -> str:
    n = name.lower()
    if "appendix" in n:
        return "practical"
    m = re.search(r"ch(d{2})", n)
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


def silhouette_css_for_file(filename: str) -> str:
    """Return CSS rules injecting:
    - Seamless Left/Right cross-spread contextual silhouette ribbon at bottom edge (11% opacity, zero text overlap)
    - Translucent contextual silhouette watermark on Chapter Opener banner (.opener-meta::after)
    """
    theme = theme_for_filename(filename)
    body = _BODIES[theme]
    left_svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 52" preserveAspectRatio="none">'
        f'<g opacity="0.115">{body}</g></svg>'
    )
    right_svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="800 0 800 52" preserveAspectRatio="none">'
        f'<g opacity="0.115">{body}</g></svg>'
    )
    # Opener watermark (light cyan/white silhouette layered delicately on dark navy opener-meta)
    opener_body = body.replace("#061A2D", "#FFFFFF").replace("#0284C7", "#38BDF8")
    opener_svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 52" preserveAspectRatio="xMidYMid meet">'
        f'<g opacity="0.15">{opener_body}</g></svg>'
    )
    left_uri = _b64_svg(left_svg)
    right_uri = _b64_svg(right_svg)
    opener_uri = _b64_svg(opener_svg)
    return f"""
/* Contextual Physics-Driven Cross-Spread Silhouettes ({theme}) */
.page:nth-child(even)::before {{
  content: "";
  position: absolute;
  left: 0; right: 0; bottom: 0.4mm;
  height: 7.4mm;
  background-image: url("{left_uri}");
  background-size: 100% 100%;
  background-repeat: no-repeat;
  pointer-events: none;
  z-index: 0;
}}
.page:nth-child(odd):not(:first-child)::before {{
  content: "";
  position: absolute;
  left: 0; right: 0; bottom: 0.4mm;
  height: 7.4mm;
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
"""
