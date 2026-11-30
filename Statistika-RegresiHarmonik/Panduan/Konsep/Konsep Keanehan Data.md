---
tipe: panduan
tags: [statistika, regresi-harmonik, konsep]
---

# Konsep: Keanehan Data dan Sikap Jujur

**Satu kalimat:** Data lapangan resmi pun bisa janggal; peneliti mencatat kejanggalannya terbuka dan tidak mengubah angka diam-diam.

## Empat keanehan pada data kita (Bab III 3.5)

1. **Nama stasiun "BMKG Lombok Barat".**
   Judul tabel BPS menyebut stasiun itu pada lima dari enam edisi (edisi 2024 tidak menyebut stasiun). Padahal laporan ini tentang Kota Mataram. Kita tidak tahu pasti sensornya berada di dalam Kota Mataram. Dicatat sebagai keterbatasan.

2. **Hujan 0,00 mm padahal ada hari hujan.**
   Juli 2021: 0,00 mm dengan 6 hari hujan. Agustus 2023: 0,00 mm dengan 1 hari hujan. Teks bahasa Inggris edisi 2024 menulis "almost 0.00 mm". **Dugaan** kami: hujan terlalu kecil untuk terukur sehingga dicatat nol. Salah cetak belum bisa dikesampingkan. Karena belum terbukti, laporan menyebutnya dugaan. Angka tidak diubah.

3. **Rata-rata 2024 berubah antaredisi.**
   Edisi 2025: 150,73 mm. Edisi 2026: 166,82 mm. Rincian bulanan 2024 hanya ada di edisi 2025, jadi 12 angka bulanan tetap dari sana. Detail: [[Revisi BPS 2024]].

4. **Desember 2024: 672,5 mm.**
   Angka terbesar di data, sekitar 3,8 kali rata-rata seluruh data (174,8). Aturan umum pencilan: batas atas = kuartil 3 + 1,5 × (kuartil 3 − kuartil 1) = 266,375 + 1,5 × 215,75 = 590,0 mm. Desember 2024 melewatinya. Tetap dipakai, karena hujan lebat memang pernah terjadi dan menghapusnya berarti mengubah kenyataan. Dampaknya: rata-rata 2024 (150,73) jauh di atas median 2024 (79,35).

5. **Hari hujan 2024 tidak masuk akal.**
   Agustus 2024 tercatat hujan 31 hari, tetapi totalnya cuma 4,7 mm. Juli–Desember 2024 semuanya 26–31 hari hujan. Kami tidak memakai kolom hari hujan, tetapi tabel yang sama memuat Desember 2024 (672,5 mm). Jadi model dicoba ulang tanpa data itu: tanpa Desember 2024 R² 0,4928; tanpa seluruh 2024 R² 0,5086. Gelombang tetap nyata dan puncak tetap Januari, lembah tetap Juli. Artinya kesimpulan laporan tidak bergantung pada data 2024.

6. **Juni 2021: 323,0 mm, lalu Juli 2021: 0,0 mm.**
   Juni biasanya mulai kemarau, tetapi Juni 2021 basah sekali. Ini galat terbesar kedua di Bab IV 4.4. Penyebabnya tidak ada di sumber kami, jadi jangan disebut (misalnya jangan langsung menyebut La Niña tanpa rujukan).

## Klaim yang belum bersumber (jangan masuk naskah)
- "Juni 2021 tinggi karena La Niña": tidak ada di rujukan kami, dan ENSO pertengahan 2021 kemungkinan netral.
- "Stasiun Klimatologi BMKG NTB berada di Lombok Barat": mungkin benar, tetapi tidak bersumber; naskah menulis lokasi stasiun tidak dapat dipastikan.
- "Penyinaran matahari 2024 tertukar satuan": dugaan, dan kolom itu tidak dipakai.

## Prinsip
Catat, jangan sembunyikan, jangan ubah angka tanpa dasar. Laporan yang mengakui kelemahan datanya lebih mudah dipercaya.

Dipakai di: [[Bab III Metode Penelitian]] (3.5), [[Catatan Kualitas Data]]. Kembali: [[00 Mulai Di Sini]].
