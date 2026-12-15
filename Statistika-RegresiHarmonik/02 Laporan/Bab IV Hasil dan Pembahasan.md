---
tipe: bab
tags: [statistika, regresi-harmonik, laporan]
---

# Bab IV Hasil dan Pembahasan

> [!info] Teks mengikuti Word v6
> Disamakan dengan [[Laporan-Statistika-Pangkas-v6.docx]] pada 15 Des 2026. Angka dari `Berkas/bab4/hasil_bab4.json`.

## 4.1 Data Curah Hujan dan Statistik Deskriptif

Setiap baris pada Tabel 4.1 memuat catatan hujan selama satu tahun. Kami menggunakan seluruh pengamatan tersebut untuk menyusun model. Sumber data setiap tahun tercantum pada Tabel 3.1 dan Lampiran A.

**Tabel 4.1 Curah hujan bulanan Kota Mataram 2020–2025 (mm)**

| Tahun | Jan | Feb | Mar | Apr | Mei | Jun | Jul | Agu | Sep | Okt | Nov | Des |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020 | 182,2 | 150,8 | 273,5 | 214,1 | 173,6 | 37,7 | 13,3 | 65,9 | 51,5 | 213,2 | 281,9 | 203,7 |
| 2021 | 259,0 | 309,0 | 173,8 | 109,0 | 144,5 | 323,0 | 0,0 | 41,0 | 65,0 | 126,5 | 291,4 | 344,0 |
| 2022 | 212,0 | 281,0 | 213,0 | 220,0 | 199,0 | 134,0 | 10,0 | 130,0 | 64,0 | 395,0 | 431,0 | 384,0 |
| 2023 | 254,0 | 454,0 | 264,0 | 114,0 | 8,0 | 4,0 | 69,0 | 0,0 | 1,0 | 31,0 | 137,0 | 303,0 |
| 2024 | 134,8 | 199,9 | 209,0 | 320,9 | 3,2 | 10,5 | 23,9 | 4,7 | 17,2 | 22,9 | 189,2 | 672,5 |
| 2025 | 253,0 | 351,0 | 353,0 | 152,0 | 194,0 | 48,0 | 143,0 | 32,0 | 120,0 | 287,0 | 286,0 | 198,0 |
| **Rata-rata** | 215,8 | 291,0 | 247,7 | 188,3 | 120,4 | 92,9 | 43,2 | 45,6 | 53,1 | 179,3 | 269,4 | 350,9 |

*Sumber: BPS Kota Mataram (2021–2026), diolah.*

![[gambar_4_1_deret_waktu.png]]

**Gambar 4.1 Deret waktu curah hujan bulanan Kota Mataram 2020–2025**  
*Sumber: Hasil pengolahan data (2026).*

Curah hujan cenderung tinggi pada awal dan akhir tahun, lalu berkurang pada pertengahan tahun. Pola ini berulang, tetapi tinggi puncaknya berbeda dari tahun ke tahun. Pada Gambar 4.1, puncak tertinggi tercatat pada Desember 2024 (672,50 mm).

**Tabel 4.2 Statistik deskriptif curah hujan bulanan (mm)**

| Tahun | Mean | Median | Simpangan baku | Minimum | Maksimum |
|---|---|---|---|---|---|
| 2020 | 155,12 | 177,90 | 91,94 | 13,3 | 281,9 |
| 2021 | 182,18 | 159,15 | 119,36 | 0,0 | 344,0 |
| 2022 | 222,75 | 212,50 | 131,48 | 10,0 | 431,0 |
| 2023 | 136,58 | 91,50 | 149,50 | 0,0 | 454,0 |
| 2024 | 150,73 | 79,35 | 195,81 | 3,2 | 672,5 |
| 2025 | 201,42 | 196,00 | 107,57 | 32,0 | 353,0 |
| 2020–2025 | 174,80 | 173,70 | 135,35 | 0,0 | 672,5 |

*Sumber: Hasil pengolahan data (2026). Simpangan baku sampel (pembagi n − 1). Modus seluruh data 0,00 mm (Juli 2021 dan Agustus 2023).*

Selama periode pengamatan, rata-rata curah hujan bulanan sebesar 174,80 mm dengan simpangan baku 135,35 mm. Perbedaan antarmusim baru terlihat jika bulan-bulan tersebut dikelompokkan. Pada November sampai April, rata-ratanya mencapai 260,52 mm per bulan, sedangkan pada Mei sampai Oktober hanya 89,07 mm.

## 4.2 Pemodelan Regresi Harmonik

