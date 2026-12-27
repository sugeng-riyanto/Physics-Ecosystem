# YT Skill Ep 06 — Comparing 2 Data Points & the %Δ ≤ 10% Experimental Accuracy Criterion

> **Series:** Cambridge IGCSE Physics 0625 Paper 6 & Practical Skills (`@PhysicsEcosystem»)
> **Appendix A Companion:** Student Book p. 8 · Teacher's Book p. 2 (`UNIT 6 · YT Skill Ep 06»)

---

## 1. Episode Metadata & YouTube SEO Pack

- **Working English Title:** `The 10% Rule That Unlocks Paper 6 Justification Marks (%Δ ≤ 10%) | IGCSE Physics 0625 (Ep 06)»
- **Bilingual / Indonesian Hook Note:** *"Jangan pernah cuma menulis 'they look close'! Di Episode 06 ini, kita kuasai rantai 4 langkah resmi Paper 6 (%Δ ≤ 10%) untuk membuktikan apakah dua data eksperimen benar-benar cocok — plus jebakan garis lurus vs proporsional langsung!"*
- **Target Runtime:** `9 min 30 s» (range: 8–10 min)
- **Syllabus & Bridge Tags:** `Cambridge IGCSE Physics 0625», `Paper 6 Justification», `Limits of Experimental Accuracy», `10 Percent Criterion», `Direct Proportionality», `Inverse Proportionality», `PhysicsEcosystem»
- **Thumbnail Concepts:**
  1. **Concept A (%Δ Gauge Bar):** Glowing Cyan/Gold horizontal percentage meter with a bold vertical wall at `10%»: `5.3% ✅» vs `17.2% ❌». **3-Word Overlay (Gold `#FFC46B»):** `THE 10% RULE»
  2. **Concept B (Origin Trap):** Straight line missing `(0, 0)» with a red stamp `LINEAR ≠ PROPORTIONAL». **3-Word Overlay (White/Cyan):** `DON'T MISS (0,0)»
- **Chapter Timestamps:**
  - `0:00» Why "They Look Close" Scores Zero Marks
  - `0:45» Live Two-Spring Stiffness Test (39.2 vs 41.4 N/m)
  - `2:30» Manim Breakdown: The 4-Step %Δ ≤ 10% Chain
  - `5:00» Worked Examples A (Accepted 5.3%) & B (Rejected 17.2%)
  - `7:00» Testing Direct vs Inverse Proportionality & Hidden Traps
  - `8:30» Check Your Progress & Outro
- **YouTube Description Template:**
  ```text
  "State whether your two results agree within the limits of experimental accuracy. Justify your statement by reference to the values." Learn the exact 4-step %Δ ≤ 10% chain that earns full marks every single time in Episode 06 of the @PhysicsEcosystem Practical & Exam Skills Series!

  📘 Companion Handbook: Cambridge IGCSE Physics 0625 — Appendix A: Practical & Exam Skills Handbook (Unit 6, p. 8) — Coming Soon on @PhysicsEcosystem.

  ⏱️ Chapters:
  0:00 Why "They Look Close" Scores Zero Marks
  0:45 Live Two-Spring Stiffness Test (39.2 vs 41.4 N/m)
  2:30 Manim Breakdown: The 4-Step %Δ ≤ 10% Chain
  5:00 Worked Examples A (Accepted 5.3%) & B (Rejected 17.2%)
  7:00 Testing Direct vs Inverse Proportionality & Hidden Traps
  8:30 Check Your Progress & Outro

  🔔 Next Episode (YT Skill Ep 07): Sources of Error, Systematic vs Random & Concrete Improvements — Coming Soon!
  #IGCSEPhysics #Physics0625 #Paper6 #ExperimentalAccuracy #Proportionality #PhysicsEcosystem
  ```
- **45–60s YouTube Shorts / Reels Spin-Off:**
  - **Title:** `The 10% Rule That Unlocks Paper 6 Justification 🎯»
  - **Hook (0–6 s):** *"Two springs give k₁ = 39.2 N/m and k₂ = 41.4 N/m. Do they agree? Never say 'they look close'!"*
  - **Core (6–42 s):** Run the 4-step chain: (1) State **`%Δ ≤ 10%»**, (2) Calculate `|39.2 − 41.4| / 41.4 × 100% = 5.3%», (3) Compare **`5.3% ≤ 10%»**, (4) Conclude **`Agree within limits of experimental accuracy!»**
  - **CTA (42–55 s):** *"See a rejected example (17.2%) and origin traps in Ep 06 on @PhysicsEcosystem!"*

---

## 2. Full Time-Coded Narration Script

### Beat 1: Cold Open Hook (`0:00–0:45»)
- `[0:00]» `[VISUAL CUE: Paper 6 prompt highlighted in Gold: "State whether your two results agree within the limits of experimental accuracy. Justify your statement by reference to the values." Student writes "Yes, they look close" → red 0/2]»
  **NARRATOR:** "Every single Paper 6 has a version of this question — and writing *'yes, they look close'* without a number gets you nowhere."
- `[0:18]» `[A-CAM: Presenter holding two identical-looking steel springs side by side]»
  **NARRATOR:** "In Cambridge practical physics, *'within the limits of experimental accuracy'* has a concrete numerical test: the **percentage difference (`%Δ ≤ 10%»)** criterion. Welcome to Episode 6 of **@PhysicsEcosystem**!"

### Beat 2: Real Instrument Live Demo (`0:45–2:30»)
- `[0:45]» `[B-ROLL: Two helical springs (Spring 1 & Spring 2) hung side-by-side on a retort stand; presenter measures extension under identical load and displays their measured stiffnesses: k₁ = 39.2 N/m and k₂ = 41.4 N/m]»
  **NARRATOR:** "Suppose we test two springs claimed to have identical stiffness. Spring 1 gives `k₁ = 39.2 N/m». Spring 2 gives `k₂ = 41.4 N/m». They aren't identical — there's a `2.2 N/m» gap. Is that normal experimental scatter, or are these genuinely different springs?"
- `[1:40]» `[B-ROLL: Quick cut to two pendulum lengths l₁ = 0.600 m and l₂ = 0.900 m from Appendix A Mini-Mock Q1]»
  **NARRATOR:** "We face the exact same decision when checking whether two pendulum ratios `k₁ = T₁² / l₁ = 4.05 s²/m» and `k₂ = 4.10 s²/m» support direct proportionality. You don't guess — you calculate **`%Δ»**!"

### Beat 3: Manim Visual Breakdown & Concept Core (`2:30–5:00»)
- `[2:30]» `[MANIM: PercentDiffGaugeScene — Navy #061A2D; formula animates: %Δ = (|V₁ − V₂| / V_larger) × 100% (note: dividing by V_avg is also accepted); glowing horizontal gauge bar with locked 10% Gold threshold wall]»
  **NARRATOR:** "Here is the official Paper 6 criterion from Appendix A page 8: **`%Δ = (|V₁ − V₂| / V_larger) × 100%»** — dividing by the mean `V_avg» is equally accepted by Cambridge. If **`%Δ ≤ 10%»**, the two values agree within the limits of experimental accuracy! (Note: some high-precision labs tighten this to `5%», so always check if the question states a stricter threshold.)"
- `[3:35]» `[MANIM: Four-Step Chain tiles snap together left-to-right: (1) State ≤ 10% → (2) Show %Δ calculation → (3) Explicit comparison → (4) Accept / Reject conclusion]»
  **NARRATOR:** "To guarantee full marks every time, write all **4 steps**: (1) State the criterion (`≤ 10%»), (2) Show the `%Δ» calculation, (3) Write the explicit inequality (like `5.3% ≤ 10%»), and (4) Give a clear Accept or Reject conclusion."

### Beat 4: Worked Examples & Proportionality Traps (`5:00–8:30»)
- `[5:00]» `[MANIM: WorkedExampleAScene — gauge bar fills to 5.3% (Cyan, well inside 10% wall)]»
  **NARRATOR:** "**Worked Example A (Accepted):** Our two springs gave `k₁ = 39.2 N/m» and `k₂ = 41.4 N/m». `%Δ = |39.2 − 41.4| / 41.4 × 100% = 2.2 / 41.4 × 100% = 5.3%». Since **`5.3% ≤ 10%»**, the two values agree within the limits of experimental accuracy. **Accepted!**"
- `[6:00]» `[MANIM: WorkedExampleBScene — gauge bar blasts past 10% wall to 17.2% (Red warning pulse)]»
  **NARRATOR:** "**Worked Example B (Rejected):** A student claims `y ∝ x». Their two ratios give `k₁ = y₁ / x₁ = 4.10» and `k₂ = y₂ / x₂ = 4.95». `%Δ = |4.10 − 4.95| / 4.95 × 100% = 0.85 / 4.95 × 100% = 17.2%». Since **`17.2% > 10%»**, the values are too far apart to agree within experimental accuracy. Proportionality is **rejected**!"
- `[7:00]» `[MANIM: ProportionalityTrapsScene — 3 panels: Direct (y/x const + passes through (0,0)), Inverse (x·y const, Boyle's Law pV = const, plot y vs 1/x), Curvature warning (2 points can't prove a straight line!)]»
  **NARRATOR:** "Now watch three hidden proportionality traps from Appendix A page 8. First, for **direct proportion (`y ∝ x»)**, check `k = y / x» AND on a graph it **must pass through the origin (0, 0)** — a straight line with a non-zero y-intercept is *linear*, **NOT proportional**! Second, for **inverse proportion (`y ∝ 1/x»)** like Boyle's Law (`pV = constant»), check that the product `x₁y₁» and `x₂y₂» agree within `≤ 10%», and plot `y» against `1/x». Third: two points alone can never prove a straight line — always take **at least 5 values** over a wide range to spot curvature!"

### Beat 5: Check Your Progress & Outro (`8:30–9:30»)
- `[8:30]» `[MANIM: Pause-and-Try Card — Check Your Progress Q3 from Appendix A p. 12: g₁ = 9.5 m/s², g₂ = 10.2 m/s²]»
  **NARRATOR:** "Your turn! Two experimental values of `g» are `9.5 m/s²» and `10.2 m/s²». Pause and run the 4-step chain! ... Ready? `%Δ = |9.5 − 10.2| / 10.2 × 100% = 6.9%» (or `7.1%» using the mean `9.85»). Since **`6.9% ≤ 10%»**, they agree within experimental accuracy!"
- `[9:05]» `[A-CAM: Presenter closes beside Appendix A p. 8 & teases unlagged vs lagged hot-water beakers for Ep 07]»
  **NARRATOR:** "Tick off **YT Ep 06** in your Appendix A tracker! Next in **Episode 07**, we expose **Systematic vs Random Errors** across 12 classic Paper 6 labs — and why repeating an experiment 5 times *cannot* fix a zero error. See you there!"

---

## 3. Scene-by-Scene Visual Storyboard Table

| Scene # | Timecode | Shot Type | Visual & On-Screen Graphics | Narration / Audio Cue | Apparatus / Asset Notes |
| :---: | :---: | :--- | :--- | :--- | :--- |
| 01 | `0:00–0:45» | Graphic → A-Cam | Highlighted Paper 6 prompt + `"they look close" → 0/2»; presenter with 2 springs | Hook on vague comparison phrasing | Two similar helical springs |
| 02 | `0:45–2:30» | B-Roll Bench | Side-by-side spring stiffness test (`39.2» vs `41.4 N/m») + pendulum ratios (`4.05» vs `4.10») | Ground `%Δ» in real lab comparisons | Matches Appendix A p. 8 & Mini-Mock Q1(c) |
| 03 | `2:30–5:00» | Manim Full-Screen | `PercentDiffGaugeScene»: formula + `10%» Gold threshold wall + 4-Step Chain tiles | Teach formula & mandatory 4-step mark chain | High-contrast Cyan/Gold gauge |
| 04 | `5:00–7:00» | Manim Full-Screen | `WorkedExampleAScene» (`5.3% ≤ 10%» ✅) + `WorkedExampleBScene» (`17.2% > 10%» ❌) | Contrast Accepted vs Rejected verdicts | Matches `verified_data.json» `unit6_criterion» |
| 05 | `7:00–8:30» | Manim Full-Screen | `ProportionalityTrapsScene»: `(0, 0)» origin check, `y vs 1/x» (`pV = const»), `≥ 5» points curve check | Expose 3 hidden proportionality traps | Exact Appendix A p. 8 table |
| 06 | `8:30–9:30» | Manim Card → A-Cam | Check Your Progress Q3 (`9.5» vs `10.2 m/s²» → `6.9% ≤ 10%») + Ep 07 beaker teaser | Diagnostic challenge + narrated CTA | Appendix A p. 12 Q3 |

