# Physics Ecosystem | 3D Animation Kit

The starter is **a football projectile lesson**: physically calculated motion, a tracking shot, a held apex and full trajectory, timed overlays, and an annotated graph. No account, audio asset, or video generator is required for this path.

## Call this template again

In Physics Space or the production chat, say: **“Use the Physics 3D Animation Kit for [topic]. Give me a private preview first.”** For the same demo just run the commands below. Use a new output workspace when testing another setup; saved frame numbers are reused on restart.

## Install and render

- **Required:** Blender (tested 4.3.2/Cycles CPU), FFmpeg and FFprobe with H.264/libx264, Python 3 with Pillow, and DejaVu Sans. Use a Bash environment. On macOS or WSL, put Blender and FFmpeg on PATH; if needed set `DEJAVU_FONT_BASE` to the path prefix ending in `DejaVuSans` (without `.ttf`).
- **Optional:** Node/npm and Remotion for React overlays and a local editing timeline. Install its pinned dependencies with `npm ci`. This path needs a working Chromium runtime and local render server; that server was blocked in the tested cloud. Use the default FFmpeg path there.
- **Optional only for stylized intros:** [Higgsfield](https://higgsfield.ai/). It is not needed for the core simulation, does not validate physics, and should not receive private voice or files. Check availability and any credit use before generating.

```bash
cd youtube-production/physics-3d
python3 -m pip install -r requirements.txt
bash render-demo.sh --smoke       # one 3D still and equation cards
bash render-demo.sh               # full private 20-second 720p preview
bash render-demo.sh --frames-ready # reuse an existing complete 132-frame sequence
```

Output: `Football-Parabola-3D-Equations.mp4`. The demo intentionally has no narration. Nothing uploads to YouTube. Source is procedural; generated frames, renders, private narration, and account files stay out of Git.

## Physics and visual review

The demo uses 15 m s⁻¹ at 45°, g = 9.81 m s⁻², no drag, and equal launch/landing heights. The checks in `equations.py` verify the 5.73 m maximum rise and 22.94 m range; flight time is 2.16 s. Compare the chosen physics inputs in `field.py`, equation cards, and captions before reusing the scene. At the apex, vertical velocity is zero, horizontal velocity is about 10.61 m s⁻¹, and gravity still points down. Keep the live-action variant honest: this template starts the ball moving from a standstill; foot contact is a future visual refinement, not implemented.

For future episodes: **predict → observe → calculate → explain**. Show realistic scales, geometry, timing and shadow. Use a clean beauty shot first, then reveal arrows, values and equations for explanation. Keep the narration at a natural pace, cue the relevant visual to the spoken phrase, leave reading/think time, and review the exported video on a phone. Check each final unit, label the model assumptions, and keep release separate from rendering.

## Reuse queue (not rendered yet)

| Topic | First visual and concept checks |
| --- | --- |
| Earth and Moon | Show both objects moving about the barycenter. Mark any exaggeration of sizes/distance and separate orbital motion from illustrative camera motion. |
| Gravitational field | Compare the direction and size of `g = GM/r²` for different radii; separately label field strength (N kg⁻¹) and potential (J kg⁻¹). Add a readable graph. |
| Bohr hydrogen model | Show discrete energy levels and photon absorption/emission, with `ΔE = hf`. Label rings as a historical model, not observed electron tracks. |
| Physics for medicine | Start with ultrasound pulse–echo. Contrast outgoing pulse and returned echo, then show `d = ct/2` and why the factor of two is needed. Use fictional, non-clinical numbers; no diagnosis. |
| TEM (transmission electron microscopy) | Follow transmitted electrons through a thin sample, then connect contrast to a detector/image. Do not blend this with SEM surface imaging. |
| SEM (scanning electron microscopy) | Animate a raster-scanned beam and map a surface-sensitive secondary-electron signal to image pixels; contrast with the TEM path through the sample. |

## Visual references

See the [transcribed animation styles and camera moves](ANIMATION-REFERENCES.md) for shot planning. These are reference labels, not installed commands.
