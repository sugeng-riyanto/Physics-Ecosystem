#!/usr/bin/env python3
"""Physics Ecosystem — World-Class International Textbook Engine (v4.0).

Implements full OUP / CUP / DK international science textbook ergonomics:
- Airy A4 layout (14mm L/R, 13mm T, 15mm B), student-friendly typography (9.8pt / 1.48 LH)
- Drop Cap opening narrative paragraphs (.dropcap::first-letter)
- Inline-wrapped photorealistic 3D phenomenon photos (.phenom-float-right / .phenom-float-left)
- Zero-clip auto-sized rounded apparatus callout labels in dedicated margin lanes
- Step-by-step Formula Derivation cards (.derivation-card)
- Equation Anatomy (.eq-anatomy) & Misconception vs Reality (.miscon-grid) cards
- Core vs Supplement left-margin stripes + distinct icon badges (grayscale-safe)
- Inline @PhysicsEcosystem YouTube Video Slot (.yt-inline-card)
- Verified 180-degree upside-down Short Answer Key (.answer-key-180)
"""
from pathlib import Path
from xml.sax.saxutils import escape
import base64
import re
import subprocess
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Mm, Pt


V4_CSS = """
@page {
  size: A4 portrait;
  margin: 0;
}
* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0;
  background: #FFFFFF;
  color: #1E293B;
  font-family: 'Liberation Sans', 'DejaVu Sans', Arial, sans-serif;
  font-size: 10pt;
  line-height: 1.46;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}
/* Print-House Mirror Margins (Double-Sided Perfect Binding):
   20 mm inner binding gutter, 14 mm outer margin, 15 mm top, 16 mm bottom.
   Odd pages = recto (right-hand, gutter on LEFT); Even pages = verso (left-hand, gutter on RIGHT). */
.page {
  width: 210mm;
  height: 297mm;
  padding: 15mm 14mm 16mm 20mm;
  position: relative;
  overflow: hidden;
  page-break-after: always;
  background: #FFFFFF;
}
.page:nth-child(even) {
  padding: 15mm 20mm 16mm 14mm;
}
.page:last-child { page-break-after: auto; }

/* Running Header & Footer */
.run-head {
  display: flex; justify-content: space-between; align-items: center;
  border-bottom: 1.4px solid #CBD5E1;
  padding-bottom: 3.5px; margin-bottom: 9px;
  font-size: 7.8pt; font-weight: 700; color: #475569; letter-spacing: 0.3px;
}
.run-head .rh-tag {
  background: #061A2D; color: #FFFFFF; padding: 1.5px 7px; border-radius: 99px;
  font-size: 7.2pt; letter-spacing: 0.5px;
}
.run-foot {
  position: absolute; left: 20mm; right: 14mm; bottom: 7.5mm;
  display: flex; justify-content: space-between; align-items: center;
  border-top: 1px solid #CBD5E1; padding-top: 4px;
  font-size: 8.2pt; color: #475569;
}
.page:nth-child(even) .run-foot {
  left: 14mm; right: 20mm;
}
.run-foot .pg-num {
  background: #0F172A; color: #FFFFFF; font-weight: 800;
  padding: 1.5px 8px; border-radius: 99px; font-size: 8pt;
}

/* Opener Hero Banner */
.opener-banner {
  border-radius: 12px; overflow: hidden;
  border: 1.5px solid #0F172A;
  box-shadow: 0 5px 16px rgba(6, 26, 45, 0.14);
  margin-bottom: 11px;
  background: #061A2D; color: #FFFFFF;
}
.opener-hero-img {
  width: 100%; height: 74mm; object-fit: cover; display: block;
}
.opener-meta {
  padding: 10px 14px 12px 14px;
  background: linear-gradient(135deg, #061A2D 0%, #0C2D4D 65%, #134E7A 100%);
}
.opener-kicker {
  font-size: 8.2pt; font-weight: 800; letter-spacing: 1.1px; text-transform: uppercase;
  color: #38BDF8; margin-bottom: 3px;
}
.opener-title {
  font-family: 'Liberation Serif', Georgia, serif;
  font-size: 25pt; font-weight: 800; line-height: 1.12; margin: 0 0 4px 0; color: #FFFFFF;
}
.opener-sub {
  font-size: 10pt; color: #E2E8F0; margin: 0; font-weight: 500;
}

/* Headings */
h2.sec-h2 {
  font-size: 15pt; font-weight: 800; color: #061A2D;
  margin: 10px 0 6px 0; padding: 3px 0 3px 10px;
  border-left: 4.5px solid #0284C7;
  line-height: 1.22;
}
h2.sec-h2.accent-warm { border-left-color: #D97706; }
h2.sec-h2.accent-prism { border-left-color: #7C3AED; }
h2.sec-h2.accent-emerald { border-left-color: #059669; }
h3.sub-h3 {
  font-size: 12pt; font-weight: 800; color: #0F172A;
  margin: 8px 0 4px 0; line-height: 1.28;
}
p { margin: 0 0 6.5px 0; text-align: left; }

/* Drop Cap on opening narrative / explanation paragraphs */
p.dropcap::first-letter {
  float: left;
  font-family: 'Liberation Serif', Georgia, serif;
  font-size: 32pt;
  line-height: 0.82;
  font-weight: 800;
  color: #061A2D;
  padding: 3px 8px 1px 0;
}

/* Inline-Wrapped 3D Phenomenon Photos */
.phenom-float-right {
  float: right;
  width: 47%;
  margin: 2px 0 8px 13px;
  border-radius: 10px;
  overflow: hidden;
  border: 1.2px solid #CBD5E1;
  background: #F8FAFC;
  box-shadow: 0 4px 12px rgba(15, 23, 42, 0.10);
}
.phenom-float-left {
  float: left;
  width: 47%;
  margin: 2px 13px 8px 0;
  border-radius: 10px;
  overflow: hidden;
  border: 1.2px solid #CBD5E1;
  background: #F8FAFC;
  box-shadow: 0 4px 12px rgba(15, 23, 42, 0.10);
}
.phenom-float-right img, .phenom-float-left img {
  width: 100%; display: block; object-fit: cover; max-height: 54mm;
}
.phenom-cap {
  padding: 5px 8px;
  font-size: 9pt; line-height: 1.35; color: #334155;
  background: #F1F5F9; border-top: 1px solid #E2E8F0;
}
.phenom-cap b { color: #061A2D; }
.clearfix::after { content: ""; display: table; clear: both; }

/* Core vs Supplement Left-Margin Stripes & Badges (Color + Grayscale safe) */
.core-block {
  border-left: 4px solid #0369A1;
  background: #F8FAFC;
  padding: 7px 11px;
  border-radius: 0 8px 8px 0;
  margin: 7px 0;
}
.supp-block {
  border-left: 4px dashed #6D28D9;
  background: #FAF5FF;
  padding: 7px 11px;
  border-radius: 0 8px 8px 0;
  margin: 7px 0;
}
.badge-core {
  display: inline-block; background: #0369A1; color: #FFFFFF;
  font-size: 7.2pt; font-weight: 800; padding: 1.5px 7px; border-radius: 4px;
  letter-spacing: 0.4px; vertical-align: middle; margin-right: 5px;
}
.badge-supp {
  display: inline-block; background: #FFFFFF; color: #5B21B6;
  border: 1.4px solid #5B21B6;
  font-size: 7.2pt; font-weight: 800; padding: 1px 7px; border-radius: 4px;
  letter-spacing: 0.4px; vertical-align: middle; margin-right: 5px;
}

/* Origin of the Equation — Step-by-Step Derivation Card */
.derivation-card {
  border: 1.4px solid #0C4A6E;
  border-radius: 10px;
  background: #F0F9FF;
  box-shadow: 0 3px 10px rgba(12, 74, 110, 0.09);
  margin: 8px 0;
  overflow: hidden;
}
.derivation-head {
  background: #0C4A6E; color: #FFFFFF;
  padding: 5px 11px; font-size: 8.8pt; font-weight: 800; letter-spacing: 0.3px;
}
.derivation-body {
  padding: 8px 11px; font-size: 9.1pt; line-height: 1.45;
}
.deriv-step {
  margin-bottom: 4.5px; padding-left: 4px;
}
.deriv-num {
  display: inline-block; background: #0284C7; color: #FFFFFF;
  font-size: 7.6pt; font-weight: 800; padding: 0.5px 6px; border-radius: 99px;
  margin-right: 5px;
}
.deriv-final {
  margin-top: 6px; padding: 6px 10px;
  background: #FFFFFF; border: 1.6px solid #0369A1; border-radius: 7px;
  text-align: center; font-size: 11.2pt; font-weight: 800; color: #061A2D;
}

/* Equation Anatomy Card */
.eq-anatomy {
  border: 1.3px solid #334155; border-radius: 10px;
  background: #FFFFFF; margin: 8px 0; overflow: hidden;
}
.eq-anat-top {
  background: #0F172A; color: #FFFFFF; padding: 6px 12px;
  display: flex; justify-content: space-between; align-items: center;
}
.eq-anat-formula {
  font-family: 'Liberation Serif', Georgia, serif;
  font-size: 14pt; font-weight: 800; color: #38BDF8;
}
.eq-anat-grid {
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px;
  padding: 7px 10px; background: #F8FAFC;
}
.eq-anat-cell {
  background: #FFFFFF; border: 1px solid #CBD5E1; border-radius: 6px;
  padding: 5px 7px; font-size: 8.4pt; line-height: 1.32;
}
.eq-anat-sym {
  font-family: 'Liberation Serif', Georgia, serif; font-style: italic;
  font-weight: 800; font-size: 11pt; color: #0369A1;
}

/* Misconception vs Reality Side-by-Side Card */
.miscon-grid {
  display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin: 8px 0;
}
.miscon-wrong {
  border: 1.3px solid #DC2626; border-radius: 8px; background: #FEF2F2;
  padding: 7px 10px; font-size: 9.3pt; line-height: 1.42;
}
.miscon-right {
  border: 1.3px solid #059669; border-radius: 8px; background: #ECFDF5;
  padding: 7px 10px; font-size: 8.9pt; line-height: 1.4;
}
.miscon-hdr-w { font-weight: 800; color: #B91C1C; font-size: 10pt; margin-bottom: 3px; }
.miscon-hdr-r { font-weight: 800; color: #047857; font-size: 8.6pt; margin-bottom: 3px; }

/* Worked Example & Practice Boxes */
.worked-box {
  border: 1.3px solid #0F766E; border-radius: 9px; background: #F0FDFA;
  margin: 7px 0; overflow: hidden;
}
.worked-head {
  background: #0F766E; color: #FFFFFF; padding: 4.5px 10px;
  font-size: 10.5pt; font-weight: 800;
}
.worked-body { padding: 7px 10px; font-size: 9.6pt; line-height: 1.44; }

.exam-q {
  border: 1.2px solid #94A3B8; border-radius: 8px; background: #FFFFFF;
  padding: 8px 11px; margin: 7px 0;
}
.exam-q-head {
  display: flex; justify-content: space-between; align-items: center;
  font-weight: 800; font-size: 10.5pt; color: #061A2D;
  border-bottom: 1px dashed #CBD5E1; padding-bottom: 3px; margin-bottom: 5px;
}
.marks-pill {
  background: #E2E8F0; color: #0F172A; font-weight: 800; font-size: 8pt;
  padding: 1px 7px; border-radius: 99px;
}

/* Inline YouTube Slot */
.yt-inline-card {
  display: flex; align-items: center; gap: 10px;
  background: linear-gradient(90deg, #061A2D 0%, #0F2E4D 100%);
  color: #FFFFFF; border-radius: 9px; padding: 7px 12px; margin: 7px 0;
  border: 1.2px solid #38BDF8;
}
.yt-play-badge {
  background: #EF4444; color: #FFFFFF; font-weight: 800; font-size: 9.5pt;
  padding: 4px 10px; border-radius: 6px; white-space: nowrap;
}
.yt-text { font-size: 8.5pt; line-height: 1.35; }
.yt-text b { color: #38BDF8; }

/* Tables */
table.data-tbl {
  width: 100%; border-collapse: collapse; margin: 6px 0; font-size: 9.2pt;
}
table.data-tbl th {
  background: #0F172A; color: #FFFFFF; padding: 5px 7px; text-align: center;
  border: 1px solid #334155; font-weight: 700;
}
table.data-tbl td {
  padding: 4.5px 7px; text-align: center; border: 1px solid #94A3B8;
}
table.data-tbl tr:nth-child(even) td { background: #F8FAFC; }

/* Writing Lines & Workboxes */
.wline {
  border-bottom: 1px dotted #64748B; height: 18px; margin: 2px 0;
}
.workbox {
  border: 1px dashed #94A3B8; border-radius: 6px; padding: 5px 9px; margin: 5px 0;
  background: #FAFAFA;
}
.ans-line {
  text-align: right; font-weight: 700; font-size: 9pt; color: #0F172A; margin-top: 4px;
}

/* Fractions & Math Typography */
.frac {
  display: inline-flex; flex-direction: column; align-items: center;
  vertical-align: middle; margin: 0 2px; line-height: 1.05;
}
.frac .num { border-bottom: 1.2px solid currentColor; padding: 0 3px 1px 3px; font-size: 0.88em; }
.frac .den { padding: 1px 3px 0 3px; font-size: 0.88em; }
.m { font-family: 'Liberation Serif', Georgia, serif; font-style: italic; }

/* Figure Framing */
.fig-box {
  margin: 7px auto; text-align: center;
  border: 1.1px solid #CBD5E1; border-radius: 9px;
  padding: 6px 8px; background: #FFFFFF;
}
.fig-cap {
  font-size: 9pt; color: #334155; margin-top: 4px; text-align: left; line-height: 1.32;
}
.fig-cap b { color: #061A2D; }

/* 180-Degree Upside-Down Short Answer Key */
.anskey-banner {
  background: #061A2D; color: #FFFFFF; border-radius: 8px;
  padding: 7px 12px; margin-bottom: 9px;
  display: flex; justify-content: space-between; align-items: center;
}
.answer-key-180 {
  transform: rotate(180deg);
  transform-origin: center center;
  border: 2px solid #061A2D;
  border-radius: 10px;
  padding: 11px 13px;
  background: #F8FAFC;
}
.anskey-grid {
  display: grid; grid-template-columns: 1fr 1fr; gap: 8px;
  font-size: 9.1pt; line-height: 1.42;
}
.anskey-card {
  background: #FFFFFF; border: 1px solid #CBD5E1; border-radius: 7px;
  padding: 7px 9px;
}
.anskey-card h4 {
  margin: 0 0 4px 0; font-size: 10.5pt; color: #0369A1; border-bottom: 1px solid #E2E8F0;
  padding-bottom: 2px;
}
"""