### 4.2.1 Pembentukan prediktor

Dalam satu siklus tahunan, sudut bertambah 360° ÷ 12 = 30° setiap bulan. Pada Januari 2020 (t = 0), nilai sinus adalah 0 dan kosinus 1. Enam bulan kemudian, pada Juli, sinus kembali bernilai 0, sedangkan kosinus berubah menjadi −1. Setelah 12 bulan, kedua fungsi kembali ke nilai awal.

### 4.2.2 Estimasi koefisien dengan OLS

Dari seluruh 72 pengamatan, OLS menghasilkan tiga koefisien yang meminimalkan jumlah kuadrat selisih antara curah hujan aktual dan nilai dugaan. Untuk memudahkan pembacaan, kami membulatkan koefisien dalam persamaan berikut.

$$\hat{Y}_t = 174{,}80 + 7{,}03 \sin\left(\frac{2\pi t}{12}\right) + 130{,}06 \cos\left(\frac{2\pi t}{12}\right)$$

**Tabel 4.3 Koefisien regresi harmonik**

| Koefisien | Nilai |
|---|---|
| $b_0$ (intersep) | 174,80 |
| $b_1$ (sinus) | 7,03 |
| $b_2$ (kosinus) | 130,06 |

*Sumber: Hasil pengolahan data (2026).*

Data selama 72 bulan mencakup enam siklus penuh. Dalam rentang ini, jumlah nilai sinus dan jumlah nilai kosinus masing-masing sama dengan nol. Karena itu, intersep $b_0$ sama dengan rata-rata curah hujan bulanan (174,80 mm). Koefisien kosinus yang positif dan jauh lebih besar daripada koefisien sinus menempatkan puncak gelombang di dekat $t = 0$, yaitu Januari.

## 4.3 Pengujian dan Evaluasi Model

### 4.3.1 Uji F

Sebagai pembanding, kami menggunakan satu nilai rata-rata untuk semua bulan. Jika hipotesis nol benar, kedua koefisien musiman bernilai nol sehingga model harmonik menghasilkan garis rata-rata tersebut. Hipotesis alternatif menyatakan bahwa setidaknya satu koefisien musiman berbeda dari nol.

**Tabel 4.4 Analisis varians uji F**

| Sumber | Jumlah kuadrat | Derajat bebas | Kuadrat tengah | F | Nilai-p |
|---|---|---|---|---|---|
| Regresi | 610.748,94 | 2 | 305.374,47 | 30,54 | 3,16 × 10⁻¹⁰ |
| Galat | 689.889,03 | 69 | 9.998,39 | | |
| Total | 1.300.637,97 | 71 | | | |

*Sumber: Hasil pengolahan data (2026).*

Penambahan dua prediktor musiman mengurangi jumlah kuadrat galat sebesar 610.748,94 mm². Karena model menaksir tiga koefisien dari 72 pengamatan, derajat bebas galatnya adalah 72 − 3 = 69.

Nilai F = 305.374,47 ÷ 9.998,39 = 30,54 lebih besar daripada F tabel 3,13 pada taraf 5%, sehingga H₀ ditolak. Jika asumsi galat uji F terpenuhi, model dengan pola musiman tahunan menggambarkan curah hujan lebih baik daripada satu nilai rata-rata untuk semua bulan.

### 4.3.2 R², Adjusted R² dan RMSE

**Tabel 4.5 Ukuran kecocokan model pada 72 bulan**

| Ukuran | Nilai |
|---|---|
| $R^2$ | 0,4696 |
| $R^2$ disesuaikan | 0,4542 |
| RMSE | 97,89 mm |

*Sumber: Hasil pengolahan data (2026).*

R² sebesar 0,4696 berarti pola musiman tahunan menjelaskan 46,96% variasi curah hujan bulanan 2020–2025. Model belum menjelaskan 53,04% sisanya. Adjusted R² sebesar 0,4542 adalah R² yang sudah disesuaikan dengan 72 bulan data dan dua prediktor. Akar rata-rata kuadrat galat (RMSE) pada 72 bulan itu sebesar 97,89 mm. Selisih yang besar lebih berpengaruh karena setiap galat dikuadratkan.

![[gambar_4_2_data_dan_nilai_duga.png]]

**Gambar 4.2 Data curah hujan dan nilai duga regresi harmonik**  
*Sumber: Hasil pengolahan data (2026).*

Selisih terbesar pada Gambar 4.2 terjadi pada Desember 2024. Saat itu, curah hujan tercatat 672,50 mm, sedangkan model hanya memperkirakan 283,91 mm. Dugaan model lebih rendah 388,59 mm dari catatan aktual.

