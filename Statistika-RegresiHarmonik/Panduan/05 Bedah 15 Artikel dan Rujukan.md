---
tipe: panduan
tags: [statistika, regresi-harmonik, panduan, literatur]
---

# Panduan 05: Bedah 15 Artikel & Rujukan (Kenapa Dipakai dan Apa Isinya)

Prasyarat: [[03 Bab II Kajian Pustaka]] · Kamus istilah metode: [[Konsep Deret Fourier dan Metode Lain di Tabel 2.1]] · Tabel ringkas: [[Tabel 2.1 Penelitian Terdahulu]] · Daftar lengkap: [[Daftar Pustaka]].

Catatan ini membedah **seluruh 22 entri Daftar Pustaka** (15 artikel jurnal di Tabel 2.1 + 1 buku teori + 6 buku BPS) dengan bahasa biasa. Tujuannya supaya setiap anggota kelompok paham:
1. **Apa isi sebenarnya** dari tiap artikel (berdasarkan PDF aslinya, bukan karangan).
2. **Di bagian mana** artikel itu disitasi pada laporan kita (Bab I–IV).
3. **Kenapa artikel itu menunjang penelitian kita** dan **apa bedanya** dengan yang kita kerjakan (supaya tidak salah jawab kalau ditanya dosen).

---

## 1. Peta Cepat: Klaim di Laporan Kita Ditopang Siapa?

Kalau dosen bertanya *"Kalimat/rumus ini dasarnya dari mana?"*, lihat peta ini:

| Bagian / Konsep di Laporan Kita | Rujukan Penunjang yang Dipakai |
|---|---|
| ** Penelitian dasar utama (alur harmonik & alasan orde $k=1$)** | **Kusdarwati dkk. (2023)** |
| **Penelitian dasar kedua (studi Fourier Kota Mataram yang dilanjutkan)** | **Astuti dkk. (2018)** |
| Dampak hujan pada pertanian & Kota Mataram pusat sosial-ekonomi NTB | Hadinata dkk. (2026) |
| Dampak hujan pada sumber daya air, banjir, tanah longsor, kekeringan | Aulia Putri dkk. (2026) |
| Pola monsun Indonesia & pembagian musim (Nov–Apr hujan, Mei–Okt kemarau) | Kusdarwati dkk. (2023); Tulak dkk. (2022); Permata dkk. (2024) |
| Gangguan iklim global antartahun (ENSO / El Niño–La Niña) | Kusdarwati dkk. (2023); Aulia Putri dkk. (2026) |
| Bukti peneliti lain juga memakai data hujan dari buku BPS *Dalam Angka* | Kusdarwati dkk. (2023); Purnama (2021) *(juga Kotarumalos, Anandari, Syendra Wanti)* |
| Bukti siklus curah hujan Indonesia berulang tiap ~12 bulan | Susilokarti dkk. (2016); Darmawan dkk. (2017); Habinuddin dkk. (2019); Tulak dkk. (2022); Kusdarwati dkk. (2023); Zega & Mardiningsih (2025) |
| Definisi fisik curah hujan 1 mm (= 1 liter/m²) | Habinuddin dkk. (2019) |
| Definisi deret waktu & tujuannya untuk mengenali pola dan meramal | Habinuddin dkk. (2019); Zega & Mardiningsih (2025) |
| Rumus mean, median, modus, simpangan baku sampel ($n-1$) | Sudaryono (2021); contoh pemakaian pada hujan: Kotarumalos dkk. (2025); Syendra Wanti dkk. (2026) |
| Persamaan regresi harmonik ($\sin$ & $\cos$) serta informasi frekuensi & amplitudo | Kusdarwati dkk. (2023); Zega & Mardiningsih (2025) |
| Penaksiran koefisien dengan *Ordinary Least Squares* (OLS) | Astuti dkk. (2018); Kotarumalos dkk. (2025) |
| Bentuk hipotesis musiman ($H_0: b_1 = b_2 = 0$) & derajat bebas uji F $(2, n-3)$ | Darmawan dkk. (2017); Purnama (2021) |
| Pembacaan uji F (*Significance F*) pada tabel ANOVA keluaran regresi | Azmi dkk. (2020) *(artikel dosen pengampu, Ibu Siti Soraya)* |
| Ukuran kecocokan $R^2 = 1 - SSE/SST$, $R^2$ disesuaikan, dan kriteria RMSE | Kotarumalos dkk. (2025); Azmi dkk. (2020); Astuti dkk. (2018); Permata dkk. (2024) |
| Penilaian visual plot data aktual vs nilai duga (kurva belum menjangkau puncak ekstrem) | Kusdarwati dkk. (2023) |
| Dampak pencilan (*outlier*) ekstrem terhadap koefisien harmonik | Kusdarwati dkk. (2023) *(kasus Banyuwangi)* |
| Pembanding nilai $R^2$ deret Fourier bulanan di Bab IV Pembahasan | Astuti dkk. (2018); Kotarumalos dkk. (2025); Syendra Wanti dkk. (2026) |

