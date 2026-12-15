---
tipe: bab
tags: [statistika, regresi-harmonik, laporan]
---

# Bab II Kajian Pustaka

Semua subbab bersitasi ([[K10 Bab II wajib bersitasi]]).

> [!info] Teks mengikuti Word v6
> Disamakan dengan [[Laporan-Statistika-Pangkas-v6.docx]] pada 15 Des 2026.

## 2.1 Curah Hujan
Hujan terjadi ketika butiran air dalam bentuk cair atau padat jatuh ke permukaan bumi. Curah hujan dinyatakan dalam milimeter (mm). Jika air tidak meresap, mengalir, atau menguap, curah hujan 1 mm membentuk lapisan air setinggi 1 mm pada permukaan datar seluas 1 m² (Habinuddin dkk., 2019). Volumenya setara dengan 1 liter per meter persegi.

Di Indonesia, musim hujan umumnya berlangsung dari November sampai April dan musim kemarau dari Mei sampai Oktober (Permata dkk., 2024). Kami menggunakan pembagian ini untuk membandingkan rata-rata curah hujan kedua musim.

## 2.2 Deret Waktu
Deret waktu atau runtun waktu adalah rangkaian pengamatan suatu variabel yang disusun menurut waktu pengukuran, misalnya setiap hari atau setiap bulan (Habinuddin dkk., 2019). Urutan ini membantu peneliti mengenali pola dan meramalkan nilai berikutnya (Zega & Mardiningsih, 2025). Pada data curah hujan bulanan, misalnya, peneliti dapat menelusuri kapan hujan mulai berkurang dan apakah pola itu berulang pada tahun berikutnya (Habinuddin dkk., 2019; Zega & Mardiningsih, 2025).

## 2.3 Statistika Deskriptif
Statistika deskriptif merangkum pemusatan dan penyebaran data (Sudaryono, 2021). Dalam penelitian curah hujan di Kota Ambon dan Kota Bengkulu, peneliti mengawali analisis dengan menghitung rata-rata, simpangan baku, nilai minimum, dan nilai maksimum (Kotarumalos dkk., 2025; Syendra Wanti dkk., 2026).

Rata-rata (mean) diperoleh dengan membagi jumlah seluruh nilai dengan banyaknya pengamatan. Median adalah nilai tengah setelah data diurutkan, sedangkan modus adalah nilai yang paling sering muncul (Sudaryono, 2021).

Simpangan baku sampel ($s$) mengukur sebaran nilai di sekitar rata-rata ($\bar{x}$). Untuk sampel berukuran $n$, jumlah kuadrat selisih setiap nilai dari rata-rata dibagi dengan $n-1$ sebelum ditarik akar kuadratnya (Sudaryono, 2021).

$$\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n}$$

$$s = \sqrt{\frac{\sum_{i=1}^{n} (x_i - \bar{x})^2}{n-1}}$$

## 2.4 Regresi Harmonik
Regresi harmonik menggunakan fungsi sinus dan kosinus dalam deret Fourier untuk menggambarkan pola yang berulang (Kusdarwati dkk., 2023; Zega & Mardiningsih, 2025). Untuk siklus tahunan pada data bulanan, periodenya $T = 12$ bulan dan frekuensi sudutnya $\omega = 2\pi/12$. Model orde pertama ($k = 1$) menggunakan satu pasangan sinus dan kosinus.

$$Y_t = b_0 + b_1 \sin\left(\frac{2\pi t}{12}\right) + b_2 \cos\left(\frac{2\pi t}{12}\right) + \varepsilon_t$$

Dalam persamaan ini, $Y_t$ menyatakan curah hujan pada bulan ke-$t$. Koefisien $b_0$ adalah intersep, sedangkan $b_1$ dan $b_2$ masing-masing merupakan koefisien sinus dan kosinus. Galat acak $\varepsilon_t$ memiliki rata-rata nol. Kami memilih orde pertama untuk menggambarkan satu pola yang berulang setiap tahun (Kusdarwati dkk., 2023).

Metode *Ordinary Least Squares* (OLS) memilih koefisien yang menghasilkan jumlah kuadrat selisih terkecil antara curah hujan aktual dan nilai dugaan model (Astuti dkk., 2018; Kotarumalos dkk., 2025).

Jika kedua koefisien musiman bernilai nol ($H_0: b_1 = b_2 = 0$), model memberikan nilai rata-rata yang sama untuk setiap bulan. Menurut hipotesis alternatif ($H_1$), setidaknya satu koefisien musiman berbeda dari nol. Darmawan dkk. (2017) dan Purnama (2021) menggunakan bentuk hipotesis serupa.