PAGE_SIZES = {
    "A4": ("210mm", "297mm"),
    "B5": ("176mm", "250mm"),
}


def get_v4_css(page_size: str = "A4") -> str:
    """Return print-house-ready v4.0 CSS for A4 (210x297 mm) or B5 (176x250 mm)."""
    w, h = PAGE_SIZES.get(page_size.upper(), PAGE_SIZES["A4"])
    if page_size.upper() == "A4":
        return V4_CSS
    return (
        V4_CSS.replace("size: A4 portrait;", f"size: {w} {h};")
        .replace("width: 210mm;\n  height: 297mm;", f"width: {w};\n  height: {h};")
    )

def img_b64(path_obj: Path) -> str:
    data = Path(path_obj).read_bytes()
    ext = Path(path_obj).suffix.lower().lstrip(".")
    mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
    return f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}"


def svg_inline(svg_path: Path, width: str = "100%") -> str:
    txt = Path(svg_path).read_text(encoding="utf-8")
    # Inject responsive width style cleanly
    txt = re.sub(r"<svg\b", f'<svg style="width:{width};height:auto;display:block;margin:0 auto;"', txt, count=1)
    return txt


def frac(num: str, den: str) -> str:
    return f'<span class="frac"><span class="num">{num}</span><span class="den">{den}</span></span>'


