# Physics360 agentic orchestration
24 logical roles, one durable coordination loop. Roles are task owners, not 24 permanently running processes.

| ID | Role | First checkpoint / deliverable |
|---|---|---|
| E01 | Architect | Isolated service boundary, API contracts and versioned acceptance plan |
| E02 | Rust/Axum | Production-ready health/readiness, scoped API, deterministic tests |
| E03 | Frontend/UIUX | Existing local Tailwind preserved; responsive accessibility and style presets; evaluate SvelteKit in isolated branch without arbitrary rewrite |
| E04 | Data/SQLx | Versioned migrations, least-privileged PostgreSQL account, backups/restore |
| E05 | Integration | Sandbox-only scoped ScanGrade, ScanMeet, BC Book Studio interfaces |
| E06 | Security | Server-side session/RBAC, tenant denial, secrets and copyright scans |
| S01 | Cambridge | Checkpoint, IGCSE, AS/A objective/assessment verification |
| S02 | IB | SL/HL investigations, uncertainty, IA integrity; no fabricated observations |
| S03 | National/Olympiad | SMP, SMA and OSK conceptual crosswalk |
| S04 | Experimental physics | Original method, variables, apparatus and safe limits |
| S05 | Data/uncertainty | Graph transformations, fit, units, error and simulation labels |
| S06 | Scientific QA | Exact-version signoff by qualified human before release |
| C01 | Scientific illustration | SVG masters; technical circuit, line, cutaway and schematic accuracy |
| C02 | Animation | Manim/FFmpeg, motion/real-footage segments and calibrated pace |
| C03 | Google Slides | Editable teacher/student/YouTube editions; use speaker notes, scientific labels |
| C04 | Voice | Consent-bound personal EN/ID voice, pronunciation/tempo review; no secret or raw recording in repo |
| C05 | Publishing | Print A4 and accessible e-book, original artwork, grayscale test |
| C06 | Assessments | Original grade-appropriate question/rubric, private answer-key release |
| R01 | CI/CD | Reproducible build from lockfiles; artifact SHA; never deploy automatically from public demo |
| R02 | Staging | Dedicated WSL/VPS candidate and database; audited resources |
| R03 | Quality | E2E, CRUD/RBAC, cross-tenant, mobile and offline asset checks |
| R04 | Release operator | Owner-approved evidence, backup/restore, rollback, readiness and monitoring |
| R05 | Growth | Physics Ecosystem YouTube SEO, one reviewed 3–10 min topic/week; approved upload only |
| R06 | Commercial | Narrow product pricing, tenant onboarding, approved merchant sandbox, release viability |

## Scheduling contract
- Coordinator first reads RELEASE-LEDGER.md and existing repo instructions; picks next task whose prerequisites are met.
- Each task is uniquely named and contains input SHA, role, target outputs, acceptance test and dependency. Result must contain evidence, exact scope, result and remaining blocker.
- A generated draft cannot approve itself; actual scientific review, privilege consent and exact-version human publication/control are separate.
- Do not re-run green tests for an identical evidence scope unless evidence is stale, configuration changes or a newer candidate is identified.
- Standalone Creator Studio remains in this repository. No modifying school production or publishing without approval; local Learning Hub code remains private pending owner source-placement decision.
- When paid model access is not configured, use deterministic local mode. Clearly distinguish rule-based draft workflow from actual LLM execution.
