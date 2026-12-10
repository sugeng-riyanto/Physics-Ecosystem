# Modul Creator Studio dan urutan pengembangan

## Yang berjalan sekarang

| Tahap | Hasil | Batas sekarang |
| --- | --- | --- |
| Ide | Tiga sudut untuk satu topik | Berbasis aturan; bukan estimasi permintaan |
| Packaging | Judul, varian, arahan thumbnail, deskripsi | Tidak ada skor CTR atau rekomendasi yang diklaim dari data |
| Outline | Pembuka, isi, dan penutup bertimestamp (5/10/15 menit), shot list, jeda latihan | Durasi masih target sampai narasi direkam |
| Narasi dan worksheet | Learning Goal, teks narasi yang bisa diedit, lembar soal dan kunci terpisah | Draf berbasis aturan; perlu pemeriksaan guru sebelum dipakai |
| QA | Daftar cek fakta, hak aset, aksesibilitas, persetujuan | Pemeriksaan manusia belum digantikan |

Alur: **brief → ide → packaging → outline → catatan produksi → review manusia**. Pilihan pembuka menentukan ide, judul, thumbnail, serta adegan pertama. Durasi mengatur timeline, termasuk jeda soal. Satu draf menyimpan hasil dan tahapan, dapat diedit atau diekspor ke Markdown. Aplikasi menyiapkan teks dan arahan produksi; tidak membuat audio, media, atau unggahan. UI dan API memakai data yang sama. Antarmuka bahasa draf EN/ID tidak memerlukan layanan eksternal.

Lihat [Catatan Produksi Video](VIDEO-PRODUCTION.md) untuk temuan vidIQ, sinkronisasi audio dan animasi, serta rencana render lokal.

## Draf narasi dan worksheet dari silabus

