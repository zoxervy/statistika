# Presentasi lima tahap

Sejalan dengan laporan akhir [[Laporan-Statistika-Pangkas-v6.docx]] (Bab I–V). Uji Breusch-Godfrey tidak dimuat di v6, jadi jawab soal autokorelasi sebagai keterbatasan.

**Pertanyaan pembuka**

Kalau rata-rata hujan Mataram 174,80 mm per bulan, mengapa ramalan Januari dan Juli berbeda jauh?

## 1. Dari mana datanya?

Kami ingin memperkirakan curah hujan Mataram setiap bulan pada 2026. Kami mengambil data BMKG yang diterbitkan BPS dari Januari 2020 sampai Desember 2025. Enam tahun dikali dua belas bulan menghasilkan 72 pengamatan.

## 2. Apa yang terlihat?

Lihat [[gambar_4_1_deret_waktu.png|Gambar 4.1]]. Pada November sampai April, rata-rata hujan mencapai 260,52 mm per bulan. Pada Mei sampai Oktober, rata-ratanya hanya 89,07 mm. Kalau semua bulan diberi satu angka yang sama, perbedaan musim ini hilang.

## 3. Bagaimana membuat gelombangnya?

Bayangkan satu putaran selama setahun. Tiap bulan kita maju 30 derajat. Sinus dan kosinus membuat posisi kita kembali sama setelah 12 bulan. Itu sebabnya kami memilih regresi harmonik orde pertama.

Kami memakai OLS untuk menentukan tiga angka dalam persamaan. Untuk setiap bulan, komputer menghitung selisih antara data dan dugaan, lalu menguadratkannya. OLS memilih angka yang membuat jumlah kuadrat selisih itu sekecil mungkin.

## 4. Apakah gelombang membantu?

Kami membandingkan gelombang dengan garis rata-rata. F hitung 30,54 melebihi F tabel 3,13. Dengan asumsi uji terpenuhi, ada bukti bahwa komponen tahunan membantu menjelaskan data.

Model menjelaskan sekitar 47% variasi hujan. Setelah disesuaikan dengan 72 pengamatan dan dua prediktor, Adjusted R² sebesar 0,4542. RMSE sebesar 97,89 mm menunjukkan ukuran galat pada data lama.

Lihat [[gambar_4_2_data_dan_nilai_duga.png|Gambar 4.2]]. Pada Desember 2024, hujan aktual lebih tinggi 388,59 mm dari dugaan. Meski model menangkap musim, hujan ekstrem masih sulit diperkirakan.

## 5. Berapa hasilnya?

Kami melanjutkan nomor bulan dari 72 sampai 83. Pada Januari, sinusnya nol dan kosinusnya satu. Jadi 174,80 ditambah 130,06 menghasilkan 304,86 mm. Pada Juli, kosinusnya menjadi minus satu sehingga hasilnya 44,74 mm.

Itulah ramalan tertinggi dan terendah pada [[gambar_4_3_ramalan_2026.png|Gambar 4.3]]. Model mengulang pola tahunan. Untuk menilai akurasinya, kami masih perlu membandingkannya dengan hujan aktual 2026.

## Kalau dosen bertanya

> [!question]- Mengapa derajat bebasnya 2 dan 69?
> Ada dua koefisien musiman yang diuji. Dari 72 pengamatan, tiga koefisien ditaksir termasuk intersep, sehingga tersisa 69 derajat bebas.

> [!question]- Dari mana Adjusted R² diperoleh?
> Hitung 1 − (1 − R²) × 71/69. Gunakan R² sebelum pembulatan. Hasilnya 0,4542 atau 45,42%.

> [!question]- Apakah uji F menjamin ramalan akurat?
> Uji F menilai tambahan informasi dari sinus dan kosinus. Autokorelasi sisaan belum diperiksa. Akurasi ramalan harus diuji dengan data aktual pada bulan yang diramalkan.

> [!question]- Kenapa Desember 2024 tetap dipakai?
> Angka 672,50 mm tercantum di BPS. Revisi rata-rata tahunan tidak menyediakan pengganti per bulan. Saat kami hitung ulang tanpa Desember 2024 maupun tanpa seluruh 2024, bulan tertinggi dan terendah tetap Januari dan Juli. Lihat [[Lampiran#Lampiran C. Pengaruh data 2024 terhadap hasil model|Lampiran C]].

> [!question]- Apa dasar pemilihan metode?
> Kami mengadaptasi tahap regresi harmonik Kusdarwati dkk. (2023). Astuti dkk. (2018) menjadi rujukan Fourier di Mataram. Kami memilih satu siklus tahunan dan belum membandingkan orde lain.