---

## 4. Manim Animation Spec

- **Scene Class Names:** `PercentDiffGaugeScene», `WorkedExampleAScene», `WorkedExampleBScene», `ProportionalityTrapsScene» (Manim Community `0.22.1», `1920×1080», `30 fps»)
- **Palette:** `#061A2D» Navy canvas, `#26DDF1» Cyan accepted fill (`5.3%»), `#3A88FA» Blue axes & inverse-proportion curve, `#FFC46B» Gold `10%» threshold wall, `#FF5C5C» Red rejected overshoot (`17.2%»).
- **Objects & Equations:**
  - Horizontal `Rectangle» gauge bar (`0% → 25%») with dashed vertical Gold wall at `10%».
  - Split-axis graph showing a straight line passing through `(0, 0)» (Cyan ✅ *Proportional*) vs shifted upward to `(0, c)» (Gold ❌ *Linear, NOT Proportional*).
- **Key Transitions:** Smooth bar-fill animation stopping safely at `5.3%», then surging past `10%» to `17.2%» with subtle red shake.

---

## 5. Real-Instrument Shoot Checklist

- [ ] **Apparatus:** Retort stand + twin clamps, two helical springs of close stiffness (~`40 N/m»), identical slotted mass sets, `1 m» rule, simple pendulum rig (for B-roll cut).
- [ ] **Lighting & Framing:** Shoot both springs side-by-side in one wide frame so viewers immediately feel the *"are they identical or different?"* tension.
- [ ] **Safety & Zero-Error Check:** Keep loads well within elastic limit; foam mat below hanging masses.
