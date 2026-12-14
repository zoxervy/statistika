---
tipe: panduan
tags: [statistika, regresi-harmonik, panduan]
---

# Mulai Di Sini

**Versi lima tahap** · [[Laporan Ringkas]] · [[Alur Regresi Harmonik]] · [[Presentasi Lima Tahap]]

PDF dan video lama merupakan bahan pendamping versi sebelumnya.

Catatan ini untuk anggota kelompok yang belum paham statistika sama sekali. Semua istilah dijelaskan dari nol, dengan contoh angka kecil. Baca berurutan; tiap istilah punya catatan sendiri di folder `Konsep/`.

## Penelitian ini tentang apa, dalam satu paragraf
Hujan di Kota Mataram tidak turun merata sepanjang tahun. Rata-rata Desember (2020–2025) 350,9 mm, rata-rata Juli hanya 43,2 mm. Pola ini berulang tiap tahun. Kami ingin tahu: kalau pola berulang itu ditulis sebagai satu rumus gelombang, seberapa cocok rumus itu dengan hujan 2020–2025, dan berapa tebakannya untuk tiap bulan tahun 2026? Rumus dibuat dari seluruh 72 bulan, karena dosen meminta langsung meramal 2026.

## Analogi pegangan
Bayangkan jam dinding yang jarumnya berputar satu putaran penuh tiap 12 bulan. Posisi jarum menentukan "hujan sedang banyak atau sedikit". Rumus kami hanya mencari tiga angka: rata-rata, pengali sinus dan pengali kosinus. Tiga angka itu cukup untuk menggambar satu gelombang tahunan.

## Bahan
- 72 angka: curah hujan bulanan Januari 2020 sampai Desember 2025, dari buku BPS *Kota Mataram dalam Angka* (data asal BMKG).
- Ke-72 angka dipakai semua untuk membuat rumus. Tidak ada data uji ([[Konsep Data Latih dan Data Uji]] menjelaskan kenapa).
- Penelitian dasar: Kusdarwati dkk. (2023) untuk cara kerja, dan Astuti dkk. (2018) yang dulu meneliti hujan Mataram dengan deret Fourier dan kini kami lanjutkan dengan data baru ([[Keputusan Ramal 2026 dan Dasar Penelitian]]).

## Langkah kerja (Bab III, subbab 3.9)
1. Periksa dan susun 72 pengamatan menurut bulan.
2. Hitung mean, median, modus, simpangan baku sampel, minimum dan maksimum. Lihat pola pada grafik.
3. Buat prediktor sinus dan kosinus untuk satu siklus 12 bulan. Cari tiga koefisien dengan OLS.
4. Bandingkan gelombang dengan garis rata-rata menggunakan uji F. Periksa R², Adjusted R², RMSE dan grafik aktual terhadap dugaan.
5. Masukkan nomor bulan 72 sampai 83 untuk meramalkan Januari sampai Desember 2026.

## Batas laporan
Naskah di vault memuat **Bab I sampai Bab V**. Bab I–III berisi latar belakang, teori, dan cara kerja. Angka hasil model dan ramalan 2026 ada di [[Bab IV Hasil dan Pembahasan]]. Jawaban ringkas atas rumusan masalah dan saran ada di [[Bab V Kesimpulan dan Saran]].

## Urutan baca
1. [[01 Abstrak dan Kata Pengantar]]
2. [[02 Bab I Pendahuluan]]
3. [[03 Bab II Kajian Pustaka]]
4. [[04 Bab III Metode Penelitian]]
5. [[05 Bedah 15 Artikel dan Rujukan]] *(isi tiap artikel, di mana dipakai, dan kenapa menunjang penelitian ini)*

Tiap catatan Panduan memakai pola yang sama: **Isi** (apa yang tertulis), **Artinya** (bahasa biasa), **Alasan** (kenapa ditulis begitu), **Kalau ditanya dosen** (jawaban pendek). Bagian **Belum beres** menandai hal yang masih dicek; jangan dijawab seolah sudah pasti.

## Kamus istilah (urut dari paling dasar)
Dasar data:
- [[Konsep Curah Hujan dan Milimeter]]
- [[Konsep Monsun dan El Nino]]
- [[Konsep Sumber Data BPS]]
- [[Konsep Keanehan Data]]
- [[Konsep Skala dan Variabel]]
- [[Konsep Populasi dan Sampel]]

Statistik deskriptif:
- [[Konsep Mean Median Modus]]
- [[Konsep Varians Sampel]]
- [[Konsep Simpangan Baku]]

Inti metode:
- [[Konsep Deret Waktu dan Pola Musiman]]
- [[Konsep Regresi Harmonik dan Gelombang Sinus Kosinus]]
- [[Konsep Estimasi OLS]]
- [[Konsep Hipotesis dan Uji F]]
- [[Konsep R-Squared dan Goodness of Fit]]

Menilai model:
- [[Konsep RMSE dan MAE]] (RMSE dipakai bersama R²)
- [[Konsep Data Latih dan Data Uji]] (kenapa tidak dipakai lagi)
- [[Konsep Baseline Ramalan Rata-rata]] (tidak dipakai lagi)

Pustaka:
- [[05 Bedah 15 Artikel dan Rujukan]]
- [[Konsep Deret Fourier dan Metode Lain di Tabel 2.1]]
- [[Konsep Penelitian Terdahulu Harmonik]]
- [[Konsep Rujukan Teori dan Daftar Pustaka]]

Aturan main proyek: [[Aturan Kerja]]. Kembali: [[00 Peta Proyek]]
