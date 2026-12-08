---
tipe: panduan
tags: [statistika, regresi-harmonik, konsep, fourier]
---

# Konsep: Deret Fourier dan Istilah Metode Lain di Tabel 2.1

**Satu kalimat:** Deret Fourier adalah cara memecah (atau menyusun) pola naik-turun yang rumit tetapi berulang menjadi penjumlahan gelombang-gelombang sinus dan kosinus yang sederhana.

Catatan ini menjelaskan **apa itu Deret Fourier** dari nol, lalu menjelaskan **semua istilah metode & ukuran lain ("dll.")** yang muncul pada 15 artikel di [[Tabel 2.1 Penelitian Terdahulu]] dan [[05 Bedah 15 Artikel dan Rujukan]], supaya tidak bingung kalau ditunjuk dosen saat tanya jawab.

---

## 1. Apa itu Deret Fourier? (Bahasa Manusia)

Bayangkan suara musik: satu petikan gitar terdengar kaya karena sebenarnya merupakan gabungan dari **nada dasar** ditambah **nada-nada lipatannya** (harmonik ke-2, ke-3, dan seterusnya).

Jean-Baptiste Joseph Fourier menemukan bahwa **pola data apa pun yang berulang secara berkala** (seperti naik-turunnya hujan dari tahun ke tahun) bisa ditulis sebagai penjumlahan gelombang sinus dan kosinus:
- **Harmonik ke-1 ($k=1$):** gelombang utama yang berulang **1 kali setahun** (periode 12 bulan). Bentuknya mulus: satu puncak musim hujan dan satu lembah musim kemarau.
- **Harmonik ke-2 ($k=2$):** gelombang tambahan yang berulang **2 kali setahun** (periode 6 bulan), gunanya memberi "lekukan tambahan" kalau naiknya cepat lalu turunnya pelan.
- **Harmonik ke-3 ($k=3$), ke-4, dst.:** gelombang makin rapat (4 bulan, 3 bulan, dst.) untuk mengejar lekukan-lekukan kecil.

Rumus umum Deret Fourier untuk data bulanan berperiode 12 bulan:
$$Y_t = b_0 + \sum_{k=1}^{K} \left[ b_{1k} \sin\left(\frac{2\pi k t}{12}\right) + b_{2k} \cos\left(\frac{2\pi k t}{12}\right) \right] + \varepsilon_t$$

### Hubungannya dengan Regresi Harmonik kita
- **Regresi Harmonik orde pertama ($k = 1$)** yang kita pakai adalah **Deret Fourier yang hanya mengambil gelombang pertamanya saja ($K = 1$)**!
- Kenapa cuma ambil $k = 1$? Karena curah hujan Kota Mataram digerakkan oleh monsun yang punya **satu siklus utama per tahun**, dan Kusdarwati dkk. (2023) menyatakan kondisi satu periode ulang tahunan cukup dimodelkan dengan harmonik orde satu. Hasilnya cuma butuh **3 angka** ($b_0, b_1, b_2$), mudah dihitung dengan OLS, dan mudah dibaca lewat amplitudo serta fase ([[Konsep Regresi Harmonik dan Gelombang Sinus Kosinus]]).

---

## 2. Bedanya "Parametrik" vs "Nonparametrik Deret Fourier"

Di Tabel 2.1 ada 4 artikel yang menyebut **Regresi Nonparametrik Deret Fourier** (Astuti dkk., 2018; Anandari dkk., 2022; Kotarumalos dkk., 2025; Syendra Wanti dkk., 2026). Apa bedanya dengan kita?