## 4.4 Peramalan Curah Hujan Tahun 2026

Januari 2026 (t = 72) berjarak tepat enam siklus tahunan dari Januari 2020. Nilai sinus kembali ke 0 dan kosinus ke 1. Dengan koefisien yang dibulatkan, perhitungan untuk Januari menghasilkan 174,80 + 7,03 × 0 + 130,06 × 1 = 304,86 mm. Untuk seluruh ramalan pada Tabel 4.6 hingga Desember (t = 83), kami menggunakan koefisien sebelum pembulatan.

**Tabel 4.6 Ramalan curah hujan bulanan Kota Mataram tahun 2026**

| Bulan | t | Ramalan 2026 (mm) | Rata-rata data 2020–2025 (mm) |
|---|---|---|---|
| Januari | 72 | 304,86 | 215,83 |
| Februari | 73 | 290,95 | 290,95 |
| Maret | 74 | 245,92 | 247,72 |
| April | 75 | 181,83 | 188,33 |
| Mei | 76 | 115,86 | 120,38 |
| Juni | 77 | 65,68 | 92,87 |
| Juli | 78 | 44,74 | 43,20 |
| Agustus | 79 | 58,64 | 45,60 |
| September | 80 | 103,67 | 53,12 |
| Oktober | 81 | 167,76 | 179,27 |
| November | 82 | 233,73 | 269,42 |
| Desember | 83 | 283,91 | 350,87 |
| **Jumlah setahun** | | **2.097,55** | **2.097,55** |

*Sumber: Hasil pengolahan data (2026). Rata-rata bulanan dari Tabel 4.1 hanya digunakan sebagai pembanding. Penilaian akurasi memerlukan data aktual pada bulan yang diramalkan.*

![[gambar_4_3_ramalan_2026.png]]

**Gambar 4.3 Data 2020–2025 dan ramalan curah hujan bulanan 2026**  
*Sumber: Hasil pengolahan data (2026).*

Ramalan setahun berjumlah 2.097,55 mm. Curah hujan diperkirakan paling tinggi pada Januari (304,86 mm) dan paling rendah pada Juli (44,74 mm). Karena model tidak memuat tren, pola yang sama berulang setiap tahun.

## 4.5 Pembahasan dan Keterbatasan

Puncak ramalan bergeser satu bulan dari pola historis. Dalam catatan BPS, rata-rata tertinggi jatuh pada Desember (350,87 mm), sedangkan kurva model mencapai puncak pada Januari. Satu gelombang simetris tidak sepenuhnya mengikuti lonjakan curah hujan menjelang Desember dan penurunannya pada Januari.

Pada data Surabaya, Kusdarwati dkk. (2023) melaporkan bahwa model hibrid mereka sudah menjangkau curah hujan rendah tetapi belum menjangkau curah hujan yang tinggi. Kami hanya memakai komponen harmonik dari model tersebut, tanpa ARMA dan pencilan, sehingga lonjakan seperti Desember 2024 juga belum terikuti.

Astuti dkk. (2018) juga meneliti curah hujan Kota Mataram, tetapi dengan regresi nonparametrik deret Fourier yang memakai 101 sampai 106 knot pada tiga stasiun. Model kami hanya memiliki tiga koefisien dan memakai data bulanan BPS, sehingga nilai R² kedua penelitian tidak dapat dibandingkan secara langsung.

Kami menaksir ulang model dengan mengeluarkan Desember 2024 saja, lalu dengan mengeluarkan seluruh data 2024. Dalam kedua perhitungan, ramalan tertinggi tetap jatuh pada Januari dan terendah pada Juli ([[Lampiran#Lampiran C. Pengaruh data 2024 terhadap hasil model|Lampiran C]]). Model utama menggunakan seluruh 72 bulan.

Kesimpulan uji F pada Subbab 4.3.1 berlaku jika galat antarbulan saling bebas, berdistribusi normal, dan memiliki varians yang sama. Kami tidak menyatakan ketiga syarat itu terpenuhi. Sisaan Desember 2024 yang sangat besar (388,59 mm) menjadi salah satu alasan untuk membaca nilai-p uji F dengan hati-hati.

Ukuran pada Tabel 4.5 menggambarkan kecocokan model dengan data yang digunakan untuk menaksir koefisien. Untuk menilai akurasi ramalan, setiap nilai ramalan perlu dibandingkan dengan curah hujan aktual pada bulan yang sama selama 2026.

Berikutnya: [[Bab V Kesimpulan dan Saran]]
