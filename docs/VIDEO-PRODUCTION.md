# Video Production | Audio, Slides, and Timing

**Catatan riset dan keputusan desain · 10 Desember 2026**  
**Status:** rencana integrasi. Creator Studio sudah membuat brief dan outline bertimestamp; aplikasi belum merender MP4, memanggil layanan narasi, atau mengunggah ke YouTube.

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

## Alur waktu dan gaya visual

1. **Pembuka:** pertanyaan atau fenomena nyata lebih dulu; untuk preset 10 menit targetnya sekitar 30 detik.
2. **Isi:** konsep → contoh terarah → miskonsepsi → satu soal dengan konteks baru. Pisahkan adegan dengan pengantar dan jeda alami. Pertahankan waktu berpikir sebelum jawaban muncul.
3. **Penutup:** simpulkan kapan konsep berlaku dan arahkan penonton ke bab serta latihan lanjutan. Preset riset: **5 menit** ringkas, **10 menit** konsep mendalam (default), **15 menit** praktikum, grafik, atau soal bertahap. Dasar riset ada di [catatan Creator Studio](CREATOR-AGENTS.md#preset-durasi-video).

[Pelajaran energi Cognito](https://www.youtube.com/watch?v=JGwcDCeYRYo) menjadi referensi pendekatan visual, sedangkan [video 9702 PLA Academy](https://www.youtube.com/watch?v=Q7twwJbocDM) menjadi pembanding cakupan. Jangan menyalin naskah, visual, audio, atau urutan adegannya. Contoh kita: saat narasi mengatakan *“energy transfers to the surroundings”*, panah bergerak dari benda ke lingkungan dan label muncul pada saat yang sama. Gerakan dipakai untuk menjelaskan perubahan, bukan menghias layar.

**Kriteria pratinjau pertama:** satu adegan fisika 30–60 detik. Nilai ketepatan konsep dan satuan, kecocokan narasi dengan gerak serta label, keterbacaan ponsel, dan suara yang jelas. Gunakan hasil itu sebelum merender satu pelajaran penuh. Pratinjau bukan persetujuan untuk publikasi.
