# Physics Ecosystem — Textbook Production SOP (v4.0)

**Publisher:** PT Bahasa Cerdas Indonesia  
**Imprint:** Physics Ecosystem  
**Author:** Sugeng Riyanto, M.Sc.  
**Target Trilogy:** Cambridge IGCSE Physics 0625 (2026–2028) • Cambridge AS & A Level Physics 9702 • Cambridge Checkpoint Science 0893  
**Status:** Master Production Standard (v4.0 — Finalized)

---

## 1. Product Ecosystem & Naming Standard

The Physics Ecosystem series consists of **three core student/teacher print & digital products** (with **NO "Classwork"** product line) plus two teacher-exclusive support packages:

1. **Student Book** — Full-colour textbook with narrative explanations, inline 3D phenomenon visuals, step-by-step derivations, guided Paper 6 practicals, enlarged plotting tests, exam-style practice, mind maps, and a 180° upside-down Short Answer Key. **Zero Post-Tests** appear inside the Student Book.
2. **Teacher's Book** — Lesson pacing, misconception remedies, **1:1 exact-match practical model graphs**, full worked solutions with Cambridge mark-scheme codes (M1/A1/B1), **unseen printable 15-mark Post-Test**, official Mark Scheme, and **>= 80% Mastery Diagnostic & Remediation Guide**.
3. **Companion Worksheet** (standalone per chapter & compiled **Workbook** volume) — Directly cross-referenced from the Student Book and paired with @PhysicsEcosystem YouTube episodes.
4. **Teacher's Answer Key for Worksheet** — Separate teacher-facing worked key for every Companion Worksheet, cross-referenced inside the Teacher's Book.
5. **Teaching Slides** — Classroom-ready 16:9 widescreen presentation decks (41-slide complete deck covering all 20 chapters: Key Equations, Core vs Supplement highlights, Common Misconceptions, Practical Demo Tips, and Companion Video/Worksheet codes) reusing the exact visual assets from the Student Book.

---

## 2. Seamless Panoramic 3D Wrap-Around Cover & International ISBN Architecture

