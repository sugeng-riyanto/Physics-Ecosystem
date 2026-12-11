# Physics Ecosystem: Playbook Produksi dan Katalog Pelajaran

Diperbarui 11 Desember 2026. Mulai di sini jika ingin mengulang produksi video fisika, pembahasan soal, atau lembar latihan. Panduan ini mendokumentasikan pekerjaan produksi terpisah dari pratinjau otomatis Creator Studio. Tidak ada perubahan aplikasi, akses publikasi, atau deployment bersama dokumen ini.

## Panggil saat dibutuhkan

| Kebutuhan | Preset | Paket hasil |
| --- | --- | --- |
| Konsep singkat | `concept-short`: 5 menit, satu tujuan utama | MP4, thumbnail, subtitle dan deskripsi |
| Pendalaman konsep | `concept-deep`: 10 menit, satu cerita visual, contoh hitungan, satu pertanyaan transfer | Paket video dan worksheet/kunci terpisah |
| Praktikum atau proses bertahap | `practical`: titik awal 15 menit, metode, data, ketidakpastian dan evaluasi | Paket video dan lembar kerja dengan bukti penilaian |
| Ringkasan satu bab | `chapter-deep`: gunakan durasi sesuai brief; contoh Kinematics 20 menit | Video ber-chapter, worksheet dan kunci guru |
| Pembahasan paper terstruktur | `past-paper-theory`: acuan 35 menit, tiap soal diberi nomor asli dan pembahasan berurutan | Video, chapter dan catatan miskonsepsi |
| Pembahasan pilihan ganda | `past-paper-mcq`: acuan 35 menit, pilihan, waktu berpikir, alasan jawaban | Video, chapter, dan Concept Lab jika relevan |

Durasi di atas adalah preset produksi, bukan durasi resmi ujian. Mulai dari tujuan belajar; jangan memperpanjang naskah dengan filler. Untuk bab atau soal berbahasa Inggris, gunakan professional English; untuk Kurikulum Nasional, default Bahasa Indonesia. Boleh mencakup beberapa proses Bloom dalam satu video: tulis satu tujuan utama dan tambahkan keterampilan yang benar-benar diperiksa. Rujuk [peta silabus](SYLLABUS-MAP.md), [panduan kedalaman](LEARNING-DEPTH.md), dan [referensi silabus](SYLLABUS-REFERENCES.md). Kata kerja resmi dibedakan dari peta kedalaman pedagogis.

Contoh brief yang bisa disalin:

```text
Gunakan preset chapter-deep, AS Physics: Kinematics, English, 20:00.
Pakai PDF dan MD sebagai sumber. Verifikasi angka, rumus, dan gambar dari keduanya.
Target: siswa membaca grafik gerak, memilih persamaan, dan memisahkan komponen proyektil.
Gunakan narasi Professional pemilik, dengan jeda alami. Buat video, thumbnail,
subtitle Inggris, chapter/deskripsi, worksheet siswa dan kunci guru terpisah.
Siapkan untuk ditinjau. Jangan unggah atau ubah visibilitas tanpa instruksi untuk rilis ini.
```

## Alur produksi

