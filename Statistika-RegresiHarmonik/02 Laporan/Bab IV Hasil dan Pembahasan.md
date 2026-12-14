---
tipe: bab
tags: [statistika, regresi-harmonik, laporan]
---

# Bab IV Hasil dan Pembahasan

Bab ini menyajikan hasil empat langkah analisis pada Bab III 3.9: penyusunan data, statistik deskriptif, estimasi regresi harmonik dengan uji F, serta penilaian kecocokan model dan ramalan tahun 2026. Seluruh 72 data bulanan Januari 2020 sampai Desember 2025 dipakai menaksir model. Regresi dan uji F dihitung dengan Python 3 (pandas, SciPy, statsmodels, matplotlib) melalui skrip `build/hitung_bab4.py`; statistik deskriptif juga dihitung di Microsoft Excel (Lampiran B). Pembahasan disusun untuk menjawab rumusan masalah pada Bab I.

Angka di bab ini berasal dari `Berkas/bab4/hasil_bab4.json`. Gambar ada di `Berkas/bab4/`.

## 4.1 Data Curah Hujan Bulanan

Tabel 4.1 menyajikan 72 data curah hujan bulanan Kota Mataram yang disusun menjadi matriks tahun × bulan. Rincian sumber tiap tahun ada pada Tabel 3.1 dan Lampiran A.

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

## 4.2 Statistik Deskriptif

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

Rata-rata curah hujan bulanan 2020–2025 adalah 174,80 mm dengan simpangan baku 135,35 mm. Rata-rata musim hujan (November–April) 260,52 mm, sedangkan musim kemarau (Mei–Oktober) 89,07 mm. Bulan terbasah menurut rata-rata adalah Desember (350,9 mm) dan terkering Juli (43,2 mm). Pada 2024 mean (150,73 mm) jauh di atas median (79,35 mm) karena satu nilai Desember yang sangat besar. Karena itu simpangan baku 2024 juga yang tertinggi.

## 4.3 Estimasi Regresi Harmonik dan Uji F

Koefisien regresi harmonik orde pertama ditaksir dengan OLS dari 72 bulan data ($t = 0$ pada Januari 2020 sampai $t = 71$ pada Desember 2025). Persamaan yang diperoleh:

$$\hat{Y}_t = 174{,}80 + 7{,}03 \sin\left(\frac{2\pi t}{12}\right) + 130{,}06 \cos\left(\frac{2\pi t}{12}\right)$$

**Tabel 4.3 Koefisien regresi harmonik**

| Koefisien | Nilai |
|---|---|
| $b_0$ (intersep) | 174,80 |
| $b_1$ (sinus) | 7,03 |
| $b_2$ (kosinus) | 130,06 |

*Sumber: Hasil pengolahan data (2026).*

Intersep $b_0$ sama dengan rata-rata 72 data (174,80 mm) karena data mencakup enam siklus penuh, sehingga sinus dan kosinus berjumlah nol. Koefisien kosinus jauh lebih besar dari koefisien sinus, artinya puncak gelombang berada dekat $t = 0$, yaitu bulan Januari.

**Tabel 4.4 Analisis varians uji F**

| Sumber | Jumlah kuadrat | Derajat bebas | Kuadrat tengah | F | Nilai-p |
|---|---|---|---|---|---|
| Regresi | 610.748,94 | 2 | 305.374,47 | 30,54 | 3,16 × 10⁻¹⁰ |
| Galat | 689.889,03 | 69 | 9.998,39 | | |
| Total | 1.300.637,97 | 71 | | | |

*Sumber: Hasil pengolahan data (2026).*

Hipotesis yang diuji adalah $H_0: b_1 = b_2 = 0$ (tidak ada pola musiman) melawan $H_1$: paling sedikit satu dari $b_1$, $b_2$ tidak nol. Nilai F hitung 30,54 lebih besar dari F tabel 3,13 (derajat bebas 2 dan 69, $\alpha = 0{,}05$), dan nilai-p $3{,}16 \times 10^{-10}$ lebih kecil dari 0,05. Jadi $H_0$ ditolak: gelombang tahunan berpengaruh nyata terhadap curah hujan bulanan Kota Mataram.