---

## 2. Bedah 15 Artikel Penelitian Terdahulu (Urut Tabel 2.1)

### Kelompok A: Regresi Deret Fourier / Harmonik (No. 1–5)

#### 1. Astuti, Hadijati, & Irwansyah (2018) — [[Astuti 2018]] *(Penelitian Dasar #2)*
- **Apa yang dibahas:** Memodelkan curah hujan bulanan Kota Mataram (data BMKG 2008–2017) pada tiga pos hujan (Selaparang, Ampenan, Cakranegara) untuk memprediksi curah hujan tahun 2017. Metodenya regresi **nonparametrik** deret Fourier dengan waktu sebagai prediktor dan estimasi parameter OLS. Saat dicoba $K=1$ knot (GCV minimum), nilai $R^2$ sangat kecil (0,002–0,006), sehingga peneliti memilih jumlah knot yang memberi $R^2$ tinggi, yaitu **101, 101, dan 106 knot** (sekitar 103–108 parameter) hingga mendapat $R^2$ sebesar **0,959; 0,967; dan 0,988**.
- **Dipakai di mana pada laporan kita:** Bab I (par. 7), Bab II (2.4 OLS, 2.5 $R^2$, 2.6 dasar penelitian, Tabel 2.1 No. 1, Gambar 2.1 sumber adaptasi), dan Bab IV (4.7.2 perbandingan hasil).
- **Kenapa menunjang penelitian kita:** Ini bukti paling langsung bahwa pola curah hujan **Kota Mataram** memang berulang dan cocok didekati dengan deret Fourier serta ditaksir dengan OLS. Penelitian kita **melanjutkan** studi ini dengan data resmi BPS Kota Mataram yang lebih baru (2020–2025) untuk meramal 2026.
- **Bedanya dengan kita (penting kalau ditanya dosen):** Astuti dkk. memakai pendekatan *nonparametrik* dengan ratusan parameter (101–106 knot) sehingga kurvanya meliuk mengikuti hampir tiap titik data ($R^2 > 0{,}95$), tetapi rumusnya sangat panjang. Kita memakai regresi harmonik *parametrik* orde pertama ($k=1$, hanya 3 parameter) supaya sederhana, tidak *overfitting*, dan bisa ditafsirkan lewat amplitudo dan fase—wajar jika $R^2$ kita lebih rendah (0,4696).

#### 2. Kusdarwati, Efendi, & Amaliana (2023) — [[Kusdarwati 2023]] *(Penelitian Dasar #1)*
- **Apa yang dibahas:** Memodelkan curah hujan bulanan di tiga kota Jawa Timur: Surabaya dan Banyuwangi (2010–2020, situs BMKG) serta Malang (2015–2020, buku BPS Malang). Langkahnya: (1) cek periode ulang dengan periodogram—ketiganya menunjukkan periode musiman **1 tahun** akibat monsun (siklus ENSO dan bintik matahari tidak terdeteksi karena data kurang panjang), (2) susun model harmonik orde $k$ (Surabaya orde 2; Malang dan Banyuwangi **orde 1**), (3) modelkan sisaannya dengan ARMA dan deteksi *Additive Outlier* (AO), lalu bandingkan AIC-nya dengan SARIMA.
- **Dipakai di mana pada laporan kita:** Rujukan tulang punggung di hampir semua bab: Bab I (par. 2, 3, 5, 6, 7), Bab II (2.4, 2.5, 2.6, Tabel 2.1 No. 2, Gambar 2.1), Bab III (3.5 pencilan, 3.7 monsun & ENSO, 3.9 urutan langkah), dan Bab IV (4.4 & 4.7.2 pembahasan).
- **Kenapa menunjang penelitian kita:** Memberi **empat pijakan utama** sekaligus:
  1. Kalimat dasar pemilihan model kita: *"Jika suatu daerah hanya memiliki satu periodesitas misalkan periode ulang 1 tahun maka pemodelan curah hujan dapat dimodelkan dengan harmonik orde satu."*
  2. Bukti bahwa data curah hujan bulanan dari buku BPS kota/kabupaten sah dipakai untuk pemodelan harmonik (kasus Malang).
  3. Cara menilai model tanpa data uji melalui **plot data aktual terhadap nilai duga**—dan temuan yang persis sama dengan Gambar 4.2 kita: model harmonik sudah menjangkau curah hujan rendah, tetapi belum mampu menjangkau puncak curah hujan yang sangat tinggi.
  4. Penjelasan dampak pencilan ekstrem (di Banyuwangi, pencilan 468,08 mm membuat koefisien cos-sin tidak nyata), yang menopang catatan keterbatasan pencilan Desember 2024 (672,5 mm) di Bab III 3.5.
