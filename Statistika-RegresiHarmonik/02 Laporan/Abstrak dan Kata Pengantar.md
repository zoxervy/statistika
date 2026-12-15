---
tipe: bagian
tags: [statistika, regresi-harmonik, laporan]
---

# Abstrak dan Kata Pengantar

Halaman terpisah sesuai catatan dosen pengampu ([[K01 Abstrak dan Kata Pengantar dipisah]]).

> [!info] Teks mengikuti Word v6
> Disamakan dengan [[Laporan-Statistika-Pangkas-v6.docx]] pada 15 Des 2026. Abstrak v6 empat paragraf dengan pembuka tebal: tujuan (beserta alasan musim), metode, hasil, kesimpulan. Teks vault sebelumnya tersimpan di riwayat git.

---

## ABSTRAK

**Tujuan penelitian ini adalah** meramalkan curah hujan bulanan Kota Mataram tahun 2026 dengan regresi harmonik. Ramalan bulanan perlu memperhitungkan musim karena selama 2020–2025 rata-rata curah hujan pada November sampai April mencapai 260,52 mm per bulan, sedangkan pada Mei sampai Oktober hanya 89,07 mm.

**Metode yang digunakan dalam penelitian ini adalah** pendekatan kuantitatif dengan 72 data curah hujan bulanan BMKG dari Januari 2020 sampai Desember 2025 yang kami ambil dari publikasi *Kota Mataram dalam Angka* (BPS). Data dirangkum dengan statistik deskriptif, lalu seluruhnya dipakai untuk menaksir regresi harmonik orde pertama berperiode 12 bulan dengan metode kuadrat terkecil (OLS). Kami menguji kedua koefisien musiman dengan uji F, menilai kecocokan model dengan R², Adjusted R², serta RMSE, lalu memakai model itu langsung untuk meramal 12 bulan pada tahun 2026.

**Hasil penelitian ini menunjukkan bahwa** curah hujan tahun 2026 diperkirakan paling tinggi pada Januari (304,86 mm) dan paling rendah pada Juli (44,74 mm), dengan total 2.097,55 mm setahun. Uji F menghasilkan F = 30,54 (nilai-p < 0,001), sehingga komponen musiman tahunan signifikan pada taraf 5% dengan syarat galat model saling bebas, berdistribusi normal, dan bervarians sama. Pada data 2020–2025, model menjelaskan 46,96% variasi curah hujan (Adjusted R² = 0,4542) dengan RMSE 97,89 mm.

**Kesimpulannya**, regresi harmonik orde pertama dapat menggambarkan pergantian musim hujan dan kemarau di Kota Mataram secara umum, tetapi belum mengikuti curah hujan ekstrem seperti Desember 2024 (672,50 mm). Akurasi ramalan 2026 belum diuji dengan data aktual 2026.

**Kata kunci:** curah hujan, Kota Mataram, deret waktu, regresi harmonik, deret Fourier, RMSE

---

## KATA PENGANTAR

Kami bersyukur kepada Tuhan Yang Maha Esa atas selesainya laporan "Analisis Curah Hujan Bulanan Kota Mataram Tahun 2020–2025 dan Peramalan Tahun 2026 dengan Model Regresi Harmonik". Kami menyusun laporan ini untuk memenuhi tugas mata kuliah Statistika di Program Studi S1 Ilmu Komputer, Fakultas Teknik, Universitas Bumigora.

Selama mengolah data, kami menemukan perbedaan rata-rata curah hujan untuk tahun yang sama pada dua edisi publikasi BPS Kota Mataram. Kami mempertahankan seluruh angka bulanan BMKG sebagaimana tercantum dalam publikasi BPS dan menjelaskan alasan pemilihan data tersebut di Bab III.

Kami berterima kasih kepada Ibu Siti Soraya, M.Si., selaku dosen pengampu, atas arahan dan koreksi selama konsultasi. Kami juga mengharapkan saran dari pembaca untuk memperbaiki laporan ini.

Mataram, November 2026
**Penulis (Kelompok 3)**

Terkait: [[K01 Abstrak dan Kata Pengantar dipisah]], [[K02 Abstrak empat paragraf]], [[Status Laporan Revisi]].
