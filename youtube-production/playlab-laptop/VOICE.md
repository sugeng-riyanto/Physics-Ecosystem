# Move Sugeng US Local to a new Windows laptop

## What moves with you

There is one approved English voice: **Sugeng US Local**, with Math Ecosystem pacing as the default for Physics, Math and PlayLab. These three channel names use the same tested reference and voice engine, not three separate voice clones. Write the lesson in the channel's own style. Indonesian narration stays on its separate workflow; do not generate Indonesian with this English-only preset or substitute another narrator.

GitHub holds portable code only. Download the approved source recording from your **private Drive** into a folder outside this checkout. Keep the original file offline during voice rendering; do not commit it, upload it to a third-party voice service, or put it in a shared folder. The first setup fetches the original public model files, but the voice step runs locally once installed.

## Install once on each Windows laptop

1. Use an Ubuntu WSL terminal. Install Git, FFmpeg, and either Python 3.11 with its venv module or uv. Python inside WSL is independent of the Windows Python used for the video renderer.
2. Open this kit folder from WSL using its mounted Windows path. Run:
   ```bash
   bash sugeng-us-local.sh setup
   ```
3. Keep this device's WSL runtime on disk. The first install downloads model dependencies; check available storage and use a reliable connection. Use an absolute WSL directory in SUGENG_RUNTIME if you need a different local location.
4. Check a short sample on the new device before a full lesson. Open fields with private paths only in your own terminal:
   ```bash
   export SUGENG_REFERENCE="/mnt/c/Users/YOUR-NAME/Videos/Sugeng-Private/Sugeng-Approved-English-Casual.webm"
   bash sugeng-us-local.sh render playlab "/mnt/c/Users/YOUR-NAME/Videos/PlayLab/opening.txt" "/mnt/c/Users/YOUR-NAME/Videos/PlayLab/opening.wav"
   ```
   Use one short English cue per line, up to 45 words. Replace playlab with math or physics to label that job; these selectors retain the same approved pacing. Use an explicit silent interval in the video timeline for student thinking time. The renderer leaves an existing output untouched.

Use the approved WAV directly by changing opening_audio or closing_audio in cards.json to the matching filename. Complete the phone playback and audio/caption checks in README.md before sharing. This tool generates a local preview; it does not publish anything. If the required reference is unavailable, use an approved recording for the same lesson or wait; do not substitute a stock voice.

Public components: [Chatterbox source revision](https://github.com/resemble-ai/chatterbox/tree/ab55923c27757c90cfcc407baa57dc25a7d25217) and [official Nano checkpoints](https://huggingface.co/ResembleAI/chatterbox-nano).
