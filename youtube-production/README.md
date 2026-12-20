# A practical YouTube production starter for teachers

Render an original graph as a Full HD MP4, pair it with a short assessment, and check the result before publishing. This starter is for Physics, Mathematics, Biology, and Chemistry teachers. The example starts with an invented speed–time graph: a cyclist travels at 3 m/s for 4 s, so the distance is 12 m.

## Objectives

By the end of this tutorial, you’ll be able to:

1. Create and play a Full HD teaching video locally or in a browser.
2. Use a speed–time graph to explain the worked example and check understanding with a different problem.
3. Add your own voiceover if you wish and check the video before publishing.

## Table of contents

1. [Set up ChatGPT and choose your tools](#set-up-chatgpt-and-choose-your-tools)
2. [Make the video in the cloud from your phone or tablet](#make-the-video-in-the-cloud-phone-or-tablet)
3. **Install locally:** [Windows](#windows-quick-start-same-as-the-beginner-pdf) · [macOS](#macos-quick-start) · [Linux](#linux-quick-start-ubuntu-and-debian)
4. [Notes for all three systems](#notes-for-all-three-systems)
5. [Alternative setup: use an existing Python environment](#1-set-up-once-alternative-existing-python-environment)
6. [Check the render and add an optional voiceover](#2-render-the-example-and-check-it)
7. [Pair the animation with a worksheet](#3-pair-the-animation-with-a-worksheet)
8. [Adapt it for your subject](#4-adapt-it-for-your-subject)
9. [Make a vertical version and review privacy](#5-make-a-vertical-version-and-review-privacy)
10. [Quality checklist before publishing](#quality-checklist-before-publishing)
11. [Conclusion](#conclusion)

## Set up ChatGPT and choose your tools

**You do not need any ChatGPT plugins for this tutorial.** Use ChatGPT to plan the lesson, write the narration, and review code or error messages. Use your computer or the Colab notebook to make the MP4.

1. Sign in to [ChatGPT](https://chatgpt.com/) and create a [private project](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) called **My First Teaching Video**. Add your own brief, fictional example, or source material you have permission to use. Keep student records out of the project.
2. **Optional:** If your teaching sources already live in Drive, open **Settings → Plugins** (called **Apps** in some interfaces), find **Google Drive**, and follow the connection steps if available. Review the requested permissions. You can skip this and paste a short excerpt or upload a permitted file directly. The public GitHub example does not need a GitHub connection. You do not need Gmail, vidIQ, or a YouTube publishing plugin.
3. Paste this prompt into your project:

   > Help me make a 45–60 second English lesson for middle school. Use a cyclist travelling at 3 m/s for 4 seconds. State one objective, explain the area under the speed–time graph, then give one new practice question. Pause before the answer and finish by answering the learning objective. Give me the narration with timestamps and a complete Manim 0.22.1 script in plain text at 1080p and 30 fps, without LaTeX. I’ll record my own voice. Do not publish or upload anything.

### What each tool does

| Tool | When to use it |
| --- | --- |
| ChatGPT | Plan, draft, and revise the lesson. It is not required for running the sample. |
| uv and Python 3.12 | uv downloads and runs the correct Python version for the demo; no separate Python install is needed on this route. |
| Manim Community 0.22.1 | Draws the graph and creates the MP4. The demo imports `manim` and Python’s built-in `os`. You do not need to install individual Python modules or LaTeX. |
| Cairo and Pango | System libraries Manim uses for drawing and text. The macOS, Linux, and Colab setup steps handle the relevant dependencies. |
| FFmpeg and ffprobe | FFmpeg adds narration and checks whether the file can be played end to end; ffprobe reads the resolution, frame rate, and duration. The Colab notebook installs both. |

See [OpenAI’s guide to connected apps](https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt) if an optional connection is unavailable.

## Make the video in the cloud (phone or tablet)

1. In your browser, [open the Colab notebook](https://colab.research.google.com/github/sugeng-riyanto/Physics-Ecosystem/blob/main/youtube-production/first_video_colab.ipynb) and sign in with a Google account if prompted. If the page is cramped, use your browser’s **Desktop site** option. Use the default CPU runtime; a GPU is not required.
2. Read each cell and tap its **▶** button in order: **Install → Render → Check → Download**. The notebook sets up the tools on a temporary cloud machine and makes the same silent eight-second sample. There is no need to connect ChatGPT to Drive or install software on your phone.
3. Play the preview. Look for the graph, the pause, and the answer **12 m**. Download `SpeedTimeDemo.mp4` before ending the session. If the download button does not work, use the notebook’s **Files** panel as described in the final step. [Colab sessions and storage](https://research.google.com/colaboratory/faq.html) are temporary, so keep your own copy.

**For your own video:** save a copy of the notebook before editing it. Record your script with your phone’s voice recorder in a quiet room. Keep the original audio private. Use the optional voiceover steps with your own file and a video long enough for the full recording. Start by changing one scene and playing the result before attempting a longer lesson.

## Windows quick start (same as the beginner PDF)

1. In PowerShell, install [uv](https://docs.astral.sh/uv/getting-started/installation/) and reopen PowerShell when installation finishes:

   ```powershell
   winget install --id=astral-sh.uv -e
   ```

2. Download the repository with **Code → Download ZIP**, extract it, and open the `youtube-production` folder. Click the File Explorer address bar, type `powershell`, and press Enter. Run:

   ```powershell
   uvx --python 3.12 manim@0.22.1 -qh --fps 30 speed_time_demo.py SpeedTimeDemo
   ```

3. Open `media/videos/speed_time_demo/1080p30/SpeedTimeDemo.mp4`. Expect a silent, eight-second Full HD clip showing 3 m/s × 4 s = 12 m. This command sets up Python and Manim for the demo; you don't need a separate installation of either or LaTeX.

If the clip plays, skip to [the worksheet](#3-pair-the-animation-with-a-worksheet). To add a voiceover, install FFmpeg (`winget install --id=Gyan.FFmpeg -e`), reopen PowerShell, and follow the optional voiceover step below. Replace its `render/videos/...` input with the `media/videos/...` path in step 3.

## macOS quick start

1. **Open Terminal.** Press **Command + Space**, type **Terminal**, and press Return. Run `brew --version`. If Homebrew is not installed, follow [the official Homebrew guide](https://brew.sh/), including its instructions to make the `brew` command available. Then run:

   ```bash
   brew install uv cairo pango pkg-config
   uv --version
   ```

   If macOS asks for the Command Line Tools, install them and retry.

2. **Download and open the example.** On the [repository page](https://github.com/sugeng-riyanto/Physics-Ecosystem), select **Code → Download ZIP**. Double-click the ZIP in Finder. Find the `youtube-production` folder inside the extracted folder. In Terminal, type `cd` followed by a space, drag that folder into Terminal, and press Return. Run `ls speed_time_demo.py` to check you are in the right folder.

3. **Create the video.** In the same Terminal window, run:

   ```bash
   uvx --python 3.12 manim@0.22.1 -qh --fps 30 speed_time_demo.py SpeedTimeDemo
   ```

4. **Play the result.** Open the clip in your default video player:

   ```bash
   open media/videos/speed_time_demo/1080p30/SpeedTimeDemo.mp4
   ```

   You should see a silent, eight-second Full HD clip. The graph appears first, then the answer: **12 m**.

## Linux quick start (Ubuntu and Debian)

1. **Open Terminal and install the tools.** Run these lines in order. The first two may ask for your password. Linux may show no characters as you type it.

   ```bash
   sudo apt update
   sudo apt install curl ca-certificates build-essential python3-dev pkg-config libcairo2-dev libpango1.0-dev
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

   Close Terminal and open it again. Run `uv --version`. If the command is not found, follow the PATH instructions printed by the installer. On Fedora, Arch, or another distribution, use [Manim’s Linux dependency guide](https://docs.manim.community/en/stable/installation/uv.html) instead of the `apt` commands, then continue below.

2. **Download and open the example.** On the [repository page](https://github.com/sugeng-riyanto/Physics-Ecosystem), select **Code → Download ZIP**, then extract it in your file manager. Open the extracted `youtube-production` folder. Use **Open in Terminal** if your file manager offers it. Otherwise, copy the folder’s full path and run `cd "/full/path/to/youtube-production"` with your actual path. Run `ls speed_time_demo.py` to confirm you are in the right folder.

3. **Create the video.** In the same Terminal window, run:

   ```bash
   uvx --python 3.12 manim@0.22.1 -qh --fps 30 speed_time_demo.py SpeedTimeDemo
   ```

4. **Play the result.** In your file manager, open `media → videos → speed_time_demo → 1080p30` and play `SpeedTimeDemo.mp4`. You should see the same silent, eight-second Full HD clip and the answer **12 m**.

## Notes for all three systems

- The first render takes longer because `uvx` downloads Python and Manim. You don’t need LaTeX for this example.
- If the command cannot find `speed_time_demo.py`, check that your terminal is inside `youtube-production`, not the main repository folder.
- Add FFmpeg only when you want to combine video and audio: `winget install --id=Gyan.FFmpeg -e` on Windows, `brew install ffmpeg` on macOS, or `sudo apt install ffmpeg` on Ubuntu and Debian. Run `ffmpeg -version` to check. For the quick-start video, use the file under `media/videos/` as the input to the optional voiceover command below.

## 1. Set up once (alternative: existing Python environment)

Install [Manim Community Edition](https://docs.manim.community/en/stable/installation/uv.html) in a project environment and [FFmpeg](https://ffmpeg.org/download.html) with ffprobe on your PATH. The demo uses plain text, not LaTeX. Open a terminal in the folder containing this README and `speed_time_demo.py`. You can download the repository ZIP instead of using Git.

```text
python -m manim --version
ffmpeg -version
ffprobe -version
```

Use the same Python environment for both the version check and the render.

## 2. Render the example and check it

```text
python -m manim -r 1920,1080 --fps 30 --media_dir render speed_time_demo.py SpeedTimeDemo
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate:format=duration -of compact render/videos/speed_time_demo/1080p30/SpeedTimeDemo.mp4
```

Expect 1920 × 1080 at 30 fps, about 8 seconds. Play it. The graph appears first; the answer comes after a three-second pause. Check that axis labels and units are readable at phone size, including at 720p. This is a silent practice clip, not a complete lesson.

**Optional voiceover:** record your own short line as `narration.wav`, or use audio you have permission to reuse. For this eight-second example keep the recording no longer than the video. This command pads shorter speech with silence and adds it without re-encoding the video:

```text
ffmpeg -i render/videos/speed_time_demo/1080p30/SpeedTimeDemo.mp4 -i narration.wav -map 0:v:0 -map 1:a:0 -map_metadata -1 -c:v copy -af apad -c:a aac -ac 2 -ar 48000 -shortest -movflags +faststart lesson-preview.mp4
```

Check the exported audio. If the narration needs more than eight seconds, extend the Manim scene rather than cutting the sentence off.

## 3. Pair the animation with a worksheet

**Objective:** use the area under a speed–time graph to find distance. On screen, show one predicted result and then the area calculation. Give the learner different data to work with:

- Draw a speed–time graph for a cyclist moving at 2 m/s for 5 s. Find the distance and explain what the horizontal line means.
- Transfer: a second cyclist travels at 4 m/s for 2 s, then stays at rest for 3 s. Who travelled farther? Explain using area.
- **Teacher check:** 10 m versus 8 m. A horizontal line above zero means constant nonzero speed. Keeping the solutions separate from the student worksheet is recommended for actual releases.

## 4. Adapt it for your subject

| Subject | Replace the graph with | Ask learners to do |
| --- | --- | --- |
| Mathematics | A straight-line graph such as `y = 2x + 1` | Find the gradient and predict a new point. |
| Biology | A small, fictional dataset of seed germination counts over several days | Compare cumulative counts and identify when most new seedlings appeared. Label the data as simulated. |
| Chemistry | A fictional cooling curve: temperature against time | Compare rates of cooling in two intervals. Label the data as simulated; do not present it as measured evidence. |

When reusing the animation, change the objective, axes/units, and worksheet together. Only use area when it actually represents the quantity being taught.

## 5. Make a vertical version and review privacy

Set the environment variable `LESSON_VERTICAL=1` for the render. In PowerShell:

```powershell
$env:LESSON_VERTICAL = "1"
python -m manim -r 1080,1920 --fps 30 --media_dir render-vertical speed_time_demo.py SpeedTimeDemo
Remove-Item Env:LESSON_VERTICAL
```

On macOS/Linux:

```bash
LESSON_VERTICAL=1 python -m manim -r 1080,1920 --fps 30 --media_dir render-vertical speed_time_demo.py SpeedTimeDemo
```

The vertical version recomposes the graph instead of cropping the widescreen file. Preview the text with space for captions and app controls before publication.

**Screen recordings:** start with fictional data and turn notifications off. Use [Tesseract OCR](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) only as a local aid to flag text. Use [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) to cover any sensitive area through the whole interval, and use a solid opaque mask for credentials and private identifiers. Review all cuts, scrolls, zooms, captions, audio and thumbnails. Do not upload unreviewed footage, voice samples, passwords, or raw recordings to the repository.

**Release checklist:** verify the objective, units, example, worksheet and answers; check the phone playback and captions; keep the upload private until [1080p processing](https://support.google.com/youtube/answer/71674?hl=en-GB) has completed. Verify the full video is public and available before using it in a worksheet QR or publishing a companion Short. Keep the teacher key separate. This starter does not automate publishing.

Related: [production playbook](../docs/PRODUCTION-PLAYBOOK.md) · [brand overlays](../brand-kit/subscribe/README.md).

## Quality checklist before publishing

| Check | Pass when… |
| --- | --- |
| **Teaching** | The video states the objective at the start and answers it at the end. The worked example is correct, with units on both axes. The worksheet tests the same skill with new numbers; keep the answer key separate. |
| **Picture** | The landscape MP4 is 1920 × 1080 at 30 fps. Play it from start to finish. On a phone, you can read the axes, captions, and answer without zooming. |
| **Sound** | You can hear every word clearly. The audio does not cut off or drown out the explanation. Captions match the recording, including numbers and units. The eight-second practice clip is intentionally silent. |
| **Privacy and rights** | No student names, faces, notifications, or private records appear. You own or have permission to use all audio, images, and other assets. |
| **Publish** | Upload as **Private** first. Review the processed 1080p video in YouTube Studio and check the audience setting. Publish only after review. If the video is part of a worksheet, test the final public link or QR code before sharing it. |

The notebook checks the file’s technical properties. It cannot confirm whether the maths is correct, the narration is clear, or you have permission to publish.

## Conclusion

Your first video is ready when the Full HD clip plays through and shows why **3 m/s × 4 s = 12 m**. With the worksheet, the learner should be able to repeat the reasoning with new numbers and explain why one cyclist travels **10 m** and the other **8 m**. If you add narration, play the whole clip again to check that the voice matches the graph. Keep it private until you’ve checked the final video.

## Reusable 3D physics animations

Use the [Physics 3D Animation Kit](physics-3d/) for physically checked 3D scenes, starting with the football projectile demo. It includes one-command rendering and the next-topic queue.
