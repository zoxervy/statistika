---
tipe: metode
tags: [statistika, regresi-harmonik, metode]
---

# Alur Regresi Harmonik

## Versi pemula

Video pengantar membagi proses menjadi enam bagian. Dalam laporan, pembentukan gelombang dan estimasi OLS dibahas bersama pada tahap 3, lalu uji F masuk tahap 4.

![[06 Metode/Video/alur-hujan.mp4|320]]

Kalau kita pakai rata-rata **174,80 mm** untuk semua bulan, Januari dan Juli dapat angka yang sama. Padahal selama 2020–2025, rata-rata Januari **215,83 mm** dan Juli **43,20 mm**. Gelombang membantu kita menggambarkan kapan hujan biasanya naik dan turun.

> [!tip]- Cara membaca animasi
> **Titik** menunjukkan hujan yang benar-benar tercatat. **Garis datar** memakai satu rata-rata sepanjang tahun. **Gelombang** memberi dugaan yang berubah mengikuti bulan.
>
> **OLS** memilih gelombang dengan jumlah kuadrat selisih terkecil.
>
> **Uji F** memberi bukti bahwa gelombang membantu menjelaskan data, dengan asumsi uji terpenuhi. **R²** menunjukkan model menjelaskan sekitar 47% variasi data lama. **Adjusted R²** sebesar 0,4542 memperhitungkan jumlah bulan dan dua prediktor. **RMSE** merangkum besar galat pada data itu, sekitar 98 mm.
>
> Ramalan Januari **304,86 mm** dan Juli **44,74 mm** berasal dari gelombang yang disesuaikan dengan seluruh 72 pengamatan. Untuk menilai akurasinya, bandingkan ramalan dengan hujan aktual 2026.

## Alur penelitian

Tahapan pemodelan regresi harmonik deret Fourier pada curah hujan bulanan Kota Mataram, diadaptasi dari alur Kusdarwati dkk. (2023) dan Astuti dkk. (2018). Seluruh 72 bulan dipakai menyusun model ([[Keputusan Ramal 2026 dan Dasar Penelitian]]).

![[Flowchart Penelitian]]

## Cara menjelaskan tiap tahap

1. **Kumpulkan.** Satu baris mewakili total hujan selama satu bulan. Enam tahun menghasilkan 72 baris.
2. **Ringkas.** Bandingkan rata-rata, median, modus dan simpangan baku. Lihat grafik untuk mengetahui kapan hujan berkurang.
3. **Buat model.** Satu bulan maju 30° pada lingkaran. Sinus dan kosinus mengulang pola tiap 12 bulan. OLS memilih tiga koefisien dengan jumlah kuadrat galat terkecil.
4. **Periksa.** Uji F membandingkan garis datar dan gelombang. R², Adjusted R², RMSE dan grafik menunjukkan seberapa cocok model dengan data lama.
5. **Ramalkan.** Lanjutkan nomor bulan dari 72 hingga 83. Hasilnya satu ramalan untuk setiap bulan pada 2026.

Latihan lisan ada di [[Presentasi Lima Tahap]]. Untuk hitungan, buka [[Bab IV Hasil dan Pembahasan]].
