# Cambridge IGCSE Physics 0625 Paper 6 & Practical Skills — 10-Episode YouTube Series

**Channel:** `@PhysicsEcosystem»
**Book Companion:** *Cambridge IGCSE Physics 0625 (2026–2028) — Appendix A: Comprehensive Practical & Exam Skills Handbook* (Student Book 16 pp. + Teacher's Book 8 pp., governed by `SOP-Textbook-Production-v3.1»)
**Target Audience:** Cambridge IGCSE Physics 0625 (Paper 5 Practical & Paper 6 Alternative to Practical, Core & Extended) + Pre-AS bridge to Cambridge International AS & A Level Physics 9702 (Papers 3 & 5)
**Status:** Production-ready scripts, scene-by-scene storyboards, Manim animation specs, and real-instrument shoot checklists (`YT Skill Ep 01–10»). **Coming Soon on `@PhysicsEcosystem»** (zero placeholder or invented URLs).

---

## 1. Visual Brand Tokens & House Standards

| Token | Hex | Usage |
| :--- | :--- | :--- |
| **Physics Navy** | `#061A2D» | Primary dark studio / Manim canvas background, header bars |
| **Lab Cyan** | `#26DDF1» | Highlighted equations, key callouts, laser/ray lines, active sliders |
| **Lab Blue** | `#3A88FA» | Secondary accents, axes, gradient triangles, apparatus outlines |
| **Accent Gold** | `#FFC46B» | Exam Trap badges, `≤ 10%» criterion callouts, mark-scheme ticks, Shorts hooks |

### Locked House Constants & Examiner Rules
- **Gravitational field strength:** `g = 9.8 m s⁻²» (Cambridge IGCSE Physics 0625 2026–2028 syllabus constant; never use `10 m/s²» in Paper 6 derivations).
- **Forbidden phrasing:** Never write or say vague *"human error"* as a Paper 6 source of error. Always specify the exact physical mechanism — e.g., **human reaction-time error** (`≈ 0.2 s»), **parallax reading error**, or **zero error**.
- **Notation & Exponent Legibility QC** (aligned with `docs/VIDEO-PRODUCTION.md» & `docs/PRODUCTION-PLAYBOOK.md»):
  - Upright unit symbols with clear spacing: `m s⁻¹», `m s⁻²», `N m⁻¹», `Ω m⁻¹» (or solidus `m/s», `m/s²», `N/m», `Ω/m» matching Appendix A Student Book tables).
  - Raised, high-contrast exponents clearly separated from their base so `s⁻²» is never misread as subtraction on a phone screen.
  - Solidus column headings in every data table: `Quantity / unit» (e.g., `Length, l / m», `T² / s²») — never units inside data cells.
- **Canonical Graph Standard:** `cambridge_graph.py» flexible major grid with locked `10 × 10» minor subdivisions, sensible `1 / 2 / 5 × 10ⁿ» scales spanning `≥ 50%» of both axes, crisp `×» plots within `±0.5» minor square, single thin line of best fit, and dashed right-angled gradient triangle spanning `≥ 50%» of the drawn line using vertices read **off the line** (never raw table rows).
- **5-Beat Episode Architecture** (SOP v3.1 Section 11):
  1. `0:00–0:45» **Cold Open Hook** (Opening visual + Exam Trap / Real-World Mistake)
  2. `0:45–2:30» **Real Instrument Live Demo** (Physical apparatus + overhead macro close-ups + Appendix A verified readings)
  3. `2:30–5:30» **Manim Visual Breakdown & Concept Core** (Animated mathematical intuition)
  4. `5:30–8:30» **Worked Cambridge Exam Application** (Canonical graph, `%Δ ≤ 10%» check, uncertainty rounding, or mark-scheme walkthrough)
  5. `8:30–10:00» **Rapid-Fire Exam Traps, Check Your Progress & Narrated Closing CTA** (Companion Appendix A reference + next episode preview)

---

## 2. 10-Episode Master Table

| Ep ID | Episode Title & File | Runtime | Appendix A Pages | Real Instrument Rig | Manim Highlight | Exam Trap Hook | 45–60s Shorts Spin-Off |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **YT Ep 01** | [Variables, Hypotheses & Fair Testing](./ep01-variables-hypotheses-fair-testing.md) | 9 min | Student p. 2 · Teacher p. 2 | Retort stand, boss & clamp, 50 g brass bob, string, metre rule, stopwatch | Live IV / DV / Control toggle sliders + `T² ∝ l» proportionality curve | *"Keep it the same"* = **0 marks!** | *3 Words That Cost You Paper 6 Marks* |
| **YT Ep 02** | [Precision Instruments & Experimental Precautions](./ep02-precision-instruments-precautions.md) | 11 min | Student p. 3 · Teacher p. 2 | Metre rule, vernier caliper, micrometer, stopwatch, thermometer, measuring cylinder, top-pan balance, ammeter/voltmeter | Animated 3D parallax eye-ray shift + meniscus eye-level line + zero-error offset | Never write vague **"human error"**! | *Why Your Ruler Has ±1 mm Error (Not ±0.5 mm)* |
| **YT Ep 03** | [Data Tables, Significant Figures & Anomalies](./ep03-data-tables-sig-figs-anomalies.md) | 9 min | Student p. 4 · Teacher p. 2 | Pendulum rig + digital stopwatch live 20-swing logging | Solidus header builder + trailing-zero lock + outlier ring animation | Units inside cells & dropped trailing zeros | *Spot the Outlier in 10 Seconds (16.9 s Trap)* |
| **YT Ep 04** | [Reporting Uncertainties — IGCSE 0625 to AS/A Level 9702 Bridge](./ep04-reporting-uncertainties-0625-to-9702.md) | 11 min | Student p. 5 · Teacher p. 2 | Micrometer screw gauge + 3× constantan wire diameter repeats (`0.46, 0.50, 0.48 mm») | Half-range interval bar, 1 s.f. & d.p. matcher, 9702 propagation & worst-fit line | `12.43 ± 0.2 cm» d.p. mismatch! | *The 1-Second Rule That Fixes Every Uncertainty* |
| **YT Ep 05** | [Cambridge Graphing Mastery — Flexible Major & Locked 10×10 Minor Grids](./ep05-cambridge-graphing-mastery.md) | 12 min | Student pp. 6–7 · Teacher pp. 2, 5 | Hooke's Law spring rig (1–6 N masses) + canonical `6×8» & `6×7» `10×10» graph sheets | Animated A–S–P–L–G checklist, `≥ 50%» scale highlight & dashed gradient triangle | Reading **raw table points** for gradient! | *Never Use Table Points for Your Gradient!* |
| **YT Ep 06** | [Comparing 2 Data Points & the %Δ ≤ 10% Experimental Accuracy Criterion](./ep06-comparing-two-data-points-10-percent.md) | 9 min | Student p. 8 · Teacher p. 2 | Two helical springs (`k₁ = 39.2», `k₂ = 41.4 N/m») + two pendulum lengths | Animated `%Δ» gauge bar with locked `10%» cutoff + origin-check line | Saying *"they look close"* with no `%Δ»! | *The 10% Rule That Unlocks Paper 6 Justification* |
| **YT Ep 07** | [Sources of Error, Systematic vs Random & Concrete Improvements](./ep07-sources-of-error-improvements.md) | 11 min | Student p. 9 · Teacher p. 2 | Unlagged vs cotton-wool lagged hot-water beakers + tilted metre rule + set-square | Systematic y-intercept shift vs random scatter cloud + bullseye accuracy/precision | Thinking **5 repeats** fixes a zero error! | *Can Repeating 5 Times Fix a Zero Error?* |
| **YT Ep 08** | [Mastering the 7-Mark Paper 6 Planning Question](./ep08-7-mark-paper-6-planning.md) | 11 min | Student p. 10 · Teacher pp. 2, 4 | 5 cylindrical borosilicate beakers of varying diameter, kettle, thermometer, stopwatch, 100 cm³ cylinder | Live 7-point checklist ticking `1/7 → 7/7» + animated 2D labelled apparatus schematic | Forgetting **how to draw the conclusion**! | *The 7-Bullet Formula for 7/7 on Paper 6 Q4* |
| **YT Ep 09** | [Essential Physics Mathematics & Formula Manipulation](./ep09-essential-physics-mathematics.md) | 10 min | Student p. 11 · Teacher p. 2 | Pendulum rig + brass density block + scientific calculator overhead | Animated inverse-operation rearrangement (`Eₖ → v», `T → g», parallel `Rₜ») + prefix ladder | `g/cm³ → kg/m³» (`× 1000») & `cm² → m²» (`÷ 10 000») trap | *Stop Messing Up cm² to m² Conversions!* |
| **YT Ep 10** | [All 15 Official Cambridge Command Verbs & Paper 6 Mini-Mock Walkthrough](./ep10-15-command-verbs-mini-mock.md) | 12 min | Student pp. 12–14 · Teacher pp. 2–4 | Live Paper 6 Mini-Mock script markup with highlighter & red examiner pen | 15-verb mark-depth meter + side-by-side *Describe* vs *Explain* split screen | Confusing **Describe** vs **Explain**! | *Describe vs Explain: The 2-Mark Difference* |

