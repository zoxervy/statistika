---
tipe: bab
tags: [statistika, regresi-harmonik, laporan]
---

# Bab I Pendahuluan

> [!info] Teks mengikuti Word v6
> Disamakan dengan [[Laporan-Statistika-Pangkas-v6.docx]] pada 15 Des 2026. Label "Paragraf N" hanya ada di vault sebagai penanda; di Word tidak ada.

## 1.1 Latar Belakang (7 paragraf, [[K03 Latar belakang minimal tujuh paragraf]])

**Paragraf 1 (Dampak curah hujan):**
Curah hujan memengaruhi kegiatan pertanian (Hadinata dkk., 2026). Hujan lebat berkepanjangan meningkatkan risiko banjir, sedangkan kemarau panjang meningkatkan risiko kekeringan (Aulia Putri dkk., 2026).

**Paragraf 2 (Pola monsun dan dua musim di Mataram):**
Di wilayah dengan pola monsun, curah hujan berubah mengikuti musim (Kusdarwati dkk., 2023 dan Tulak dkk., 2022). Kami membandingkan dua periode di Mataram berdasarkan pembagian musim Permata dkk. (2024). Rata-rata curah hujan bulanan pada November sampai April mencapai 260,52 mm, hampir tiga kali lipat rata-rata pada Mei sampai Oktober (89,07 mm).

**Paragraf 3 (Kota Mataram dan sumber data BPS):**
BPS Kota Mataram menerbitkan catatan curah hujan bulanan BMKG dalam *Kota Mataram dalam Angka*. Peneliti di daerah lain juga menggunakan publikasi BPS sebagai sumber data curah hujan (Kusdarwati dkk., 2023 dan Purnama, 2021).

**Paragraf 4 (Deret waktu berpola periodik):**
Urutan catatan hujan dari bulan ke bulan membentuk deret waktu. Di Jawa Barat, pola hujan berulang kira-kira setiap 12 bulan, meskipun bentuk siklusnya dapat berubah dari satu periode ke periode berikutnya (Susilokarti dkk., 2016 dan Darmawan dkk., 2017).

**Paragraf 5 (Regresi harmonik dan periode 12 bulan):**
Penelitian di Bandung dan Jayapura juga menemukan siklus tahunan (Habinuddin dkk., 2019 dan Tulak dkk., 2022). Dalam regresi harmonik, fungsi sinus dan kosinus menggambarkan naik turunnya curah hujan sepanjang siklus tersebut (Kusdarwati dkk., 2023 dan Zega & Mardiningsih, 2025).

**Paragraf 6 (SARIMA dan regresi harmonik):**
Purnama (2021) dan Aulia Putri dkk. (2026) menggunakan SARIMA untuk meramalkan curah hujan. Kami memilih regresi harmonik orde pertama karena satu pasangan sinus dan kosinus dapat menggambarkan satu siklus hujan dalam setahun (Kusdarwati dkk., 2023).

**Paragraf 7 (Penelitian di Mataram dan posisi penelitian ini):**
Untuk Kota Mataram, Astuti dkk. (2018) menerapkan deret Fourier pada data dari tiga stasiun, sedangkan Hadinata dkk. (2026) mengolah data harian dengan LSTM. Dalam penelitian ini, kami menggunakan 72 pengamatan bulanan BPS selama 2020–2025 untuk memperkirakan curah hujan setiap bulan pada 2026.

---

## 1.2 Rumusan Masalah ([[K04 Rumusan dan tujuan satu]])
Bagaimana hasil peramalan curah hujan bulanan Kota Mataram tahun 2026 dengan model regresi harmonik?

## 1.3 Batasan Masalah
1. Wilayah penelitian terbatas pada Kota Mataram, Provinsi Nusa Tenggara Barat.
2. Data mencakup 72 pengamatan bulanan dari Januari 2020 sampai Desember 2025.
3. Kami mengambil data sekunder dari *Kota Mataram dalam Angka* edisi 2021–2026 yang diterbitkan BPS Kota Mataram. Kami tidak mengunduh data langsung dari portal BMKG.
4. Regresi harmonik yang digunakan bersifat univariat. Suhu, tekanan udara, dan indeks ENSO tidak masuk dalam model.
5. Kami menggunakan seluruh 72 pengamatan untuk menyusun model. Ramalan Januari sampai Desember 2026 belum dibandingkan dengan data aktual 2026.

## 1.4 Tujuan Penelitian ([[K04 Rumusan dan tujuan satu]])
Penelitian ini bertujuan mengetahui hasil peramalan curah hujan bulanan Kota Mataram tahun 2026 dengan model regresi harmonik. Pola musiman curah hujan 2020–2025 dimodelkan sebagai langkah untuk menyusun ramalan tersebut.

## 1.5 Manfaat Penelitian
Hasil penelitian memberi gambaran tentang bulan yang cenderung basah atau kering di Mataram. Penelitian ini juga memberi contoh cara menerapkan regresi harmonik pada data BPS.

Berikutnya: [[Bab II Kajian Pustaka]]
