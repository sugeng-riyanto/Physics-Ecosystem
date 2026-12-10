# Working in Physics Ecosystem

- This repository owns Creator Studio only. Do not operate on ScanGrade or ScanMeet.
- Read README.md and docs/CREATOR-AGENTS.md before making changes. Keep local demos runnable without external accounts or paid credentials.
- Compilation: `npm ci --ignore-scripts && npm run css:build`, then `cargo fmt --check && cargo test --locked`. PostgreSQL tests may use only a designated disposable test database.
- Use local CSS, English and Indonesian content, mobile-first layouts, text escaping, labeled keyboard controls and visible feedback.
- Analytics output must identify source and time window. Synthetic data must never be shown as live performance. Do not scrape private data or manufacture trends.
- Do not log/commit tokens, voice samples, or customer information. Do not add public deployment or live publication without owner approval.
- Separate generation, review, and publication. Neither rules nor model output constitutes owner approval. Preserve a distinct, exact-version, human publication control.
