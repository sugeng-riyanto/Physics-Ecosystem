# Modul Creator Studio dan urutan pengembangan

## Yang berjalan sekarang

| Tahap | Hasil | Batas sekarang |
| --- | --- | --- |
| Ide | Tiga sudut untuk satu topik | Berbasis aturan; bukan estimasi permintaan |
| Packaging | Judul, varian, arahan thumbnail, deskripsi | Tidak ada skor CTR atau rekomendasi yang diklaim dari data |
| Outline | Pembuka, isi, dan penutup bertimestamp (5/10/15 menit), shot list, jeda latihan | Belum menulis naskah penuh, suara, maupun render video |
| QA | Daftar cek fakta, hak aset, aksesibilitas, persetujuan | Pemeriksaan manusia belum digantikan |

Alur: **brief → ide → packaging → outline → catatan produksi → review manusia**. Pilihan pembuka menentukan ide, judul, thumbnail, serta adegan pertama. Durasi mengatur timeline, termasuk jeda soal. Satu draf menyimpan hasil dan tahapan, dapat diedit atau diekspor ke Markdown. Tahap produksi hanya menyiapkan arahan; tidak membuat narasi, media, atau unggahan. UI dan API memakai data yang sama. Antarmuka bahasa draf EN/ID tidak memerlukan layanan eksternal.

Lihat [Catatan Produksi Video](VIDEO-PRODUCTION.md) untuk temuan vidIQ, sinkronisasi audio dan animasi, serta rencana render lokal.

## Tahap berikutnya, urut menurut manfaat

1. **Riset kanal, read-only.** Tambahkan adapter resmi [YouTube Data API](https://developers.google.com/youtube/v3) dan [YouTube Analytics API](https://developers.google.com/youtube/analytics); pisahkan statistik publik dan statistik kanal sendiri yang memerlukan OAuth dan persetujuan pemilik. Simpan waktu pengambilan, rentang tanggal, dan sumber. Untuk video baru gunakan perbandingan umur publikasi setara, bukan ranking angka mentah. Kuota, timeout, exponential backoff, cache, dan pembatalan job harus eksplisit.
2. **Ruang kerja dan hak akses.** Pisahkan workspace/tenant pada setiap query. Terapkan owner, editor, reviewer dan viewer di backend. Tambahkan auth, sesi server, CSRF untuk mutasi, audit, penghapusan akses, retensi, dan uji penolakan lintas workspace. Rahasia hanya di secret store. Tidak ada akun produksi atau database bersama di tahap demo.
3. **Agen naskah, visual dan QA.** Satu worker per tugas yang dapat diputar ulang; input/output berversi dan tervalidasi. Gunakan adaptor model dengan mode fixture, limit biaya dan durasi, cancel, retry terbatas, serta review fakta dan latihan fisika. Anggap hasil riset dan masukan model sebagai data tak tepercaya. FFmpeg untuk render lokal dan subtitle; gunakan suara/aset hanya dengan izin pemilik. Narasi dan audio bukan fitur otomatis pada demo.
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
