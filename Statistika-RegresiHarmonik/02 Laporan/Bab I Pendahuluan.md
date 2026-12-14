---
tipe: bab
tags: [statistika, regresi-harmonik, laporan]
---

# Bab I Pendahuluan

## 1.1 Latar Belakang (7 paragraf, [[K03 Latar belakang minimal tujuh paragraf]])

**Paragraf 1 (Dampak curah hujan):**  
Curah hujan memengaruhi kegiatan pertanian (Hadinata dkk., 2026). Hujan lebat berkepanjangan meningkatkan risiko banjir, sedangkan kemarau panjang meningkatkan risiko kekeringan (Aulia Putri dkk., 2026).

**Paragraf 2 (Pola monsun di NTB dan Mataram):**  
Di wilayah berpola monsun, curah hujan berubah mengikuti musim (Kusdarwati dkk., 2023 dan Tulak dkk., 2022). Mengikuti pembagian musim Permata dkk. (2024), rata-rata bulanan Mataram pada November–April mencapai 260,52 mm, hampir tiga kali rata-rata Mei–Oktober sebesar 89,07 mm.

**Paragraf 3 (Kota Mataram dan sumber data BPS):**  
BPS Kota Mataram menerbitkan catatan hujan bulanan BMKG dalam *Kota Mataram dalam Angka*. Publikasi BPS juga menjadi sumber data penelitian hujan di daerah lain (Kusdarwati dkk., 2023 dan Purnama, 2021).

**Paragraf 4 (Deret waktu berpola periodik):**  
Jika disusun menurut waktu, catatan bulanan membentuk deret waktu. Di Jawa Barat, penelitian menemukan siklus sekitar 12 bulan yang bentuknya dapat berubah antarperiode (Susilokarti dkk., 2016 dan Darmawan dkk., 2017).

**Paragraf 5 (Regresi harmonik dan periode 12 bulan):**  
Siklus tahunan juga ditemukan di Bandung dan Jayapura (Habinuddin dkk., 2019 dan Tulak dkk., 2022). Regresi harmonik menggambarkan siklus ini dengan sinus dan kosinus (Kusdarwati dkk., 2023 dan Zega & Mardiningsih, 2025).

**Paragraf 6 (SARIMA dan regresi harmonik):**  
Purnama (2021) dan Aulia Putri dkk. (2026) menggunakan SARIMA untuk meramalkan hujan. Penelitian ini memilih regresi harmonik orde pertama karena satu pasangan sinus dan kosinus cukup untuk menggambarkan satu siklus tahunan (Kusdarwati dkk., 2023).

**Paragraf 7 (Penelitian di Mataram dan posisi penelitian ini):**  
Di Mataram, Astuti dkk. (2018) menggunakan deret Fourier pada tiga stasiun, sedangkan Hadinata dkk. (2026) menggunakan LSTM pada data harian. Penelitian ini menggunakan 72 pengamatan bulanan BPS tahun 2020–2025 untuk menyusun ramalan tiap bulan tahun 2026.

---

## 1.2 Rumusan Masalah ([[K04 Rumusan dan tujuan satu]])
Bagaimana hasil peramalan curah hujan bulanan Kota Mataram tahun 2026 dengan model regresi harmonik?

## 1.3 Batasan Masalah
1. Lokasi hanya Kota Mataram, Provinsi Nusa Tenggara Barat.
2. Periode Januari 2020 sampai Desember 2025, 72 pengamatan bulanan.
3. Data sekunder dari publikasi BPS Kota Mataram (*Kota Mataram dalam Angka* edisi 2021–2026), tidak diunduh langsung dari portal BMKG.
4. Metode hanya regresi harmonik univariat; variabel meteorologi lain seperti suhu, tekanan udara, dan indeks ENSO tidak dimasukkan.
5. Seluruh 72 data dipakai menyusun model. Ramalan dibuat untuk Januari sampai Desember 2026 dan belum dievaluasi terhadap data aktual 2026.

## 1.4 Tujuan Penelitian ([[K04 Rumusan dan tujuan satu]])
Mengetahui hasil peramalan curah hujan bulanan Kota Mataram tahun 2026 dengan model regresi harmonik.

## 1.5 Manfaat Penelitian
Penelitian ini memberi gambaran tentang bulan yang cenderung basah dan kering di Mataram serta contoh penerapan regresi harmonik pada data BPS.

Berikutnya: [[Bab II Kajian Pustaka]]