- **Bedanya dengan kita:** Kusdarwati dkk. melanjutkan sisaan model harmonik ke ARMA + deteksi *outlier* AO; kita berhenti pada model regresi harmonik murni ($k=1$) untuk peramalan musiman 2026 sesuai lingkup mata kuliah.

#### 3. Anandari, Supandi, & Musthofa (2022) — [[Anandari 2022]]
- **Apa yang dibahas:** Memodelkan curah hujan bulanan Provinsi Jawa Barat 2015–2019 ($n=60$ bulan, bersumber dari laporan tahunan BPS Provinsi Jawa Barat) dengan 4 variabel bebas cuaca (kelembapan, tekanan udara, kecepatan angin, suhu). Menggunakan regresi nonparametrik deret Fourier, estimasi parameter **OLS**, pemilihan $K$ dengan GCV/AIC/BIC ($K=13$ optimal, 57 parameter, GCV 549,92; MSE 462,09; $R^2 = 97{,}30\%$), serta uji kelayakan model serempak dengan **uji F**. Kelembapan dan tekanan udara berpengaruh signifikan terhadap curah hujan.
- **Dipakai di mana pada laporan kita:** Tabel 2.1 No. 3 dan pengelompokan literatur Fourier di Bab II 2.6.
- **Kenapa menunjang penelitian kita:** Memperkuat bukti bahwa pada data curah hujan bulanan BPS di Indonesia, pendekatan deret Fourier yang ditaksir dengan OLS dan diuji kelayakannya dengan uji F lazim digunakan. Bedanya, mereka multivariat nonparametrik (57 parameter), sedangkan kita univariat terhadap waktu (3 parameter).

#### 4. Syendra Wanti, Siallagan, Sagala, Sriliana, & Sunandi (2026) — [[Syendra Wanti 2026]]
- **Apa yang dibahas:** Memodelkan curah hujan bulanan Kota Bengkulu 2021–2025 ($n=60$ per stasiun, dari buku *Bengkulu Dalam Angka* BPS) pada dua stasiun (Meteorologi dan Klimatologi) dengan prediktor kecepatan angin, tekanan, suhu, dan kelembapan. Analisis diawali statistik deskriptif (mean, standar deviasi, min, maks), lalu regresi nonparametrik deret Fourier $K=1\dots5$. Osilasi terbaik $K=5$ menghasilkan $R^2 = 61{,}2\%$ (MAPE 52,2%) di Stasiun Meteorologi dan $R^2 = 60{,}9\%$ (MAPE 74,09%) di Stasiun Klimatologi. Penulis menyimpulkan deret Fourier mampu menangkap pola periodik umum, tetapi akurasi titiknya masih terbatas.
- **Dipakai di mana pada laporan kita:** Bab I (par. 5 gelombang puncak-lembah), Bab II (2.3 contoh pemakaian statistik deskriptif awal; Tabel 2.1 No. 4), dan Bab IV (4.7.2 pembanding nilai $R^2$).
- **Kenapa menunjang penelitian kita:** Menjadi pembanding yang sangat realistis di Bab IV: bahkan dengan 4 variabel cuaca dan 5 osilasi Fourier, $R^2$ pada curah hujan bulanan pesisir Indonesia berkisar ~61% dan kurva lebih cocok dibaca sebagai gambaran pola musiman umum daripada tebakan angka eksak tiap bulan—persis mendukung kesimpulan kita di Subbab 4.7.1 & 4.7.2 ($R^2 = 46{,}96\%$).