Every compiled volume (**Student Book**, **Teacher's Book**, and **Compiled Workbook**) carries its own print ISBN and digital e-ISBN under **PT Bahasa Cerdas Indonesia**.

### Seamless Panoramic 3D Wrap-Around Cover Standard
- **Photorealistic 3D Flagship Artwork (Zero Baked-In Text):** Generated as a single continuous panoramic composition (16:9 / 2:1 landscape) with museum-grade cinema studio lighting on a deep Physics Navy (#061A2D) backdrop and clean dark typography zones at top and bottom.
- **Continuous Back → Spine → Front Visual Flow:** The right 50% serves as the Front Cover hero centerpiece; luminous spectrum rays, field lines, and ambient caustics sweep continuously leftward across the spine into a calm, readable Back Cover zone.
- **Print-House Full Cover Spread PDF:** Exported alongside the interior Master PDF as a single 446 mm × 303 mm print-ready spread (3 mm bleed + 210 mm Back Cover + 20 mm Spine with vertical title/author/BCI mark + 210 mm Front Cover + 3 mm bleed) with spine-fold crop marks and crisp white ISBN-13 barcode box.
- **Teacher's Edition Distinction:** Carries a metallic gold TEACHER'S EDITION ribbon/badge on the Front Cover and Spine.

### Complete International Front Matter (16 pp: Unnumbered Covers/Imprint + Roman i–xii)
- **Unnumbered Front Pages:** Full-Bleed 3D Front Cover, Half-Title Page, Title Page (PT Bahasa Cerdas Indonesia imprint & official BCI logo), and Copyright / ISBN / KDT Colophon Page (with independent syllabus attribution notice).
- **Roman-Numbered Front Matter (i–xii):** Preface, How to Use This Book, Live Table of Contents (TOC), Complete Syllabus Mapping, List of Tables, List of Figures & Illustrations, Assessment Overview & Official Command Words, and SI Units, Prefixes & Mathematical Conventions.

### Continuous Arabic Main Text (1, 2, 3...) & Required Back Matter
- Continuous Arabic pagination starting at 1 on Chapter 01 Page 1 through Appendix A, followed by **About the Author (Sugeng Riyanto, M.Sc.)**, **A–Z Physics Glossary**, **Formula & Physical Constants Reference**, **Image & Illustration Credits**, **References & Acknowledgements**, and the **Full-Bleed 3D Wrap-Around Back Cover** with ISBN-13 barcode.

---

## 3. Mandatory Editorial & Natural Human Author Rules

1. **Zero Internal Production or Technical Jargon Inside Book Pages:** Never include "SOP", "QC", "v3", "v4", "Pilot", "canonical", "engine", "render", "batch", "manifest", "Style A/B", or "Classwork" anywhere inside Student Book, Teacher's Book, or Teaching Slides.
2. **Zero Em-Dashes (— / &mdash;) & Natural Human Textbook Prose:** Zero em-dashes anywhere in book or slide prose, captions, headers, or footers. Ban AI-telltale clichés (delve, unlock, tapestry, deep dive, in today's world, not only... but also..., pivotal, realm, embark, testament, seamless).
3. **Strict Physics & Mathematical Typography:** Zero ASCII math (^2, 10^-, <=, >=, !=). Always use proper superscripts/subscripts, full vinculum square roots, italic variable symbols, and upright SI units. Always use g = 9.8 m/s² for IGCSE 0625. Never write vague "human error"; always specify "human reaction-time error" or "parallax error".
4. **Verified Companion Links & Vector YouTube QR-Code Integration Spec:** Embed real mapped YouTube episodes and Companion Worksheet codes from the Content Master Plan; use @PhysicsEcosystem (Coming Soon) for unmapped topics (never invent URLs). Once live YouTube URLs are published, every Companion Video & Worksheet box embeds a crisp vector black-and-white SVG QR code (18–22 mm, ECC Level M, quiet zone >= 4 modules, 100% grayscale-safe) for direct print scanning.

---

## 4. Layout, Visual Design, Callouts & Contextual Cross-Spread Continuity (v4.0)

- **Print-House Compatibility (Offset & Digital Perfect Binding):** Master trim size **A4 (210 mm × 297 mm)** locked as primary master, with native **B5 (176 mm × 250 mm)** switch in textbook_engine_v4.get_v4_css("B5") preserving proportional typography (never naive shrink-to-fit). Double-sided recto/verso mirror margins with **20 mm inner binding gutter**, **14 mm outer margin**, **15 mm top**, **16 mm bottom**, **3 mm cover bleed**, and **>= 300 DPI / vector SVG** print resolution.
- **Proportional Typography Hierarchy:** H1 24–26 pt bold, H2 15–16 pt bold, H3 12–13 pt bold, H4 10.5–11 pt bold, Body 10–10.5 pt (1.45–1.5 LH), Captions/Tables/Graph & Mind Map labels >= 9–10 pt equivalent.
- **Mandatory External-Lane 3D Callout Rule (100% Outside Viewport):** 100% of callout labels on 3D illustrations and apparatus diagrams sit strictly OUTSIDE the 3D image viewport inside uniform external lanes — Left/Right outer margin lanes (build_callout_diagram_svg) with automatic 2-line wrapping, or Top/Bottom external lanes (build_top_bottom_callout_diagram_svg) for widescreen 16:9 visuals (such as the Solar System) with strictly monotonic x-ordering so zero leader lines cross. Every label sits dead-center inside a rounded pill (text-anchor="middle", dominant-baseline="central") with zero overlap onto the 3D subject.
- **Contextual Physics-Driven Cross-Spread Silhouettes:** Every chapter carries a subtle (10%–12% opacity, Physics Navy/Cyan, ink-efficient, 100% grayscale-safe) contextually matched panoramic vector silhouette ribbon along the bottom page edge (0.4 mm from bottom, zero text overlap), split continuously across facing spreads (:left = 0..50% entering inner gutter; :right = 50..100% emerging from inner gutter) plus a translucent matching Chapter Opener hero watermark (Measurement/Motion ruler-to-trajectory; Forces/Energy pendulum-to-parabola; Thermal lattice-to-convection; Waves/Sound wavelength-to-compressions; Light prism-to-spectrum; Electricity/Magnetism circuit-to-solenoid; Nuclear shells-to-decay; Space orbits-to-redshift; Appendix A grid-to-best-fit).
- **Interactive HTML5 Promo Flipbook Spec:** Every completed volume ships with a self-contained, watermark-free HTML5 3D Page-Flip Promo Flipbook showcasing Front Cover, Title/ISBN, TOC/Syllabus Mapping, best Student & Teacher spreads, and Back Cover for school promotion.

---

## 5. Practical Graph Standard (cambridge_graph.py v4.0) — Both Best-Fit Lines & Curves Tested

- **Best-Fit Straight Lines & Mandatory Gradient Triangle Rule:** (1) dashed Δx and Δy legs ALWAYS underneath the best-fit/tangent line, (2) both vertices strictly ON the best-fit/tangent line, and (3) horizontal span strictly > 50% (target 65%–75%). Crisp white halo pill backgrounds on axis titles, tick numbers, and Δx/Δy labels.
- **Best-Fit Smooth Curves & Tangents:** Catmull-Rom cubic Bezier curves with straight tangents at named points and large gradient triangles.
- **Always-On Grayscale-Proof 10×10 Gridlines:** Enlarged 150–175 mm width, true 1:1 major squares, 10 × 10 minor subdivisions verified crisp in colour and 8-bit grayscale, with 1:1 identical-scale Teacher model graphs.

---

## 6. Automated & Visual QC Gate (Mandatory Before Release)

1. post_test_hits == 0 in Student Book HTML/PDF.
2. ascii_math_hits == [], em_dash_hits == 0, ai_cliche_hits == [], and jargon_hits == [] across Student Book, Teacher's Book, and Teaching Slides.
3. viewport_overlap_pills == 0 across every 3D callout diagram SVG (100% external lanes, dead-center pills).
4. cambridge_graph.geometry_report() confirms square == True, ten_by_ten_minors == True, and grad_tri_ok == True for every graph SVG.
5. High-resolution Colour & 8-bit Grayscale visual audits confirming wrap-around cover continuity, facing-spread cross-gutter silhouette alignment, crisp 10×10 gridlines, and 180° upside-down Short Answer Keys.
