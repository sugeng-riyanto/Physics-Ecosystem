# Physics Ecosystem production team

One coordinator owns the daily sprint; specialist roles hand off artifacts, not conversation history. The roles are work assignments, not seven independently scheduled bots. Parallelize only work that does not depend on unfinished input. No role may silently change another role's frozen output.

| Role | Owns and hands off | Can start when |
| --- | --- | --- |
| Coordinator | Allocates the day's lesson IDs, reconciles the production and release queues, assigns a single owner per stage, resolves blockers and records decisions. | On daily wake or a user request. |
| Curriculum and Sources | Verifies official syllabus/edition, learning goal, rights, approved reference and math/science assumptions. Saves source revisions and open questions. | From the Drive inbox or queue. |
| Script and Pedagogy | Opening, measurable goal, prediction, concept/model, evidence, worked steps, misconception and transfer. Freezes script and scene/timer cues. | After confirmed objectives; can sketch while sources are being checked, but not freeze an unverified result. |
| Classroom Materials | Makes the worksheet and separate restricted teacher key, with reasoning, marking and objective-to-question mapping. | In parallel with scripting once goal and source scope are clear; reconcile against final script. |
| Simulation and Visuals | Models variables, units and labels in 2D/3D where justified, mobile-safe charts and simulation assets. Signs off only accurate, readable evidence. | Alongside worksheet and drafting using reviewed equations; then align to frozen cues. |
| Voice and Render | Uses exact owner-approved EN/ID narration, freezes audio and captions, and renders from the manifest on qualified PC/laptop/cloud. Emits immutable preview and technical report. | Animation proof can render early; final-cut assembly waits for matching approved audio, cue times and scene assets. |
| QA and Release | Independently reviews rendered science, playback, narration, subtitles and worksheet, then checks scheduling authorization and YouTube Studio evidence. Only this role can mark final QA, Scheduled or Public verified. | Exact preview and classroom materials exist. Existing first-seven QA and owner approvals still apply. |

## Book-linked episodes

For book projects, follow the [book companion workflow](BOOK-COMPANIONS.md). The shared input is the manuscript chapter/version and its learning objectives. Classroom Materials and Video Production must map their outputs to the same chapter objectives. QA reviews manuscript ↔ exact video ↔ student worksheet ↔ separate teacher key before the book receives a verified public link or QR.

## Memory that survives a machine or chat

- GitHub: generic role handoffs, [intake/quality gate](ON-DEMAND-VIDEO-INTAKE.md), [cloud renderer](CLOUD-DRIVE-RENDERING.md), [cross-device tests](RENDER-PARITY.md) and [faceless strategy](FACELESS-YOUTUBE-STRATEGY.md). No private voice, books, pupil data or credentials.
- Restricted Drive Production: `<lesson_id>.<revision>.handoff.json` and exact assets. Google Sheets Release Queue is the status index; use the 20-Day Production Sprint for the daily allocation. Do not infer completion from a file name or planned date.
- Save source edition and identifiers, latest stage, assigned role, immutable artifact IDs/hashes and where they can be accessed, human approvals with exact cut/hash, blockers, next action and last verified time. A local-only pointer is recorded honestly, not advertised as available in cloud. Use `null` or `pending` for unverified fields, never invent checks. Do not record private key or voice model credentials.
- The coordinator claims work unique to `lesson_id + revision + stage + input hash`. Before retrying, inspect manifest, Drive and (for upload) Studio. Only one writer owns a stage. Verify destination/hash/access before committing the handoff, and write the queue state last. Content changes create a new revision and invalidate dependent approvals. Resume from the last verified output.

## Automation and release

Existing daily wake begins at 07:00 WIB, follows the production sprint, and reads the shared records first. It advances the available stages, even if another episode is waiting for approval; it must name the concrete blocker and never lower the gate. Use the approved personal voice only; keep voice pending if an approved renderer is unavailable. Previews are Restricted. A passed technical fixture is not a passed lesson. Mark `Scheduled` only with Studio readback of YouTube video ID, visibility and date/time, matching 06:00 WIB release plan. Mark `Public verified` only after the public link is confirmed. No duplicate render/publication, and no changes to another product's services.

## Current priority: finish one classroom-ready chapter before scaling

Use [the master map](ECOSYSTEM-MASTER.md), [assessment profiles](ASSESSMENT-BY-SYLLABUS.md), and [assessment cadence](ASSESSMENT-CADENCE.md) together. For the first integrated pilot, use AS Level Chapter 1 (Physical Quantities, Measurement Techniques & Experimental Skills). Link one measurable syllabus objective from book section to exact video timecode, worksheet/test item and a separate reasoned teacher key. Test one diagnostic → unit test → comparable retake with synthetic learners. Verify teacher correction and publication, that students only see their own published feedback, and that school reporting distinguishes missing evidence from low attainment. Do not expand this integrated LMS pilot to more chapters or market it to schools before the end-to-end result is verified. Record blockers, scope, and evidence instead of calling a template or an isolated demo ready.

Keep the scheduled 07:00 WIB video production running independently. Do not pause today's lesson prep while an LMS check or approval is pending; do not move any release date or bypass the existing YouTube QA/scheduling gate. A paused/offline machine cannot be reported as continuous operation.
