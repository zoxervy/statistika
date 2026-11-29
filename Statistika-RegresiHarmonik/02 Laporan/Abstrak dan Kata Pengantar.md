---
tipe: bagian
tags: [statistika, regresi-harmonik, laporan]
---

# Abstrak dan Kata Pengantar

Halaman terpisah sesuai catatan dosen pengampu ([[K01 Abstrak dan Kata Pengantar dipisah]]).

---

## ABSTRAK

**Paragraf 1 (Latar belakang):**  
Curah hujan Kota Mataram berpola musiman: rata-rata Desember 2020–2025 sebesar 350,9 mm, sedangkan Juli hanya 43,2 mm. Besarnya curah hujan bulanan berdampak pada pertanian, ketersediaan air, dan risiko banjir maupun kekeringan, sehingga diperlukan model yang dapat menggambarkan dan meramalkan pola musimannya.

**Paragraf 2 (Tujuan):**  
Penelitian ini bertujuan mengetahui hasil peramalan curah hujan bulanan Kota Mataram tahun 2026 dengan model regresi harmonik.

**Paragraf 3 (Metode):**  
Data sekunder berupa 72 pengamatan bulanan Januari 2020 sampai Desember 2025 dari Tabel 1.2.1 publikasi *Kota Mataram dalam Angka* 2021 sampai 2026 (data asal BMKG). Seluruh 72 data dipakai menyusun model. Tahapannya statistik deskriptif, pembentukan variabel sinus dan kosinus berperiode 12 bulan, estimasi *Ordinary Least Squares* dengan uji F, penilaian kecocokan model dengan R² dan RMSE, lalu peramalan 12 bulan tahun 2026.

**Paragraf 4 (Hasil dan kesimpulan):**  
Uji F menunjukkan pola musiman tahunan yang nyata (F = 30,54; nilai-p < 0,05). Model Ŷ = 174,80 + 7,03 sin(2πt/12) + 130,06 cos(2πt/12) menjelaskan 46,96% keragaman data (R² = 0,4696) dengan RMSE 97,89 mm; puncaknya pada awal Januari dan lembahnya pada awal Juli. Ramalan curah hujan bulanan tahun 2026 berkisar 44,74 mm (Juli) sampai 304,86 mm (Januari), dengan jumlah setahun 2.097,55 mm, tetapi model belum menjangkau puncak hujan yang tinggi.

**Kata kunci:** curah hujan, Kota Mataram, deret waktu, regresi harmonik, deret Fourier, RMSE

---

## KATA PENGANTAR

Puji syukur kami panjatkan ke hadirat Tuhan Yang Maha Esa sehingga laporan tugas mata kuliah Statistika berjudul "Analisis Curah Hujan Bulanan Kota Mataram Tahun 2020–2025 dan Peramalan Tahun 2026 dengan Model Regresi Harmonik" dapat diselesaikan. Laporan ini disusun untuk tugas Program Studi S1 Ilmu Komputer, Fakultas Teknik, Universitas Bumigora.

Laporan memuat Bab I Pendahuluan, Bab II Kajian Pustaka, Bab III Metode Penelitian, Bab IV Hasil dan Pembahasan, serta Bab V Kesimpulan dan Saran. Seluruh data curah hujan bersumber dari BMKG dan dimuat dalam publikasi resmi BPS Kota Mataram; tidak ada angka yang diisi atau diperkirakan sendiri. Hal yang tidak lazim pada sumber data dicatat pada Bab III.

Penulis berterima kasih kepada Ibu Siti Soraya, M.Si selaku dosen pengampu atas arahan dan koreksi selama konsultasi, serta terbuka terhadap masukan untuk perbaikan laporan ini.

Mataram, November 2026  
**Penulis (Kelompok 3)**

Terkait: [[K01 Abstrak dan Kata Pengantar dipisah]], [[K02 Abstrak empat paragraf]], [[Status Laporan Revisi]].
