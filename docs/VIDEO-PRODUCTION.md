# Video Production | Audio, Slides, and Timing

**Catatan riset dan keputusan desain · 10 Desember 2026**  
**Status:** Creator Studio sudah membuat brief, outline bertimestamp, draf teks narasi, serta worksheet dan kunci terpisah. Aplikasi belum menghasilkan audio, merender MP4, atau mengunggah ke YouTube.

## Apa yang diketahui dari vidIQ

[Dokumentasi resmi vidIQ](https://vidiq.com/agent-skills/) menunjukkan alat yang terpisah untuk membuat voiceover (`vidiq_voiceover_generate`), membuat klip dari prompt (`vidiq_generate_video`), dan merakit gambar atau klip, narasi, musik, dan teks (`vidiq_compose`). Alat narasi mendukung alur per baris atau adegan. Alat komposisi menerima durasi adegan dan menyatukan media; panjang video dan panjang audio harus diperiksa agar kalimat terakhir tidak terpotong.

**Yang belum terverifikasi:** mesin text-to-speech, library render internal, dan algoritma penyelarasan yang dipakai vidIQ. Nama alat atau rekomendasi produk di blog bukan bukti bahwa vidIQ memakai ElevenLabs, FFmpeg, atau library lain di balik layar.

## Keputusan untuk Physics Ecosystem

**Audio menjadi patokan waktu.** Satu bagian silabus menjadi satu tujuan belajar. Buku menyediakan penjelasan dan contoh, [peta silabus](SYLLABUS-MAP.md) menjaga cakupan, dan hasil narasi menentukan kapan visual tampil. Untuk video fisika 5–15 menit, utamakan diagram dan render lokal yang bisa ditinjau ulang. Gunakan klip generatif hanya jika ada kebutuhan visual spesifik, bukan sebagai pengganti diagram yang harus akurat.

| Tahap | Pilihan awal | Hasil |
| --- | --- | --- |
| Brief dan naskah | Creator Studio (Rust), review konsep oleh guru | Satu tujuan, naskah per adegan, latihan, dan storyboard |
| Narasi | Rekaman pemilik atau model suara yang disetujui | Satu berkas audio per adegan; jangan buat klon baru atau keluarkan biaya tanpa izin |
| Penentuan waktu | [ffprobe](https://ffmpeg.org/ffprobe.html) untuk durasi berkas; [forced alignment](https://elevenlabs.io/docs/overview/capabilities/forced-alignment) opsional jika perlu waktu per kata | Waktu mulai/akhir, jeda, isyarat visual, dan subtitle SRT/VTT. Durasi audio per adegan bukan timestamp kata |
| Visual | SVG/Canvas dengan aset lokal; foto atau demo nyata jika membantu | Diagram, label, rumus, panah, grafik, dan animasi original yang mengikuti isyarat waktu |
| Perakitan dan QA | [FFmpeg](https://ffmpeg.org/documentation.html) untuk render dan mix; ffprobe untuk verifikasi | MP4 pratinjau, subtitle terpisah, dan durasi akhir. Turunkan musik saat narasi berjalan; jangan menutup suara atau menghapus jeda latihan |
| Publikasi | Physics Ecosystem saja; persetujuan atas versi final | Periksa video, judul, deskripsi, kanal, dan visibilitas yang disetujui sebelum mengirim; verifikasi URL setelah tayang |

## Dari tujuan belajar ke naskah dan latihan

Gunakan [alur Creator Studio](CREATOR-AGENTS.md#draf-narasi-dan-worksheet-dari-silabus) untuk memilih silabus, proses Bloom, dan kata kerja. Ambil contoh orisinal dari pelajaran, cocokkan dengan Learning Goal, lalu siapkan visual pendukung dan satu latihan. Saat cek akhir, pastikan contoh yang dijelaskan dan latihan menguji tujuan yang sama tanpa membocorkan jawaban sebelum jeda. Unduh worksheet siswa dan kunci guru secara terpisah. Jangan anggap panjang draf teks sudah memenuhi target waktu: ukur ulang setelah direkam.

## Alur waktu dan gaya visual

1. **Pembuka:** pertanyaan atau fenomena nyata lebih dulu; untuk preset 10 menit targetnya sekitar 30 detik.
2. **Isi:** konsep → contoh terarah → miskonsepsi → satu soal dengan konteks baru. Pisahkan adegan dengan pengantar dan jeda alami. Pertahankan waktu berpikir sebelum jawaban muncul.
3. **Penutup:** simpulkan kapan konsep berlaku dan arahkan penonton ke bab serta latihan lanjutan. Preset riset: **5 menit** ringkas, **10 menit** konsep mendalam (default), **15 menit** praktikum, grafik, atau soal bertahap. Dasar riset ada di [catatan Creator Studio](CREATOR-AGENTS.md#preset-durasi-video).

[Pelajaran energi Cognito](https://www.youtube.com/watch?v=JGwcDCeYRYo) menjadi referensi pendekatan visual, sedangkan [video 9702 PLA Academy](https://www.youtube.com/watch?v=Q7twwJbocDM) menjadi pembanding cakupan. Jangan menyalin naskah, visual, audio, atau urutan adegannya. Contoh kita: saat narasi mengatakan *“energy transfers to the surroundings”*, panah bergerak dari benda ke lingkungan dan label muncul pada saat yang sama. Gerakan dipakai untuk menjelaskan perubahan, bukan menghias layar.

**Kriteria pratinjau pertama:** satu adegan fisika 30–60 detik. Nilai ketepatan konsep dan satuan, kecocokan narasi dengan gerak serta label, keterbacaan ponsel, dan suara yang jelas. Gunakan hasil itu sebelum merender satu pelajaran penuh. Pratinjau bukan persetujuan untuk publikasi.

## Cognito: production tools and timing

The [Cognito Digital Artist/Animator job description, May 2025](https://startup.jobs/digital-artist-animator-for-cognitos-educational-videos-cognito-education-6746275) names **Adobe Illustrator** for diagrams and artwork, **Adobe After Effects** for layout and animation, and **iMovie or Final Cut Pro** for pairing the rendered animation with audio. It describes a handoff in which the animator receives the script and narration. This is evidence of the workflow advertised for that role, not a production log for every video. The microphone, voice-processing tools, plugins, and exact setup for the linked energy lesson are not verified.

For Physics Ecosystem, adopt the timing technique rather than the software subscriptions: mark the spoken cue, change just the relevant object, then hold the result long enough to read. Put answer reveals after a deliberate pause. Keep an audio-first timeline with scene ID, cue time, visual action, and answer-reveal time. Use one high-contrast accent in teaching mode, with line style, symbols or labels as a second cue so meaning never depends on colour alone.

## Scientific line drawings and technical schematics

The supplied archives were sampled visually, not audited page by page. Page numbers in parentheses are PDF positions, not necessarily the printed page numbers. The 0625 sample is one question paper selected from the supplied folder.

| Sample reviewed | Visual technique to adopt |
| --- | --- |
| 9702/11 May/June 2020, PDF p. 8 | Velocity–time graph with a fine grid; projectile diagram uses directional arrows, a horizontal reference and dimension labels. |
| 9702/21 May/June 2020, PDF p. 12, Fig. 4.1 | Optics schematic: isolate the light path, double slit and screen; mark distances and note when an illustration is not to scale. |
| 9702/31 May/June 2020, PDF p. 11, Figs. 2.2–2.3 | Apparatus: differentiate stand, clamp and bench, label the measurement endpoints, and use a second drawing to show the changed angle. |
| 9702/41 May/June 2020, PDF p. 6, Fig. 1.1 | Model motion with a sequence of small diagrams, consistent geometry and explicit time labels. |
| 9702/51 May/June 2020, PDF p. 4, Fig. 1.1 | Use a separate detail view for a quantity too small to read on the apparatus diagram. Keep the planning prompt separate from any worked solution. |
| 0625/61 May/June 2020, PDF pp. 3, 5 | Use standard circuit symbols, enlarged meter scales for reading, and a separate graph with an explicit scale and variable labels. |
| 0893/01 April 2024, PDF p. 62, Q11(b) | Use a simple labelled box and arrows to show inputs and outputs before introducing more abstract models. |

PDF inspection found vector paths in the sampled diagram regions. The sampled 0625 PDF reports Adobe InDesign CC 2015 in its metadata, evidence of the document's layout/export workflow only. The PDF contents do not establish which program drew the original figures. The visual method is **scientific line drawing / technical schematic illustration**, not a single software package.

### Our baseline: one original drawing, two outputs

- **Source:** editable SVG with separately named geometry, labels, data and cue layers. Author manually in [Inkscape](https://inkscape.org/) or generate consistently from templates. Use real photos only to orient students where a physical detail matters.
- **Book / practice:** monochrome SVG or vector PDF; use clearly separated strokes, arrowheads, units, labels and a white background. Use standard circuit symbols; specify when a schematic is not to scale. For quantitative graphs, use labelled axes with units, explicit scales, crosses for measured data and a separate best-fit line (not dot-to-dot). Discuss an anomalous point before excluding it; do not silently hide it.
- **Video:** use the same geometry, progressively reveal labels and motions from the approved narration. Start with our existing SVG/Canvas plan and FFmpeg. [Manim Community](https://docs.manim.community/en/stable/examples.html) is optional for equation transitions, time-dependent plots or spatial views; 3D should clarify geometry, not replace a readable 2D measurement view.
- **Depth progression:** Basic: identify the apparatus or read one quantity. Intermediate: make a measurement, calculate or interpret the graph. Advanced: justify controls, evaluate uncertainty, or design and defend a test. Use the syllabus and [learning-depth map](LEARNING-DEPTH.md) to choose the expected evidence. Original pilot example: identify the pendulum's length from pivot to bob centre, time ten swings, then compare the reliability of one-swing and repeated measurements.
- **Review before publication:** check the science, meeting points of leader lines, units and scale, graph integrity, pause before the answer, and legibility on a phone and in grayscale print. Use [Cambridge's copyright guidance](https://help.cambridgeinternational.org/hc/en-gb/articles/115004418469-How-do-I-apply-for-permission-to-use-Cambridge-copyrighted-material): supplied papers are internal style references. Publish our own diagrams, questions and data, not scans, traces, question text or mark schemes. Do not add private Drive links to the public repo.