#### 5. Kotarumalos, Helwend, Rumeon, Rahawarin, Salhuteru, & Loklomin (2025) — [[Kotarumalos 2025]]
- **Apa yang dibahas:** Membandingkan regresi nonparametrik *Spline Truncated* dan **Deret Fourier** pada curah hujan bulanan Kota Ambon Januari 2020 – Desember 2024 ($n=60$, dari *Kota Ambon Dalam Angka* BPS dan BMKG) dengan 4 prediktor iklim (suhu, kelembapan, kecepatan angin, tekanan udara). Diawali statistik deskriptif, koefisien ditaksir dengan OLS (meminimalkan jumlah kuadrat galat), lalu model dibandingkan dengan $R^2 = 1 - SSE/SST$, *Adjusted* $R^2$, AIC, uji F, dan kriteria RMSE. Model Deret Fourier 2 harmonik mengungguli Spline dengan **$R^2 = 0{,}5719$** (*Adjusted* $R^2 = 0{,}5143$, AIC 820,8226).
- **Dipakai di mana pada laporan kita:** Bab I (par. 7), Bab II (2.3 statistik deskriptif, 2.4 estimasi OLS, 2.5 rumus $R^2$, $R^2$ disesuaikan, & kriteria RMSE, 2.6, Tabel 2.1 No. 11), Bab III (3.9), dan Bab IV (4.7.2 perbandingan $R^2$).
- **Kenapa menunjang penelitian kita:** Menjadi sumber resmi rumus **$R^2 = 1 - SSE/SST$**, penggunaan ***Adjusted* $R^2$**, penaksiran **OLS**, serta aturan keputusan bahwa model dengan **$R^2$ lebih besar dan RMSE lebih kecil** lebih baik menggambarkan pola curah hujan. Nilai $R^2 = 0{,}5719$ pada data bulanan BPS 5 tahun juga menunjukkan bahwa $R^2 = 0{,}4696$ pada model univariat kita berada pada kisaran yang wajar.

---

### Kelompok B: Analisis Spektral / Periodogram (No. 6–11 di Kelompok, No. 5–10 di Tabel 2.1)

Keenam artikel ini dipakai untuk menjawab satu pertanyaan mendasar: **"Dari mana kita yakin periode gelombang curah hujan bulanan itu $T = 12$ bulan, dan bagaimana cara menguji ada/tidaknya pola musiman?"**

#### 6. Susilokarti, Arif, Susanto, & Sutiarso (2016) — [[Susilokarti 2016]] *(Tabel 2.1 No. 5)*
- **Apa yang dibahas:** Menganalisis siklus curah hujan bulanan jangka panjang (1975–2012, 10 stasiun) di wilayah selatan Jatiluhur, Kabupaten Subang, dengan *Fast Fourier Transform* (FFT / analisis spektral), dilanjutkan prediksi jaringan saraf tiruan (ANN). Puncak periodogram tertinggi berada pada periode **11,97 ≈ 12 bulan** (satu puncak musim per tahun akibat angin monsun), sementara galatnya menunjukkan fluktuasi antartahun (~71,68 bulan).
- **Dipakai di mana pada laporan kita:** Bab I (par. 4), Bab II (2.6, Tabel 2.1 No. 5).
- **Kenapa menunjang penelitian kita:** Bukti empiris data panjang (38 tahun) bahwa siklus utama curah hujan bulanan di wilayah monsun Indonesia adalah **12 bulan**, sekaligus alasan mengapa pola berulang harus dimodelkan dengan fungsi periodik (bukan regresi garis lurus).

#### 7. Darmawan, Handoko, & Zulhanif (2017) — [[Darmawan 2017]] *(Tabel 2.1 No. 6)*
- **Apa yang dibahas:** Menguji pola musiman dan perubahan periode curah hujan bulanan di Cimulu, Ciamis, Jawa Barat ($n=132$ bulan) dengan periodogram standar menggunakan makro R. Menuliskan deret Fourier sebagai regresi kosinus-sinus, merumuskan hipotesis musiman **$H_0: \alpha = \beta = 0$** (tidak dipengaruhi faktor musiman) melawan **$H_1: \alpha \neq 0 \text{ atau } \beta \neq 0$** (dipengaruhi faktor musiman), serta menuliskan kriteria **uji F dengan derajat bebas $(2, n-3)$** di samping uji Fisher. Menemukan bahwa 84 bulan awal konsisten berperiode 12 bulan, namun potongan akhir bergeser.
- **Dipakai di mana pada laporan kita:** Bab I (par. 4), Bab II (2.4 bentuk hipotesis & derajat bebas uji F), Bab III (3.9 langkah 3), Tabel 2.1 No. 6.
- **Kenapa menunjang penelitian kita:** Sangat krusial karena menyediakan rujukan jurnal Indonesia untuk **rumusan hipotesis $H_0: b_1 = b_2 = 0$** dan **derajat bebas $(2, n-3)$ pada uji F** untuk sepasang koefisien sinus dan kosinus (pada data kita $n=72 \rightarrow df = (2, 69)$).

