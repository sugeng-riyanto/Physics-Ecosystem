# Creator Studio: render, review, publish

## Local workflow

1. Choose a syllabus section or type a topic and keep one Learning Goal. **Advanced** holds the level, Bloom, duration, audience and opener. Every topic shows a short depth guide; the full guide stays separate.
2. Optionally read a PDF, DOCX, Markdown file, PPTX or public Google Drive/Docs/Slides link. **Read text** extracts an excerpt; choose and edit what the draft should use. Files up to 10 MiB are read locally except for a deliberately requested public Drive download. The app saves only your selected excerpt, with the draft. No OCR or image extraction: scans and password-protected files need an editable text export. Private Google Drive files can be downloaded first and selected from disk.
3. **Generate video** saves the draft and starts the local render. The progress list follows draft preparation, speech, slides/thumbnail, MP4 encoding and media verification. The **Video generated and verified** checkbox is set only after the current cut has video and audio tracks and a valid thumbnail. **Save draft only** does not render.
4. Preview the MP4 inline. Download the video, thumbnail and WebVTT captions, or copy the generated title/description and hand off to YouTube Studio. The output is a slide-based preview with offline system TTS (not a cloned owner voice). Duration follows the supplied script; it is not padded to the planning preset. Caption timing is approximate. The render confirmation is technical, not a claim that the science, pronunciation, music or student comprehension were reviewed.
5. For a publishable cut, edit all three narration sections and regenerate. Review the exact cut, title, description, thumbnail, rights and audience classification. Select **Private** (default) or **Public**, explicitly set the audience classification, and confirm. Rendering, reading sources and previewing never upload anything.

A render can be reopened after refresh. If the draft is edited, the previous cut becomes stale. An upload receipt is kept separately, and an uncertain result requires checking Studio rather than blindly retrying. The current version does not edit existing uploads or auto-post future drafts.

## Local dependencies

On the dedicated Creator Studio Ubuntu/WSL distro:

```bash
sudo apt-get update
sudo apt-get install --no-install-recommends ffmpeg espeak-ng python3-pil fonts-dejavu-core poppler-utils
```

Render assets stay under the app user's private home directory, outside Git. The demo supports one media job at a time, a 40 MiB preview ceiling and at most 50 render folders. Do not expose the app outside loopback.

## Hubungkan YouTube Studio

The existing vidIQ API key does **not** configure uploads. Direct upload needs your own Google Cloud desktop OAuth client with YouTube Data API v3 enabled and authorization for the Physics Ecosystem channel. Keep the desktop client JSON in a private WSL location, never in Git or chat. From the checkout, under the user that runs Creator Studio:

```bash
python3 scripts/connect_youtube.py /path/to/private/google-desktop-client.json
```

Open the URL on the same computer, choose the correct channel, and finish the Google approval. The script checks that the authorized channel is Physics Ecosystem before storing the refresh credential locally. Do not share the OAuth URL or token. If the app reports the upload was denied or the outcome is uncertain, check [Studio](https://studio.youtube.com/channel/UCwWKL24pCVZB0EgMgQkN8vA). A failed thumbnail or visibility readback is reported separately from the video receipt.

References: [Google installed app OAuth](https://developers.google.com/identity/protocols/oauth2/native-app), [YouTube videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert), [thumbnails.set](https://developers.google.com/youtube/v3/docs/thumbnails/set).

## Three parts: introduction, main, closing

- **Introduction:** show the title, make the learning objective explicit, and open with a relevant question or demonstration. In your playback check, verify the first 30 seconds match what the title and thumbnail promised. Use YouTube's [intro retention](https://support.google.com/youtube/answer/9314415) after publication; do not confuse audience retention with mastery.
- **Main:** use a short bridge from the objective to a labelled visual or original data. Explain the reasoning, work one example, then invite a prediction or answer. Pause before the reveal. Use "how to check" for open tasks that have criteria rather than a unique numerical key. Retrieval practice in online lectures was tested by [Szpunar et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3631699/).
- **Closing:** answer the opening objective, correct one misconception, then point to a new situation in the worksheet. A guided case with no data intentionally asks the author to add the scientific conclusion instead of guessing an answer.
- **Pacing:** use short sentences and slower delivery at a question or takeaway, plus deliberate section transitions. [Mayer and Chandler](https://tecfa.unige.ch/tecfa/teaching/methodo/Mayer_Chandler01.pdf) tested learner-controlled chunks in narrated multimedia; [Guo et al.](https://juhokim.com/files/LAS2014-Engagement.pdf) studied MOOC viewing behaviour. Neither establishes a universal speaking rate for Physics Ecosystem. The local TTS settings are starting values only; listen with a target learner before approval. Actual speech timing drives the final MP4. If the three measured parts are long enough, the description includes three [YouTube chapters](https://support.google.com/youtube/answer/9884579); otherwise it does not present short beats as eligible chapters.
