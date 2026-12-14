# 6. R² dan RMSE

[[Belajar Statistika/Roadmap/05 Uji F musiman|← Sebelumnya]] · [[Belajar Statistika/00 Mulai Belajar|Roadmap]] · [[Belajar Statistika/Roadmap/07 Peramalan 2026|Lanjut →]]

**Seberapa dekat model dengan data lama?**

![[Belajar Statistika/Roadmap/Video/tahap-06.mp4|320]]

**$R^2$ menjawab berapa bagian variasi data yang dijelaskan model.** Ambil pengurangan jumlah kuadrat galat dari tahap 5, lalu bagi variasi total terhadap rata-rata.

$$R^2=\frac{610.748{,}94}{1.300.637{,}97}=0{,}4696\approx46{,}96\%$$

**Adjusted R² = 0,4542.** Dua prediktor dan 72 pengamatan memberi faktor koreksi 71/69. Hitung 1 − (1 − R²) × 71/69 dengan R² sebelum pembulatan.

**RMSE menjawab seberapa besar galat dalam satuan hujan.** Ambil rata-rata kuadrat residual dari 72 bulan lalu tarik akarnya.

$$RMSE=\sqrt{\frac{689.889{,}03}{72}}=97{,}89\text{ mm}$$

Kenapa sekarang dibagi 72? Kita menghitung rata-rata kuadrat dari 72 residual. Pembagi 69 pada uji F memperhitungkan tiga koefisien yang ditaksir.

**Contoh Desember 2024.** Aktual 672,50 mm, dugaan 283,91 mm. Selisihnya 388,59 mm. Jadi galat satu bulan bisa jauh lebih besar dari RMSE.

Kedua ukuran dihitung dari data pembentuk model tahun 2020–2025. Untuk menilai ramalan 2026, bandingkan dengan pengamatan aktual 2026.

> [!question] Cek paham
> Bolehkah bilang ramalan 2026 akurat 46,96%?

> [!success]- Buka jawaban setelah mencoba
> Belum. Angka itu menyatakan persentase variasi data 2020–2025 yang dijelaskan model. Akurasi ramalan 2026 belum diukur dalam laporan.

[[Belajar Statistika/Roadmap/05 Uji F musiman|← Sebelumnya]] · [[Belajar Statistika/00 Mulai Belajar|Roadmap]] · [[Belajar Statistika/Roadmap/07 Peramalan 2026|Lanjut →]]
