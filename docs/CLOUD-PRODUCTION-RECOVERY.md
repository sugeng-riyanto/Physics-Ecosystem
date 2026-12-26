# Cloud production and recovery

This checklist supports phone-first review and resilient production when a laptop is off. It complements the [autonomous production runbook](AUTONOMOUS-PHYSICS-PRODUCTION.md). Never store secrets, reference voice masters, private links or student/teacher data in GitHub.

## Reproducible environment

- Record cloud environment/tool versions and pin repository source revision, Python and dependencies. Verify actual imports and a short render; install only the required CPU/GPU dependencies. Do not equate a successful installation with a successful end-to-end lesson.
- For English voiceover, restore the approved Sugeng US Local profile using the maintained PlayLab voice guide and exact renderer/model revision. Check model lengths and trusted SHA-256 values before use. Keep the approved reference in restricted storage, fetch it only in the authorised workspace, and do not send it to external voice services. Do not substitute another synthetic voice without approval.
- Persist dependency manifests, verified source/checkpoint hashes, scene/cue files, captions, worksheets, renderer commands and outputs. Use a bounded resumable download for large public weights; verify each range/byte length, checkpoint progress, and validate the complete official hash after assembly. Never load a partial model.
- Confirm FFmpeg/ffprobe, font and drawing/render dependencies. Test a short intended-language cue and verify pronunciation, timing and sound. Run exact-cut QC on the complete export, not just a test sample.

## Restart protocol

1. Resume the latest verified lesson checkpoint and compare with current syllabus queue and release ledger. Keep pending upload identity unchanged.
2. Check which assets actually survive the restart; restore only missing items from restricted durable storage. Verify file sizes and hashes. Resume partial downloads from their verified offsets; do not discard a valid prefix.
3. Resume the next unfinished scene/voice cue, not the whole render. Save measured audio timing, retain the four-second hook pause and real-time measurements, and reassemble the exact version. Verify actual speech, captions and visual playback.
4. Reconcile existing upload request and receipt before a release action. If the release connection is unavailable or a request has no confirmed result, hold publishing, continue production, and do not send a duplicate.
5. Archive confirmed deliverables and editable source separately. Clean disposable cloud intermediates only when verified durable copies exist and they are no longer needed for an active render. Preserve original footage, voice masters, private keys, and public links.

## Decision log fields

Date/time, lesson ID, stage, exact revision/hash, verified checkpoint, missing component, recovery action, next check, and release state. Distinguish an environment that is available from an actual completed job. Never claim a scheduled or proposed job has already run.

## Release gate rejects valid QC evidence

If the scheduled publisher completes but no receipt appears, inspect its execution log before retrying. A validation rejection is not a failed upload; confirm the exact job is absent from Studio and no upload is pending before any retry.

- Compare the approval's SOP revision with the production version pinned by the publisher. Review the actual repository diff and accept only explicitly reviewed revisions. Do not relabel an older or newer release as compliant simply to satisfy a version check.
- If authentic, substantive QC evidence exceeds a configured text-length limit, reconcile that limit and documented record format. Keep the evidence intact, require nonempty/nonplaceholder evidence, and retain a bounded record size. Never turn off required QC, exact asset checksum, authorized reviewer, channel, marker, or receipt validation.
- Test with the existing authenticated marker and normal idempotent trigger. Confirm the exact video ID, source checksum, and Private receipt; do not replace the marker or submit another upload solely because a receipt was delayed. Continue the usual processed playback QC before changing visibility.
- A Private watch URL can be unavailable to someone signed into another account even when the upload succeeded. Offer the matching restricted Drive review file and verify the signed-in channel and exact processed YouTube video. Do not make a video Unlisted or Public just to bypass Private access; only release it after the established QC gate passes.