def lines(n: int) -> str:
    return "".join('<div class="wline"></div>' for _ in range(n))


def workbox(label: str, n: int = 3, final_lbl: str = None, unit: str = "") -> str:
    fin = ""
    if final_lbl:
        fin = f'<div class="ans-line">{final_lbl} = ........................................ {unit}</div>'
    return f'<div class="workbox"><div style="font-size:8.2pt;font-weight:700;color:#475569;">{label}</div>{lines(n)}{fin}</div>'


def yt_inline_slot(ep_label: str, title: str, bullets: str) -> str:
    return f"""
    <div class="yt-inline-card">
      <div class="yt-play-badge">&#9654; YouTube</div>
      <div class="yt-text">
        <b>@PhysicsEcosystem &bull; {escape(ep_label)}: {escape(title)}</b> (Coming Soon)<br/>
        {escape(bullets)}
      </div>
    </div>
    """


def make_callout_pill(
    W: int,
    H: int,
    px: float,
    py: float,
    text: str,
    anchor_x: float,
    anchor_y: float,
    *,
    font_px: float = 12.0,
    fill: str = "#061A2D",
    text_color: str = "#FFFFFF",
    stroke: str = "#38BDF8",
) -> str:
    """Zero-clip auto-sized rounded callout pill clamped strictly inside [10, W-10] x [10, H-10]."""
    pill_w = max(96.0, len(text) * font_px * 0.67 + 26.0)
    pill_h = font_px + 14.0
    x = max(10.0, min(W - pill_w - 10.0, px))
    y = max(10.0, min(H - pill_h - 10.0, py))
    # Choose nearest side of pill to anchor point for crisp leader line
    cx = x + pill_w / 2.0
    cy = y + pill_h / 2.0
    if anchor_x < x:
        lx, ly = x, cy
    elif anchor_x > x + pill_w:
        lx, ly = x + pill_w, cy
    elif anchor_y < y:
        lx, ly = cx, y
    else:
        lx, ly = cx, y + pill_h
    parts = [
        f'<line x1="{lx:.1f}" y1="{ly:.1f}" x2="{anchor_x:.1f}" y2="{anchor_y:.1f}" stroke="#FFFFFF" stroke-width="4.2" stroke-linecap="round"/>',
        f'<line x1="{lx:.1f}" y1="{ly:.1f}" x2="{anchor_x:.1f}" y2="{anchor_y:.1f}" stroke="{fill}" stroke-width="2.0" stroke-linecap="round"/>',
        f'<circle cx="{anchor_x:.1f}" cy="{anchor_y:.1f}" r="5.2" fill="{stroke}" stroke="#FFFFFF" stroke-width="2.2"/>',
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{pill_w:.1f}" height="{pill_h:.1f}" rx="8" ry="8" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>',
        f'<text x="{cx:.1f}" y="{cy:.1f}" text-anchor="middle" dominant-baseline="central" font-size="{font_px:.1f}" font-weight="700" fill="{text_color}">{escape(text)}</text>',
    ]
    return "\n".join(parts)


