---
tipe: bab
tags: [statistika, regresi-harmonik, laporan]
---

# Bab II Kajian Pustaka

Semua subbab bersitasi ([[K10 Bab II wajib bersitasi]]).

## 2.1 Curah Hujan
Hujan adalah peristiwa jatuhnya butiran air dalam bentuk cair atau padat ke permukaan bumi. Curah hujan diukur dalam milimeter (mm); curah hujan 1 mm berarti air hujan setinggi 1 mm tertampung pada permukaan datar seluas 1 m² tanpa meresap, mengalir, atau menguap (Habinuddin dkk., 2019); volume itu setara dengan 1 liter per meter persegi. Di Indonesia, musim hujan umumnya terjadi sekitar November sampai April dan kemarau sekitar Mei sampai Oktober (Permata dkk., 2024); pembagian ini dipakai untuk membandingkan rata-rata musiman.

## 2.2 Deret Waktu
Deret waktu (data runtun waktu) adalah serangkaian pengamatan terhadap suatu peubah yang diukur menurut urutan waktu, misalnya harian atau bulanan (Habinuddin dkk., 2019). Pengamatan yang dibuat berurutan sepanjang waktu itu dianalisis untuk mengenali pola dan meramalkan nilai berikutnya (Zega & Mardiningsih, 2025). Data curah hujan bulanan termasuk deret waktu (Habinuddin dkk., 2019; Zega & Mardiningsih, 2025).

## 2.3 Statistika Deskriptif
Statistika deskriptif merangkum data dengan ukuran pemusatan dan ukuran penyebaran (Sudaryono, 2021). Penelitian curah hujan di Kota Ambon dan Kota Bengkulu juga memulai analisis dengan rata-rata, simpangan baku, nilai minimum, dan nilai maksimum (Kotarumalos dkk., 2025; Syendra Wanti dkk., 2026). Mean adalah jumlah nilai dibagi banyaknya data, median nilai tengah data terurut, dan modus nilai yang paling sering muncul (Sudaryono, 2021). Simpangan baku sampel mengukur sebaran data terhadap mean, dengan pembagi $n-1$ karena data merupakan sampel (Sudaryono, 2021):
$$\bar{x} = \frac{\sum x_i}{n} \qquad s = \sqrt{\frac{\sum (x_i - \bar{x})^2}{n-1}}$$

## 2.4 Regresi Harmonik
Regresi harmonik memakai fungsi sinus dan kosinus (deret Fourier) untuk memodelkan pola periodik (Kusdarwati dkk., 2023; Zega & Mardiningsih, 2025). Untuk data bulanan dengan periode $T = 12$ bulan, frekuensi sudutnya $\omega = 2\pi/12$, dan model orde pertama ($k = 1$) adalah:
$$Y_t = b_0 + b_1 \sin\left(\frac{2\pi t}{12}\right) + b_2 \cos\left(\frac{2\pi t}{12}\right) + \varepsilon_t$$
dengan $Y_t$ curah hujan bulan ke-$t$, $b_0$ intersep, $b_1$ dan $b_2$ koefisien sinus dan kosinus, serta $\varepsilon_t$ galat acak dengan rata-rata nol. Orde pertama dipakai karena curah hujan di daerah yang hanya memiliki satu periode ulang, misalnya satu tahun, dapat dimodelkan dengan harmonik orde satu (Kusdarwati dkk., 2023).

Koefisien ditaksir dengan *Ordinary Least Squares* (OLS), yaitu meminimalkan jumlah kuadrat galat (Astuti dkk., 2018; Kotarumalos dkk., 2025).

Uji F membandingkan model tahunan dengan garis rata-rata. Hipotesis nol ($H_0: b_1 = b_2 = 0$) menyatakan bahwa kedua koefisien musiman bernilai nol. Hipotesis alternatif ($H_1$) menyatakan bahwa setidaknya satu koefisien berbeda dari nol. Pada taraf 5%, pengujian ini menilai komponen tahunan yang dipilih, tanpa menguji semua kemungkinan pola musim. Darmawan dkk. (2017) dan Purnama (2021) menggunakan bentuk hipotesis serupa. Derajat bebasnya (2, n − 3) mengikuti Darmawan dkk. (2017).

## 2.5 Ukuran Kecocokan Model
Kecocokan model dinilai pada data yang dipakai menaksir koefisien, dengan koefisien determinasi ($R^2$) beserta $R^2$ disesuaikan (*Adjusted* $R^2$) dan *Root Mean Square Error* (RMSE) (Azmi dkk., 2020; Kotarumalos dkk., 2025). Model dengan $R^2$ lebih besar dan RMSE lebih kecil dianggap lebih baik menggambarkan pola curah hujan (Kotarumalos dkk., 2025). $R^2$ juga dipakai memilih model deret Fourier curah hujan Kota Mataram oleh Astuti dkk. (2018), dan RMSE dipakai sebagai kriteria pemilihan model oleh Permata dkk. (2024).
$$R^2 = 1 - \frac{SSE}{SST} = 1 - \frac{\sum (Y_t - \hat{Y}_t)^2}{\sum (Y_t - \bar{Y})^2} \qquad \text{RMSE} = \sqrt{\frac{\sum (Y_t - \hat{Y}_t)^2}{n}}$$
dengan $Y_t$ curah hujan aktual, $\hat{Y}_t$ nilai duga model, $\bar{Y}$ rata-rata curah hujan, dan $n$ banyaknya data.

Adjusted R² memperhitungkan jumlah observasi dan prediktor. Dengan dua prediktor dan 72 bulan, nilainya dihitung sebagai $1-(1-R^2)\times71/69$. Grafik aktual dan dugaan membantu menunjukkan bulan yang meleset jauh (Kusdarwati dkk., 2023). Ketiga ukuran kecocokan di atas dihitung pada data penyusun model.

## 2.6 Penelitian Terdahulu
[[Tabel 2.1 Penelitian Terdahulu]] merangkum 15 penelitian terdahulu di Indonesia yang terbit tahun 2016–2026. Sebelas di antaranya membahas deret Fourier, regresi harmonik, atau analisis spektral curah hujan; tiga lainnya berlokasi di Kota Mataram dan NTB dengan metode non-harmonik; satu menjadi acuan pembagian musim dan kriteria RMSE. Dengan Astuti dkk. (2018) yang masuk kelompok Fourier, empat penelitian berlokasi di Kota Mataram atau NTB. Isi tabel diringkas dari abstrak masing-masing artikel; beberapa angka rincian data diambil dari isi artikel.

Susilokarti dkk. (2016), Habinuddin dkk. (2019) dan Tulak dkk. (2022) menemukan siklus hujan sekitar 12 bulan di beberapa wilayah Indonesia. Untuk Mataram, penelitian ini mengadaptasi tahap pemodelan harmonik Kusdarwati dkk. (2023) dan merujuk pada penerapan Fourier oleh Astuti dkk. (2018). Kami menggunakan data bulanan BPS yang lebih baru dan satu pasangan sinus dan kosinus untuk meramalkan 2026.

## 2.7 Kerangka Pemikiran
Mengikuti pendekatan Kusdarwati dkk. (2023), penelitian ini merangkum data, membentuk model musiman, lalu menguji dan menilai kecocokannya sebelum meramal. Kelima tahap ditampilkan pada [[Gambar 2.1 Kerangka Pemikiran]].

Berikutnya: [[Bab III Metode Penelitian]]
