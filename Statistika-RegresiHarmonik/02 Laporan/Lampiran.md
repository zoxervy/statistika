---
tipe: bagian
tags: [statistika, regresi-harmonik, laporan]
---

# Lampiran

Naskah laporan memuat dua kelompok tangkapan layar sesuai arahan dosen pengampu ([[K09 Lampiran tangkapan BPS dan Excel]]) dan satu pemeriksaan tambahan pada Lampiran C.

## Lampiran A: Tangkapan Layar Tabel 1.2.1 BPS Kota Mataram
Menyajikan bukti autentik halaman publikasi *Kota Mataram dalam Angka* untuk 6 edisi penerbitan BPS (satu gambar per halaman):
- **Gambar A.1:** Publikasi Edisi 2021 (Data Tahun 2020), Halaman PDF 78.
- **Gambar A.2:** Publikasi Edisi 2022 (Data Tahun 2021), Halaman PDF 84.
- **Gambar A.3:** Publikasi Edisi 2023 (Data Tahun 2022), Halaman PDF 79.
- **Gambar A.4:** Publikasi Edisi 2024 (Data Tahun 2023), Halaman PDF 80.
- **Gambar A.5:** Publikasi Edisi 2025 (Data Tahun 2024), Halaman PDF 73.
- **Gambar A.6:** Publikasi Edisi 2026 (Data Tahun 2025), Halaman PDF 73.

## Lampiran B: Tangkapan Layar Lembar Kerja Excel

Berkas sumber: `Berkas/Data_Curah_Hujan_Mataram_Bab3.xlsx` (versi rapi pengguna, 2 Nov 2026; tiga sheet: Data, Ringkasan, Deret Waktu; hanya data dan statistik deskriptif, tanpa regresi). Gambar diekspor langsung dari Excel per sheet lalu dimasukkan ke docx.

Isi di docx:
- **Gambar B.1:** Sheet Data: curah hujan bulanan 2020–2025 (tahun × bulan) beserta rata-rata tahunan dan bulanan.
- **Gambar B.2:** Sheet Ringkasan: statistik deskriptif, statistik per tahun, rata-rata per bulan, dan grafik.

Sheet Deret Waktu (format panjang 72 baris) tidak ditampilkan; isinya sama dengan sheet Data.

Tidak ada tangkapan yang memuat koefisien, uji F, R², RMSE, atau ramalan: angka itu disajikan di [[Bab IV Hasil dan Pembahasan]] ([[Aturan Kerja]]). Tangkapan lama yang memuat hasil regresi sudah dipindah ke `arsip_di_luar_bab3/`.

## Lampiran C. Pengaruh data 2024 terhadap hasil model

BPS merevisi rata-rata 2024 tanpa merinci nilai bulanan penggantinya (Subbab 3.5). Sebagai pemeriksaan, kami menaksir ulang model dengan dua pilihan pengeluaran data. Nomor bulan asli dipertahankan agar posisi setiap bulan dalam siklus tahunan tidak berubah.

| Data yang digunakan | n | R² | RMSE (mm) | F | Tertinggi | Terendah |
|---|---:|---:|---:|---:|---|---|
| Seluruh bulan | 72 | 0,4696 | 97,89 | 30,54 | Januari | Juli |
| Tanpa Desember 2024 | 71 | 0,4928 | 86,59 | 33,03 | Januari | Juli |
| Tanpa tahun 2024 | 60 | 0,5086 | 84,43 | 29,50 | Januari | Juli |

*Sumber pengolahan data (2026), bagian `uji_kepekaan` pada `Berkas/bab4/hasil_bab4.json`.*

Ketiga skenario menghasilkan bulan tertinggi dan terendah yang sama. Karena himpunan datanya berbeda, RMSE yang lebih kecil tidak membuktikan bahwa menghapus data 2024 memperbaiki ramalan. Hasil utama memakai seluruh 72 bulan.

Terkait: [[Status Laporan Revisi]], [[Data BPS 72 Bulan]].
