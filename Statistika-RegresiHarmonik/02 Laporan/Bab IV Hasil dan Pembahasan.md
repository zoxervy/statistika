---
tipe: bab
tags: [statistika, regresi-harmonik, laporan]
---

# Bab IV Hasil dan Pembahasan

## 4.1 Data Curah Hujan dan Statistik Deskriptif

Tabel 4.1 memuat seluruh pengamatan yang digunakan untuk menyusun model. Sumber tiap tahun tercantum pada Tabel 3.1 dan Lampiran A.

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

Gambar 4.1 memperlihatkan pola naik-turun yang berulang tiap tahun. Curah hujan tinggi pada akhir dan awal tahun, lalu turun pada pertengahan tahun. Puncak tiap tahun tidak sama tinggi; yang tertinggi adalah Desember 2024 (672,5 mm).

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

Rata-rata bulanan mencapai 174,80 mm dengan simpangan baku 135,35 mm. Rata-rata November–April (260,52 mm) lebih tinggi daripada Mei–Oktober (89,07 mm). Satu rata-rata untuk semua bulan menyamarkan perbedaan tersebut.

## 4.2 Pemodelan Regresi Harmonik

### 4.2.1 Pembentukan prediktor

Setiap bulan menambah sudut sebesar 360° ÷ 12 = 30°. Pada Januari 2020 (t = 0), sinus bernilai 0 dan kosinus 1. Enam bulan kemudian, sinus kembali 0 dan kosinus menjadi −1. Setelah 12 bulan keduanya kembali ke nilai awal.

### 4.2.2 Estimasi koefisien dengan OLS

OLS memilih tiga koefisien yang meminimalkan jumlah kuadrat selisih antara data aktual dan dugaan untuk seluruh 72 bulan. Persamaan dengan koefisien yang dibulatkan adalah

$$\hat{Y}_t = 174{,}80 + 7{,}03 \sin\left(\frac{2\pi t}{12}\right) + 130{,}06 \cos\left(\frac{2\pi t}{12}\right)$$

**Tabel 4.3 Koefisien regresi harmonik**

| Koefisien | Nilai |
|---|---|
| $b_0$ (intersep) | 174,80 |
| $b_1$ (sinus) | 7,03 |
| $b_2$ (kosinus) | 130,06 |

*Sumber: Hasil pengolahan data (2026).*

Intersep $b_0$ sama dengan rata-rata 72 data (174,80 mm) karena data mencakup enam siklus penuh, sehingga sinus dan kosinus berjumlah nol. Koefisien kosinus jauh lebih besar dari koefisien sinus, artinya puncak gelombang berada dekat $t = 0$, yaitu bulan Januari.

## 4.3 Pengujian dan Evaluasi Model

### 4.3.1 Uji F

Apakah penambahan sinus dan kosinus memperbaiki kecocokan dibandingkan dengan garis rata-rata? Hipotesis nol menyatakan kedua koefisien musiman sama dengan nol. Hipotesis alternatif menyatakan setidaknya satu berbeda dari nol.

**Tabel 4.4 Analisis varians uji F**

| Sumber | Jumlah kuadrat | Derajat bebas | Kuadrat tengah | F | Nilai-p |
|---|---|---|---|---|---|
| Regresi | 610.748,94 | 2 | 305.374,47 | 30,54 | 3,16 × 10⁻¹⁰ |
| Galat | 689.889,03 | 69 | 9.998,39 | | |
| Total | 1.300.637,97 | 71 | | | |

*Sumber: Hasil pengolahan data (2026).*

Penambahan dua prediktor mengurangi jumlah kuadrat galat sebesar 610.748,94 mm². Sisa derajat bebas adalah 72 − 3 = 69. Rasio kedua kuadrat tengah menghasilkan F = 305.374,47 ÷ 9.998,39 = 30,54. Nilai ini melebihi batas 3,13 pada taraf 5%, sehingga H₀ ditolak. Dengan asumsi uji terpenuhi, komponen tahunan signifikan.

### 4.3.2 R², Adjusted R² dan RMSE

**Tabel 4.5 Ukuran kecocokan model pada 72 bulan**

| Ukuran | Nilai |
|---|---|
| $R^2$ | 0,4696 |
| $R^2$ disesuaikan | 0,4542 |
| RMSE | 97,89 mm |

*Sumber: Hasil pengolahan data (2026).*

Model menjelaskan 46,96% variasi hujan bulanan 2020–2025. Setelah memperhitungkan 72 pengamatan dan dua prediktor, Adjusted R² sebesar 0,4542. Akar rata-rata kuadrat galat (RMSE) sebesar 97,89 mm.

![[gambar_4_2_data_dan_nilai_duga.png]]

**Gambar 4.2 Data curah hujan dan nilai duga regresi harmonik**  
*Sumber: Hasil pengolahan data (2026).*

Gambar 4.2 memperlihatkan satu keterbatasan model. Pada Desember 2024, curah hujan aktual mencapai 672,50 mm dan dugaan model hanya 283,91 mm. Selisih 388,59 mm ini merupakan galat absolut terbesar.

## 4.4 Peramalan Curah Hujan Tahun 2026

Januari 2026 (t = 72) berada tepat enam putaran dari Januari 2020. Dengan sinus 0 dan kosinus 1, ramalannya sebesar 174,80 + 7,03 × 0 + 130,06 × 1 = 304,86 mm. Perhitungan diteruskan sampai Desember (t = 83) menggunakan koefisien sebelum pembulatan.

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

*Sumber: Hasil pengolahan data (2026). Kolom rata-rata dihitung dari Tabel 4.1 sebagai pembanding baca, bukan ukuran akurasi.*

![[gambar_4_3_ramalan_2026.png]]

**Gambar 4.3 Data 2020–2025 dan ramalan curah hujan bulanan 2026**  
*Sumber: Hasil pengolahan data (2026).*

Ramalan tertinggi terjadi pada Januari (304,86 mm) dan terendah pada Juli (44,74 mm). Total ramalan setahun sebesar 2.097,55 mm. Model mengulang siklus yang sama setiap tahun karena tidak memuat tren.

## 4.5 Pembahasan dan Keterbatasan

Rata-rata historis tertinggi terjadi pada Desember (350,87 mm), sedangkan model mencapai puncak pada Januari. Satu gelombang simetris tidak sepenuhnya mengikuti kenaikan tajam menjelang Desember dan penurunan pada Januari.

Kusdarwati dkk. (2023) juga menemukan bahwa model harmonik sulit mengikuti hujan yang sangat tinggi. Penelitian ini hanya mengadaptasi pemodelan harmonik dan tidak menambahkan ARMA atau model pencilan. Astuti dkk. (2018) memakai deret Fourier yang lebih fleksibel pada tiga stasiun di Mataram. Perbedaan data dan model membatasi perbandingan langsung nilai R².

Bulan tertinggi dan terendah tetap Januari dan Juli saat model ditaksir ulang tanpa Desember 2024 atau tanpa seluruh 2024 (Lampiran C). Model utama tetap menggunakan 72 bulan.

Uji F klasik mengasumsikan galat antarbulan saling bebas, berdistribusi normal dan memiliki varians yang sama. Autokorelasi sisaan belum diperiksa sehingga nilai-p perlu ditafsirkan dengan hati-hati. Ukuran kecocokan pada Tabel 4.5 hanya menggambarkan data penyusun model. Untuk mengetahui akurasi ramalan, diperlukan perbandingan dengan pengamatan aktual 2026.

Berikutnya: [[Bab V Kesimpulan dan Saran]]
