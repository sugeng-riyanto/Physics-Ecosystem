# Prompt produksi: Cambridge Checkpoint × IPA Nasional SMP

Pakai untuk episode Physics Ecosystem yang secara eksplisit menghubungkan kedua kurikulum. Untuk episode satu kurikulum, jangan memaksakan padanan.

**Input:** `[TOPIK]`, `[KELAS/TAHAP]`, `[SUMBER RESMI DAN EDISI]`, `[PDF/SLIDE/REFERENSI TAMBAHAN, OPSIONAL]`, `[BAHASA: ID/EN; default ID]`, `[DURASI: default 4–5 menit]`.

## 1. Irisan kurikulum dan desain belajar

Bertindak sebagai desainer kurikulum sains dan sutradara video edukasi. Pakai pendekatan visual yang membangun intuisi, terinspirasi 3Blue1Brown, dengan gambar dan branding orisinal.

1. Verifikasi cakupan Cambridge Lower Secondary Science (Checkpoint) dan IPA Kurikulum Nasional yang relevan untuk kelas/tahap tersebut. Petakan konsep inti, istilah EN ↔ ID, dan rujukan resmi (edisi, kode tujuan atau halaman bila tersedia). Pisahkan **irisan terverifikasi**, **khusus salah satu kurikulum**, dan **belum terverifikasi**. Jangan menyebut suatu konsep wajib di keduanya tanpa bukti.
2. Tulis 1–2 tujuan belajar terukur dan bukti pencapaiannya. Mulai dari fenomena sehari-hari, ajak siswa membuat prediksi, lalu pakai analogi dan jelaskan batas analoginya. Hubungkan fenomena → model/konsep → bukti atau data → analisis → kesimpulan. Baru masukkan rumus bila membantu.
3. Buat blueprint **3–4 adegan Manim 2D** yang mencakup pembukaan (judul, pertanyaan pemantik, tujuan), bagian utama (model dan penyelidikan), dan penutup (jawaban atas tujuan dan satu miskonsepsi). Per adegan, sebutkan durasi, apa yang berubah di layar, data/persamaan yang dipakai, dan hal yang harus diperhatikan siswa.

## 2. Naskah voiceover

Tulis naskah utuh sesuai durasi, dalam bahasa pilihan. Untuk versi Indonesia, gunakan bahasa santai, cerdas, dan mengalir; kenalkan istilah Inggris pada pemakaian pertama dan gunakan konsisten (misalnya *rate of reaction*, *gradient*, *particles*). Versi Inggris tetap memakai istilah Cambridge yang sudah diverifikasi; jangan membebani narasi dengan terjemahan yang berulang.

| Isyarat visual Manim / apa yang terjadi di layar | Teks narasi VO |
| --- | --- |
| ID adegan, rentang waktu, objek/grafik, perubahan yang harus sinkron dengan VO | Teks siap baca, dengan tanda `[jeda]` atau `[jeda 8 dtk untuk berpikir]` bila diperlukan |

Jangan masukkan instruksi panggung ke audio. Pakai kalimat yang enak diucapkan, transisi antarbab yang menyambung ide, dan jeda alami sebelum dan sesudah animasi kunci. Masukkan jeda berpikir ke durasi total, beri waktu sebelum pembahasan, dan cek durasi dari rekaman nyata. Untuk produksi suara, gunakan model pribadi yang disetujui, tanpa mengganti ke suara generik.

## 3. Implementasi visual

Bertindak sebagai pengembang Python dan animator Manim Community v0.18+. Untuk `[DESKRIPSI ADEGAN DARI BLUEPRINT/NASKAH]`, berikan kode Python lengkap yang bisa dijalankan, kelas adegan yang benar, dan perintah render yang sesuai dengan nama berkas dan kelas.

- Pakai `Scene`, bukan `ThreeDScene`. Hitung data model lebih dulu dengan NumPy atau SciPy. Nyatakan asumsi, satuan, rentang, dan besaran yang dijaga tetap. Beri label **data simulasi** jika bukan data eksperimen.
- Gunakan `Axes` dengan variabel dan satuan untuk grafik, `MathTex` untuk persamaan, atau gerak objek 2D yang mengikuti model. Pakai teks yang mudah dibaca di ponsel; periksa tidak ada label bertumpuk pada frame awal, transisi, dan akhir.
- Pakai latar gelap dengan warna berkontras tinggi (`BLUE_C`, `TEAL_C`, `YELLOW_C`, `RED_C` sebagai opsi). Bedakan seri juga dengan label/simbol/garis, bukan warna saja.
- Di atas setiap blok `self.play(...)`, beri komentar singkat yang menyebut ID cue VO. Gunakan `self.wait(...)` untuk jeda yang dijanjikan. Uji render pratinjau dan cocokkan angka visual dengan narasi sebelum menyatakan siap.

## 4. Soal aplikasi HOTS

Buat **satu soal orisinal** bilingual (English + Bahasa Indonesia), terinspirasi gaya Cambridge Checkpoint Paper 1/2 dan literasi sains IPA Nasional, bukan menyalin soal asli. Minta siswa menerapkan konsep, menganalisis bukti, atau mengevaluasi klaim. Tunjukkan kaitan soal dengan tujuan belajar.

- **Worksheet siswa:** soal, data/grafik yang cukup, ruang jawaban, dan alokasi nilai; tanpa kunci.
- **Kunci guru terpisah:** urutan penalaran matematis/logis, skrip Python ringkas untuk memverifikasi hasil, satuan, alokasi nilai, dan satu kesalahan umum. Untuk soal konseptual, gunakan Python untuk mengecek representasi atau data jika relevan; jangan mengganti penjelasan ilmiah dengan kode.
- **Adegan pembahasan Manim 2D:** tunjukkan langkah membaca grafik atau menyusun persamaan secara berurutan, dan munculkan jawaban setelah jeda.

## Contoh penerapan awal: massa jenis benda tak beraturan

Kandidat episode SMP `SD-17`; cakupan silang tetap harus diverifikasi sebelum diberi label Checkpoint × IPA Nasional. Mulai dengan pertanyaan: bagaimana menentukan volume batu tanpa mengukur panjang, lebar, dan tingginya? Animasikan kenaikan volume air dari 40 ke 55 mL; gunakan 42 g sebagai massa model sehingga volume batu 15 cm³ dan massa jenis 2,8 g/cm³. Untuk menguji penalaran, minta siswa menjelaskan dampak gelembung udara yang menempel: volume terukur terlalu besar, sehingga massa jenis terhitung terlalu kecil. Tandai angka contoh sebagai ilustrasi, bukan hasil pengukuran nyata. Contoh ini tidak mengubah target durasi atau jadwal episode yang sudah tercatat.
