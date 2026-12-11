# Cloud-first production | Physics Ecosystem

See [the production playbook](PRODUCTION-PLAYBOOK.md) for the full workflow. This supplement keeps video production independent of a Windows PC where possible.

## Production and release
- Run a 20-day production sprint. Aim for one verified lesson package per day; defer a lesson if source, science, narration, or rights are unresolved. Drafting, animations, worksheets and encoding can run on a CPU-based cloud workspace.
- Keep production days separate from the YouTube release calendar. Start the daily 06:00 WIB releases only when the first seven lessons have cleared final QA. A target in the spreadsheet is not a Studio booking.
- Track qualified public watch hours and subscribers in Studio → Earn. Production volume does not guarantee eligibility. Reference: [YouTube Partner Program](https://support.google.com/youtube/answer/72851).

## One lesson package
1. Record the syllabus section, observable goal, trustworthy sources and the difference between modelled and measured data.
2. Write the opening, main and conclusion. Move from a phenomenon to prediction, evidence, model, reasoning and a transferable conclusion.
3. Render original diagrams and deterministic simulations. Put units on axes; show assumptions and the limit of the model.
4. Produce an original student worksheet and separate restricted answer key with reasoning and marks.
5. Assemble narration, motion, captions and thumbnail from the exact cut. The approved personal models only; never fall back to generic TTS. Verify clip decode, caption timing, equations, listening clarity, and pacing. Disclose AI-assisted narration in the public description where used.
6. Keep working assets in owner-only storage; do not put voice references, model conditionals, credentials, private reviews, publisher PDFs or teacher keys in the public repository. If a cloud voice runner is not yet validated, queue the narration and complete the other stages. Do not claim a voice-offline workflow until both English and Indonesian tests succeed.

## Color and accessibility
Use a consistent visual structure, not the same palette for every episode. Motion: cobalt/amber; fluids: jade/amber; waves and optics: violet/rose; thermal: terracotta/teal; circuits: navy/gold. Keep a curve, object or quantity the same color throughout the explanation. Use direct labels, line styles and markers so color is not the only distinction. Check on mobile and in grayscale. Use 3D when spatial geometry is part of the concept, otherwise prefer clear 2D.

## Background music
Default to silence. For a lift at the opening or closing, use the repo's original procedural Lab Lift (CC0, no external samples), or a track whose CC0/public-domain dedication is verified and logged. Don't infer reuse rights from the words “free” or “royalty-free.” Record track name, original source and license in production notes. Keep music subordinate to speech, and mute it during calculations, key definitions, and thinking pauses.

## Reproduce the proof
```bash
python -m pip install numpy matplotlib
python tools/production/render_hydrostatics.py --theme fluids --output SF-11-Simulasi-Tekanan.mp4
ffmpeg -v error -xerror -i SF-11-Simulasi-Tekanan.mp4 -f null -
python tools/production/lab_lift_cc0.py intro.wav 5
```
The 12-second physics proof is intentionally silent. It is not the finished lesson. Two open containers with the same water have equal static pressure at equal depth; the graph represents modelled gauge pressure, not experimental readings. Source: [OpenStax University Physics, §14.1](https://openstax.org/books/university-physics-volume-1/pages/14-1-fluids-density-and-pressure).
