# Cross-device render quality: Physics Ecosystem

## Same lesson, same source package

Use the same approved PDF/syllabus version, narration script, scene timing manifest, fonts, palette, charts, original visual assets, approved narration master and caption file on PC, laptop and cloud. Store authorized masters and per-job artifacts in Restricted Drive; keep raw voice samples and private model assets out of GitHub. Record SHA-256 for lesson inputs and output, tool versions and all publishing evidence. Treat render paths as interchangeable only after verification. Output bitstreams can differ when encoders differ; perceptual and timing quality must not.

For immediate consistency, synthesize the approved voice once per exact script version and reuse the **same approved audio** across devices (EN/ID tracks are separate). Do not regenerate the same voice per render by default. Fresh personal-voice generation remains a separate qualification: confirm model revision/reference, settings and language, and compare pronunciation, timbre, pauses and pace using the same script before enabling a new machine. Never substitute generic TTS. A fix to the script or narration invalidates the prior timing/approval and requires a new check.

## Technical fixture

Run `python3 docs/fixtures/physics-render-parity.py /tmp/physics-parity` under WSL/Linux with FFmpeg, FFprobe and libx264. Use a new scratch output directory. The fixture makes a 2-second non-voice animation with two color states, timed tones and two caption cues. It fails on a corrupt decode, unexpected video/audio/subtitle profile, missing frames, timing, color drift, or an incorrect cue/pause. It does not contain an owner voice or prove lesson sound quality. Capture `result.json`. Observed 12 Dec 2026: desktop WSL (FFmpeg 4.4.2) and cloud (7.1.6) each passed all six checks: 2.000 s, RGB delta ≤2, cue −14.97 dBFS. Laptop was offline, no claim of pass.

## Check every real output before scheduling

1. Full HD at 30 fps, H.264/yuv420p, AAC 48 kHz, exact deliverable duration (including think time), complete decode and captions matched to approved audio. Verify captions end before the video does; check language and no clipping.
2. Compare opening, teaching checkpoint and conclusion against the approved cut at the same timestamps. Verify force arrows, signs, data, equation units, contrast and phone legibility; no overlapping text or missing symbols.
3. Listen to the actual export for voice identity, clear diction, natural pauses, balanced backing audio and subtitle alignment. Independently review scientific content and worksheet with separate teacher key. A passing technical fixture or machine label does **not** waive exact-cut review.
4. If a device fails, use the verified route, keep its result out of the release queue and rerun after fixing the profile. Leave the release schedule and seven-video approval gate unchanged.