---

## 3. Production & Pre-Release QC Checklist

Before publishing any episode in this series (following `docs/PRODUCTION-PLAYBOOK.md» & `docs/VIDEO-PRODUCTION.md»):

- [ ] **Numerical Parity:** Every reading, mean, uncertainty, gradient, and `%Δ» matches `verified_data.json» for Appendix A verbatim.
- [ ] **Camera & Audio Setup:** A-Cam (1080p/30fps or 4K, clean Navy/neutral backdrop) + B-Cam overhead macro rig for real-instrument close-ups; own-voice narration recorded cleanly without clipping.
- [ ] **Manim Render & Exponent QC:** Export at `1920×1080, 30 fps»; verify every superscript, minus sign (`−»), `×» vs `x», and solidus heading is legible at phone screen size without zooming.
- [ ] **Canonical Graph Overlay:** Use exact `6×8» (worked Hooke's Law) and `6×7» (practice `R» vs `l») `10×10» minor grid exports matching Appendix A Student pp. 6–7 & Teacher p. 5.
- [ ] **Opening Visual & Narrated Closing:** First 3 seconds show a concrete lab/exam visual hook (no slow logo splash); final 20 seconds deliver a narrated closing summary pointing to Appendix A and the next episode.
- [ ] **Private-First Review:** Upload as *Unlisted/Private* first, verify chapters, subtitles, thumbnail contrast at mobile size, and link hygiene (zero broken or placeholder URLs) before switching to Public.
