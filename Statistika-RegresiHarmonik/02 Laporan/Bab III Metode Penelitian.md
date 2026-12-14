---
tipe: bab
tags: [statistika, regresi-harmonik, laporan]
---

# Bab III Metode Penelitian

## 3.1 Jenis Penelitian
Penelitian kuantitatif dengan data sekunder deret waktu; analisisnya deskriptif (merangkum data) dan prediktif (memodelkan pola musiman dan meramalkan dengan regresi harmonik).

## 3.2 Lokasi dan Waktu Penelitian
Kota Mataram, Provinsi Nusa Tenggara Barat, data Januari 2020 sampai Desember 2025. Pengumpulan dan pengolahan data dilakukan pada Oktober sampai November 2026.

## 3.3 Metode Pengumpulan Data
Studi dokumen: kolom jumlah curah hujan (mm) pada Tabel 1.2.1 dibaca dari publikasi *Kota Mataram dalam Angka* edisi 2021 sampai 2026 (Badan Pusat Statistik Kota Mataram, 2021, 2022, 2023, 2024, 2025, 2026). Satu edisi memuat satu tahun, sehingga edisi N berisi data tahun N−1 (Tabel 3.1; tangkapan halaman pada Lampiran A). Data tidak diunduh dari portal data online BMKG karena unduhan dibatasi dua tahun per permintaan dan memerlukan akun.

**Tabel 3.1 Sumber data tiap tahun**

| Tahun data | Publikasi | Halaman PDF | Stasiun pada judul tabel |
|---|---|---|---|
| 2020 | Kota Mataram dalam Angka 2021 | 78 | BMKG Lombok Barat |
| 2021 | Kota Mataram dalam Angka 2022 | 84 | BMKG Lombok Barat |
| 2022 | Kota Mataram dalam Angka 2023 | 79 | BMKG Lombok Barat |
| 2023 | Kota Mataram dalam Angka 2024 | 80 | tidak disebut |
| 2024 | Kota Mataram dalam Angka 2025 | 73 | BMKG Lombok Barat |
| 2025 | Kota Mataram dalam Angka 2026 | 73 | BMKG Lombok Barat |

## 3.4 Populasi dan Sampel Penelitian
Populasi adalah seluruh curah hujan bulanan Kota Mataram sepanjang waktu. Sampel adalah curah hujan bulanan Januari 2020 sampai Desember 2025 (72 pengamatan), diambil seluruhnya karena semua bulan tersedia dan urutan waktu harus utuh.

## 3.5 Jenis dan Sumber Data
Data berasal dari BMKG dan diterbitkan oleh BPS. Kami mencocokkan 72 angka dengan tabel sumber dan memeriksa rata-rata setiap tahun. Ada tiga catatan yang memengaruhi interpretasi hasil.

- Sebagian besar edisi menyebut stasiun BMKG Lombok Barat. Lokasi stasiun di dalam Kota Mataram belum dapat dipastikan.
- Juli 2021 dan Agustus 2023 tercatat 0,00 mm meski ada hari hujan. Nilai asli dipertahankan.
- Rata-rata 2024 berubah dari 150,73 mm pada edisi 2025 menjadi 166,82 mm pada edisi 2026. Karena edisi baru tidak memuat revisi per bulan, kami memakai rincian edisi 2025, termasuk Desember sebesar 672,50 mm. Lampiran C memeriksa pengaruh data tersebut.

## 3.6 Teknik dan Alat Pengolahan Data
Berkas PDF diubah ke teks dengan *pdftotext*, lalu 12 nilai tiap edisi disalin ke satu berkas CSV (72 baris) dan dicek dengan rata-rata tahunan. Statistik deskriptif dihitung di Microsoft Excel (Lampiran B); regresi harmonik dan uji F dihitung dengan Python 3 (pandas, SciPy, statsmodels, matplotlib).

## 3.7 Identifikasi dan Klasifikasi Variabel
Variabel terikat adalah curah hujan bulanan ($Y_t$), kuantitatif kontinu berskala rasio. Variabel bebasnya dibentuk dari waktu $t$, yaitu $\sin(2\pi t/12)$ dan $\cos(2\pi t/12)$.

Hanya curah hujan yang diamati. Kedua prediktor dihitung dari nomor bulan, tanpa variabel iklim tambahan.

## 3.8 Definisi Operasional Variabel
Curah hujan bulanan adalah jumlah curah hujan satu bulan kalender yang dicatat BMKG dan dimuat pada kolom "Jumlah Curah Hujan" Tabel 1.2.1 publikasi *Kota Mataram dalam Angka*, dalam milimeter (mm).

## 3.9 Teknik Analisis Data dan Uji Hipotesis
1. **Data.** Susun dan periksa 72 pengamatan dari Januari 2020 (t = 0) sampai Desember 2025 (t = 71).
2. **Statistik deskriptif.** Hitung rata-rata, median, modus, simpangan baku sampel, minimum dan maksimum. Tinjau grafik menurut waktu.
3. **Pemodelan.** Bentuk sinus dan kosinus dengan periode 12 bulan. Taksir tiga koefisien menggunakan OLS pada seluruh data (Kusdarwati dkk., 2023 dan Astuti dkk., 2018).
4. **Pengujian dan evaluasi.** Uji apakah kedua koefisien musiman sama dengan nol pada taraf 5% dengan derajat bebas (2, 69) (Darmawan dkk., 2017 dan Purnama, 2021). Nilai kecocokan melalui R², Adjusted R², RMSE dan grafik aktual terhadap dugaan (Azmi dkk., 2020 dan Kotarumalos dkk., 2025).
5. **Peramalan.** Masukkan nomor bulan 72 sampai 83 ke persamaan untuk memperoleh ramalan Januari sampai Desember 2026.

Berikutnya: [[Bab IV Hasil dan Pembahasan]]
