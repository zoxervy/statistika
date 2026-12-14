---
tipe: panduan
tags: [statistika, regresi-harmonik, panduan]
---

# Panduan 04: Bab III Metode Penelitian

Naskah asli: [[Bab III Metode Penelitian]]. Prasyarat: [[03 Bab II Kajian Pustaka]].

Bab III menjawab: **bagaimana penelitian dikerjakan, supaya orang lain bisa mengulangi dan memeriksa?** Isinya data dari mana, diolah pakai apa, dan analisisnya langkah apa.

## 3.1 Jenis penelitian
- **Isi:** Kuantitatif, data sekunder deret waktu; analisis deskriptif (merangkum) dan prediktif (memodelkan pola dan meramal).
- **Artinya:** Kuantitatif = berupa angka. Sekunder = angkanya dikumpulkan pihak lain (BPS/BMKG), bukan kami ukur sendiri. Deskriptif = menceritakan data apa adanya. Prediktif = menebak yang belum terjadi.
- Konsep: [[Konsep Deret Waktu dan Pola Musiman]].

## 3.2 Lokasi dan waktu
Kota Mataram, NTB; data Januari 2020–Desember 2025; pengolahan Oktober sampai November 2026. Satu kalimat, tidak perlu dijelaskan panjang.

## 3.3 Pengumpulan data
- **Isi:** Dibaca dari Tabel 1.2.1 buku *Kota Mataram dalam Angka* edisi 2021–2026. Satu edisi memuat satu tahun, jadi edisi N berisi data tahun N−1. Data tidak diunduh dari portal BMKG karena dibatasi dua tahun per permintaan dan perlu akun.
- **Artinya:** Buku terbitan 2021 berisi hujan tahun 2020, dan seterusnya. Itu membingungkan, jadi ada tabel pemetaan.

| Tahun data | Buku | Halaman PDF |
|---|---|---|
| 2020 | Dalam Angka 2021 | 78 |
| 2021 | Dalam Angka 2022 | 84 |
| 2022 | Dalam Angka 2023 | 79 |
| 2023 | Dalam Angka 2024 | 80 |
| 2024 | Dalam Angka 2025 | 73 |
| 2025 | Dalam Angka 2026 | 73 |

- **Alasan:** Setiap angka bisa dilacak sampai halaman. Bukti tangkapan layar ada di Lampiran A (enam gambar, satu per halaman).
- Konsep: [[Konsep Sumber Data BPS]].

## 3.4 Populasi dan sampel
- **Isi:** Populasi = seluruh hujan bulanan Mataram sepanjang waktu. Sampel = 72 bulan Jan 2020–Des 2025, diambil semua karena deret waktu tidak boleh bolong.
- **Dampak ke hitungan:** karena sampel, simpangan baku memakai pembagi n−1.
- Konsep: [[Konsep Populasi dan Sampel]].

## 3.5 Jenis dan sumber data, serta keanehan data
- **Isi:** Data sekunder, kuantitatif, skala rasio. Sebelum dipakai, dua pemeriksaan dilakukan: rata-rata 12 bulan tiap tahun dicocokkan dengan baris "Kota Mataram" di tabel BPS, dan 72 angka dicocokkan satu per satu dengan halaman PDF.
- **Artinya:** Yang dicek adalah *kami menyalin dengan benar*. Itu tidak membuktikan angka BPS sendiri benar, dan laporan menyebutnya terus terang.
- **Tiga catatan data pada Subbab 3.5**
  1. Judul tabel menyebut stasiun "BMKG Lombok Barat" (edisi 2024 tidak menyebut stasiun). Jadi belum pasti stasiunnya ada di dalam Kota Mataram.
  2. Juli 2021 dan Agustus 2023 tercatat 0,00 mm, padahal ada hari hujan (6 dan 1). Dugaan: hujan di bawah batas ukur dicatat nol, tetapi salah cetak belum bisa dikesampingkan. Angka tidak diubah.
  3. Rata-rata 2024: edisi 2025 menulis 150,73 mm, edisi 2026 menulis 166,82 mm. Data bulanan 2024 tetap dari edisi 2025 karena edisi 2026 tidak memuat rincian bulanan.
- Pengaruh Desember 2024 dan seluruh tahun 2024 diperiksa di [[Lampiran#Lampiran C. Pengaruh data 2024 terhadap hasil model|Lampiran C]].
- Konsep: [[Konsep Keanehan Data]]; rincian: [[Catatan Kualitas Data]], [[Revisi BPS 2024]].

## 3.6 Teknik dan alat
- **Isi:** PDF diubah ke teks dengan *pdftotext*, 12 nilai tiap edisi disalin ke satu CSV (72 baris). Hitungan statistik dan regresi memakai Python 3 (pandas, SciPy, statsmodels, matplotlib). Tabel data dan statistik deskriptif disajikan di Excel (Lampiran B).
- **Artinya:** Python mengerjakan semuanya, termasuk regresi. Excel hanya memuat data dan statistik deskriptif (mean, median, dan seterusnya), supaya dosen bisa membuka dan mengklik rumusnya. Regresi, uji F, dan ramalan **tidak** ada di Excel.
- **Berkas Excel:** `Data_Curah_Hujan_Mataram_Bab3.xlsx`, dua sheet. *Data*: tabel 6 tahun × 12 bulan, rata-rata, kolom cek terhadap BPS, dua grafik. *Ringkasan*: mean, median, modus, simpangan baku, min, maks, jumlah data, rata-rata musim, grafik. Statistik di sana berupa rumus aktif, jadi bisa diklik dan dilihat rumusnya.

## 3.7 Variabel
- **Isi:** Variabel terikat Y_t = curah hujan bulanan (kontinu, rasio). Variabel bebas dibentuk dari waktu: sin(2πt/12) dan cos(2πt/12). Monsun menjelaskan pola musiman; ENSO memengaruhi variasi antartahun tetapi tidak dimasukkan.
- **Artinya:** "Variabel bebas" di sini bukan suhu atau angin, melainkan hasil olahan nomor bulan. Karena itu penelitian disebut univariat.
- **Alasan tidak memasukkan ENSO/IOD:** kesederhanaan; dan dosen mengatakan variabel X dan Y terpisah tidak wajib ([[K11 Variabel x dan y tidak wajib]]).
- Konsep: [[Konsep Skala dan Variabel]], [[Konsep Monsun dan El Nino]].

## 3.8 Definisi operasional
Curah hujan bulanan = jumlah hujan satu bulan kalender yang dicatat BMKG, dimuat di kolom "Jumlah Curah Hujan" Tabel 1.2.1, dalam mm. Definisi operasional = definisi yang menyebut persis kolom mana dan satuan apa yang dipakai, supaya tidak ada tafsir lain.

## 3.9 Teknik analisis dalam lima tahap

![[Alur Regresi Harmonik#Cara menjelaskan tiap tahap]]

Untuk latihan tanya jawab, buka [[Presentasi Lima Tahap]]. Rincian pemeriksaan data 2024 ada di [[Lampiran]].

Berikutnya: [[05 Bedah 15 Artikel dan Rujukan]]
