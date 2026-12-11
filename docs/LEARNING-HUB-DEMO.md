# Learning Hub (local demo)

- Creator Studio and its notes, voice masters, previews and OAuth stay on 18081. Learning Hub is a separate loopback application on 18084 with its own PostgreSQL cluster and database. This branch does not add a network-facing service.
- Public lane: syllabus catalog, released video embeds, and student-only worksheets. No answer keys, rosters, submissions, voice sources, or unpublished video are exposed.
- Classroom lane: students record evidence for their own enrolled assignment. Teachers grade only their class, against the same 27-point task. Review and marks are separate from self-reported activity. An edited answer requires fresh review. A teacher role can open the shared teacher answer key; it is loaded from an external private file at startup and is not in Git.
- The persona switch is only for synthetic local fixtures, not identity verification. Real classes need trusted sign-in, verified staff and pupil provisioning, selected classroom visibility, role checks at application/database layers, access and grade-change auditing, backup/restore, and a privacy/retention policy before any deployment. Do not forward this port or run this demo with real records.
- Near-term workflow: create a reviewed lesson snapshot keyed by syllabus ID, section, language and revision. Publish only the approved copy, with checked YouTube visibility and the student-facing worksheet. Keep the teacher key on the classroom lane. A protected review page and automated CMS publishing are future work; the demo catalog is curated in source.

## Run and verify
In WSL as a regular user, install Rust (see rust-toolchain.toml), PostgreSQL 14+, Python 3, Git and the build toolchain. From the repository root run `bash learning/start-local.sh`, then open http://127.0.0.1:18084 on the same Windows computer. The first build may need internet access to fetch dependencies. The PC and laptop run independent synthetic databases; this is not syncing customer data. A teacher key is optional: set PHYSICS_HUB_TEACHER_KEY to an absolute path to an authorized local HTML file outside the repo. Without a key the protected route returns 404. Test via `python3 learning/check-demo.py` only against the synthetic database. Student A1 and the A/B teachers used in this check are fake accounts.

## Syllabus catalog

English is the default interface and worksheet language. The syllabus browser reads
the same section IDs as Creator Studio. The full syllabus map is visible by default with collapsible programmes and topics. Ready to study links open the corresponding section. Check With a video or worksheet to show only published material. Section links use stable IDs.
Videos are labelled by spoken language and load only on user click. The
Cambridge IGCSE Momentum, Cambridge AS quantities, and Indonesian Grade XI
fluids packs each have PDF, DOCX, HTML, EPUB and flipbook. The AS lesson is linked
to two related syllabus sections; it is not two separate packs. Class tracking
and the protected 27-mark teacher key still apply only to the Momentum assignment.

After changing approved material, regenerate the static packs and allowlist:
`python3 learning/build-catalog.py`, then rebuild the Hub. Consumer endpoints
never accept arbitrary local paths.
