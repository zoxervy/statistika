---
tipe: catatan
tags: [statistika, regresi-harmonik, data]
---

# Catatan Kualitas Data

Ditulis secara transparan pada Subbab 3.5 Laporan Revisi sebagai bukti integritas data ilmiah:

1. **Stasiun BMKG Lombok Barat:** Judul Tabel 1.2.1 pada edisi 2021, 2022, 2023, 2025, dan 2026 mencantumkan keterangan "Stasiun BMKG Lombok Barat", sedangkan edisi 2024 tidak mencantumkan nama stasiun. Lokasi fisik alat penakar hujan tidak dapat dipastikan berada tepat di dalam batas wilayah administratif Kota Mataram (Mataram dan Lombok Barat bertetangga langsung). Peneliti mengutip angka publikasi resmi Kota Mataram apa adanya dan mencatatnya sebagai keterbatasan penelitian.
2. **Nilai 0,00 mm dengan Hari Hujan:** Pada Juli 2021 tercatat 0,00 mm dengan 6 hari hujan, dan Agustus 2023 tercatat 0,00 mm dengan 1 hari hujan. Teks pengantar bahasa Inggris BPS 2024 menyebutkan "almost 0.00 mm", yang mengindikasikan curah hujan sangat kecil di bawah ambang ukur alat (*trace rainfall*). Angka tidak diubah sepihak demi menjaga keaslian data BPS, meski menyebabkan nilai modus menjadi 0,00 mm.
3. **Revisi Angka 2024:** Edisi 2025 mencatat rata-rata 2024 sebesar 150,73 mm, sedangkan edisi 2026 mencatat revisi tahunan 166,82 mm. Rincian bulanan 2024 tetap diambil dari edisi 2025 karena edisi 2026 tidak menyediakan rincian 12 bulannya.
4. **Hari hujan 2024 tidak cocok dengan curah hujan (temuan 30 Nov 2026):** Pada edisi 2025, hari hujan Juli–Desember 2024 tercatat 26, 31, 30, 31, 30, 31 hari (hampir sama dengan jumlah hari kalender), padahal curah hujan Agustus–Oktober 2024 hanya 4,7–22,9 mm. Agustus 2024: 31 hari hujan, total 4,7 mm. Kolom hari hujan tidak dipakai, tetapi tabelnya sama dengan Desember 2024 (672,5 mm), dan rata-rata 2024 direvisi pada edisi 2026. Penyebabnya tidak diketahui; jangan ditebak di naskah. Dicatat di Bab III 3.5. Uji kepekaan (`hasil_bab4.json`, `uji_kepekaan`): tanpa Desember 2024 R² 0,4928, RMSE 86,59 mm; tanpa seluruh 2024 R² 0,5086, RMSE 84,43 mm; F tetap nyata, puncak dan lembah tetap Januari dan Juli (Bab IV 4.5 dan Lampiran C).
5. **Label kolom:** edisi 2024–2026 menulis "Curah Hujan (mm/tahun)" padahal isinya data bulanan. Salah label saja; tidak memengaruhi angka.
6. **Verifikasi Ganda:** Data disalin dengan bantuan pdftotext, diverifikasi dengan pencocokan rata-rata tahunan, dan divalidasi silang angka per angka terhadap lembar PDF BPS untuk memastikan tidak ada kesalahan input.

Terkait: [[Data BPS 72 Bulan]], [[Revisi BPS 2024]], [[Bab III Metode Penelitian]].
