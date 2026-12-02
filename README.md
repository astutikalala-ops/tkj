# Website TKJ Muhi

Website profil dan informasi Kompetensi Keahlian Teknik Komputer dan Jaringan (TKJ)
SMK Muhammadiyah 1 Yogyakarta.

## Struktur folder

- `index.html` — halaman Beranda
- `kurikulum/index.html` — halaman Kurikulum
- `prestasi/index.html` — halaman Prestasi
- `kontak/index.html` — halaman Kontak
- `pendaftaran/index.html` — halaman Pendaftaran
- `assets/` — foto dokumentasi praktik siswa
- `CATATAN-REVISI.txt` — catatan perubahan proyek

## Menjalankan secara lokal

Buka `index.html` di browser. Website menggunakan Tailwind CSS CDN dan Google Fonts,
jadi koneksi internet diperlukan agar seluruh gaya huruf dan komponen tampil optimal.

## Publish ke GitHub Pages

1. Buat repository baru di GitHub.
2. Ekstrak seluruh isi ZIP ini.
3. Upload **isi folder** ke root repository (pastikan `index.html` berada langsung di root).
4. Buka **Settings → Pages**.
5. Pada **Build and deployment**, pilih **Deploy from a branch**.
6. Pilih branch `main` dan folder `/ (root)`, lalu klik **Save**.
7. Tunggu proses deploy selesai; alamat website akan muncul di halaman GitHub Pages.

## Catatan

- Navigasi halaman utama, kurikulum, prestasi, kontak, dan pendaftaran sudah diarahkan
  ke file HTML yang tersedia.
- Tombol Lab TKJ diarahkan ke bagian video praktik pada halaman Beranda.
- Video YouTube menggunakan ID `LGdzgJoa31A`.
- Konten yang masih memakai tautan contoh atau `#` perlu diperiksa dan diganti
  dengan tautan resmi sebelum website dipublikasikan.
- Gambar dan font yang dimuat dari layanan eksternal memerlukan koneksi internet.

## Foto dokumentasi

Foto praktik siswa disimpan lokal di folder `assets/`, sehingga ikut terunggah bersama website.
Gambar ditampilkan dengan mode `contain` agar bagian foto tidak terpotong.
