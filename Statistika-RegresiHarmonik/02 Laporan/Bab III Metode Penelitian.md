---
tipe: bab
tags: [statistika, regresi-harmonik, laporan]
---

# Bab III Metode Penelitian

> [!info] Teks mengikuti Word v6
> Disamakan dengan [[Laporan-Statistika-Pangkas-v6.docx]] pada 15 Des 2026.

## 3.1 Jenis Penelitian
Penelitian kuantitatif ini menggunakan data sekunder berupa deret waktu. Analisis deskriptif merangkum catatan hujan bulanan, sedangkan analisis prediktif menggunakan regresi harmonik untuk memodelkan pola musiman dan meramalkan curah hujan.

## 3.2 Lokasi dan Waktu Penelitian
Penelitian ini mencakup curah hujan di Kota Mataram, Provinsi Nusa Tenggara Barat, dari Januari 2020 sampai Desember 2025. Kami mengumpulkan dan mengolah data pada Oktober sampai November 2026.

## 3.3 Metode Pengumpulan Data
Kami mencatat jumlah curah hujan bulanan (mm) dari Tabel 1.2.1 dalam *Kota Mataram dalam Angka* edisi 2021 sampai 2026 (Badan Pusat Statistik Kota Mataram, 2021, 2022, 2023, 2024, 2025, 2026). Edisi tahun N memuat data tahun N−1. Tabel 3.1 mencantumkan edisi dan halaman sumber untuk setiap tahun, sedangkan Lampiran A memuat tangkapan layarnya.

Kami menggunakan publikasi BPS karena pengunduhan langsung melalui portal BMKG memerlukan akun dan dibatasi dua tahun untuk setiap permintaan.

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
Populasi penelitian mencakup seluruh pengamatan curah hujan bulanan Kota Mataram sepanjang waktu. Sampel terdiri atas 72 pengamatan dari Januari 2020 sampai Desember 2025. Karena catatan tersedia untuk setiap bulan, kami dapat mempertahankan urutan waktu secara utuh.

## 3.5 Jenis dan Sumber Data
Kami mencocokkan 72 nilai curah hujan BMKG dengan tabel yang diterbitkan BPS, lalu memeriksa rata-rata setiap tahun. Dalam pemeriksaan ini, kami menemukan tiga hal yang perlu diperhatikan saat membaca hasil penelitian.

- Sebagian besar edisi mencantumkan nama stasiun BMKG Lombok Barat. Dari keterangan itu, kami belum dapat memastikan apakah stasiun pengamatan berada di dalam wilayah Kota Mataram.
- Pada Juli 2021 dan Agustus 2023, BPS mencatat curah hujan 0,00 mm meskipun terdapat hari hujan. Kami mempertahankan kedua nilai tersebut.
- Untuk tahun 2024, BPS mencantumkan rata-rata 150,73 mm pada edisi 2025 dan 166,82 mm pada edisi 2026. Edisi terbaru tidak memuat revisi per bulan. Karena itu, kami memakai rincian dari edisi 2025, termasuk 672,50 mm pada Desember. Hasil pemeriksaan pengaruh data ini terhadap model tercantum dalam Lampiran C.

## 3.6 Teknik dan Alat Pengolahan Data
Kami mengubah berkas PDF menjadi teks dengan *pdftotext*, lalu menyalin 12 nilai dari tiap edisi ke dalam satu berkas CSV berisi 72 baris. Untuk memeriksa hasil penyalinan, kami membandingkan rata-rata tahunan hasil perhitungan dengan angka di tabel BPS.

Kami menghitung statistik deskriptif di Microsoft Excel (Lampiran B). Untuk regresi harmonik dan uji F, kami menggunakan Python 3 dengan pustaka pandas, SciPy, statsmodels, dan matplotlib.

## 3.7 Identifikasi dan Klasifikasi Variabel
Curah hujan bulanan ($Y_t$) merupakan variabel terikat yang bersifat kuantitatif kontinu dan berskala rasio. Kedua prediktornya, $\sin(2\pi t/12)$ dan $\cos(2\pi t/12)$, dihitung dari nomor bulan $t$.

Penelitian ini tetap bersifat univariat karena hanya curah hujan yang diamati. Kedua prediktor tersebut tidak memerlukan pengamatan variabel iklim tambahan.

## 3.8 Definisi Operasional Variabel
Untuk setiap bulan kalender, kami menggunakan jumlah curah hujan yang dicatat BMKG dalam milimeter (mm). Angka ini tercantum pada kolom "Jumlah Curah Hujan" dalam Tabel 1.2.1 publikasi *Kota Mataram dalam Angka*.

## 3.9 Teknik Analisis Data dan Uji Hipotesis
Lima tahap, sama dengan [[Gambar 2.1 Kerangka Pemikiran]]:

1. Kami memeriksa dan mengurutkan 72 pengamatan dari Januari 2020 (t = 0) sampai Desember 2025 (t = 71).
2. Kami menghitung rata-rata, median, modus, simpangan baku sampel, nilai minimum, dan nilai maksimum. Grafik deret waktu membantu kami mengenali pola hujan sepanjang periode pengamatan.
3. Dari nomor bulan, kami menghitung sinus dan kosinus dengan periode 12 bulan. Seluruh pengamatan digunakan untuk menaksir tiga koefisien dengan OLS (Kusdarwati dkk., 2023 dan Astuti dkk., 2018).
4. Dengan uji F pada taraf 5% dan derajat bebas (2, 69), kami menguji apakah kedua koefisien musiman sama dengan nol (Darmawan dkk., 2017 dan Purnama, 2021). Kami menilai kecocokan model melalui R², Adjusted R², RMSE, serta grafik yang membandingkan curah hujan aktual dengan nilai dugaan (Azmi dkk., 2020 dan Kotarumalos dkk., 2025).
5. Untuk memperoleh ramalan Januari sampai Desember 2026, kami memasukkan nomor bulan 72 sampai 83 ke dalam persamaan regresi.

Berikutnya: [[Bab IV Hasil dan Pembahasan]]
