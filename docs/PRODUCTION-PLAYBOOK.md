# Physics Ecosystem: Production Playbook and Lesson Catalogue

Originally updated on 11 December 2026. Start here to reproduce a physics lesson, a worked paper, or a practice worksheet. This guide describes production work outside Creator Studio's automatic previews. It does not change the app, publishing access, or deployment.

## Choose a production preset

| Lesson type | Preset | Deliverables |
| --- | --- | --- |
| Short concept lesson | `concept-short`: 5 minutes, one main goal | MP4, thumbnail, subtitles, and description |
| In-depth concept lesson | `concept-deep`: 10 minutes, one visual story, one worked calculation, and one transfer question | Video package, student worksheet, and separate answer key |
| Practical or multi-step process | `practical`: start with 15 minutes for method, data, uncertainty, and evaluation | Video and worksheet with evidence for assessment |
| Chapter summary | `chapter-deep`: use the duration in the brief; the Kinematics example runs 20 minutes | Video with chapters, student worksheet, and teacher key |
| Structured past-paper walkthrough | `past-paper-theory`: start with 35 minutes; work through questions in their original numbering and order | Video, chapters, and notes on misconceptions |
| Multiple-choice walkthrough | `past-paper-mcq`: start with 35 minutes; show choices, thinking time, and reasoning | Video, chapters, and Concept Lab where useful |

These are production presets, not official examination durations. Start from the learning goal and avoid filler. Use professional English for English-language chapters or papers, and default to Bahasa Indonesia for Kurikulum Nasional. A video can cover more than one Bloom process: write one main objective, then add only the skills the lesson actually checks. See the [syllabus map](SYLLABUS-MAP.md), [learning-depth guide](LEARNING-DEPTH.md), and [syllabus references](SYLLABUS-REFERENCES.md). Keep official command words separate from the teaching depth map.

Copy this sample brief to get started:

```text
Use the chapter-deep preset for AS Physics: Kinematics, in English, 20:00.
Use the PDF and Markdown sources. Check the numbers, equations, and diagrams against both.
Goal: learners can read motion graphs, select equations, and separate projectile components.
Use the owner's Professional narration with natural pauses. Prepare the video, thumbnail,
English subtitles, chapters and description, student worksheet, and separate teacher key.
Prepare the package for review. Do not upload or change visibility without release instructions.
```

## Production workflow

1. **Read the sources.** Record the syllabus, series and year, paper code, question number, and page when relevant. For a scan, render the page, run local OCR if needed, and check equations and diagram labels against the Markdown and page image. Verify OCR rather than treating it as the source of truth. Do not publish copyrighted pages, logos, full question papers, or mark schemes. Use paraphrases, original examples, and redrawn technical diagrams.
2. **Write the script.** Open with a question, a short preview, and the objective. In the main section, connect ideas, show calculations as you would on a board, use consistent notation, and pause before the answer. Close by answering the opening objective, correcting a misconception, and offering a transfer question or next lesson. Distinguish speed (*kelajuan*) from velocity (*kecepatan*), and explain signs in one-dimensional motion.
3. **Draw and animate what needs explaining.** Use line diagrams or technical schematics, one important change per step, and labels large enough to read on a phone. Colour can mark different roles; also use labels or shapes that work in grayscale. For motion graphs, synchronise trolley position, the time marker, the zero line, and the shaded area. In a projectile example, use the same clock for both objects.
4. **Record narration before the final render.** Use the owner's approved Professional recording or voice model, separately for English and Indonesian. Keep a natural pace with pauses between ideas. Check how numbers, units, and technical terms sound. The Kinematics example used a local narration engine, Python/Pillow for visuals, and FFmpeg for assembly. Creator Studio's built-in text-to-speech preview is not the final narration. See the [render and review guide](VIDEO-RENDER.md). If you use music, document its source and licence, keep it below the voice, and preserve thinking pauses.
5. **Prepare two practice files.** Give students the objective or task, questions, and working space without the answers. In the teacher key, show the method, result, units, reasoning, mark allocation, and valid alternatives. Map each question to a learning goal and a video chapter. Use A4 PDF for printing. Produce DOCX, responsive HTML, EPUB, or a flipbook if requested. Keep teacher keys out of the public student catalogue.
6. **Check the files before delivery.** Verify the final duration, playback from start to finish, audio levels, key narration passages, readable diagrams and thumbnail, subtitle order, and the match between description and chapters. Independently check calculations, signs, units, and answers. For publication, verify the audience setting and rights, upload to the correct channel, and check the URL and visibility. If the upload result is unclear, check Studio before trying again. This pilot does not require vidIQ.
7. **Record the release.** Note the lesson code and topic, language, actual duration, version, chapters, status (`draft`, `reviewed`, `public`), video URL once public, companion page, assets, and QA results. Keep private drafts separate from verified public URLs.

