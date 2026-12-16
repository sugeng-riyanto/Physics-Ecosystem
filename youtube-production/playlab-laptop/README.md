# PlayLab laptop render kit

Record the game on your own laptop. Use this kit to add a PlayLab opening, a learning recap, and a subscribe message, then render a 1080p/30 FPS review MP4. The kit does not capture Roblox Studio, generate a new voice, or upload to YouTube.

## 1. Set up once

Install Git, Python 3.10 or later, and FFmpeg with FFprobe and the libx264 encoder. Open PowerShell and run:

```powershell
git --version
py --version
ffmpeg -version
ffprobe -version
git clone -b production/playlab-laptop https://github.com/sugeng-riyanto/Physics-Ecosystem.git
cd Physics-Ecosystem\youtube-production\playlab-laptop
py -m pip install -r requirements.txt
```

Already cloned? Run `git fetch origin`, switch to `production/playlab-laptop`, then run `git pull --ff-only` from that branch. Avoid switching a checkout with uncommitted work; use a fresh clone instead.

## 2. Create a private episode folder outside the repository

Use a local copy of your restricted Drive assets. The example uses `$HOME\Videos\PlayLab\Mini Obby`. Put these files in it:

- `lesson.mp4`: the edited Roblox Studio screen recording, with its approved narration or audio, native 1920 × 1080 at constant 30 FPS.
- `opening.m4a` and `closing.m4a`: approved narration for the new bookends. The closing recording should answer each opening objective, thank the viewer, and invite them to subscribe.
- `cards.json` and `project.json`: copies of the two example JSON files. Edit the three objectives and the three matching answers in `cards.json`.
- Optional `captions.srt`: already timed against the **complete** timeline, including the bookends. Add `"captions": "captions.srt"` to `project.json` before the output field, with a comma. Keep the SRT for YouTube Studio.

Keep all gameplay recordings, personal voice recordings, model files and unpublished exports outside GitHub. The renderer accepts previously produced Sugeng US Local narration; it does not install or synthesize that voice. A newly recorded personal take is also supported.

Record the whole Studio window, then zoom in on Explorer, Properties, and Luau where needed. Show each action before the code. Name the exact Explorer location, explain why the script belongs there and what it calls, and finish with a Play test. Check the picture for private names, chats, tokens, or other unrelated on-screen information before rendering.

## 3. Render

```powershell
$p = Join-Path $HOME 'Videos\PlayLab\Mini Obby'
New-Item -ItemType Directory -Path $p -Force | Out-Null
# Copy these examples once; put your recording and approved audio in $p.
Copy-Item .\cards.example.json (Join-Path $p 'cards.json')
Copy-Item .\project.example.json (Join-Path $p 'project.json')
powershell -NoProfile -ExecutionPolicy RemoteSigned -File .\render_episode.ps1 -ProjectFolder "$p"
```

Open `playlab-review-1080p.mp4` in the same folder. If you already have a rendered intro and outro at 1080p/30 with audio, put them in the folder and run the same command; it will reuse both. If Windows blocks a downloaded script, inspect it first and use the manual commands below instead of changing a machine-wide setting. Rename existing outputs before re-rendering; the scripts do not replace them. If FFmpeg is not found after installation, reopen PowerShell and recheck PATH.

Manual equivalent in PowerShell:

```powershell
py .\make_cards.py "$p"
py .\render_playlab.py (Join-Path $p 'project.json')
```

## 4. Review before release

- At 720p on a phone, can a learner read the key Explorer locations, code, and colored corner cues?
- Does the opening name the lesson goals, and does the final playtest demonstrate what worked?
- Are the original audio, new bookends and captions aligned? Does the ending answer the three goals and include thanks and subscribe?
- Verify visibility and approved thumbnail, cards, end screen and quiz where YouTube supports them. This kit never makes a video Public.

For portable English voice setup, see [Move Sugeng US Local to a new laptop](VOICE.md).
