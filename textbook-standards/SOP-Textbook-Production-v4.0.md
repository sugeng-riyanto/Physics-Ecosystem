# Physics Ecosystem: Textbook Production SOP (v4.0)

**Publisher:** PT Bahasa Cerdas Indonesia  
**Imprint:** Physics Ecosystem  
**Author:** Sugeng Riyanto, M.Sc.  
**Target Trilogy:** Cambridge IGCSE Physics 0625 (2026–2028) • Cambridge AS & A Level Physics 9702 • Cambridge Checkpoint Science 0893  
**Status:** Master Production Standard (v4.0: Finalized)

---

## 1. Product Ecosystem & Naming Standard

The Physics Ecosystem series consists of **three core student/teacher print & digital products** (with **NO "Classwork"** product line) plus two teacher-exclusive support packages:

1. **Student Book**: Full-colour textbook with narrative explanations, inline 3D phenomenon visuals, step-by-step derivations, guided Paper 6 practicals, enlarged plotting tests, exam-style practice, mind maps, and a 180° upside-down Short Answer Key. **Zero Post-Tests** appear inside the Student Book.
2. **Teacher's Book**: Lesson pacing, misconception remedies, **1:1 exact-match practical model graphs**, full worked solutions with Cambridge mark-scheme codes (M1/A1/B1), **unseen printable 15-mark Post-Test**, official Mark Scheme, and **>= 80% Mastery Diagnostic & Remediation Guide**.
3. **Companion Worksheet** (standalone per chapter & compiled **Workbook** volume): Directly cross-referenced from the Student Book and paired with @PhysicsEcosystem YouTube episodes.
4. **Teacher's Answer Key for Worksheet**: Separate teacher-facing worked key for every Companion Worksheet, cross-referenced inside the Teacher's Book.
5. **Teaching Slides**: Classroom-ready 16:9 widescreen presentation decks (41-slide complete deck covering all 20 chapters: Key Equations, Core vs Supplement highlights, Common Misconceptions, Practical Demo Tips, and Companion Video/Worksheet codes) reusing the exact visual assets from the Student Book.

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
- **Mandatory External-Lane 3D Callout Rule (100% Outside Viewport):** 100% of callout labels on 3D illustrations and apparatus diagrams sit strictly OUTSIDE the 3D image viewport inside uniform external lanes: Left/Right outer margin lanes (build_callout_diagram_svg) with automatic 2-line wrapping, or Top/Bottom external lanes (build_top_bottom_callout_diagram_svg) for widescreen 16:9 visuals (such as the Solar System) with strictly monotonic x-ordering so zero leader lines cross. Every label sits dead-center inside a rounded pill (text-anchor="middle", dominant-baseline="central") with zero overlap onto the 3D subject.
- **Contextual Physics-Driven Cross-Spread Silhouettes:** Every chapter carries a subtle (10%–12% opacity, Physics Navy/Cyan, ink-efficient, 100% grayscale-safe) contextually matched panoramic vector silhouette ribbon along the bottom page edge (0.4 mm from bottom, zero text overlap), split continuously across facing spreads (:left = 0..50% entering inner gutter; :right = 50..100% emerging from inner gutter) plus a translucent matching Chapter Opener hero watermark (Measurement/Motion ruler-to-trajectory; Forces/Energy pendulum-to-parabola; Thermal lattice-to-convection; Waves/Sound wavelength-to-compressions; Light prism-to-spectrum; Electricity/Magnetism circuit-to-solenoid; Nuclear shells-to-decay; Space orbits-to-redshift; Appendix A grid-to-best-fit).
- **Interactive Responsive HTML5 Flipbook (`<CODE>-<Syllabus>-Interactive-Flipbook.html`) + PlayLab Ecosystem Web Audio Spec:** Every completed volume ships with a 100% self-contained, watermark-free HTML5 3D Page-Flip Interactive Flipbook (zero external dependencies) that is fully responsive across Desktop/Landscape Tablet (`>= 900px` 2-page facing spread + keyboard arrows) and Mobile/Portrait Tablet (`< 900px` automatic single-page full-width view + left/right touch swipe + thumb-friendly `100dvh` bottom toolbar + zero horizontal overflow `scrollWidth <= innerWidth`), enhanced with a built-in **Sugeng Riyanto: PlayLab Ecosystem Web Audio Engine** (synthesized glossy paper page-flip whoosh, warm scientific Cmaj9 pentatonic harmonic chime on cover open/thumbnail jump, soft tactile micro-clicks, and one-tap `Audio ON / Audio OFF` toggle), **Multi-Step Zoom (`100% / 150% / 200%` with smooth touch pan)**, **Collapsible Page Thumbnails Drawer**, and an **In-Place YouTube Modal Player** (`allowfullscreen` + `Open in New Tab` linking ONLY verified real `@PhysicsEcosystem` videos).