1. **Baca sumber.** Catat silabus, seri/tahun, kode paper, nomor soal dan lokasi halaman bila berlaku. Jika PDF merupakan scan, render halaman, lakukan OCR lokal bila perlu, lalu cocokkan rumus dan label diagram dengan MD dan gambar. OCR bukan sumber kebenaran. Jangan menyalin halaman berhak cipta, logo, atau seluruh naskah/mark scheme ke output publik. Gunakan parafrasa, contoh orisinal dan gambar ulang teknis.
2. **Susun naskah.** Pembuka: pertanyaan pemantik, gambaran materi, dan tujuan. Isi: penjelasan dengan jembatan antartopik, langkah hitungan seperti di papan tulis, notasi konsisten, dan kesempatan berpikir sebelum jawaban. Penutup: jawab tujuan awal, luruskan miskonsepsi, beri soal transfer atau arah video berikutnya. Bedakan kelajuan (speed), kecepatan (velocity), dan makna tanda untuk gerak satu dimensi.
3. **Gambar dan animasikan yang perlu dijelaskan.** Diagram garis/technical schematic, satu perubahan penting per langkah, label besar untuk HP. Warna membedakan peran; teks atau bentuk tetap membawa arti dalam grayscale. Pada grafik gerak, sinkronkan posisi troli, penanda waktu, garis nol, dan area. Pada proyektil, gerakkan dua benda dengan jam yang sama.
4. **Narasi sebelum render final.** Gunakan model atau rekaman Professional yang sudah disetujui pemilik, terpisah untuk EN dan ID. Pertahankan tempo alami, jeda antaride, dan cek pelafalan angka, satuan, serta istilah. Untuk contoh Kinematics, narasi dirender dengan mesin lokal, visual memakai Python/Pillow dan video dirakit dengan FFmpeg. Pratinjau TTS sistem di Creator Studio berbeda dari narasi final; lihat [panduan render dan review](VIDEO-RENDER.md). Jika memakai musik, catat sumber/lisensi, rendahkan di bawah narasi, dan jangan mengganggu jeda berpikir.
5. **Buat dua keluaran latihan.** Worksheet siswa berisi tujuan atau tugas, pertanyaan dan ruang kerja; jangan sertakan jawaban. Kunci guru memisahkan metode, hasil, satuan, alasan, pembagian poin dan alternatif yang sah. Petakan setiap soal ke tujuan dan chapter video. PDF A4 cocok untuk cetak; DOCX, HTML responsif, EPUB atau flipbook dibuat bila diminta. Katalog publik hanya memuat materi yang diizinkan untuk siswa, bukan kunci.
6. **Periksa file sebelum menyerahkan.** Verifikasi durasi aktual, pemutaran penuh MP4, level audio, cuplikan narasi kritis, keterbacaan diagram dan thumbnail, urutan subtitle, serta kesesuaian deskripsi/chapter. Cek sendiri perhitungan, tanda, satuan, dan kunci. Untuk edisi yang akan tayang, periksa status audiens dan hak pakai, unggah ke kanal yang benar, lalu cek URL dan visibilitas langsung. Jika hasil upload tidak pasti, periksa Studio sebelum mencoba lagi. Pilot ini tidak memerlukan vidIQ.
7. **Simpan catatan rilis.** Tulis kode/topik, bahasa, durasi aktual, versi, chapter, status (`draft`, `reviewed`, `public`), URL video jika memang publik, URL halaman pendamping, daftar aset, dan hasil QA. Pisahkan draft privat dari URL rilis yang sudah terverifikasi.

## Contoh yang sudah dibuat