Uji F membandingkan model harmonik dengan model yang hanya berisi rata-rata. Jika F hitung lebih besar daripada F tabel pada taraf 5% dengan derajat bebas (2, n − 3), H₀ ditolak (Darmawan dkk., 2017). Uji ini hanya menilai komponen tahunan yang dipilih, sehingga tidak mencakup semua pola musiman yang mungkin. Kesimpulan uji F berlaku jika galat antarbulan saling bebas, berdistribusi normal, dan memiliki varians yang sama.

## 2.5 Ukuran Kecocokan Model
Kami menilai kecocokan model pada data yang digunakan untuk menaksir koefisien. Ukurannya meliputi koefisien determinasi ($R^2$), $R^2$ yang disesuaikan (*Adjusted* $R^2$), dan *Root Mean Square Error* (RMSE) (Azmi dkk., 2020; Kotarumalos dkk., 2025).

Pada data yang sama, $R^2$ yang lebih besar dan RMSE yang lebih kecil menunjukkan kecocokan yang lebih baik (Kotarumalos dkk., 2025). Astuti dkk. (2018) menggunakan $R^2$ untuk memilih model deret Fourier bagi curah hujan Kota Mataram. Permata dkk. (2024) menggunakan RMSE sebagai kriteria pemilihan model.

$$R^2 = 1 - \frac{SSE}{SST} = 1 - \frac{\sum_t (Y_t - \hat{Y}_t)^2}{\sum_t (Y_t - \bar{Y})^2}$$

$$\text{RMSE} = \sqrt{\frac{\sum_t (Y_t - \hat{Y}_t)^2}{n}}$$

$Y_t$ menyatakan curah hujan aktual, $\hat{Y}_t$ nilai dugaan model, $\bar{Y}$ rata-rata curah hujan, dan $n$ jumlah pengamatan. SSE menjumlahkan kuadrat selisih terhadap dugaan model, sedangkan SST menjumlahkan kuadrat selisih terhadap rata-rata. RMSE menyatakan besarnya galat dalam satuan yang sama dengan curah hujan.

Adjusted $R^2$ memperhitungkan jumlah pengamatan dan prediktor. Untuk 72 bulan dan dua prediktor, rumusnya menjadi $1 - (1 - R^2) \times 71/69$. Grafik yang menampilkan data aktual bersama nilai dugaan memperlihatkan bulan mana saja yang memiliki selisih besar (Kusdarwati dkk., 2023).

## 2.6 Penelitian Terdahulu
Dari 15 penelitian di Indonesia yang terbit pada 2016–2026 dalam [[Tabel 2.1 Penelitian Terdahulu|Tabel 2.1]], sebelas membahas deret Fourier, regresi harmonik, atau analisis spektral curah hujan. Tiga penelitian lain menggunakan metode nonharmonik di Kota Mataram atau NTB. Satu penelitian menjadi acuan pembagian musim dan penggunaan RMSE. Jika studi Fourier oleh Astuti dkk. (2018) ikut dihitung, empat penelitian berlokasi di Mataram atau NTB. Ringkasan tiap penelitian bersumber dari abstrak, dengan beberapa rincian angka dari isi artikel.

Susilokarti dkk. (2016), Habinuddin dkk. (2019), dan Tulak dkk. (2022) menemukan siklus hujan sekitar 12 bulan di beberapa wilayah Indonesia. Dari Kusdarwati dkk. (2023), kami hanya mengambil komponen harmonik orde satu untuk pola musim tahunan, tanpa ARMA dan pencilan dari model hibridnya. Astuti dkk. (2018) menyusun prediksi curah hujan Kota Mataram tahun 2017 dengan regresi nonparametrik deret Fourier. Kami melanjutkannya di kota yang sama dengan data BPS 2020–2025 dan ramalan 2026, tetapi dengan model parametrik berisi satu pasangan sinus dan kosinus.

## 2.7 Kerangka Pemikiran
Penelitian ini berjalan dalam lima tahap seperti pada [[Gambar 2.1 Kerangka Pemikiran|Gambar 2.1]]: pengumpulan 72 bulan data BMKG melalui BPS (2020–2025), statistik deskriptif, regresi harmonik orde 1 berperiode 12 bulan dengan OLS, uji F serta R², Adjusted R², dan RMSE, lalu ramalan langsung untuk 2026. Seperti pada Kusdarwati dkk. (2023), model dinilai dengan plot data terhadap nilai duga.

Berikutnya: [[Bab III Metode Penelitian]]
