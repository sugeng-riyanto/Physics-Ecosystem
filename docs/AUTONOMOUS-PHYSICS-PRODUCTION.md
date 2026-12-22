# Autonomous Physics Ecosystem production

This runbook extends the [Production Playbook](PRODUCTION-PLAYBOOK.md) and [Cambridge Physics production SOP](CAMBRIDGE-PHYSICS-PRODUCTION-SOP.md). It is an operating guide, not an executable scheduler, approval token, or substitute for registered channel permissions.

## Daily operating loop

1. Read the current syllabus queue, production SOP, brand kit and release ledger. Reconcile the channel's actual public catalogue and existing Private uploads against lesson IDs and prerequisites. Preserve public URLs and companion QR codes. Select the earliest uncovered eligible objective in each curriculum pathway; use the approved slot and rate limit. Do not jump ahead to fill a slot unless the selected lesson is independently eligible.
2. Prepare the next lesson and its companion material in parallel with rendering. Verify syllabus edition, section, level, objectives, depth and assessment component. Use internal references and past papers to identify patterns; write original wording/data. Keep restricted source material private.
3. Plan title/3D hook, welcome, spoken prediction, four seconds of silence, 1–3 measurable objectives, concept instruction, application and conclusion. Use the appropriate colour variant. Show worked examples and command-word response depth, common errors and transfer. Prepare separate worksheet/teacher key; grayscale and phone checks are mandatory.
4. Produce narration from the approved Sugeng US Local profile per the applicable voice guide. Prefer a relaxed, conversational pace. Render the visual actions against measured voice cues, not a guessed timeline. Demonstrate real instruments where required; label simulations. A Private-only simulation permission is not Public permission.
5. Render 1920×1080, 30 fps with audible narration and English captions. Include correct title, thumbnail, descriptions/chapters, cards, end screen and quiz per the active playbook. Keep a versioned copy and calculate the final export SHA-256. Complete the [QC record](RELEASE-QC-RECORD.md) for that exact cut; retain editable sources and reproducible dependency/model hashes.
6. Stage the package via the existing restricted collaborative Drive workflow. Use the designated authenticated release connection and verified target channel. Do not share masters, credentials or teacher keys. Submit one upload request for an exact release ID, never a duplicate request when the first is ambiguous. Upload Private first; record the returned YouTube video ID and processing status.
7. Check the processed Private playback at 1080p, mobile readability, thumbnail, sound, subtitles, actual video ID and package version. Record real evidence. For scheduled autonomous releases, a registered approver must have authenticated owner authorization that covers the action and that exact QC-passed package, and the release gate must accept it. Standing owner direction can remove redundant conversation approvals where supported; it does not waive the Private QC, registered identity, channel connection, or exact-ID approval gate. If the gate requires owner action or real footage cannot be obtained, HOLD; do not invent an approval or QC result.
8. With all applicable checks passed, release the same video ID to the correct authorised channel and verify actual Public playback independently of the creator account. Record publish time, link, exact cut and approval receipt. Then update the student companion/QR, playlist and eligible follow-on assets. No release is counted until public playback is verified.
9. If a later review identifies an issue, log the correction with severity, affected objective, version and evidence; revise production source, and correct publication through normal authorised channel workflow. Do not silently delete, reupload, replace old QR links, or change a different public video.

## Release state machine

`DRAFT → SOURCE_VERIFIED → READY_TO_RENDER → RENDERED → QC_PASSED → PRIVATE_REQUESTED → PRIVATE_VERIFIED → PUBLIC_APPROVED → PUBLIC_VERIFIED`.

Any missing evidence or failed check → `HOLD`, with cause, next action and next check time. A timeout/uncertain upload stays `PRIVATE_REQUESTED` or `HOLD` until a receipt or Studio confirms state; never re-upload blindly. A changed cut returns to `RENDERED` for fresh QC. Do not mark a silent preview as narrated or a simulated experiment as actual footage.

## Cloud continuation

Use [Cloud production recovery](CLOUD-PRODUCTION-RECOVERY.md). At every durable checkpoint store only authorized media, sources and reproducibility metadata in appropriately restricted storage. Use the existing release ledger as the source of truth for actual publishing. If one item is held, continue the next independent production stage or a genuinely eligible backup without bypassing prerequisites. No PC should be necessary for cloud-capable stages; if a required physical capture or account access is unavailable, record that exact limitation.

At each scheduled run, report newly verified Public links, a meaningful production milestone, or a blocker requiring a decision. Do not count render starts, upload intents, or repeated unchanged checks as completed videos.