| Pelajaran | Status yang tercatat | Aset dan pola yang bisa dipakai |
| --- | --- | --- |
| IGCSE Physics 0625/42, May/June 2024 | [Video revisi Public](https://www.youtube.com/watch?v=fYiufOPJSDM) | Pembahasan teori 35 menit, soal bernomor, alur pemecahan, diagram baru tanpa logo Cambridge |
| IGCSE Physics 0625/22, May/June 2024 | [Video Public](https://www.youtube.com/watch?v=l80t56EwJy0) dan [Concept Lab](https://sugeng-riyanto.github.io/ASA-Summaries/physics-ecosystem/igcse/0625-22-mj-2024/) | 40 soal, chapter per soal, hitung mundur, dua kuis YouTube, enam model web. Di video, jeda dan visual bukan kontrol interaktif; model web benar-benar bisa dicoba |
| AS Physics Kinematics, English | [Video Public](https://www.youtube.com/watch?v=fwzRsWCTnZE); aset guru tetap privat | MP4 20:00, 12 chapter, 206 subtitle, lima jeda berpikir, thumbnail dan deskripsi. Worksheet A4: enam soal orisinal, 40 marks, saran 45 menit. PDF kunci guru terpisah, berisi reasoning, pembagian poin dan pemetaan chapter |

Untuk sesi Kinematics, cocokkan latihan dengan chapter: 01:04 vektor; 02:35 speed/velocity; 05:53 luas bertanda dan kemiringan grafik; 07:40 persamaan percepatan konstan; 09:19 pengereman; 11:02 jatuh bebas; 13:01 gerak dua tahap; 14:43 proyektil horizontal; 16:47 proyektil bersudut.

## Evaluasi tooling: Remotion dan motion.md

- [Remotion](https://www.remotion.dev/) adalah mesin untuk membuat animasi dan video terprogram dengan React. [Prompt Showcase](https://www.remotion.dev/prompts) adalah galeri contoh; gunakan sebagai referensi visual, bukan bukti bahwa contoh menguji konsep fisika atau menyinkronkan suara milik kita.
- [motion.md](https://motion.md/) adalah proyek berbeda yang mendokumentasikan alur Markdown/MDX ke video berbasis Remotion. Pemeriksaan paket registry `motion.md@0.0.1`: biner terdaftar, Node ≥18, tetapi komponen Voiceover pada paket tersebut belum menghasilkan audio. Tidak diuji end-to-end dan tidak dipasang pada Creator Studio. Jangan disamakan dengan [library Motion untuk animasi web](https://motion.dev/docs/quick-start).
- **Uji berikutnya (belum dikerjakan):** cuplikan 15–30 detik pada proyek terpisah, grafik velocity–time yang sinkron dengan troli saat melalui v = 0 dan berbalik. Masukkan track suara Professional sebagai audio yang sudah jadi. Uji ketepatan adegan, label pada HP, sinkronisasi, hasil render, dan periksa lisensi penggunaan sebelum keputusan integrasi. Pertahankan alur Python/FFmpeg yang sudah berjalan sampai uji ini lulus.

## Batas arsip publik

Repo kode publik menyimpan panduan, sumber publik, konfigurasi contoh, dan metadata rilis yang boleh dibagikan. Rekaman mentah/master suara, kredensial, data siswa, scan soal, mark scheme, worksheet/kunci yang dimaksudkan privat, dan video yang belum diterbitkan tidak ikut diunggah. Pisahkan penyimpanan privat, periksa hak aksesnya, dan jangan memasukkan tautan privat ke dokumentasi publik. Rilis konten berikutnya memerlukan keputusan untuk versi dan visibilitasnya sendiri.


## Peta topik produksi: konsep → hukum/hubungan → model

Peta ini menyusun playlist dan storyboard, bukan mengganti struktur silabus resmi. Satu konten boleh diberi lebih dari satu tag. **Konsep** adalah gagasan yang perlu dipahami. **Hukum atau hubungan** memberi prediksi yang dapat diuji. **Prinsip/model** menjelaskan pola serta batas berlakunya. Jangan memaksakan satu label kalau memang lebih tepat disebut hubungan matematika.

| Rumpun | Konsep | Hukum/hubungan | Model visual |
| --- | --- | --- | --- |
| Mechanics | Gerak, gaya, momentum | Hukum Newton | Troli dan grafik sinkron. Kekekalan momentum saat impuls eksternal dapat diabaikan. |
| Thermal Physics | Suhu, kalor, energi internal | Hukum I Termodinamika | Piston; perlihatkan energi masuk/keluar dan definisikan tanda kerja yang dipakai. |
| Light / Optics | Pembiasan, pemantulan, bayangan | Hukum Snell | Diagram sinar dengan garis normal; sudut diukur dari normal, bukan permukaan. |
| Waves | Amplitudo, frekuensi, fase | Hubungan v = fλ | Dua pulsa bertemu; superposisi berlaku dalam model linear. |
| Electricity | Arus, beda potensial, hambatan | Hukum Ohm untuk komponen ohmik pada kondisi tetap | Rangkaian arus tunak; konservasi muatan di simpul. |
| Magnetism & Electromagnetism | Medan, fluks, induksi | Hukum Faraday dan aturan arah Lenz | Magnet masuk dan keluar kumparan; sambungkan pembacaan meter dengan perubahan fluks. |
| Atomic & Nuclear | Isotop, peluruhan, waktu paruh | Peluruhan eksponensial | Populasi kecil dan besar dibandingkan dengan kurva harapan; kejadian individual tetap acak. |
| Space Physics | Gravitasi, orbit, redshift | Gravitasi Newton dan hukum Kepler | Orbit sebagai jatuh bebas; bedakan vektor kecepatan dan percepatan. |
| Modern Physics (tag lintas rumpun) | Foton, spektrum, probabilitas, relativitas | Pilih sesuai model: E = hf, selisih tingkat energi, atau transformasi relativistik | Mulai dari pembacaan alat, spektrum, titik detektor, atau jam; jangan gambar klasik sebagai fakta kuantum. |

## Standar visual: mulai dari yang dapat diukur

- **Demo nyata → overlay model → persamaan → soal transfer.** Satu adegan menekankan satu perubahan. Kamera tetap, frame rate diketahui, dan skala berada di bidang gerak. Jika animasi diperlambat, beri label dan bedakan waktu simulasi dari waktu tayang.
- **Satu jam untuk semua representasi.** Hitung koordinat, panah, penanda grafik dan penghitung waktu dari sumber waktu yang sama. Motion dapat digunakan untuk label dan transisi; jangan tambahkan easing ke koordinat fisika kecuali model memang memprediksi itu. Uji beberapa frame dengan hitungan manual, satu kondisi batas, dan satu kondisi yang diubah.
- **Pisahkan rekaman, simulasi, dan prediksi.** Gunakan label berbeda dan jelaskan asumsi. Pada dua bola dengan ketinggian awal sama dan hambatan udara diabaikan, setelah 0,50 s keduanya turun sekitar 1,23 m; bola dengan kecepatan horizontal 6 m/s juga maju 3,00 m. [Foto stroboskop dan model OpenStax](https://openstax.org/books/university-physics-volume-1/pages/4-1-displacement-and-velocity-vectors).
- **Beri kesempatan berpikir.** Urutkan prediksi → bukti → penjelasan; sinkronkan penjelasan lisan dan label, gunakan chapter, dan ajak penonton menjeda ketika soal membutuhkan lebih banyak waktu. [Prinsip segmentasi Mayer](https://www.cambridge.org/core/books/abs/multimedia-learning/segmenting-principle/37240877DDA0362355ADB39936027982).

### Referensi Modern Physics

| Topik | Adegan yang disarankan | Referensi ilmiah |
| --- | --- | --- |
| Efek fotolistrik | Ubah intensitas pada frekuensi tetap, lalu ubah frekuensi. Tampilkan arus dan energi maksimum sebagai besaran yang berbeda. | [OpenStax](https://openstax.org/books/university-physics-volume-3/pages/6-2-photoelectric-effect) · [PhET](https://phet.colorado.edu/oc/simulations/photoelectric-effect) |
| Spektrum hidrogen | Garis spektrum ↔ selisih energi; panah diagram bukan orbit elektron. | [PhET: Models of the Hydrogen Atom](https://phet.colorado.edu/en/simulations/models-of-the-hydrogen-atom) |
| Celah ganda kuantum | Titik detektor individual membentuk pola. Labeli titik hasil sampling sebagai simulasi; jangan gambar lintasan pasti elektron. | [Eksperimen elektron Bach dkk.](https://iopscience.iop.org/article/10.1088/1367-2630/15/3/033018) |
| Radioaktivitas | Tampilkan cacah mentah, background, dan hasil koreksi; bandingkan sampel kecil dan besar dengan kurva harapan. Gunakan data sintetis yang transparan, bukan sumber radioaktif untuk video rumahan. | [OpenStax: Radioactive Decay](https://openstax.org/books/university-physics-volume-3/pages/10-3-radioactive-decay) |
| Relativitas khusus | Bandingkan dua kerangka pada jam cahaya dan labeli dua peristiwa yang sama. | [OpenStax: Time Dilation](https://openstax.org/books/university-physics-volume-3/pages/5-3-time-dilation) |

Referensi cara bercerita: [Veritasium: mulai dari eksperimen](https://www.youtube.com/watch?v=GzbKb59my3U); [MinutePhysics: diagram ruang-waktu](https://www.youtube.com/watch?v=hTxWAQGgeQw); [Cognito: grafik dan latihan waktu paruh](https://www.youtube.com/watch?v=wvgT52mwM3Y). Gunakan pola visual dan pedagoginya; gunakan gambar dan narasi orisinal sendiri.

### Manim dan perlengkapan produksi

- [3b1b/manim](https://github.com/3b1b/manim) adalah mesin yang digunakan 3Blue1Brown. [Manim Community](https://github.com/ManimCommunity/manim/) adalah fork yang dipelihara komunitas. API dan contoh kode kedua varian tidak selalu dapat dipertukarkan. Untuk belajar dan membuat purwarupa baru, pilih Community Edition serta dokumentasi yang sesuai, sebagaimana [disarankan oleh 3Blue1Brown](https://www.3blue1brown.com/about/).
- **Belum menjadi dependensi produksi.** Uji kandidat Manim dengan satu adegan pendek, misalnya menyorot background pada grafik peluruhan, kemudian bandingkan hasil rendernya dengan storyboard yang sama. Periksa persamaan, keterbacaan HP, durasi, dan kemampuan mengulang hasil. Jangan ganti alur 15 menit yang sudah berjalan hanya karena pustaka baru tersedia.
- **Produksi tanpa Codex** sesuai pilihan pemilik. Python/Pillow, narasi lokal dan FFmpeg masih menjadi alur yang sudah berfungsi. Motion 15.0.2 dan Motion AI Kit 14.5.0 diuji terpisah di cloud: interpolasi Motion lulus, koneksi MCP belum diuji dan bukan syarat render. Jangan memasukkan konfigurasi pribadi atau kredensial ke repo.
