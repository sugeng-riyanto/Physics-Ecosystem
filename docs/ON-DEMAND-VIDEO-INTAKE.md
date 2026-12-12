# On-demand Physics Ecosystem video intake

Run requested episodes alongside the regular syllabus queue. Use a unique lesson ID and an immutable source version. An on-demand request starts preparation; it does not displace a scheduled episode or authorize publishing sooner.

| Intake field | Default if omitted |
| --- | --- |
| Syllabus, edition, topic, and intended level | Derive from the supplied source, then verify the official scope; flag uncertainty before recording |
| Language and duration | Use the syllabus language; 5–6 min for one concept, 10 min for a worked investigation, longer for past-paper discussion |
| Sources | Owner-supplied PDF/MD/slides plus verified syllabus; IGCSE uses authorized MCE, OUP, CUP or Hodder references, with Save My Exams only for presentation inspiration |
| Audience and use | Mobile-first lesson and classroom-ready worksheet; private preview first |
| Narration | Approved owner voice only when available, with natural pauses and no generic voice substitution |
| Publication target | Physics Ecosystem; preserve the standing release queue, 06:00 WIB target and launch gates |

## Curriculum-specific templates

For SMP episodes that combine Cambridge Lower Secondary Science (Checkpoint) and IPA Kurikulum Nasional, use the [Checkpoint × IPA production prompt](CHECKPOINT-IPA-VIDEO-PROMPT.md) before drafting. It also applies to dual-curriculum episodes in the regular syllabus queue. Keep official curriculum overlap separate from optional enrichment; do not force alignment.

## Default quality standard for every YouTube episode

Apply the [faceless YouTube strategy](FACELESS-YOUTUBE-STRATEGY.md) alongside this checklist for both on-demand and scheduled episodes. Start with a visible phenomenon that delivers the title and thumbnail promise. Build from prediction to evidence and explanation before the transfer question. Use the approved personal voice at a natural pace, with real thinking time and captions synced to the final audio.

Before marking a cut ready, play the actual export. Check that scientific models, signs, scales and units agree with the narration; diagrams and captions are readable on a phone; and the worksheet and its separate answer key assess the stated objectives. If a check fails, keep the cut in preview and fix it before scheduling. When enough analytics are available, use comparable retention and traffic-source data to improve future cuts, without lowering the quality gate.

## Visual theme follows the physics

Vary looks between episodes; keep colors meaningful and consistent within each lesson. Pick one main palette from the scientific model and use the same semantic labels in the companion lab. Use direct labels, dashed lines or distinct shapes as well as color; check the graph and caption at phone size and greyscale. These are starting points, not fixed genre rules:

| Topic | Recommended direction | What the palette should make clear |
| --- | --- | --- |
| Measurement and graphs | Light Lab: paper white, navy ink, teal and orange accents | Read axes, compare scales, distinguish a model from measurements; reserve orange for a highlighted point or anomaly. |
| Mechanics and energy | Clear Motion: bright cool background, navy lines, cobalt and coral vectors | Distinguish direction and changing quantities; keep the same label and color for each tracked quantity. |
| Optics and waves | Modern Dark: navy/slate, amber or cyan, pale dashed guides | Keep the ray or wave visible; label normal, incident/refracted rays or phase explicitly. |
| Thermal physics and fluids | Deep teal and warm copper, or a light variation for data tables | Indicate warm/cool only where the color scale is explained; use visible labels for pressure, depth and direction. |

Keep the channel identity through consistent type, layout and thumbnails; do not change palette mid-explanation just for variety. Verify accessible contrast before locking the visual cut.

## Production checklist

1. Verify source, copyright, goal, numbers and assumptions. Write an original example and an independently checked answer.
2. Keep three sections: title and measurable objectives; main phenomenon → model → reasoning → evidence; closing that answers the objectives.
3. Produce a visual proof early. Use equation-driven Python/Manim/Matplotlib for video and a lightweight HTML/SVG companion when sliders or in-page feedback help. Use one set of model parameters for both. YouTube-native quiz optional; no fake clickable motion graphics.
4. Produce captions from the exact narration, an original thumbnail, worksheet and separate restricted teacher key. Keep teacher keys and private voice samples out of GitHub and public materials.
5. Verify exact render, timing, equations, audio, and readable frames on a phone before sharing a restricted preview. Schedule only under the approved release queue; if a slot is not ready, leave it unchanged rather than publishing a draft.

Avoid duplicate renders: keep the exact inputs, audio cues and rendered artifact hash linked to the same lesson ID. The queue can continue while a requested episode renders or another awaits review.