## Collaborative release gate (approved policy; enable only after a successful pilot)

1. **Submit.** Registered production members can push a versioned content package to the team's restricted staging area and request the matching channel's release workflow. GitHub write access by itself does not confer release authority. Keep the teacher key, source voice assets, and credentials outside the release package.
2. **Upload Private.** Validate the package against this playbook and the channel's pre-upload QC checklist. Record the SOP revision, package version, assets, requester, and target channel. Upload as **Private** only, then record the returned video ID. Never upload to a different channel or retry an ambiguous upload without checking Studio first.
3. **Review and approve Public.** A registered release approver, not necessarily ScanGrade, can approve after checking the processed **1080p** video on a phone, including playback, sound, captions, and thumbnail. Record the approver's authenticated identity, QC evidence, and exact video ID and package version. An edited package or a different video ID requires a new review. Do not treat a staging edit, shared link, unchecked template, or unverified identity as approval.
4. **Release and verify.** The designated channel connection, controlled by its owner, publishes the **same** reviewed video only after the approval gate passes. Scope Physics, Math, and PlayLab to their own channels; verify the account and resulting visibility, and record the final link. Update the public companion page and student resources only after publication is confirmed. Do not share a YouTube password or token with reviewers.

Keep automation in dry-run mode until eligible identities, folder access, and the channel connection have been verified. Run one Private-only pilot before permitting Public. Do not grant new channel access just to make an approval work.

## Published examples