#### 8. Tulak, Bungkang, & Huda (2022) — [[Tulak 2022]] *(Tabel 2.1 No. 7)*
- **Apa yang dibahas:** Menganalisis periodisitas, tren, dan frekuensi hujan ekstrem di Kota Jayapura (data BMKG 2001–2018, diolah bulanan dan dasarian) dengan FFT dan statistik. Periodogram menghasilkan Kekuatan Kerapatan Spektral (KKS) tertinggi pada **11,63 ≈ 12 bulan/siklus** (36 dasarian/siklus) akibat pergerakan monsun barat dan monsun timur, disertai tren kenaikan hujan dan kejadian hujan ekstrem (>100 mm/hari) 1–5 kali per tahun pada awal dan akhir tahun.
- **Dipakai di mana pada laporan kita:** Bab I (par. 2 monsun, par. 5 periode 12 bulan di Jayapura), Bab II (2.6, Tabel 2.1 No. 7), Bab III (3.7 monsun).
- **Kenapa menunjang penelitian kita:** Membuktikan bahwa periode dominan 12 bulan akibat monsun tidak hanya berlaku di Indonesia barat (Jawa/Sumatera), tetapi juga konsisten hingga kawasan timur Indonesia.

#### 9. Zega & Mardiningsih (2025) — [[Zega 2025]] *(Tabel 2.1 No. 8)*
- **Apa yang dibahas:** Mengeksplorasi analisis harmonik (pendekatan Fourier) dan periodogram pada curah hujan bulanan Kabupaten Serdang Bedagai, Sumatera Utara, Januari 2014 – Desember 2023 (120 data). Setelah uji stasioneritas Phillips-Perron, koefisien Fourier dihitung dan diuji dengan uji Fisher ($T = 0{,}2053 > 0{,}1132$), menghasilkan frekuensi dominan **$\omega = 0{,}524$** yang setara dengan **periode 12 bulan** ($\approx 2\pi/12 = 0{,}5236$). Artikel ini juga menguraikan definisi deret waktu dan peran analisis harmonik dalam mengekstrak frekuensi serta amplitudo siklus.
- **Dipakai di mana pada laporan kita:** Bab I (par. 5 & 6), Bab II (2.2 deret waktu, 2.4 persamaan Fourier serta informasi frekuensi & amplitudo, 2.6, Tabel 2.1 No. 8).
- **Kenapa menunjang penelitian kita:** Menopang definisi deret waktu, penulisan fungsi harmonik sinus-kosinus untuk curah hujan bulanan, serta penjelasan bahwa analisis harmonik memberi informasi **frekuensi dan amplitudo** siklus musiman. *(Catatan: Zega memakai uji Phillips-Perron & uji Fisher periodogram—itu metode mereka, bukan metode kita).*

#### 10. Habinuddin, Binarto, & Sartika (2019) — [[Habinuddin 2019]] *(Tabel 2.1 No. 9)*
- **Apa yang dibahas:** Meramalkan curah hujan bulanan Kota Bandung (Januari 2006 – Desember 2015, $n=120$) dengan dua tahap: mencari periode musiman lewat periodogram (puncak pada frekuensi ke-10, $\omega = 0{,}5236 \rightarrow T = 12$ bulan), lalu memodelkan dan meramal dengan **SARIMA(0,1,1)(0,1,1)$_{12}$** (hujan maksimum Desember, minimum Agustus). Di kajian pustakanya juga tertulis jelas definisi fisik curah hujan 1 mm dan pengertian deret waktu.
- **Dipakai di mana pada laporan kita:** Bab I (par. 5 periode 12 bulan Bandung), Bab II (2.1 definisi fisik curah hujan 1 mm = air 1 mm pada bidang datar 1 m² tanpa meresap/mengalir/menguap; 2.2 definisi deret waktu; 2.6; Tabel 2.1 No. 9).
- **Kenapa menunjang penelitian kita:** Selain memperkuat bukti periode $T = 12$ bulan, artikel ini memberi sitasi jurnal Indonesia yang sangat presisi untuk **definisi operasional 1 mm curah hujan** dan **definisi deret waktu** di Bab II (yang wajib bersitasi sesuai arahan konsul K10).