---

## 5. Practical Graph Standard (cambridge_graph.py v4.0): Both Best-Fit Lines & Curves Tested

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
---

## 7. Official Publisher Imprint Standard (Trilogy Lock)

Every textbook in the Physics Ecosystem Trilogy (Cambridge Checkpoint Science 0893, Cambridge IGCSE Physics 0625, and Cambridge International AS & A Level Physics 9702) must carry the exact official publisher imprint across the Front Cover, Title Page, Copyright/Colophon Page, Back Cover, and Print-Ready Wrap-Around Cover Spread:

- **Edition & Copyright Year:** **First Edition 2027** (`© 2027 PT Bahasa Cerdas Indonesia`)
- **Official Publisher:** **PT Bahasa Cerdas Indonesia** (BC Book Studio Educational Imprint)
- **Official Address:** CFX Tower, Jl. Gatot Subroto Kav. 35–36, Kuningan Timur, Setiabudi, Jakarta Selatan, DKI Jakarta 12950, Indonesia
- **Official Catalog Website:** `https://publikasi.bahasacerdas.com/` (`publikasi.bahasacerdas.com`)
- **Official Publisher Email:** `halo@bahasacerdas.com`

---

## 8. Series Rollout Governance (0625, 9702, 0893)

- All three series inherit this v4.0 SOP, `textbook_engine_v4.py`, `cambridge_graph.py`, `contextual_silhouettes.py`, and `verify_physics_3d_cover.py` without exception.
- **Public Showcase Auto-Sync (`Public-Preview-Showcase`):** Whenever a Student Master Book PDF or Interactive HTML5 Flipbook (`<CODE>-<Syllabus>-Interactive-Flipbook.html`) is updated, automatically refresh the matching files inside the separate public-view Google Drive folder `Public-Preview-Showcase` (`Anyone with the link can view`) and `docs/flipbook/<code_id>/index.html` in `Physics-Ecosystem`, keeping `drive_sync_manifest.json` updated in-place. NEVER place Teacher's Book or answer keys in `Public-Preview-Showcase`.
- Every release must pass the automated & visual QC gates (zero jargon, zero em-dashes, zero ASCII math, zero callout-viewport overlaps, grayscale-safe 10×10 grids, and verified wrap-around physics) before Google Drive sync or GitHub PR publication.

---

## 9. Python/Manim Equation-Verified 3D Realistic Visuals

All flagship 3D photorealistic covers and high-stakes conceptual 3D illustrations across the Physics Ecosystem Trilogy must be **equation-verified in Python/Manim BEFORE image generation**:

1. **Pre-Generation Numerical Blueprint (`verify_physics_3d_cover.py`):** Compute exact trajectories, angles, field lines, and spatial clearances in Python (`numpy` / `manim` / `scipy`) and render a high-resolution coordinate blueprint PNG used as the spatial reference for 3D generation.
2. **Exact Optical Refraction & Dispersion (Snell's Law + Cauchy Equation):** For prism dispersion visuals, solve `n₁ sin θ₁ = n₂(λ) sin θ₂` at both entry and exit faces with realistic glass dispersion `n(λ) = A + B / λ²`. Verify monotonically increasing deviation `δ_red < δ_violet` (Red strictly on top, Violet strictly on bottom) with primary fanning occurring cleanly at the exit face.
3. **Zero Solid-Object Obstruction:** Verify positive geometric clearance (`clearance > 15 mm` on full cover spread) between every light ray and any opaque apparatus (gyroscope, stand, coil) so zero rays pass through solid metal or opaque surfaces.
4. **Exact Solenoid / Dipole Magnetic Fields (`∇ · B = 0`):** Compute closed-loop magnetic field lines via Biot-Savart ring integration or magnetic flux streamfunction `Ψ(ρ, z) = ρ A_φ(ρ, z)`. Every loop must exit one pole and return smoothly to the opposite pole with zero crossing lines and verified closure error `< 0.1 mm`.
5. **Exact Orthogonal Electromagnetic Waves (`E ⊥ B`, `c = fλ`):** Verify `E · B = 0` identically (exact 90° orthogonality between electric and magnetic oscillations) when depicting propagating EM waves across Back Cover -> Spine -> Front Cover transitions.
6. **Post-Generation Visual Physics Audit:** Visually inspect the rendered 3D artwork against the Python blueprint before compiling Master Volumes, Print-Ready Cover Spreads, or Interactive Flipbooks. Any optical inversion, broken field loop, or ray-through-solid artifact fails QC and must be regenerated.

---

## 10. Unified Single-Story Causal Cover Philosophy (Trilogy Standard)

Every flagship wrap-around cover (Back Cover -> Spine -> Front Cover) in the Physics Ecosystem Trilogy must express **ONE unbroken, equation-verified causal physical story** rather than disconnected textbook icons, helping students perceive the entire syllabus as one fundamental unity of natural law:

1. **IGCSE Physics 0625: *"From Field to Spectrum"* (Foundations of Classical Physics):** A copper electromagnetic solenoid on the Back Cover generates closed-loop Biot-Savart magnetic fields (`∇·B = 0`) that launch an orthogonal electromagnetic wave (`E ⊥ B`, `c = fλ`) collimating across the Spine into white light, dispersing through a `60°` flint-glass prism (Snell's Law + Cauchy dispersion, zero solid obstruction) to illuminate a Keplerian cosmic orbital horizon on the Front Cover (*Fields -> Waves -> Light -> Cosmos*).
2. **AS & A Level Physics 9702: *"From Waves to Quantum Fields"* (Analytical & Modern Physics):** Double-slit interference and diffraction wave fronts on the Back Cover flow across the Spine into gravitational field curvature and charged-particle cyclotron spirals (`r = mv / Bq`) on the Front Cover, uniting wave mechanics, fields, quantum physics, and nuclear physics.
3. **Cambridge Lower Secondary Checkpoint Science 0893: *"One Living Planet"* (Integrated Science):** Solar radiation and energy flow from the Back Cover across the Spine link living cells, molecular reactions, physical forces, and Earth-and-Space systems on the Front Cover.

Each volume's Copyright & Colophon page includes a concise 2-sentence **"Cover Story"** note explaining this unified visual narrative.

### Standard Interactive Flipbook Naming Convention
- **Canonical Filename:** `<CODE>-<Syllabus>-Interactive-Flipbook.html` (e.g., `0625-IGCSE-Physics-Interactive-Flipbook.html`, `9702-AS-AL-Physics-Interactive-Flipbook.html`, `0893-Checkpoint-Science-Interactive-Flipbook.html`). Do **not** use the word "Promo" in filenames, HTML `<title>`, or header bars.
- **Canonical Title & Header Format:** `Cambridge <Qualification> <Subject> <CODE> | Interactive Flipbook`.

### 10.6 Mandatory Physics Concept Verification on Every Custom Diagram
Every custom hand-coded vector schematic and 3D physics illustration across all chapters MUST pass an automated + visual physics-concept verification before Master Volume compilation:
1. **Optics & Snell's Law:** Every reflection/refraction/TIR/lens/dispersion ray MUST carry a directional arrowhead (`->`); dashed normals MUST be exact `90°` to the boundary with angles `i` and `r` measured strictly **between the ray and the normal**; triangular prism dispersion MUST show **polychromatic white light** undergoing **two refractions strictly toward the prism base** so **ALL 7 exiting monochromatic rays (Red on top -> Violet on bottom) slope strictly downward (`y_end > y_start`)** with ZERO upward or horizontal rays.
2. **Electromagnetic Spectrum & Redshift/Blueshift:** The EM spectrum MUST draw a continuous varying-wavelength sinusoidal wave (`c = fλ = 3.0 × 10⁸ m/s`) transitioning from wide `λ` / low `f` (Radio) to tight `λ` / high `f` (Gamma), with an actual rainbow gradient in Visible ordered **Red (`700 nm`) adjacent to IR -> Violet (`400 nm`) adjacent to UV**. Redshift/Blueshift diagrams MUST use actual full-colour spectral bars (Blue/Violet on short-`λ` end, Red on long-`λ` end) with dark absorption lines shifting strictly toward Red for receding galaxies (`+Δλ`) and toward Blue for approaching sources (`-Δλ`).
3. **Magnetic Fields & Electromagnetism:** Every magnetic field line (bar magnets, solenoids, plotting compasses, DC motors, AC generators, transformers, and Biot–Savart cover blueprints) MUST carry **crisp on-curve directional arrowheads** pointing strictly **`N -> S` outside the magnet/solenoid** (zero floating arrows, zero bare arrowless loops, zero crossing lines), consistent with the Right-Hand Grip Rule and Fleming's Left-Hand Rule.
4. **Circuits, Mechanics, Waves & Nuclear:** Circuits MUST label cell polarity (`+` long thin line, `-` short thick line) with conventional current arrows (`+ -> -`), ammeters in series, and voltmeters in parallel. Wavefronts MUST show propagation direction arrows; force vectors MUST respect gravity downward / normal perpendicular; nuclear electric-field deflection MUST show `α (+2, heavy)` bending slightly toward `-`, `β⁻ (-1, light)` bending sharply toward `+`, and `γ (0)` undeflected, all with directional arrowheads.
5. **Human Eye & Vision Correction (IGCSE 0625 Ch 13, 3.2 Light):** The eye-defect diagram MUST be a dedicated, crystal-clear 5-panel conceptual ray diagram: (1) **Normal eye, distant object**: parallel rays refract at the cornea and at the internal biconvex eye lens and converge to a sharp focus directly **on the retina**; (2) **Short-sightedness (myopia), uncorrected**: parallel rays from a distant object converge too strongly (or the eyeball is too long) to a focus **in front of the retina**, then continue to form a blurred image on the retina; (3) **Short-sightedness corrected**: a **diverging (biconcave) lens** spreads the parallel rays slightly before they enter the cornea and eye lens, which then focus them sharply **on the retina**; (4) **Long-sightedness (hypermetropia), uncorrected**: diverging rays from a **near object O** are converged too weakly (or the eyeball is too short), reach the retina unfocused, and would meet only **behind the retina**, shown by **dashed extensions** meeting behind the retina; (5) **Long-sightedness corrected**: a **converging (biconvex) lens** makes the diverging rays from near object O less divergent before they enter the cornea and eye lens, which then focus them sharply **on the retina**. Every eyeball MUST visibly show the eyeball outline, cornea bulge, shaded internal biconvex crystalline eye lens, highlighted retina curve, and a subtle dashed principal axis. Every ray MUST bend only at the corrective lens, the cornea, and the internal eye lens as continuous piecewise-linear segments (zero floating kinks, zero bends in empty space), and every ray segment MUST carry a crisp directional arrowhead (`->`) showing light travelling left to right. The Snell's Law dispersion diagram (all 7 monochromatic rays bending strictly downward toward the prism base, labelled polychromatic white light -> monochromatic rays) MUST remain intact.