| Ciri | Regresi Harmonik Kita (Parametrik $k=1$) | Regresi Nonparametrik Deret Fourier |
|---|---|---|
| **Bentuk kurva** | Sudah ditetapkan sejak awal: 1 gelombang tahunan mulus | Tidak menetapkan bentuk kaku; gelombang ditumpuk sebanyak $K$ sampai kurva cukup lentur mengikuti titik data |
| **Jumlah parameter** | Hanya **3 parameter** ($b_0, b_1, b_2$) | Bisa puluhan sampai ratusan parameter (mis. Astuti dkk. memakai $K=101\text{–}106$ → >100 parameter; Anandari dkk. 57 parameter) |
| **Kelebihan** | Sederhana, tidak menghafal *noise*, puncak & lembah mudah ditafsirkan | $R^2$ pada data sendiri bisa sangat tinggi karena kurva meliuk mengejar titik data |
| **Kelemahan** | Tidak menjangkau lonjakan hujan ekstrem di bulan tertentu | Rumus sangat panjang dan rawan *overfitting* kalau dipakai meramal tahun depan |

- **Apa itu *Knot* / *Titik Osilasi* ($K$)?** Pada regresi nonparametrik Fourier, $K$ adalah banyaknya suku gelombang kosinus/sinus yang ditumpuk untuk mengatur kelenturan kurva. Makin besar $K$, kurva makin keriting mengikuti tiap titik; makin kecil $K$, kurva makin mulus.

---

## 3. Istilah Keluarga Frekuensi: Analisis Spektral, FFT, & Periodogram

Muncul di 6 artikel Tabel 2.1 (Susilokarti, Darmawan, Tulak, Zega, Habinuddin, Purnama):

- **Analisis Spektral:** Cara melihat data deret waktu bukan dari urutan bulannya (*domain waktu*), melainkan dari **"seberapa sering polanya berulang"** (*domain frekuensi*). Analoginya seperti *equalizer* audio yang memisahkan suara bass (siklus lambat) dan treble (siklus cepat).
- **FFT (*Fast Fourier Transform*):** Algoritma hitung cepat di komputer untuk mengubah data deret waktu menjadi komponen frekuensi gelombang sinus-kosinusnya (dipakai Susilokarti, 2016 dan Tulak, 2022).
- **Periodogram (dan KKS — Kekuatan Kerapatan Spektral):** Grafik batang/garis hasil analisis spektral yang menunjukkan periode mana yang paling kuat. Kalau batang tertinggi jatuh di angka **12 bulan** (atau frekuensi $\omega = 2\pi/12 \approx 0{,}524$), artinya pola paling kuat pada data hujan itu berulang tiap 12 bulan.
- **Uji Fisher ($T$ vs $g_\alpha$):** Uji statistik khusus pada periodogram untuk memastikan tiang tertinggi di periodogram itu benar-benar siklus musiman, bukan kebetulan acak (dipakai Darmawan, Purnama, dan Zega). *Ingat: kita tidak memakai uji Fisher; kita langsung memakai uji F regresi OLS.*

---

## 4. Istilah Model Deret Waktu & Mesin Lain di Tabel 2.1

Kalau dosen menunjuk metode artikel lain di Tabel 2.1 dan bertanya *"Kalau metode itu apa?"*, ini jawaban singkatnya:

- **ARMA / ARIMA / SARIMA / ARIMAX:**
  - **ARMA / ARIMA:** Menebak hujan bulan ini dari **hujan beberapa bulan sebelumnya** (*Autoregressive* / AR) dan **sisa tebakan bulan sebelumnya** (*Moving Average* / MA), ditambah selisih antardata (*Integrated* / *differencing* I) supaya data rata/stasioner.
  - **SARIMA (*Seasonal* ARIMA):** ARIMA yang ditambah ingatan ke **12 bulan lalu** (mis. Januari tahun ini melihat Januari tahun lalu). Dipakai Habinuddin (2019), Purnama (2021), dan Aulia Putri (2026).
  - **ARIMAX:** ARIMA yang ditambah variabel luar (*Exogenous* / X), misalnya penanda bulan musiman pada Permata dkk. (2024).