def _wrap_pill_lines(text: str, max_chars: int = 23) -> list:
    if len(text) <= max_chars:
        return [text]
    words = text.split()
    lines, cur = [], ""
    for w in words:
        cand = (cur + " " + w).strip()
        if len(cand) <= max_chars or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > 2:
        lines = [lines[0], " ".join(lines[1:])]
    return lines


def _make_external_pill(
    x: float,
    y: float,
    pill_w: float,
    pill_h: float,
    lines_list: list,
    lx: float,
    ly: float,
    ax: float,
    ay: float,
    *,
    font_px: float = 10.6,
    fill: str = "#061A2D",
    text_color: str = "#FFFFFF",
    stroke: str = "#38BDF8",
) -> str:
    cx = x + pill_w / 2.0
    cy = y + pill_h / 2.0
    parts = [
        f'<line x1="{lx:.1f}" y1="{ly:.1f}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#FFFFFF" stroke-width="4.0" stroke-linecap="round" opacity="0.88"/>',
        f'<line x1="{lx:.1f}" y1="{ly:.1f}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{stroke}" stroke-width="1.9" stroke-linecap="round"/>',
        f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.8" fill="{stroke}" stroke="#FFFFFF" stroke-width="2.0"/>',
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{pill_w:.1f}" height="{pill_h:.1f}" rx="8" ry="8" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>',
    ]
    if len(lines_list) == 1:
        parts.append(
            f'<text x="{cx:.1f}" y="{cy:.1f}" text-anchor="middle" dominant-baseline="central" font-size="{font_px:.1f}" font-weight="700" fill="{text_color}">{escape(lines_list[0])}</text>'
        )
    else:
        dy = font_px * 0.62
        parts.append(
            f'<text x="{cx:.1f}" y="{cy - dy:.1f}" text-anchor="middle" dominant-baseline="central" font-size="{font_px:.1f}" font-weight="700" fill="{text_color}">{escape(lines_list[0])}</text>'
        )
        parts.append(
            f'<text x="{cx:.1f}" y="{cy + dy:.1f}" text-anchor="middle" dominant-baseline="central" font-size="{font_px:.1f}" font-weight="700" fill="{text_color}">{escape(lines_list[1])}</text>'
        )
    return "\n".join(parts)