#### 11. Purnama (2021) — [[Purnama 2021]] *(Tabel 2.1 No. 10)*
- **Apa yang dibahas:** Meramalkan curah hujan bulanan Kabupaten Parigi Moutong, Sulawesi Tengah, Januari 2014 – Oktober 2020 (82 bulan dari publikasi BPS *Kabupaten Parigi Moutong Dalam Angka*; 70 bulan latih, 12 bulan uji). Sebelum masuk ke SARIMA, penulis menguji keberadaan pola musiman dengan regresi spektral ($Z_t = \alpha\cos\omega t + \beta\sin\omega t + \varepsilon_t$, hipotesis $H_0: \alpha = \beta = 0$ ditolak, periode 12 bulan), lalu memperoleh model terbaik SARIMA(1,1,0)(0,1,1)$_{12}$ (MAPE latih 12,02%, uji 16,46%).
- **Dipakai di mana pada laporan kita:** Bab I (par. 3 sumber data buku BPS, par. 6 pemakaian SARIMA), Bab II (2.4 hipotesis musiman), Bab III (3.9 hipotesis langkah 3), Tabel 2.1 No. 10.
- **Kenapa menunjang penelitian kita:** Mendukung dua hal penting: (1) pemakaian buku tahunan **BPS *Dalam Angka*** sebagai sumber resmi data deret waktu curah hujan bulanan, dan (2) perumusan hipotesis nol bahwa koefisien kosinus dan sinus sama dengan nol ketika menguji ada/tidaknya pola musiman.

---

### Kelompok C: Wilayah Kota Mataram dan NTB dengan Metode Lain (No. 12–14)

Ketiga artikel ini menunjukkan penelitian yang **sudah pernah dilakukan di Kota Mataram / NTB**, sehingga posisi dan pembeda penelitian kita menjadi jelas.

#### 12. Hadinata, Somi, Kartika, Rusadi, & Hardiyanti (2026) — [[Hadinata 2026]] *(Tabel 2.1 No. 12)*
- **Apa yang dibahas:** Memprediksi curah hujan **harian** Kota Mataram 2019–2023 (1.824 data portal BMKG; 80% latih, 20% uji) menggunakan jaringan saraf tiruan *Long Short-Term Memory* (**LSTM**) multivariat dengan 4 prediktor cuaca (suhu, kelembapan, kecepatan angin, tekanan udara). Konfigurasi terbaik menghasilkan MAE 4,020 mm dan RMSE 7,915 mm pada data uji harian, tetapi masih terbatas dalam menangkap hujan ekstrem.
- **Dipakai di mana pada laporan kita:** Bab I (par. 1 dampak pada pertanian, par. 3 Kota Mataram pusat kegiatan sosial-ekonomi NTB, par. 7 penelitian terdahulu di Mataram), Tabel 2.1 No. 12.
- **Kenapa menunjang penelitian kita:** Menopang latar belakang pentingnya prediksi hujan khusus di **Kota Mataram**, sekaligus memperlihatkan celah penelitian: studi terbaru di Mataram memakai model *deep learning* kotak-hitam (*black-box*) skala harian yang butuh 4 variabel cuaca dari portal BMKG, sedangkan kita menyediakan model gelombang bulanan yang transparan (3 parameter) dari publikasi terbuka BPS.

#### 13. Aulia Putri, Yusuf, Dinata, Sulistianingsih, & Syaharuddin (2026) — [[Aulia Putri 2026]] *(Tabel 2.1 No. 13)*
- **Apa yang dibahas:** Membandingkan kinerja **SARIMA(1,0,1)(0,1,1)$_{12}$** dan jaringan saraf **AMBP** pada curah hujan bulanan Provinsi NTB periode 1981–2025 (540 data satelit NASA POWER) menggunakan evaluasi 8 blok waktu (latih 120 bulan, prediksi 12 bulan). Uji ADF menunjukkan data stasioner pada level ($p = 8{,}91 \times 10^{-7}$), dan model statistik linier SARIMA terbukti jauh lebih stabil dan akurat (rata-rata RRMSE 49,18%, $R^2 = 68{,}13\%$) dibanding AMBP ($R^2 = 31{,}25\%$ / $42{,}40\%$). Menariknya, Blok ke-8 pada artikel ini juga dipakai meramal **tahun 2026** dan tidak dihitung metrik evaluasinya karena data aktual 2026 belum tersedia.
- **Dipakai di mana pada laporan kita:** Bab I (par. 1 sumber daya air, banjir, longsor, kekeringan, mitigasi bencana; par. 6 SARIMA), Bab III (3.7 pengaruh ENSO terhadap variabilitas antartahun NTB), Tabel 2.1 No. 13.
- **Kenapa menunjang penelitian kita:** Memberi dasar kuat tentang kerentanan bencana hidrometeorologi (banjir saat puncak musim hujan & kekeringan saat kemarau panjang) serta pengaruh ENSO di NTB. Selain itu, temuan mereka bahwa model statistik sederhana lebih stabil daripada jaringan saraf pada pola musiman kuat di NTB—serta skema meramal 2026 tanpa evaluasi data aktual 2026—sangat sejalan dengan desain penelitian kita.

