# Physics360 original experimental content pack (draft)
The four experiments are master content inputs for the existing Creator Studio, not a finished LMS or released course. `experiments.json` contains EN/ID title, hook, learning objective, apparatus, safety, procedure and check questions; technical modelling, table headings, uncertainty, assessment-level suggestions, virtual lab parameter specifications and video scene order are included. The proposed level crosswalk is not formal syllabus approval.

## Editions
- YouTube (16:9, 3–10 minutes): one hook, prediction, observation, scientific model, worked interpretation and one transfer challenge. Use common visual masters, adapt narration and terminology per language. Shorts derive from a reviewed clip.
- Teacher Slides: editable setup, safety, procedure, expected trends, teaching notes and separately controlled mark scheme.
- Student Slides: editable objective, labeled diagram, data table, prediction and formative questions. No unreleased answers.
- Print: A4 / grayscale-ready, vector diagrams, space for measured data and reflection; no sample data presented as authentic.
- Virtual lab: parameter bounds, unit labels, stated model assumptions, measured-vs-modelled separation, keyboard and mobile support.
- ScanGrade: original validated question set and rubric; no API writes until scoped sandbox approved.

## Visual and production policy
Use clean scientific line drawing as the master. Themes may use bright science, clean academic, dark mathematical, pastel, neon technology, blueprint, nature, cinematic space, retro, monochrome, lab fresh, and high contrast pop. Keep geometry, direction, variables, units and semantic labels stable; visual genre can vary (real experiments, narrative, whiteboard, mathematical animation, isometric, cutaway, slow motion, infographic). Never rely on colour alone.

Run `python3 physics360/creator-pilots/validate.py` from the repository root. This checks structural completeness, local SVG and ideal numerical examples; it does not substitute scientific review. SVGs are diagram drafts with English labels; bilingual label variants and rendered quality review are outstanding. A full voice track, Slides deck, print PDF, simulated interactive app and exam rubric remain next-stage artifacts.