| Lesson | Recorded status | Assets and reusable patterns |
| --- | --- | --- |
| IGCSE Physics 0625/42, May/June 2024 | [Revised public video](https://www.youtube.com/watch?v=fYiufOPJSDM) | A 35-minute theory walkthrough with numbered questions, a worked approach, and original diagrams without the Cambridge logo |
| IGCSE Physics 0625/22, May/June 2024 | [Public video](https://www.youtube.com/watch?v=l80t56EwJy0) and [Concept Lab](https://sugeng-riyanto.github.io/ASA-Summaries/physics-ecosystem/igcse/0625-22-mj-2024/) | 40 questions, a chapter per question, a countdown, two YouTube quizzes, and six web models. Pauses and graphics in the video are not interactive controls; learners can interact with the web models. |
| AS Physics Kinematics, English | [Public video](https://www.youtube.com/watch?v=fwzRsWCTnZE); teacher assets remain private | A 20:00 MP4, 12 chapters, 206 subtitle entries, five thinking pauses, a thumbnail, and a description. The A4 worksheet has six original questions, 40 marks, and a suggested time of 45 minutes. The separate teacher PDF includes reasoning, mark allocation, and chapter mapping. |

Match Kinematics practice to these chapters: 01:04 vectors; 02:35 speed and velocity; 05:53 signed area and graph gradient; 07:40 constant-acceleration equations; 09:19 braking; 11:02 free fall; 13:01 two-stage motion; 14:43 horizontal projectiles; 16:47 projectiles launched at an angle.

## Tool evaluation: Remotion and motion.md

- [Remotion](https://www.remotion.dev/) creates programmatic animation and video in React. Use its [Prompt Showcase](https://www.remotion.dev/prompts) for visual references. The showcase does not establish the accuracy of a physics example or how well it syncs with our narration.
- [motion.md](https://motion.md/) is a separate project documenting a Markdown/MDX-to-video workflow built on Remotion. A registry check of `motion.md@0.0.1` found a command-line executable and a Node ≥18 requirement, but its Voiceover component did not generate audio. It was not tested end to end or installed in Creator Studio. Do not confuse it with the [Motion web animation library](https://motion.dev/docs/quick-start).
- **Next test (not yet run):** Use a separate project to make a 15–30 second clip that synchronises a velocity–time graph with a trolley as it passes through v = 0 and reverses direction. Import the finished Professional narration. Check scene accuracy, label readability on a phone, timing, render output, and licensing before deciding whether to integrate it. Keep the existing Python/FFmpeg workflow until this test passes.

## What belongs in the public archive

The public repository holds guides, public sources, sample configurations, and release metadata approved for sharing. Do not upload raw recordings, voice masters, credentials, student data, exam scans, mark schemes, private worksheets or answer keys, or unpublished videos. Use separate private storage, verify access, and keep private links out of public documentation. Each future release needs its own decision on version and visibility.


## Production topics: concepts, relationships, and models

Use this map to organise playlists and storyboards without replacing the official syllabus. One asset can have several tags. A **concept** is an idea learners need to understand. A **law or relationship** makes a testable prediction. A **principle or model** explains a pattern and where it applies. Use the most accurate label, such as mathematical relationship where appropriate.

| Area | Concept | Law or relationship | Visual model |
| --- | --- | --- | --- |
| Mechanics | Motion, force, momentum | Newton's laws | Synchronise trolleys and their graphs. Momentum is conserved when external impulse is negligible. |
| Thermal Physics | Temperature, heating, internal energy | First law of thermodynamics | Use a piston to show energy transfers into and out of the system. Define the sign convention for work. |
| Light / Optics | Refraction, reflection, images | Snell's law | Show rays and the normal. Measure angles from the normal, not the surface. |
| Waves | Amplitude, frequency, phase | v = fλ | Show two pulses meeting. Superposition applies in the linear model. |
| Electricity | Current, potential difference, resistance | Ohm's law for ohmic components under constant conditions | Use steady current in a circuit and show charge conservation at a junction. |
| Magnetism & Electromagnetism | Field, flux, induction | Faraday's law and Lenz's rule for direction | Move a magnet into and out of a coil. Link the meter reading to the change in flux. |
| Atomic & Nuclear | Isotopes, decay, half-life | Exponential decay | Compare small and large populations against the expected curve. Individual decay events are random. |
| Space Physics | Gravitation, orbits, redshift | Newtonian gravitation and Kepler's laws | Show orbiting as continuous free fall and distinguish velocity from acceleration. |
| Modern Physics (cross-topic tag) | Photons, spectra, probability, relativity | Choose a relationship that fits the model: E = hf, energy-level differences, or relativistic transformations | Start from a reading, spectrum, detector event, or clock. Do not present classical pictures as literal quantum behaviour. |

## Visual standards: start with what can be measured

- **Real demonstration → model overlay → equation → transfer question.** Highlight one change per scene. Use a fixed camera, a known frame rate, and a scale in the plane of motion. Label slow motion and distinguish simulation time from playback time.
- **One clock for every representation.** Calculate coordinates, arrows, graph markers, and the timer from the same time source. Use Motion for labels and transitions if useful. Do not add easing to physical coordinates unless the model predicts it. Check several frames by hand, one boundary condition, and one changed condition.
- **Distinguish footage, simulation, and prediction.** Label each and state assumptions. If two balls start at the same height and air resistance is neglected, both fall about 1.23 m in 0.50 s; the ball with a horizontal velocity of 6 m/s also travels 3.00 m horizontally. See [OpenStax's strobe photograph and model](https://openstax.org/books/university-physics-volume-1/pages/4-1-displacement-and-velocity-vectors).
- **Give viewers time to think.** Sequence prediction, evidence, and explanation. Align spoken explanations with labels, add chapters, and invite viewers to pause for harder questions. See the [Mayer segmenting principle](https://www.cambridge.org/core/books/abs/multimedia-learning/segmenting-principle/37240877DDA0362355ADB39936027982).

### Canvas pencil and exponent legibility (required QC)

- **Make the exponent clearly raised.** Keep the base on the writing line. Raise the entire exponent, including its minus sign, and keep it large and dark enough to read on a phone. Place it immediately after its base, with enough clearance to avoid touching the base or the next symbol. If it can be read as subtraction, enlarge or reposition it.
- **Keep symbols distinct.** Use upright unit symbols and spaces between unit factors: **20 m s⁻¹**, **9.81 m s⁻²** and **12 N m⁻¹**. Check superscript 1 versus 2, minus (−) versus a dash, × versus the variable x, and the detached dot of a question mark. Do not rely on colour for the distinction.
- **Write with deliberate strokes.** Trace each glyph with firm, continuous strokes. Lift and reposition the pencil between separate strokes, including when moving up to the exponent. Match the writing to the spoken explanation, and hold the completed result long enough to read.
- **Pass/fail before release.** On the exported video at normal phone size, read each base, exponent and sign without zooming. Check the matching worksheet in grayscale at print size. If either fails, fix the layout and check the export again. Match notation across video, worksheet and teacher key.

### Modern Physics references

| Topic | Suggested scene | Scientific reference |
| --- | --- | --- |
| Photoelectric effect | Change intensity at a fixed frequency, then change frequency. Distinguish current from maximum kinetic energy. | [OpenStax](https://openstax.org/books/university-physics-volume-3/pages/6-2-photoelectric-effect) · [PhET](https://phet.colorado.edu/oc/simulations/photoelectric-effect) |
| Hydrogen spectrum | Connect spectral lines to energy differences. Arrows in the energy-level diagram do not represent electron orbits. | [PhET: Models of the Hydrogen Atom](https://phet.colorado.edu/en/simulations/models-of-the-hydrogen-atom) |
| Quantum double slit | Show individual detector events building a pattern. Label sampled points as simulated and do not draw a definite electron path. | [Bach et al.'s electron experiment](https://iopscience.iop.org/article/10.1088/1367-2630/15/3/033018) |
| Radioactivity | Show raw counts, background, and corrected results. Compare small and large samples against the expected curve. Use clearly labelled synthetic data rather than radioactive sources for home video production. | [OpenStax: Radioactive Decay](https://openstax.org/books/university-physics-volume-3/pages/10-3-radioactive-decay) |
| Special relativity | Compare two frames with a light clock and label the same two events in both. | [OpenStax: Time Dilation](https://openstax.org/books/university-physics-volume-3/pages/5-3-time-dilation) |

Storytelling references: [Veritasium: start with an experiment](https://www.youtube.com/watch?v=GzbKb59my3U), [MinutePhysics: spacetime diagrams](https://www.youtube.com/watch?v=hTxWAQGgeQw), and [Cognito: half-life graphs and practice](https://www.youtube.com/watch?v=wvgT52mwM3Y). Learn from their visual and teaching methods, and use our own diagrams and narration.

### Manim and production tools

- [3b1b/manim](https://github.com/3b1b/manim) is the engine used by 3Blue1Brown. [Manim Community](https://github.com/ManimCommunity/manim/) is the community-maintained fork. Their APIs and examples are not always interchangeable. For learning and new prototypes, use Community Edition and its matching documentation, as [3Blue1Brown recommends](https://www.3blue1brown.com/about/).
- **Optional for the core production workflow.** Test a short Manim scene first, such as highlighting the background rate on a decay graph, and compare it with the same storyboard. Check equations, phone readability, duration, and reproducibility. Keep the existing workflow when it already meets the lesson's needs. For a hands-on example, see the [YouTube Production Starter](../youtube-production/README.md).
- **Production does not require Codex.** Python/Pillow, local narration, and FFmpeg are a working route. Motion 15.0.2 and Motion AI Kit 14.5.0 were tested separately in the cloud. Motion interpolation passed. The MCP connection was not tested and is not needed for rendering. Keep personal configuration and credentials out of the repository.


## Cross-channel SOP: opening visual, objectives, and narrated closing

Applies to all Ecosystem video channels, including Physics, Math, and PlayLab. Keep each channel's own visual identity and follow its syllabus or skill sequence. This SOP does not change voice approvals or release authority.

1. **Start with a relevant visual.** Open on the title and a real shot or accurate 3D scene that represents the main learning objective. Use a clean diagram where it explains the idea better. The visual should give students something to reason about, not merely decorate the title. Keep it readable on a phone and label simulations if they could be mistaken for footage.
2. **Welcome, ask, and wait.** Show the opening question in large, high-contrast text and read it aloud. After the question, allow four full seconds without narration or revealing the answer. Then bridge into the lesson with “Today we'll …”. Show and read each objective in turn, with one to two seconds between objectives and about three seconds on the complete list before the main lesson.
3. **Connect each idea to the next.** Close each section with a takeaway and introduce the reason for the next section. Time graphics, pencil strokes, equations, and captions to the narration. Keep the notation, units, and example values consistent with the matching worksheet. Leave voice and music out of any moment when students are meant to listen to a demonstration.
4. **Return to the opening visual.** Use it again or visibly transform it to answer the opening question. Narrate the reason, not just the answer, and recap what students can now do against the stated objectives. Offer a fresh question or a next step before closing. New or replaced endings need matched narration and captions, not a silent added slide.
5. **Check the exact export on a phone.** Verify the visual and question are legible, the thinking pause is intact, objectives are readable, and the closing narration and captions match the answer. Example: a track and stopwatch introduce “Speed = distance × time?”; the same objects return to show why m·s is not m s⁻¹. Record the 1080p Private review and use the existing release gate for that exact version. Keep teacher keys and source recordings private.


## Cross-format SOP and QC: concept bridging and coherent learning sequence

Effective 30 December 2026. Required for Checkpoint Science, Cambridge IGCSE, AS & A Level, and other Physics Ecosystem curricula; apply to video and Shorts, book chapters, worksheets, student slides and teacher materials. Preserve the existing opening, main lesson and closing standards.

- **Bridge before each new concept, case or demonstration.** Briefly recall what the learner just established, explain why it is not yet sufficient or what new question it raises, and introduce the next idea as the logical response. Use a connecting sentence or visual, then a clear prediction or inquiry. Do not abruptly switch topics or rely on a transition animation alone.
- **Carry the thread forward.** Retain a familiar object, notation, data set or diagram only when scientifically appropriate; explicitly distinguish a new setup, changed assumptions or counterexample. Move from observation to mechanism, equation/derivation, meaningful evidence and application; explain limitations and connect results back to the objective. For a new topic, activate the relevant prior knowledge without assuming an unrelated prerequisite.
- **Transfer rather than repeat.** For example, after a balanced central pivot, ask what happens if the pivot moves; after an end pivot, ask how two supports share the load; then connect the same principle to a wall-mounted sign and perpendicular moment arm. Use a new prediction and rationale, not recycled questions or premature answers.
- **Apply the same pedagogy in print and slides.** Add brief transitional text, a linking prompt or a recap box between subtopics; align question progression with the explanation and student worksheet, and keep teacher reasoning and marking separate. Opening and conclusion explicitly connect to prior knowledge and subsequent learning.
- **QC evidence required:** in the planning storyboard/script, record previous concept, bridging line/prompt, next objective and any changed assumptions for every major transition. Check the actual final render/page sequence (not merely the script); verify spoken and visual continuity, no abrupt unexplained cut, appropriate thinking time, scientifically accurate links, and no duplicate assessment. For videos, keep the canonical horizontal objectives layout, natural pencil progression, clean instrument labels and unobstructed caption-safe lower area. Mark HOLD if a required transition is missing or contradicts the model. Correct the exact affected scope before the normal independent scientific, technical, mobile and release gates. This addition applies alongside all existing SOP/QC; it does not waive rights, approval, accessibility or publication checks.


## Cross-channel SOP: organic growth and monetization readiness

Effective 23 December 2026 for Physics, Math and PlayLab. Growth supports the lesson: it never replaces curriculum alignment, original teaching or the existing release QC.

| Tool / role | Before production | After publication |
| --- | --- | --- |
| vidIQ (growth analyst and SEO support) | Verify channel; discover relevant search intent, keywords, title and thumbnail ideas, and use free script preparation. Select trends only if they match the lesson objective. | Compare like-for-like CTR, watch time, retention and subscriber conversion when sufficient data exist; recommend one test and record results. Do not substitute an AI score for actual results. |
| YouTube Studio (release and eligibility authority) | Verify exact video, correct channel/audience, disclosure, rights, 1080p/audio/captions, private review and existing release gate. | Confirm public playback, chapters, card, quiz, end screen and related lesson when supported; use Insights and Earn as the source of record. |
| Google Trends (free demand research) | Compare YouTube Search topics within the same country and date range; interpret scores as relative interest, not searches or views. Validate against the syllabus or skill roadmap. | Revisit topic and geography hypotheses using observed data, not assumptions. |
| Python / NumPy / SymPy; Manim, Blender or Motion Canvas; Roblox Studio | Verify calculations and use original, accurate visuals or native playtest footage with appropriate rights and disclosure. | Preserve source and version evidence; independently check rendering, audio and captions with FFmpeg/ffprobe, worksheet and QR decoding (ZXing), signed-out student access and restricted teacher key. |
| Sheets, Drive and GitHub (private production evidence and versioned SOP) | Record lesson ID, scope, original contribution, source licences, QC and asset hashes. | Update verified release link and private growth/eligibility tracker; retain approved public versions and preserve private assets. |

### Monetization quality gate

- Every episode must teach a distinct objective with substantive original explanations, worked reasoning, relevant visual demonstrations and an original transfer task or practice question. Generic mass-produced or interchangeable template content, readings of copied text, misleading packaging and minimally transformed reused clips are not acceptable. A consistent channel introduction and design are fine when the substance differs. Clearly disclose realistic altered or synthetic material when required; retain licences and related attribution.
- Check the current [YouTube channel monetization policies](https://support.google.com/youtube/answer/1311392), no active Community Guidelines strikes, correct audience designation, appropriate rights and accurate metadata. Do not change audience merely to enable features. No purchased engagement or traffic.
- Monitor each channel separately using the official Studio Earn metrics, not ordinary Analytics watch time. In eligible Indonesia, the [expanded YPP](https://support.google.com/youtube/answer/13429240) permits earlier features at 500 subscribers, three public uploads in 90 days and either 3,000 qualified public long-form watch hours in 12 months or 3 million qualified Shorts views in 90 days. [Full ad-revenue eligibility through 31 January 2027](https://support.google.com/youtube/answer/72851) requires 1,000 subscribers and either 4,000 qualified long-form hours in 365 days or 10 million qualified Shorts views in 90 days. **From 1 February 2027, new applicants must meet 1,000 subscribers plus either 8,000 qualified watch hours in 365 days or 20 million qualified Shorts views in 90 days.** Plan now for the higher thresholds; early fan-funding entry is unchanged. New entry thresholds do not affect existing YPP status. See the [official upcoming changes](https://support.google.com/youtube/answer/12843009). Private, unlisted, deleted, paid-campaign and Shorts-feed watch hours do not qualify for the long-form watch-hour route.
- Verify eligible country, two-step verification, advanced features and AdSense readiness before applying; YouTube reviews the whole channel, so reaching a threshold is not approval. Recheck the official criteria at application time. Long-form teaching is the primary watch-hour strategy; standalone Shorts can guide viewers to the relevant full lesson.
- Routine checks use free tools. Spend existing vidIQ credits only for a concrete authorized decision and keep a cost log; do not request tokens, purchase credits or upgrade when depleted. vidIQ never grants publication authority or certifies monetization. Record HOLD when an objective, rights or QC gate fails, even if predicted engagement is high.

- From 1 February 2027, the YPP activity criteria include any one of 1,000 qualifying hours/365 days, 1 million qualifying Shorts views/90 days, two long-form uploads/90 days or five Shorts/90 days. Monthly Shorts revenue share requires 10 million qualifying Shorts views/90 days; falling short does not remove YPP membership or other earnings. Existing monetizing creators should review relevant updated terms before 31 January 2027. Do not accept legal agreements or submit applications without owner approval.
- Watch-hour growth plan: 8,000 ÷ 365 ≈ 21.92 qualified hours each day per channel as a planning average. Prioritize the best-performing authentic learning topics, a connected sequence of high-quality public lessons, original standalone Shorts that lead to their full lessons, and optional real question-and-answer livestreams archived publicly with consent. Use weekly analytics comparisons and change one packaging variable at a time. Never accelerate a release by skipping QC, adding filler, or soliciting artificial playback.

## Graph-drawing SOP and QC: transparent 30 cm ruler and natural reasoning bridge (30 Dec 2026)

Applies across Checkpoint, IGCSE, AS and A Level and all relevant video, slide, worksheet and book teaching demonstrations. For a straight line of best fit, show a real transparent 30 cm metric ruler (or a clearly labelled, physically plausible transparent 30 cm model reproducing the actual 0–30 cm/1 mm scale when it is animated), visibly long enough to span the entire intended fitted segment. Actual recognition photographs must have verified rights, source and scale; never describe a simulated instrument or reading as real. The long straight edge must align with the intended fit on the graph, not merely decorate the frame. Students must be able to see the plotted crosses and grid through the ruler. Use natural pencil canvas movement with the tip tracing the straight edge, then lift/remove the ruler so the completed line, axes, units, legend and gradient triangle are unobstructed. Do not use a ruler to join points dot-to-dot or to draw a smooth fitted curve. The ruler's metric markings measure the physical paper; graph coordinates and gradient come from the plotted axis scales, not centimetres on the ruler. Preserve exact original points, appropriate unforced fit, blank predict/plot hold, two off-raw fit points spanning more than half the observed horizontal range, and a large triangle beneath the fit where appropriate. Keep a genuine distinction between rounded graphical estimates and exact calculated regression values. Before each transition, say naturally what was just observed, why the next method follows and what the learner should predict or test: data crosses → evidence of a trend → why/how to position the transparent ruler → draw and remove → why gradient or subsequent comparison is useful. This is conceptual coherence, not a transition effect. QC inspect the actual encoded ruler position, 0–30 scale, transparency, pencil tip contact, full fit and graph after ruler removal at phone and grayscale sizes, plus narration/CC timing and no premature answer. Apply all earlier SOP/QC and release gates. Correct affected source versions without duplicating or silently republishing existing native IDs.

## Graph geometry SOP and QC: minimum 6 × 8 major grid (31 Dec 2026)

Apply to every relevant student/teacher graph in videos, worksheets, slides, books and interactive simulations. Use at least six major squares horizontally (x) and eight vertically (y), each subdivided into exactly ten equal minor intervals per axis. Major cells must be square in the rendered/printed graph: use identical pixel or physical spacing for x and y grid cells; preserve aspect ratio during compositing, print layout, resizing and mobile zoom. Axis numerical scales may differ, but select sensible easily read increments and a range that uses the plotting area well without clipping data or uncertainty bars. Place the x-axis labels below the plot, y-axis labels on the left, with quantity and unit; show a readable legend where needed. Keep the plot large enough to read on phones and in grayscale, not flattened or stretched. A straight-line fit uses the approved transparent 30 cm ruler and natural pencil tracing; a smooth curve is drawn freehand, not dot-to-dot. Plot/model data must remain exact and correctly labelled; use off-raw fit points spanning >50% of the observed horizontal range for a gradient triangle underneath the fit, as applicable. Verify actual final frames/pages (including blank, plotted, ruler, reveal and gradient states), count major/minor intervals and measure pixel/physical cell aspect ratio; audit labels, clipping and clear space. Any graph failing this geometry is HOLD until corrected and independently rechecked; no automatic public release or book QR before all existing QC gates. This is the Physics Ecosystem Cambridge-style production minimum, not a claim that every official Cambridge graph has identical dimensions.