#### 14. Azmi, Hadi, & Soraya (2020) — [[Azmi 2020]] *(Tabel 2.1 No. 14 — Artikel Dosen Pengampu)*
- **Apa yang dibahas:** Artikel yang ditulis bersama dosen pengampu mata kuliah ini (**Ibu Siti Soraya, M.Si**) di *Jurnal Varian* Universitas Bumigora. Memprediksi jumlah hari hujan tahunan di NTB untuk tahun 2011 menggunakan metode regresi deret waktu *Autoregressive Distributed Lag* (**ARDL**) dari data BPS. Pengolahan regresi dilakukan di Microsoft Excel, menampilkan tabel *Regression Statistics* (*Multiple R*, *R Square* = 0,787, ***Adjusted R Square*** = 0,761, *Standard Error*) serta **Tabel ANOVA** (*df*, *SS*, *MS*, *F*, ***Significance F***) untuk menguji penerimaan model. Prediksi tahun 2011 sebesar **246,539 hari hujan** (dibulatkan **247 hari**) dan dievaluasi dengan MAD, MSE, RMSE (2,004), dan MAPE (10,97%).
- **Dipakai di mana pada laporan kita:** Bab II (2.4 pembacaan uji F pada keluaran regresi, 2.5 $R^2$ disesuaikan), Bab III (3.9 langkah 3), Tabel 2.1 No. 14.
- **Kenapa menunjang penelitian kita:** Sangat relevan karena ditulis oleh dosen pengampu sendiri untuk peramalan hujan NTB dan memberi contoh langsung cara menyajikan serta menafsirkan **Tabel ANOVA (uji F / *Significance F*)**, **$R^2$ dan *Adjusted* $R^2$**, serta evaluasi **RMSE**—format yang kita ikuti pada Tabel 4.4 dan Tabel 4.5 di Bab IV.

---

### Kelompok D: Pembagian Musim dan Kriteria Evaluasi RMSE (No. 15)

#### 15. Permata, Ni'mah, & Dani (2024) — [[Permata 2024]] *(Tabel 2.1 No. 15)*
- **Apa yang dibahas:** Meramalkan curah hujan harian pada enam pos pengamatan di Kota Surabaya (2009–2018) menggunakan **ARIMAX** (dengan variabel *dummy* bulan musiman) dan *Support Vector Regression* (**SVR**), terbit di *Jurnal Varian* Universitas Bumigora. Menyebutkan secara eksplisit bahwa musim kemarau berlangsung **Mei sampai Oktober** dan musim hujan **November sampai April** (enam pos rata-rata mengalami hujan pada Jan–Apr dan Nov–Des), serta memilih model terbaik berdasarkan **RMSE terkecil** karena pengkuadratan galat pada RMSE memberi bobot penalti lebih besar terhadap kesalahan prediksi yang besar.
- **Dipakai di mana pada laporan kita:** Bab I (par. 2 pembagian bulan musim hujan & kemarau), Bab II (2.1 pembagian musim, 2.5 kriteria RMSE), Bab III (3.7 pembagian musim), Tabel 2.1 No. 15.
- **Kenapa menunjang penelitian kita:** Menjadi dasar kutipan resmi saat kita membagi 72 bulan data Kota Mataram menjadi dua kelompok 36 bulan—**Musim Hujan (November–April, rata-rata 260,52 mm)** dan **Musim Kemarau (Mei–Oktober, rata-rata 89,07 mm)**—serta memperkuat alasan pemilihan **RMSE** sebagai ukuran besarnya meleset model dalam satuan mm.

