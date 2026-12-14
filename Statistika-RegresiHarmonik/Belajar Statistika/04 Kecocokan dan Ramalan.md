# 4. Kecocokan dan ramalan

## Seberapa dekat model dengan data?

- **$R^2 = 0{,}4696$**. Gelombang menjelaskan sekitar **47% keragaman** curah hujan bulanan. Hitungannya $1 - 689\,889{,}03/1\,300\,637{,}97$.
**Adjusted R² = 0,4542.** Dua prediktor dan 72 pengamatan memberi faktor koreksi 71/69. Hitung 1 − (1 − R²) × 71/69 dengan R² sebelum pembulatan.

- **RMSE = 97,89 mm**. Kuadratkan sisaan, ambil rata-ratanya, lalu akarkan. Hitungannya $\sqrt{689\,889{,}03/72}$. Satuan kembali ke mm dan selisih besar lebih terasa pengaruhnya.

![[Berkas/bab4/gambar_4_2_data_dan_nilai_duga.png]]

Kurva mengikuti siklus tahunan, tetapi Desember 2024 masih meleset **388,59 mm**. Angka aktualnya **672,50 mm**, sedangkan nilai duganya **283,91 mm**. $R^2$ dan RMSE di atas mengukur kecocokan pada **72 bulan yang dipakai menaksir model**. Akurasi ramalan 2026 perlu dinilai dengan data aktual 2026.

## Gimana ramalan 2026 keluar?

Lanjutkan nomor bulan dari **$t=72$** untuk Januari sampai **$t=83$** untuk Desember. Masukkan masing-masing ke persamaan yang sama. Untuk Januari, $2\pi(72)/12 = 12\pi$, tepat enam putaran. Sinusnya 0, kosinusnya 1, jadi ramalannya **304,86 mm**. Ramalan terendah ada pada **Juli, 44,74 mm**.

Model ini mengulang nilai yang sama untuk bulan kalender yang sama setiap tahun. Jadi angka ramalan menggambarkan **pola musiman** yang dipelajari dari 2020–2025.

> [!question] Cek paham
> Kenapa nilai duga Januari 2020 sama dengan ramalan Januari 2026? Apa bedanya ketika lu menjelaskan dua angka itu?

> [!success]- Jawaban
> Jaraknya 72 bulan, tepat enam siklus. Nilai sinus dan kosinus sama di kedua bulan. Januari 2020 punya data aktual yang ikut dipakai menaksir model, sedangkan Januari 2026 adalah hasil penerapan persamaan ke bulan di luar data yang dipakai menaksir model.

Untuk **tes akhir**, jelaskan bagaimana 72 angka hujan berubah jadi satu persamaan, apa yang ditunjukkan uji F, dan bagaimana lu bisa menghitung satu ramalan dari persamaan itu.

Kembali ke [[Belajar Statistika/00 Mulai Belajar|Mulai belajar]].