## 4.4 Kecocokan Model, Amplitudo, dan Fase

**Tabel 4.5 Ukuran kecocokan model pada 72 bulan**

| Ukuran | Nilai |
|---|---|
| $R^2$ | 0,4696 |
| $R^2$ disesuaikan | 0,4542 |
| RMSE | 97,89 mm |

*Sumber: Hasil pengolahan data (2026).*

Nilai $R^2$ 0,4696 berarti gelombang tahunan menjelaskan sekitar 47% keragaman curah hujan bulanan 2020–2025, dengan $R^2$ disesuaikan sebesar 0,4542 setelah memperhitungkan jumlah parameter model. Sisanya, sekitar 53%, adalah perbedaan antartahun dan faktor lain yang tidak dimodelkan. RMSE 97,89 mm berarti nilai duga model rata-rata meleset sekitar 98 mm dari data bulanan.

![[gambar_4_2_data_dan_nilai_duga.png]]

**Gambar 4.2 Data curah hujan dan nilai duga regresi harmonik**  
*Sumber: Hasil pengolahan data (2026).*

Gambar 4.2 menunjukkan bahwa kurva model mengikuti pola musiman, tetapi tidak menjangkau puncak hujan yang tinggi. Lima galat terbesar adalah Desember 2024 (data 672,5 mm, nilai duga 283,91 mm, galat 388,59 mm), Juni 2021 (323,0 dan 65,68 mm), Oktober 2022 (395,0 dan 167,76 mm), November 2022 (431,0 dan 233,73 mm), serta Januari 2024 (134,8 dan 304,86 mm). RMSE per tahun paling besar pada 2024 (146,75 mm) dan paling kecil pada 2020 (67,82 mm). Pola ini sama dengan temuan Kusdarwati dkk. (2023) pada data Kota Surabaya: model harmonik sudah menjangkau curah hujan rendah tetapi belum menjangkau curah hujan yang tinggi.

Bentuk gelombang dibaca dari amplitudo dan fase:

$$A = \sqrt{7{,}03^2 + 130{,}06^2} = 130{,}25 \qquad \phi = \operatorname{atan2}(7{,}03;\ 130{,}06) = 0{,}0540 \text{ rad}$$

Puncak kurva kontinu terjadi pada $t = \phi/\omega = 0{,}10$, yaitu awal Januari, dengan nilai 174,80 + 130,25 = 305,05 mm, sedangkan lembah terjadi enam bulan kemudian ($t = 6{,}10$, awal Juli) dengan nilai 174,80 − 130,25 = 44,55 mm (pada titik bulan bulat Januari dan Juli, nilainya 304,86 mm dan 44,74 mm). Lembah model cocok dengan bulan terkering pada data (Juli, rata-rata 43,2 mm). Puncak model sekitar satu bulan lebih lambat dari bulan terbasah pada data (Desember, rata-rata 350,9 mm).

## 4.5 Ramalan Curah Hujan Bulanan Tahun 2026

Ramalan diperoleh dengan memasukkan $t = 72$ sampai $83$ ke persamaan pada subbab 4.3.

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

Ramalan tertinggi adalah Januari 2026 (304,86 mm) dan terendah Juli 2026 (44,74 mm). Rata-rata ramalan musim hujan (November–April) 256,87 mm dan musim kemarau (Mei–Oktober) 92,72 mm, dekat dengan rata-rata data pada musim yang sama (260,52 mm dan 89,07 mm). Jumlah curah hujan setahun yang diramalkan 2.097,55 mm.

Selisih terbesar antara ramalan dan rata-rata data per bulan terjadi pada Januari (ramalan 89,02 mm lebih tinggi), Desember (66,95 mm lebih rendah), dan September (50,56 mm lebih tinggi). Model orde pertama membentuk satu gelombang simetris, sehingga kenaikan cepat dari Oktober ke Desember dan turunnya hujan pada Januari tidak tergambar.

## 4.6 Penilaian Hipotesis

**Tabel 4.7 Penilaian hipotesis penelitian**