---

## 3. Rujukan Pendukung di Luar 15 Artikel (Melengkapi 22 Entri Daftar Pustaka)

Selain 15 artikel jurnal di atas, Daftar Pustaka memuat **7 entri lagi** (total 15 + 1 + 6 = 22 entri):

1. **Sudaryono (2021) — *Statistik I: Statistik Deskriptif untuk Penelitian* (Penerbit Andi)** — [[Sudaryono 2021]]
   - **Apa isinya:** Buku teks statistika deskriptif berbahasa Indonesia (ISBN 978-623-01-16-42-1).
   - **Kenapa dijadikan rujukan:** Tidak satu pun dari 15 artikel jurnal curah hujan di atas menuliskan definisi maupun rumus dasar *mean*, *median*, *modus*, dan pembagi $n-1$ pada *simpangan baku sampel* (Kotarumalos dkk. dan Syendra Wanti dkk. hanya langsung menyajikan angkanya di tabel). Karena arahan dosen mewajibkan seluruh subbab Bab II bersitasi ([[K10 Bab II wajib bersitasi]]), buku Indonesia ini dipakai di **Bab II 2.3**.
2. **Badan Pusat Statistik Kota Mataram (2021, 2022, 2023, 2024, 2025, 2026) — *Kota Mataram dalam Angka* (6 buku)** — [[Data BPS 72 Bulan]]
   - **Apa isinya:** Publikasi tahunan resmi BPS Kota Mataram yang memuat Tabel 1.2.1 (jumlah curah hujan dan hari hujan bulanan hasil pencatatan BMKG). Edisi tahun $N$ memuat data 12 bulan tahun $N-1$.
   - **Kenapa dijadikan rujukan:** Sumber data primer/sekunder resmi untuk ke-72 angka curah hujan bulanan Januari 2020 – Desember 2025 yang dirujuk di **Bab III (3.3, Tabel 3.1)**, **Bab IV (Tabel 4.1)**, dan **Lampiran A**.

---

## 4. Rambu Penting Saat Tanya Jawab dengan Dosen ("Jangan Salah Klaim!")

1. **Kenapa memilih 2 dasar utama Kusdarwati dkk. (2023) dan Astuti dkk. (2018)?**
   - Karena dosen mengarahkan untuk memilih 1–2 penelitian terdahulu sebagai pegangan lalu melanjutkannya dengan data berbeda. **Astuti dkk. (2018)** mengikat **lokasi & topik** (deret Fourier curah hujan Kota Mataram, kita lanjutkan dengan data BPS 2020–2025 untuk ramalan 2026), sedangkan **Kusdarwati dkk. (2023)** mengikat **metode** (aturan harmonik orde satu untuk satu periode ulang tahunan dan cara menilai kecocokan kurva terhadap data tanpa data uji).
2. **Jangan tertukar antara "analisis spektral/periodogram" dan "regresi harmonik OLS"!**
   - Artikel seperti Susilokarti (2016), Darmawan (2017), Habinuddin (2019), Purnama (2021), Tulak (2022), dan Zega (2025) memakai FFT/periodogram untuk **mencari atau menguji periode musiman (12 bulan)**. Kita mengutip temuan periode 12 bulan dan bentuk hipotesis musimannya, lalu langsung memodelkan gelombang 12 bulan itu dengan regresi harmonik OLS.
3. **Jangan tertukar antara "regresi nonparametrik Fourier" dan "regresi harmonik parametrik $k=1$"!**
   - Astuti (2018), Anandari (2022), Kotarumalos (2025), dan Syendra Wanti (2026) memakai regresi *nonparametrik* deret Fourier (banyak osilasi/knot atau banyak variabel cuaca). Penelitian kita memakai regresi harmonik *parametrik univariat orde pertama ($k=1$)* dengan 3 parameter saja ($b_0, b_1, b_2$).
4. **Kalau ditanya tentang Anandari dkk. (2022):**
   - Artikel ini tercantum di Tabel 2.1 No. 3 dan dirangkum dalam kelompok 5 studi Fourier di Bab II 2.6 (sehingga sah masuk Daftar Pustaka), meskipun tidak dipanggil tersendiri pada kalimat subbab lain. Perannya menunjukkan penerapan deret Fourier dengan estimasi OLS dan uji F pada data hujan bulanan BPS.

Kembali ke menu utama panduan: [[00 Mulai Di Sini]] · Kembali ke peta proyek: [[00 Peta Proyek]]