1. Di [Creator Studio lokal](http://127.0.0.1:18081/), pilih **Silabus → Topik → Bagian → Use for a plan**. Pilih bahasa draf, kedalaman, proses kognitif Bloom, dan kata kerja soal. Satu kata kerja tidak otomatis menentukan tingkat Bloom; tuntutan soal dan bukti pemahaman tetap menentukan kedalamannya. Lihat [peta silabus](SYLLABUS-MAP.md) dan [panduan kedalaman](LEARNING-DEPTH.md).
2. Isi **Learning Goal** jika ingin tujuan yang lebih terukur. Jika kosong, Creator Studio membuat draf tujuan dari pilihan kata kerja dan topik. **Generate narration draft** menghasilkan pembuka, isi, dan penutup. Lengkapi arahan dalam kurung, contoh, dan alasan jawaban sebelum merekam.
3. **Buat, buka, edit, atau hapus** draf dari Saved plans. Kombinasi bagian silabus, tingkat, proses Bloom, kata kerja, dan bahasa yang sama hanya memiliki satu draf; untuk topik tanpa silabus, nama topik menggantikan bagian silabus. Tanda draf mengikuti data yang tersimpan, bukan checklist kemajuan belajar. Gunakan **Open existing draft** untuk melanjutkan. Jika dihapus, kombinasi itu bisa dibuat ulang. Draf lama tetap bisa dibuka; **Edit → Save changes** menambahkan struktur baru tanpa perlu membuat salinan.
4. Buka **Worksheet** dan **Separate answer key** untuk mengunduh dua berkas Markdown. Periksa berkas siswa sebelum dibagikan: kunci tidak ikut dalam unduhan soal. Bagian pengukuran AS 9702 dan kinematika IB yang sudah memiliki contoh memakai data orisinal dan solusi lengkap. Untuk bagian lain, lengkapi contoh pada latihan terpandu; kuncinya berupa kriteria jawaban terbuka.
5. Tautan **sumber resmi** tampil ketika bagian silabus dipilih; [peta silabus](SYLLABUS-MAP.md) dan [panduan kedalaman](LEARNING-DEPTH.md) juga tersedia dari brief, draf, dan unduhan. Tinjau bahwa tujuan, narasi, visual, soal, dan kunci mengukur kemampuan yang sama. Ikuti [panduan produksi](VIDEO-PRODUCTION.md) sebelum membuat audio atau video.

## Tahap berikutnya, urut menurut manfaat

1. **Riset kanal, read-only.** Tambahkan adapter resmi [YouTube Data API](https://developers.google.com/youtube/v3) dan [YouTube Analytics API](https://developers.google.com/youtube/analytics); pisahkan statistik publik dan statistik kanal sendiri yang memerlukan OAuth dan persetujuan pemilik. Simpan waktu pengambilan, rentang tanggal, dan sumber. Untuk video baru gunakan perbandingan umur publikasi setara, bukan ranking angka mentah. Kuota, timeout, exponential backoff, cache, dan pembatalan job harus eksplisit.
2. **Ruang kerja dan hak akses.** Pisahkan workspace/tenant pada setiap query. Terapkan owner, editor, reviewer dan viewer di backend. Tambahkan auth, sesi server, CSRF untuk mutasi, audit, penghapusan akses, retensi, dan uji penolakan lintas workspace. Rahasia hanya di secret store. Tidak ada akun produksi atau database bersama di tahap demo.
3. **Agen naskah, visual dan QA.** Satu worker per tugas yang dapat diputar ulang; input/output berversi dan tervalidasi. Gunakan adaptor model dengan mode fixture, limit biaya dan durasi, cancel, retry terbatas, serta review fakta dan latihan fisika. Anggap hasil riset dan masukan model sebagai data tak tepercaya. FFmpeg untuk render lokal dan subtitle; gunakan suara/aset hanya dengan izin pemilik. Teks awal sudah dibuat dari aturan lokal; generasi naskah lengkap dan audio belum tersedia.
4. **Tinjau lalu rilis.** Simpan snapshot final (video, judul, deskripsi, visibilitas, channel dan waktu). Owner menyetujui snapshot persis itu. Untuk publikasi kemudian gunakan OAuth dengan scope yang sesuai, kunci idempotensi, rekonsiliasi status, dan audit. Kredensial publish terpisah dari read-only. Saat koneksi gagal, jangan unggah ulang sebelum status pertama jelas.

**Kriteria P0:** satu topik fisika dapat menjadi draf lengkap untuk ditinjau dari dashboard, tanpa akses jaringan saat runtime. **Kriteria P1:** pemilik melihat data resmi kanal sendiri, bukan data fixture. Perlu OAuth proyek milik pemilik sebelum P1 dapat diuji nyata. Penerapan VPS/public, agen AI dan upload YouTube belum dibuka.


## Buku fisika × YouTube

Buku adalah sumber utama. Satu bab dapat memiliki versi video EN/ID atau beberapa jenis video (konsep, demonstrasi, latihan). Jangan membuat video baru apabila aset yang tepat sudah tayang. Katalog awal memasangkan ringkasan **AS Level 9702 Topik 01** dengan dua video yang sudah tayang. Memilih bab menambahkan tautan balik ke bacaan pada draf deskripsi. Aplikasi belum membaca isi bab secara otomatis dan belum mengubah halaman buku atau membuat QR.

Tujuan kanal tunggal: [Physics Ecosystem](https://studio.youtube.com/channel/UCwWKL24pCVZB0EgMgQkN8vA) (`UCwWKL24pCVZB0EgMgQkN8vA`). ID ini bukan kredensial. Status saat ini **target only**: aplikasi ini sendiri belum diberi akses OAuth. Koneksi yang dipakai untuk publikasi sebelumnya tidak memberikan token ke aplikasi baru. Saat upload diimplementasikan, cocokkan kanal OAuth dengan ID ini, jangan kirim draf otomatis, dan catat URL setelah YouTube mengonfirmasi visibilitas. Setelah disetujui, antrean boleh mengunggah dan menayangkan **versi yang disetujui itu** tanpa klik ulang. Untuk integrasi sendiri, lihat [videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert), termasuk batas visibilitas untuk proyek API yang belum diaudit.


Lihat [Panduan Kedalaman Belajar](LEARNING-DEPTH.md) untuk kata kerja soal, konsep inti, praktikum, dan bukti pemahaman per tingkat.

## Preset durasi video

- **5 menit**, pengenalan atau review satu gagasan.
- **10 menit (default)**, satu tujuan belajar, satu contoh lengkap, dan satu soal transfer yang harus dijelaskan alasannya. Pembuka 0:00–0:30; isi sampai 9:15; penutup sampai 10:00.
- **15 menit**, praktikum, pembacaan grafik, atau soal beberapa langkah.

Ini keputusan desain, bukan batas durasi dari penelitian. Riset [durasi dan keterlibatan MOOC](https://juhokim.com/files/LAS2014-Engagement.pdf), [segmentasi](https://maria-wirzberger.de/wp-content/uploads/2019/01/Rey2019_Article_AMeta-analysisOfTheSegmentingE.pdf), dan [kuis di sela kuliah](https://pmc.ncbi.nlm.nih.gov/articles/PMC3631699/) mendukung pemisahan subbagian dan cek pemahaman. Tontonan yang bertahan tidak membuktikan pemahaman; gunakan soal dengan konteks baru.
