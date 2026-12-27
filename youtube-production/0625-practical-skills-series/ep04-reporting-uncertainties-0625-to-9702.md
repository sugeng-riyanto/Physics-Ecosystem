# YT Skill Ep 04 — Reporting Uncertainties (IGCSE 0625 → AS/A Level 9702 Bridge)

> **Series:** Cambridge IGCSE Physics 0625 Paper 6 & Practical Skills (`@PhysicsEcosystem»)
> **Appendix A Companion:** Student Book p. 5 · Teacher's Book p. 2 (`UNIT 4 · YT Skill Ep 04»)

---

## 1. Episode Metadata & YouTube SEO Pack

- **Working English Title:** `Reporting Uncertainties Made Easy (x ± Δx) | IGCSE 0625 → AS Physics 9702 Bridge (Ep 04)»
- **Bilingual / Indonesian Hook Note:** *"Kenapa menulis 12.43 ± 0.2 cm langsung salah di ujian Cambridge? Di Episode 04 ini, kita kuasai setengah rentang (half-range), persentase ketidakpastian (%U), aturan 1 s.f. & kesamaan desimal, plus jembatan menuju AS & A Level Physics 9702!"*
- **Target Runtime:** `11 min 00 s» (range: 10–12 min)
- **Syllabus & Bridge Tags:** `Cambridge IGCSE Physics 0625», `Reporting Uncertainties», `Half-Range Uncertainty», `Percentage Uncertainty», `AS Physics 9702 Paper 3», `Uncertainty Propagation», `Worst-Fit Line», `PhysicsEcosystem»
- **Thumbnail Concepts:**
  1. **Concept A (d.p. Mismatch Trap):** Giant glowing equation `12.43 ± 0.2 cm ❌» transforming into `12.4 ± 0.2 cm ✅» on Navy `#061A2D». **3-Word Overlay (Gold `#FFC46B»):** `FIX THIS MISTAKE»
  2. **Concept B (0625 → 9702 Bridge):** Micrometer clamping a wire with glowing Cyan error bar `0.48 ± 0.02 mm (4.2%)». **3-Word Overlay (White/Cyan):** `0625 TO 9702»