def build_callout_diagram_svg(
    art_path: Path,
    out_svg: Path,
    callouts: list,
    title: str = "",
    W: int = 900,
    H: int = 440,
):
    """Place a photorealistic 3D apparatus image inside a framed center viewport with dedicated
    left & right outer margin lanes so 100% of rounded callout pills sit strictly OUTSIDE the
    3D image viewport with dead-center text and ZERO overlap or clipping!
    """
    b64 = img_b64(art_path)
    margin_l, margin_r = 212, 212
    top_y = 44 if title else 16
    bot_pad = 16
    img_x = margin_l
    img_y = top_y
    img_w = W - margin_l - margin_r
    img_h = H - top_y - bot_pad
    max_pill_w = margin_l - 20.0  # 192 px -> guaranteed strictly outside [img_x, img_x+img_w]

    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif">',
        f'<defs><clipPath id="appClip"><rect x="{img_x}" y="{img_y}" width="{img_w}" height="{img_h}" rx="12" ry="12"/></clipPath></defs>',
        f'<rect width="{W}" height="{H}" rx="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>',
    ]
    if title:
        o.append(f'<text x="{W/2:.1f}" y="27" text-anchor="middle" dominant-baseline="central" font-size="14" font-weight="800" fill="#061A2D">{escape(title)}</text>')
    o.append(f'<image href="{b64}" x="{img_x}" y="{img_y}" width="{img_w}" height="{img_h}" preserveAspectRatio="xMidYMid slice" clip-path="url(#appClip)"/>')
    o.append(f'<rect x="{img_x}" y="{img_y}" width="{img_w}" height="{img_h}" rx="12" ry="12" fill="none" stroke="#0F172A" stroke-width="2"/>')

    for side in ("left", "right"):
        items = sorted([c for c in callouts if c["side"] == side], key=lambda d: d["y_frac"])
        last_bot = img_y - 8.0
        for c in items:
            font_px = 10.6
            lines_list = _wrap_pill_lines(c["text"], max_chars=24)
            longest = max(len(ln) for ln in lines_list)
            pill_w = min(max_pill_w, max(104.0, longest * font_px * 0.62 + 24.0))
            pill_h = (font_px + 14.0) if len(lines_list) == 1 else (font_px * 2.45 + 14.0)
            raw_y = img_y + c["y_frac"] * (img_h - pill_h)
            py = max(raw_y, last_bot + 10.0)
            py = min(py, H - pill_h - 12.0)
            last_bot = py + pill_h
            ax = img_x + c["ax"] * img_w
            ay = img_y + c["ay"] * img_h
            if side == "left":
                px = img_x - 14.0 - pill_w
                px = max(8.0, px)
                lx = px + pill_w
            else:
                px = img_x + img_w + 14.0
                px = min(W - pill_w - 8.0, px)
                lx = px
            ly = py + pill_h / 2.0
            o.append(
                _make_external_pill(
                    px, py, pill_w, pill_h, lines_list, lx, ly, ax, ay,
                    font_px=font_px,
                    fill=c.get("fill", "#061A2D"),
                    stroke=c.get("stroke", "#38BDF8"),
                )
            )

    o.append("</svg>")
    out_svg.parent.mkdir(parents=True, exist_ok=True)
    out_svg.write_text("\n".join(o), encoding="utf-8")
    return out_svg


