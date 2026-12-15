---
tipe: bagian
tags: [statistika, regresi-harmonik, laporan]
---

# Lampiran

Paragraf pengantar dan Lampiran C disamakan dengan [[Laporan-Statistika-Pangkas-v6.docx]] (15 Des 2026). Naskah laporan memuat dua kelompok tangkapan layar sesuai arahan dosen pengampu ([[K09 Lampiran tangkapan BPS dan Excel]]) dan satu pemeriksaan tambahan pada Lampiran C.

## Lampiran A: Tangkapan Layar Tabel 1.2.1 BPS Kota Mataram
Pada setiap tangkapan Tabel 1.2.1, kolom jumlah curah hujan memuat nilai bulanan dari Januari sampai Desember. Baris "Kota Mataram" menunjukkan rata-rata 12 bulan tersebut. *(Teks Word v6.)*

Enam edisi BPS, satu gambar per halaman:
- **Gambar A.1** Tabel 1.2.1 Kota Mataram dalam Angka 2021 (data 2020, halaman PDF 78)
- **Gambar A.2** Tabel 1.2.1 Kota Mataram dalam Angka 2022 (data 2021, halaman PDF 84)
- **Gambar A.3** Tabel 1.2.1 Kota Mataram dalam Angka 2023 (data 2022, halaman PDF 79)
- **Gambar A.4** Tabel 1.2.1 Kota Mataram dalam Angka 2024 (data 2023, halaman PDF 80)
- **Gambar A.5** Tabel 1.2.1 Kota Mataram dalam Angka 2025 (data 2024, halaman PDF 73)
- **Gambar A.6** Tabel 1.2.1 Kota Mataram dalam Angka 2026 (data 2025, halaman PDF 73)

## Lampiran B: Tangkapan Layar Lembar Kerja Excel

Berkas sumber: `Berkas/Data_Curah_Hujan_Mataram_Bab3.xlsx` (versi rapi pengguna, 2 Nov 2026; tiga sheet: Data, Ringkasan, Deret Waktu; hanya data dan statistik deskriptif, tanpa regresi). Gambar diekspor langsung dari Excel per sheet lalu dimasukkan ke docx.

Teks Word v6: Dalam lembar kerja Data_Curah_Hujan_Mataram_Bab3.xlsx, sel berwarna biru memuat angka dari publikasi BPS. Sel lainnya berisi rumus Excel (AVERAGE, MEDIAN, MODE, STDEV, MIN, MAX, COUNT).

Isi di docx:
- **Gambar B.1:** Sheet Data: curah hujan bulanan 2020–2025 (tahun × bulan) beserta rata-rata tahunan dan bulanan.
- **Gambar B.2:** Sheet Ringkasan: statistik deskriptif, statistik per tahun, rata-rata per bulan, dan grafik.

Sheet Deret Waktu (format panjang 72 baris) tidak ditampilkan; isinya sama dengan sheet Data.

Tidak ada tangkapan yang memuat koefisien, uji F, R², RMSE, atau ramalan: angka itu disajikan di [[Bab IV Hasil dan Pembahasan]] ([[Aturan Kerja]]). Tangkapan lama yang memuat hasil regresi sudah dipindah ke `arsip_di_luar_bab3/`.

## Lampiran C. Pengaruh data 2024 terhadap hasil model

BPS merevisi rata-rata tahun 2024 tanpa mencantumkan nilai pengganti untuk tiap bulan (Subbab 3.5). Untuk melihat seberapa besar pengaruh data tersebut, kami menaksir ulang model tanpa Desember 2024, lalu tanpa seluruh data tahun 2024. Setiap pengamatan tetap memakai nomor bulan semula agar posisinya dalam siklus tahunan tidak bergeser.

| Data yang digunakan | n | R² | RMSE (mm) | F | Tertinggi | Terendah |
|---|---:|---:|---:|---:|---|---|
| Seluruh bulan | 72 | 0,4696 | 97,89 | 30,54 | Januari | Juli |
| Tanpa Desember 2024 | 71 | 0,4928 | 86,59 | 33,03 | Januari | Juli |
| Tanpa tahun 2024 | 60 | 0,5086 | 84,43 | 29,50 | Januari | Juli |

*Sumber: pengolahan data (2026), bagian `uji_kepekaan` pada `Berkas/bab4/hasil_bab4.json`.*

Pada ketiga skenario, ramalan tertinggi jatuh pada Januari dan terendah pada Juli. RMSE lebih kecil ketika sebagian data dikeluarkan, tetapi setiap skenario menggunakan kumpulan pengamatan yang berbeda. Karena itu, penurunan RMSE belum membuktikan bahwa menghapus data 2024 akan memperbaiki ramalan. Model utama tetap menggunakan seluruh 72 bulan.

Terkait: [[Status Laporan Revisi]], [[Data BPS 72 Bulan]].