| Kriteria | Hasil | Penilaian |
|---|---|---|
| Uji F, $H_0: b_1 = b_2 = 0$ | F = 30,54 > F tabel 3,13; nilai-p 3,16 × 10⁻¹⁰ < 0,05 | $H_0$ ditolak, ada pola musiman |
| Kecocokan model | $R^2$ 0,4696; RMSE 97,89 mm | Pola musiman tertangkap; puncak tinggi belum terjangkau |
| Bentuk gelombang | Puncak awal Januari, lembah awal Juli; amplitudo 130,25 mm | Sesuai pola monsun: hujan November–April, kemarau Mei–Oktober |

*Sumber: Hasil pengolahan data (2026).*

## 4.7 Pembahasan

### 4.7.1 Hasil peramalan curah hujan bulanan 2026

Jawaban rumusan masalah: regresi harmonik orde pertama meramalkan curah hujan bulanan Kota Mataram tahun 2026 berkisar 44,74 mm (Juli) sampai 304,86 mm (Januari), dengan jumlah setahun 2.097,55 mm. Ramalan mengikuti pola monsun yang dijelaskan pada Bab I: tinggi pada November–April dan rendah pada Mei–Oktober. Uji F menunjukkan gelombang tahunan ini nyata, dan model menjelaskan sekitar 47% keragaman data 2020–2025.

Model tidak memuat tren, jadi ramalan untuk tahun mana pun sama dengan kurva musiman pada Tabel 4.6. Rata-rata 12 ramalan (174,80 mm) sama dengan rata-rata data 2020–2025. Ramalan ini perlu dibaca sebagai gambaran pola musiman yang diharapkan, bukan perkiraan tepat untuk tiap bulan.

### 4.7.2 Perbandingan dengan penelitian dasar

Hasil ini sejalan dengan Kusdarwati dkk. (2023), yang memodelkan curah hujan Malang dan Banyuwangi dengan harmonik orde pertama karena hanya ada satu periode ulang tahunan. Penelitian itu juga mendapati model harmonik belum menjangkau curah hujan yang tinggi, sama dengan Gambar 4.2. Kusdarwati dkk. (2023) menambahkan ARMA dan pencilan pada sisaan model harmonik; langkah itu tidak dilakukan di sini.

Astuti dkk. (2018) memodelkan curah hujan Kota Mataram dengan regresi nonparametrik deret Fourier dan memperoleh $R^2$ 0,959 sampai 0,988 dengan 101 sampai 106 knot. Penelitian ini hanya memakai tiga parameter, sehingga $R^2$ 0,4696 lebih rendah. Angka itu dekat dengan regresi deret Fourier curah hujan bulanan Kota Ambon dengan $R^2$ 0,5719 (Kotarumalos dkk., 2025) dan Kota Bengkulu dengan $R^2$ 61,2% (Syendra Wanti dkk., 2026). Nilai $R^2$ antarpenelitian tidak dapat dibandingkan langsung karena data dan jumlah parameternya berbeda.

### 4.7.3 Keterbatasan hasil

1. $R^2$ dan RMSE dihitung pada data yang dipakai menaksir model. Akurasi ramalan 2026 baru dapat dinilai setelah data 2026 terbit pada *Kota Mataram dalam Angka 2027*.
2. Desember 2024 (672,5 mm) memberi galat terbesar (388,59 mm) dan menaikkan RMSE 2024. Nilai ini tetap dipakai sesuai Bab III 3.5. Sebagai pemeriksaan, model ditaksir ulang tanpa Desember 2024 ($R^2$ 0,4928; RMSE 86,59 mm; F = 33,03) dan tanpa seluruh data 2024 ($R^2$ 0,5086; RMSE 84,43 mm; F = 29,50). Pola musiman tetap nyata dan puncak serta lembah tetap pada Januari dan Juli, sehingga kesimpulan tidak berubah.
3. Uji F mengandaikan galat saling bebas. Autokorelasi sisaan tidak diuji, sehingga nilai-p uji F dapat terlalu kecil bila sisaan berautokorelasi.
4. Gelombang orde pertama simetris, sehingga puncak Desember pada data bergeser ke awal Januari pada model.
5. Model univariat; faktor seperti ENSO tidak dimasukkan.

Berikutnya: [[Bab V Kesimpulan dan Saran]]