- **Chapter Timestamps:**
  - `0:00» Spot the Fatal Mistake in `12.43 ± 0.2 cm»
  - `0:45» Live Micrometer Demo: 3 Wire Diameter Repeats
  - `2:30» Manim Breakdown: Half-Range, %U & the 1 s.f. / d.p. Lock
  - `5:30» Worked Wire Example (`0.48 ± 0.02 mm», `4.2%»)
  - `7:00» AS & A Level 9702 Bridge: Propagation & Worst-Fit Lines
  - `9:15» Rapid-Fire Traps, Check Your Progress & Outro
- **YouTube Description Template:**
  ```text
  Master reporting uncertainties (x ± Δx) for Cambridge IGCSE Physics 0625 AND build a seamless bridge to AS & A Level Physics 9702 (Papers 3 & 5)! In Episode 04 of the @PhysicsEcosystem Practical & Exam Skills Series, we measure real wire diameters with a micrometer, animate the 1 s.f. & decimal-place matching rule, and preview 9702 uncertainty propagation and worst-fit lines.

  📘 Companion Handbook: Cambridge IGCSE Physics 0625 — Appendix A: Practical & Exam Skills Handbook (Unit 4, p. 5) — Coming Soon on @PhysicsEcosystem.

  ⏱️ Chapters:
  0:00 Spot the Fatal Mistake in 12.43 ± 0.2 cm
  0:45 Live Micrometer Demo: 3 Wire Diameter Repeats
  2:30 Manim Breakdown: Half-Range, %U & the 1 s.f. / d.p. Lock
  5:30 Worked Wire Example (0.48 ± 0.02 mm, 4.2%)
  7:00 AS & A Level 9702 Bridge: Propagation & Worst-Fit Lines
  9:15 Rapid-Fire Traps, Check Your Progress & Outro

  🔔 Next Episode (YT Skill Ep 05): Cambridge Graphing Mastery (10×10 Minor Grids) — Coming Soon!
  #IGCSEPhysics #Physics0625 #ASPhysics9702 #Uncertainties #Paper6 #PhysicsEcosystem
  ```
- **45–60s YouTube Shorts / Reels Spin-Off:**
  - **Title:** `The 1-Second Rule That Fixes Every Uncertainty ⚡»
  - **Hook (0–6 s):** Flash `12.43 ± 0.2 cm» and `15.34 ± 0.2 cm». *"Both of these lose marks in Cambridge Physics. Why?"*
  - **Core (6–42 s):** Step 1: Round `Δx» to **1 significant figure** (`±0.2»). Step 2: Lock `x» to the **exact same decimal place** (`12.4 ± 0.2 cm» and `15.3 ± 0.2 cm»). Done!
  - **CTA (42–55 s):** *"Master half-range, %U, and 9702 propagation in Ep 04 on @PhysicsEcosystem!"*

---

## 2. Full Time-Coded Narration Script

### Beat 1: Cold Open Hook (`0:00–0:45»)
- `[0:00]» `[VISUAL CUE: Giant bold equation on #061A2D Navy screen: "12.43 ± 0.2 cm" — red stamp slams "MISMATCHED d.p.!"]»
  **NARRATOR:** "Look closely at `12.43 ± 0.2 cm». If your uncertainty is already in the *tenths* place — `±0.2 cm» — claiming you know the *hundredths* digit `3» makes zero physical sense!"
- `[0:18]» `[A-CAM: Presenter holding a micrometer screw gauge and a spool of constantan wire]»
  **NARRATOR:** "Every physical measurement has an inherent range of doubt called its **uncertainty** (`Δx»). Reporting `x ± Δx» properly doesn't just win marks in IGCSE 0625 — it is the exact foundation of AS & A Level Physics 9702 Papers 3 and 5. Welcome to Episode 4 of **@PhysicsEcosystem**!"

### Beat 2: Real Instrument Live Demo (`0:45–2:30»)
- `[0:45]» `[OVERHEAD MACRO: Micrometer screw gauge closed to 0.00 mm zero check, then gently turning the ratchet at three positions along a thin constantan wire]»
  **NARRATOR:** "Let's measure the diameter of this constantan wire at three positions and perpendicular angles using our `0.01 mm» micrometer. Remember Episode 2: always turn the **ratchet**, never the thimble!"
- `[1:20]» `[ON-SCREEN CALLOUTS: Reading 1 = 0.46 mm, Reading 2 = 0.50 mm, Reading 3 = 0.48 mm]»
  **NARRATOR:** "Look at our three repeats: `0.46 mm», `0.50 mm», and `0.48 mm». Why aren't they identical even though the micrometer resolves to `0.01 mm»? Because real wire has tiny thickness variations along its length! That scatter is bigger than the `0.01 mm» instrument resolution — so we need the **half-range uncertainty**."

### Beat 3: Manim Visual Breakdown & Concept Core (`2:30–5:30»)
- `[2:30]» `[MANIM: UncertaintySourcesTableScene — 4 crisp rows animate on #061A2D Navy: Analogue (±½ smallest division), Digital (±1 LSD), Two-End Rule (2 × ±0.5 mm = ±1 mm), Repeated Readings (larger of resolution or half-range)]»
  **NARRATOR:** "First, know all four Cambridge sources of absolute uncertainty from Appendix A page 5. One: a single **analogue** reading like a `1 °C» thermometer gives **±½ smallest division** — `24.5 ± 0.5 °C». Two: a **digital display** like a `0.01 A» ammeter gives **±1 least significant digit** — `1.24 ± 0.01 A». Three: a **two-end metre rule reading** gives `2 × (±0.5 mm) = ±1 mm» (`12.4 ± 0.1 cm»). Four: **repeated readings** use the **larger** of instrument resolution or the **half-range**."
- `[3:35]» `[MANIM: HalfRangeAndPctScene — number line plots 0.46, 0.48, 0.50 mm; glowing Cyan bracket shows (x_max − x_min)/2; then %U = (Δx / x) × 100%]»
  **NARRATOR:** "Here are the two formulas to lock in: **Half-Range Uncertainty** `Δx = (x_max − x_min) / 2» — always after excluding any circled anomaly! And **Percentage Uncertainty** `%U = (Δx / x) × 100%». Smaller `%U» means higher relative precision."
- `[4:25]» `[MANIM: DpMatcherScene — Step 1 rounds Δx to 1 s.f. (or 2 s.f. only if leading digit is 1, e.g. ±0.14); Step 2 snaps decimal place of x to match Δx: "12.43 ± 0.2 cm" → "12.4 ± 0.2 cm"]»
  **NARRATOR:** "Now the **1 s.f. Rounding & d.p. Matching Rule**: Step 1, round `Δx» to **1 significant figure** (or 2 s.f. only if its leading digit is 1, like `±0.14»). Step 2, round the measured value `x» to the **exact same decimal place** as `Δx». So `12.43 ± 0.2 cm» becomes `12.4 ± 0.2 cm» — both to 1 d.p.!"

### Beat 4: Worked Cambridge Exam Application & 9702 Bridge (`5:30–9:15»)
- `[5:30]» `[MANIM: MicrometerWorkedScene — animates Appendix A p. 5 wire diameter repeats 0.46, 0.50, 0.48 mm]»
  **NARRATOR:** "Let's finish our live micrometer calculation. Mean diameter: `d = (0.46 + 0.50 + 0.48) / 3 = 0.48 mm». Half-range: `Δd = (0.50 − 0.46) / 2 = 0.02 mm» — notice that's larger than the `0.01 mm» resolution, and it has 1 s.f. and 2 d.p. Final report: **`d = 0.48 ± 0.02 mm»**. Percentage uncertainty: `%U = (0.02 / 0.48) × 100% = 4.2%»."
- `[7:00]» `[MANIM: ALevel9702BridgeScene — Gold badge "AS & A LEVEL 9702 BRIDGE (PAPERS 3 & 5)" appears; animates 4 propagation rules + error bars with best-fit vs worst-fit line]»
  **NARRATOR:** "Ready to level up? Here is the exact **AS & A Level 9702 Bridge** from Appendix A page 5. One: for **addition or subtraction** (`z = a ± b»), add **absolute** uncertainties: `Δz = Δa + Δb». Two: for **multiplication or division** (`z = ab / c»), add **percentage** uncertainties: `%U(z) = %U(a) + %U(b) + %U(c)». Three: for **powers** (`z = aⁿ», like wire cross-sectional area `A = πd² / 4»), multiply `%U» by `|n|» — so `%U(A) = 2 × %U(d) = 2 × 4.2% = 8.4%»! Four: for **gradient uncertainty**, draw the steepest or shallowest **worst acceptable fit line** passing through all error bars, and compute `Δm = |m_best − m_worst|»."

### Beat 5: Rapid-Fire Traps, Check Your Progress & Outro (`9:15–11:00»)
- `[9:15]» `[MANIM: Pause-and-Try Card — Check Your Progress Q2 from Appendix A p. 12: "15.34 ± 0.2 cm"]»
  **NARRATOR:** "Quick check! A student writes `15.34 ± 0.2 cm». Spot the error and fix it! ... Right: `±0.2 cm» is to 1 decimal place, so the value must match: **`15.3 ± 0.2 cm»**."
- `[9:55]» `[A-CAM: Presenter holds up Appendix A p. 5 & teases Hooke's Law 10×10 graph paper for Ep 05]»
  **NARRATOR:** "Tick off **YT Ep 04** in your Appendix A tracker! In **Episode 05**, we conquer the 5-mark Paper 6 centrepiece: **Cambridge Graphing Mastery** on locked `10 × 10» minor grids. See you on the graph paper!"

---

## 3. Scene-by-Scene Visual Storyboard Table

| Scene # | Timecode | Shot Type | Visual & On-Screen Graphics | Narration / Audio Cue | Apparatus / Asset Notes |
| :---: | :---: | :--- | :--- | :--- | :--- |
| 01 | `0:00–0:45» | Graphic → A-Cam | `12.43 ± 0.2 cm» red mismatch stamp; presenter holding micrometer + wire | Hook on why mismatched d.p. makes no physical sense | Micrometer + constantan wire |
| 02 | `0:45–2:30» | Overhead Macro | Zero check `0.00 mm», 3× ratchet repeats: `0.46, 0.50, 0.48 mm» | Show real wire variation > resolution | Matches `verified_data.json» `unit4_uncertainty» |
| 03 | `2:30–4:25» | Manim Full-Screen | `UncertaintySourcesTableScene» (4 rows) + `HalfRangeAndPctScene» formulas | Teach all 4 sources + `Δx» & `%U» | Exact Appendix A p. 5 table |
| 04 | `4:25–5:30» | Manim Full-Screen | `DpMatcherScene»: `12.43 ± 0.2» → `12.4 ± 0.2 cm» snapping d.p. alignment | Lock the 1 s.f. & d.p. matching rule | High-contrast Gold highlight on decimal places |
| 05 | `5:30–7:00» | Manim Full-Screen | `MicrometerWorkedScene»: `d = 0.48 ± 0.02 mm», `%U = 4.2%» | Complete worked example live | Verbatim match to Appendix A p. 5 |
| 06 | `7:00–9:15» | Manim Full-Screen | `ALevel9702BridgeScene»: `Δz», `%U(z)», `%U(A) = 2 × %U(d)», worst-fit line `Δm» | Bridge IGCSE 0625 → AS/A Level 9702 | Error-bar graph with best & worst lines |
| 07 | `9:15–11:00» | Manim Card → A-Cam | Check Your Progress Q2 (`15.3 ± 0.2 cm») + narrated closing + Ep 05 teaser | Diagnostic check + CTA to Appendix A p. 5 | Appendix A p. 12 Q2 |

---

## 4. Manim Animation Spec

- **Scene Class Names:** `UncertaintySourcesTableScene», `HalfRangeAndPctScene», `DpMatcherScene», `ALevel9702BridgeScene» (Manim Community `0.22.1», `1920×1080», `30 fps»)
- **Palette:** `#061A2D» Navy canvas, `#26DDF1» Cyan best-fit line & `Δx» brackets, `#3A88FA» Blue error bars & axes, `#FFC46B» Gold 9702 bridge badge & worst-fit line.
- **Objects & Equations:**
  - Number line with 3 dots (`0.46, 0.48, 0.50»), animated `Brace» spanning `0.04 mm» splitting into half-range `±0.02 mm».
  - Stacked fractions: `Δx = (x_max − x_min) / 2», `%U = (Δx / x) × 100%», `%U(A) = 2 × %U(d)», `Δm = |m_best − m_worst|».
  - Scatter plot with vertical error bars, solid Cyan best-fit line rotating gently to dashed Gold worst-fit line still clipping every error bar.
- **Key Transitions:** Digit-drop fade on trailing `3» in `12.43»; smooth slope pivot from `m_best» to `m_worst».

---

## 5. Real-Instrument Shoot Checklist

- [ ] **Apparatus:** Micrometer screw gauge (`0.01 mm»), constantan wire (~`0.48 mm» diameter), alcohol thermometer (`1 °C»), digital ammeter (`0.01 A»), `1 m» rule + wooden block (for quick visual comparison of all 4 uncertainty sources).
- [ ] **Lighting & Framing:** Macro lens angled slightly off-specular on chrome micrometer sleeve so engraved `0.5 mm» and `0.01 mm» marks read razor-sharp.
- [ ] **Safety & Zero-Error Check:** Verify closed micrometer reads `0.00 mm» before rolling; hold wire ends safely so thin wire cannot poke eyes.