def build_top_bottom_callout_diagram_svg(
    art_path: Path,
    out_svg: Path,
    callouts: list,
    title: str = "",
    W: int = 900,
    H: int = 640,
):
    """Place a widescreen 16:9 photorealistic 3D image inside a framed center viewport with dedicated
    TOP and BOTTOM external callout lanes so 100% of rounded pills sit strictly OUTSIDE the 3D image
    viewport with dead-center text, zero overlap, and zero crossing leader lines.

    Each item in callouts:
      {"lane": "top"|"bottom", "x_frac": 0.05..0.95, "text": "...", "ax": 0.0..1.0, "ay": 0.0..1.0, "stroke": optional}
    """
    b64 = img_b64(art_path)
    img_x = 30
    img_w = W - 60  # 840 px
    img_h = int(round(img_w * 9 / 16))  # 472 px (exact 16:9, zero crop!)
    img_y = 100
    H = max(H, img_y + img_h + 70)

    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Liberation Sans, DejaVu Sans, Arial, sans-serif">',
        f'<defs><clipPath id="wideClip"><rect x="{img_x}" y="{img_y}" width="{img_w}" height="{img_h}" rx="12" ry="12"/></clipPath></defs>',
        f'<rect width="{W}" height="{H}" rx="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>',
    ]
    if title:
        o.append(f'<text x="{W/2:.1f}" y="25" text-anchor="middle" dominant-baseline="central" font-size="14.5" font-weight="800" fill="#061A2D">{escape(title)}</text>')
    # Subtle lane separator bands
    o.append(f'<rect x="14" y="42" width="{W-28}" height="46" rx="8" fill="#EEF2F6" stroke="#E2E8F0" stroke-width="1"/>')
    o.append(f'<rect x="14" y="{img_y+img_h+12}" width="{W-28}" height="46" rx="8" fill="#EEF2F6" stroke="#E2E8F0" stroke-width="1"/>')
    # Framed 16:9 3D visual
    o.append(f'<image href="{b64}" x="{img_x}" y="{img_y}" width="{img_w}" height="{img_h}" preserveAspectRatio="xMidYMid meet" clip-path="url(#wideClip)"/>')
    o.append(f'<rect x="{img_x}" y="{img_y}" width="{img_w}" height="{img_h}" rx="12" ry="12" fill="none" stroke="#0F172A" stroke-width="2.2"/>')

    for lane in ("top", "bottom"):
        items = sorted([c for c in callouts if c["lane"] == lane], key=lambda d: d["x_frac"])
        font_px = 10.8
        pill_h = 28.0
        py = 51.0 if lane == "top" else (img_y + img_h + 21.0)
        # Compute desired boxes and resolve horizontal spacing strictly inside [18, W-18]
        boxes = []
        for c in items:
            pw = max(78.0, len(c["text"]) * font_px * 0.62 + 24.0)
            cx = 18.0 + c["x_frac"] * (W - 36.0)
            px = max(18.0, min(W - 18.0 - pw, cx - pw / 2.0))
            boxes.append([px, pw, c])
        # Forward push to prevent any overlap
        gap = 10.0
        for i in range(1, len(boxes)):
            prev_right = boxes[i - 1][0] + boxes[i - 1][1] + gap
            if boxes[i][0] < prev_right:
                boxes[i][0] = prev_right
        # Backward clamp if last box pushed past right edge
        if boxes and boxes[-1][0] + boxes[-1][1] > W - 18.0:
            shift = (boxes[-1][0] + boxes[-1][1]) - (W - 18.0)
            boxes[-1][0] -= shift
            for i in range(len(boxes) - 2, -1, -1):
                max_right = boxes[i + 1][0] - gap
                if boxes[i][0] + boxes[i][1] > max_right:
                    boxes[i][0] = max(18.0, max_right - boxes[i][1])

        for px, pw, c in boxes:
            ax = img_x + c["ax"] * img_w
            ay = img_y + c["ay"] * img_h
            lx = px + pw / 2.0
            ly = (py + pill_h) if lane == "top" else py
            o.append(
                _make_external_pill(
                    px, py, pw, pill_h, [c["text"]], lx, ly, ax, ay,
                    font_px=font_px,
                    fill=c.get("fill", "#061A2D"),
                    stroke=c.get("stroke", "#38BDF8"),
                )
            )

    o.append("</svg>")
    out_svg.parent.mkdir(parents=True, exist_ok=True)
    out_svg.write_text("\n".join(o), encoding="utf-8")
    return out_svg