- **ARDL (*Autoregressive Distributed Lag*):** Regresi deret waktu yang memasukkan nilai masa lalu (*lag*) dari variabel yang diramal maupun variabel penjelasnya. Dipakai pada artikel dosen pengampu, **Azmi, Hadi, & Soraya (2020)**, untuk meramal jumlah hari hujan NTB.
- **Spline Truncated:** Regresi nonparametrik yang menyambung beberapa potongan garis/kurva di titik-titik patahan (*simpul / knot*), sehingga cocok untuk pola yang berubah mendadak secara lokal. Dibandingkan dengan deret Fourier oleh Kotarumalos dkk. (2025) di Ambon (dan deret Fourier menang).
- **SVR (*Support Vector Regression*):** Metode *machine learning* yang mencari garis/kurva tebakan di dalam lorong batas toleransi (*margin* $\varepsilon$) sehingga tahan terhadap titik ekstrem. Dipakai Permata dkk. (2024).
- **ANN / AMBP / LSTM (*Jaringan Saraf Tiruan / Deep Learning*):**
  - **ANN (*Artificial Neural Network*) & AMBP (*Adaptive Momentum Backpropagation*):** Model komputer yang meniru sambungan saraf untuk mempelajari pola nonlinier rumit dari data historis (dipakai Susilokarti, 2016 dan Aulia Putri, 2026).
  - **LSTM (*Long Short-Term Memory*):** Jenis jaringan saraf mendalam (*deep learning*) yang punya "pintu pengingat" jangka panjang untuk urutan waktu. Dipakai Hadinata dkk. (2026) pada data hujan harian Kota Mataram.
- **Outlier Aditif (*Additive Outlier* / AO):** Lonjakan ekstrem yang hanya terjadi pada satu waktu tertentu saja (misalnya akibat badai/cuaca ekstrem sesaat) tanpa mengubah pola bulan-bulan sesudahnya. Dimodelkan oleh Kusdarwati dkk. (2023).

---

## 5. Istilah Ukuran & Uji Lain yang Muncul di Tabel 2.1

*(Hanya muncul sebagai isi ringkasan artikel orang lain—bukan yang kita hitung, kecuali MSE/RMSE dan $R^2$):*

- **GCV (*Generalized Cross Validation*):** Angka ukuran untuk memilih jumlah osilasi/knot $K$ terbaik pada regresi nonparametrik agar kurva pas di tengah-tengah: tidak terlalu kaku dan tidak terlalu keriting. Dicari nilai GCV **paling kecil**.
- **AIC (*Akaike Information Criterion*) & BIC:** Ukuran pembanding antarmodel yang memberi "denda" kalau jumlah parameter terlalu banyak. Dicari nilai AIC/BIC **paling kecil** (dipakai Kusdarwati, Anandari, Kotarumalos, Aulia Putri).
- **MSE, MAD/MAE, MAPE, RRMSE:**
  - **MSE (*Mean Squared Error*):** Rata-rata kuadrat selisih tebakan (sebelum diakar menjadi RMSE).
  - **MAD / MAE:** Rata-rata selisih mutlak (tanpa tanda minus) dalam satuan asli (mm atau hari).
  - **MAPE (*Mean Absolute Percentage Error*):** Rata-rata melesetnya tebakan dalam **persen (%)**. (Tidak cocok untuk hujan Mataram karena data kita punya bulan bernilai **0,0 mm**—pembagian dengan nol membuat MAPE tak terdefinisi!).
  - **RRMSE (*Relative RMSE*):** RMSE yang dibagi rata-rata data aktual lalu dijadikan persen (dipakai Aulia Putri, 2026).
- **Stasioneritas, Uji ADF (*Augmented Dickey-Fuller*), & Uji Phillips-Perron:**
  - **Stasioner:** Rata-rata dan sebaran data tidak melenceng naik/turun terus sepanjang waktu. Syarat wajib sebelum memakai ARMA/SARIMA/periodogram.
  - **ADF & Phillips-Perron:** Uji statistik untuk mengecek apakah data sudah stasioner atau belum (dipakai Aulia Putri, Purnama, dan Zega). Regresi harmonik OLS kita tidak mensyaratkan uji ADF.

Lihat juga: [[Konsep Regresi Harmonik dan Gelombang Sinus Kosinus]] · [[05 Bedah 15 Artikel dan Rujukan]] · Kembali: [[00 Mulai Di Sini]]
