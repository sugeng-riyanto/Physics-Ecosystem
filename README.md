# Physics Ecosystem — Creator Studio

Ruang kerja untuk merencanakan video edukasi fisika: dari topik hingga draf judul, arahan thumbnail, outline, dan pemeriksaan sebelum publikasi. Proyek ini berdiri sendiri, bukan bagian ScanGrade atau ScanMeet, dan tidak berafiliasi dengan vidIQ.

**Status:** prototipe lokal. Empat tahap saat ini berbasis aturan, bukan agen LLM atau analitik YouTube. Tidak mengambil statistik sungguhan, tidak membuat video, dan tidak bisa memublikasikan apa pun.

## Referensi kurikulum

[Indeks Referensi Silabus](docs/SYLLABUS-REFERENCES.md) dan [Peta Silabus per Topik dan Bagian](docs/SYLLABUS-MAP.md) mencakup Cambridge, Kurikulum Indonesia, IB, dan OSN 2026. Dashboard menampilkan Silabus → Topik → Bagian, checklist tersimpan di browser yang sama, dan bagian terpilih dapat mengisi brief video.

[Panduan kedalaman belajar](docs/LEARNING-DEPTH.md) memetakan kata kerja soal, konsep inti, dan praktikum dari Dasar ke Lanjut untuk setiap jalur. Ini bukan glosarium resmi lintas kurikulum.

## Draf video dan lembar kerja

Di Creator Studio pilih bagian silabus, bahasa, kedalaman, proses Bloom dan kata kerja. Learning Goal terisi pada draf bila tidak ditulis manual. Buat, buka, edit, atau hapus draf; satu kombinasi hanya punya satu draf. Badge daftar silabus berasal dari draf yang benar-benar tersimpan dan terpisah dari checklist kemajuan belajar. Draf lama tetap dapat dibuka dan bisa ditingkatkan lewat Edit → Simpan.

Narasi Pembuka / Isi / Penutup adalah draf awal untuk ditinjau, belum rekaman. Worksheet dan kunci memiliki unduhan Markdown terpisah, dengan rujukan silabus. Beberapa bagian memakai soal orisinal dengan data dan solusi lengkap; bagian lain memakai latihan terpandu dan kriteria jawaban, untuk dilengkapi dengan contoh pelajaran. Tidak mengunggah ke YouTube maupun menerbitkan draf.

## Jalankan di laptop

Butuh Rust (lihat `rust-toolchain.toml`) dan compiler C untuk dependensi native. Node.js 24 + npm diperlukan hanya saat membangun ulang CSS. CSS hasil kompilasi sudah disertakan, jadi dashboard tidak bergantung pada CDN.

```bash
cargo run --locked
```

Buka **http://127.0.0.1:8080**. Coba topik **Besaran Fisika dan Satuan**, pilih Bahasa Indonesia, durasi 5/10/15 menit (default 10), dan cara membuka. Pilih bab pendamping dari katalog, lalu tambahkan audiens serta tujuan belajar bila perlu. Satu brief mengisi semua tahap; buka hasilnya untuk meninjau dan mengunduh Markdown. Mode default menyimpan maksimal 100 draf di memori. Untuk penyimpanan lokal lintas restart, tetapkan `CREATOR_LOCAL_DRAFTS` ke path absolut file JSON dalam folder privat yang dapat ditulis. Jalankan hanya satu instance per file; opsi ini tidak digunakan bila `DATABASE_URL` aktif. **Jangan ekspos server demo ini ke internet**, karena belum memiliki login maupun RBAC.

Untuk mengubah frontend:

```bash
npm ci --ignore-scripts
npm run css:build
cargo fmt --check
cargo test --locked
```

### PostgreSQL opsional

Pakai database kosong dan khusus proyek ini. Isi `DATABASE_URL` hanya di environment lokal. Jika disetel, kegagalan koneksi atau migrasi menghentikan startup (tidak diam-diam kembali ke memori). Jangan arahkan ke database ScanGrade, ScanMeet, atau produksi tanpa provisioning terpisah. Untuk VPS: sambung dari sesi privat melalui jalur terenkripsi; aplikasi prototipe tetap loopback-only.

```bash
# Contoh dengan database lokal khusus dan autentikasi dev yang telah disiapkan.
DATABASE_URL=postgresql://localhost/physics_ecosystem cargo run --locked
# Jalankan tes ini hanya pada database tes kosong dan disposable.
TEST_DATABASE_URL=postgresql://localhost/physics_ecosystem_test cargo test --locked postgres_crud -- --ignored
```

### API lokal

- `GET /api/learning-depth`: profil panduan pembelajaran, tiga tingkat untuk tiap silabus.
- `GET /api/syllabi`: indeks topik/bagian dari sembilan silabus atau panduan.
- `GET /api/catalog`: satu bab percontohan dengan video EN/ID dan tujuan kanal yang sudah ditetapkan, tanpa akses publikasi.
- `GET /health`: liveness aplikasi, bukan pemeriksaan dependensi.
- `POST /api/plans`: buat draf dari `{"topic":"Besaran Fisika dan Satuan","language":"id"}` (`id` atau `en`). Opsional: objek `brief` dengan `duration_seconds` (300/600/900), `angle` (`prediction`, `demonstration`, `misconception`), `audience`, `objective`, serta `depth` (`basic`, `intermediate` atau `advanced`) dan rujukan `chapter_id` atau `syllabus_section_id`. Data lama dan permintaan tanpa `brief` tetap didukung.
- `GET /api/plans`: 100 draf terbaru.
- `GET /api/plans/{id}`, `PUT /api/plans/{id}` dengan bentuk data yang sama, `DELETE /api/plans/{id}`: baca, regenerasi, dan hapus draf.

Lihat [rencana integrasi](docs/CREATOR-AGENTS.md). Fondasi ini tidak memerlukan kunci Google, vidIQ maupun layanan AI untuk dicoba.