def render_pdf(html_path: Path, pdf_path: Path):
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    render_src = html_path
    try:
        import contextual_silhouettes as _cs
        raw = Path(html_path).read_text(encoding="utf-8")
        if "Contextual Physics-Driven Cross-Spread Silhouettes" not in raw and "</head>" in raw:
            sil_css = _cs.silhouette_css_for_file(pdf_path.name)
            injected = raw.replace("</head>", f"<style>{sil_css}</style></head>", 1)
            tmp_html = Path(html_path).with_name(Path(html_path).stem + "_sil.html")
            tmp_html.write_text(injected, encoding="utf-8")
            render_src = tmp_html
    except Exception:
        render_src = html_path
    subprocess.run([
        "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
        "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", f"file://{render_src}"
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def build_docx_from_pdf(pdf_path: Path, docx_path: Path, tmp_dir: Path):
    tmp_dir.mkdir(parents=True, exist_ok=True)
    for old in tmp_dir.glob("pg-*.png"):
        old.unlink()
    subprocess.run(["pdftoppm", "-r", "160", "-png", str(pdf_path), str(tmp_dir / "pg")], check=True)
    pages = sorted(tmp_dir.glob("pg-*.png"))
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Mm(210)
    sec.page_height = Mm(297)
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin", "header_distance", "footer_distance"):
        setattr(sec, m, Mm(0))
    for i, p in enumerate(pages):
        para = doc.add_paragraph()
        pf = para.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        pf.line_spacing = 1.0
        if i:
            pf.page_break_before = True
        para.add_run().add_picture(str(p), width=Mm(210), height=Mm(296.5))
    doc.save(str(docx_path))
    return len(pages)


FORBIDDEN_JARGON_RE = re.compile(
    r"\b(SOP|SOPs|QC|v3|v3\.1|v4|v4\.0|Pilot|canonical|engine|render|rendered|Style A|Style B|batch|manifest|grayscale-safe|auto-sized)\b",
    flags=re.I,
)
AI_CLICHE_RE = re.compile(
    r"\b(delve|unlock|tapestry|deep dive|in today's world|not only\b.{0,40}\bbut also|pivotal|realm|embark|testament|seamless)\b",
    flags=re.I,
)


def qc_audit_html(html_path: Path, is_student: bool = True) -> dict:
    txt = Path(html_path).read_text(encoding="utf-8")
    no_style = re.sub(r"<style[^>]*>.*?</style>", " ", txt, flags=re.S)
    no_comments = re.sub(r"<!--.*?-->", " ", no_style, flags=re.S)
    vis = re.sub(r"<[^>]+>", " ", no_comments)
    post_test_hits = len(re.findall(r"post-test|post test", vis, flags=re.I))
    ascii_math_hits = re.findall(r"(?:\^2|\^3|10\^-|<=|>=|!=)", vis)
    jargon_hits = sorted(set(FORBIDDEN_JARGON_RE.findall(vis)))
    em_dash_hits = len(re.findall(r"—|&mdash;|&#8212;", no_comments))
    ai_cliche_hits = sorted(set(AI_CLICHE_RE.findall(vis)))
    return {
        "file": html_path.name,
        "post_test_hits": post_test_hits,
        "student_post_test_clean": (post_test_hits == 0) if is_student else True,
        "ascii_math_hits": ascii_math_hits,
        "jargon_hits": jargon_hits,
        "jargon_clean": len(jargon_hits) == 0,
        "em_dash_hits": em_dash_hits,
        "em_dash_clean": em_dash_hits == 0,
        "ai_cliche_hits": ai_cliche_hits,
        "natural_writer_clean": (em_dash_hits == 0 and len(ai_cliche_hits) == 0),
        "has_dropcap": 'class="dropcap"' in txt,
        "has_derivation": 'class="derivation-card"' in txt,
        "has_misconception": 'class="miscon-grid"' in txt,
        "has_eq_anatomy": 'class="eq-anatomy"' in txt,
        "has_180_anskey": 'class="answer-key-180"' in txt if is_student else True,
    }


def make_showcase_montage(labeled_pngs: list, out_color: Path, out_gray: Path = None, cols: int = 3, thumb_w: int = 540):
    """Build a crisp high-res 2x3 montage for visual QC."""
    imgs = []
    for label, p in labeled_pngs:
        im = Image.open(p).convert("RGB")
        ratio = thumb_w / im.width
        im = im.resize((thumb_w, int(im.height * ratio)), Image.Resampling.LANCZOS)
        imgs.append((label, im))
    if not imgs:
        return
    tw, th = imgs[0][1].size
    rows = (len(imgs) + cols - 1) // cols
    pad, lh = 16, 28
    W = cols * tw + (cols + 1) * pad
    H = rows * (th + lh) + (rows + 1) * pad
    sheet = Image.new("RGB", (W, H), "#E2E8F0")
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 16)
    except Exception:
        font = ImageFont.load_default()
    for idx, (label, im) in enumerate(imgs):
        r, c = divmod(idx, cols)
        x = pad + c * (tw + pad)
        y = pad + r * (th + lh + pad)
        draw.rectangle([x - 2, y + lh - 2, x + tw + 2, y + lh + th + 2], outline="#0F172A", width=2)
        draw.text((x, y + 3), label, fill="#061A2D", font=font)
        sheet.paste(im, (x, y + lh))
    out_color.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_color)
    if out_gray:
        sheet.convert("L").save(out_gray)
