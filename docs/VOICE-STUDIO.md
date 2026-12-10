# Rekam sampel suara untuk Physics Ecosystem

Buka **Voice Studio** dari Creator Studio, atau `http://127.0.0.1:18081/voice-studio` di Chrome/Edge pada PC yang menjalankan aplikasi. Pilih bahasa, gaya, lalu pilih **Mulai rekam**. Beri izin mikrofon ke browser; kamera tidak diminta. Tunggu hitung mundur, sisakan sekitar satu detik hening, baca teksnya, lalu **Berhenti**. Tunggu **Tersimpan di database lokal**, lalu putar pratinjau atau unduh salinan.

## Delapan take

Mulai dari **Santai** (Bahasa Indonesia dan English), lalu **Semangat**, **Profesional**, dan **Formal**. Santai adalah titik awal untuk narasi sehari-hari; Semangat untuk pembuka atau prediksi, Profesional untuk uraian konsep, Formal untuk metode dan kesimpulan. Setiap take memakai topik fisika yang sama agar perbedaan ritme dan ekspresi mudah dibandingkan.

- Ruangan tenang, posisi mikrofon stabil sekitar 15–20 cm dan sedikit di samping mulut. Jangan pakai backsound, reverb, atau noise gate saat merekam sampel.
- `/` adalah jeda pendek, `//` satu ketukan lebih panjang. Jangan membacakan simbol. Huruf kapital pada ejaan bantu menandai tekanan suku kata.
- Untuk English, baca baris asli dengan suara sendiri. Ejaan bantu Indonesia hanya perkiraan. Pelankan bunyi baru, bukan seluruh kalimat. Latih *th* seperti *think* dan *this*, serta *r* Inggris yang tidak digulung. Tombol kata memakai suara en-US **lokal** jika browser menyediakannya.
- Rekaman selesai disimpan ke PostgreSQL lokal bila dikonfigurasi. Jika database mati, unduh hasilnya sebelum tab ditutup. Tidak ada unggahan ke layanan suara atau ke YouTube. Maksimum tiga menit per take.

Rekaman manusia dapat digunakan sebagai narasi tanpa kloning. Jika nanti dipakai untuk membuat atau memperbarui voice model, kirim sampel secara sengaja dan minta persetujuan terpisah sebelum menggunakan penyedia. Tidak ada angka kemiripan yang dijanjikan. Bandingkan karakter suara, artikulasi, ritme, dan naturalitas lewat uji dengar. 

## Penyimpanan lokal
Set `VOICE_DATABASE_URL` untuk database PostgreSQL terpisah yang dimiliki pengguna aplikasi. Migrasi dibuat otomatis, terpisah dari database draf. Gunakan socket Unix privat atau jaringan privat; prototipe Voice Studio hanya untuk satu pengguna di loopback dan belum mempunyai login. Jangan meneruskannya melalui reverse proxy publik. Batas pustaka: 100 rekaman, 8 MiB per rekaman, 160 MiB total audio. Audio singkat dan metadata tersimpan atomik dalam PostgreSQL; siapkan pg_dump dan uji restore sebelum memindahkannya. Untuk versi multi-pengguna di VPS, tambahkan autentikasi, pembatasan akses per pemilik, dan penyimpanan file privat bila volume audio tumbuh.

Dari halaman utama, buka **Voice Library** untuk menambahkan WAV/WEBM/OGG/M4A, memutar, mengunduh, mengganti metadata, atau menghapus entri. Hapus entri tidak menghapus arsip asli. General American adalah target pelafalan untuk narasi English, bukan perubahan pada sampel. Direktori `local-voice/` diabaikan Git dan tidak boleh diunggah ke repo publik.
