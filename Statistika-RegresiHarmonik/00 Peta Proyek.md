---
tipe: peta
tags: [statistika, regresi-harmonik, peta]
---

# Peta Proyek: Curah Hujan Kota Mataram dengan Regresi Harmonik

**Versi lima tahap** · [[Laporan Ringkas]] · [[Alur Regresi Harmonik]] · [[Presentasi Lima Tahap]]

**Laporan akhir (15 Des 2026): [[Laporan-Statistika-Pangkas-v6.docx|Word v6 versi pangkas]]**, Bab I–V. Naskah berhenti di v6. Status dan arsip versi: [[Status Laporan Revisi]].

PDF dan video lama merupakan bahan pendamping versi sebelumnya.

Tugas Statistika Kelompok 3 Program Studi S1 Ilmu Komputer, Universitas Bumigora. Naskah di vault memuat Bab I sampai Bab V.

## Alur Proyek
```mermaid
flowchart LR
  KONSUL["Konsul 27 Okt 2026"] --> KEP["Keputusan K01-K11"]
  KEP --> HARMONIK["Keputusan Regresi Harmonik"]
  HARMONIK --> LAP["Naskah Bab I-V"]
  ART["15 Artikel (2016-2026)"] --> T21["Tabel 2.1"]
  ART --> B1["Bab I Pendahuluan"]
  TEORI["Buku Teori (Sudaryono)"] --> B2["Bab II Kajian Pustaka"]
  T21 --> B2
  DATA["Data BPS 72 Bulan"] --> B3["Bab III Metode Penelitian"]
  B1 --> LAP
  B2 --> LAP
  B3 --> LAP
  B4["Bab IV Hasil dan Pembahasan"] --> B5["Bab V Kesimpulan dan Saran"]
  B5 --> LAP
```

## Peta Navigasi Vault
- **Riwayat apa saja yang sudah dikerjakan:** [[Riwayat Pekerjaan]]
- **Progres terbaru:** [[Status Laporan Revisi]] (Word v6 pangkas, 15 Des 2026); catatan lama: [[Catatan Progres 31 Okt 2026]]
- **Skrip build:** folder `build/` ([[README]]): `buat_xlsx.py` dan `buat_docx.py`
- **Aturan kerja:** [[Aturan Kerja]] (jangan build ulang jika tidak disuruh)
- **Konsultasi Dosen:** [[Konsul 27 Okt 2026]] (14 catatan keputusan dosen, seluruhnya terintegrasi); arahan 25 Nov 2026: [[Keputusan Ramal 2026 dan Dasar Penelitian]]
- **Naskah Laporan:** [[Laporan-Statistika-Pangkas-v6.docx]] (dokumen akhir), [[Status Laporan Revisi]], [[Abstrak dan Kata Pengantar]], [[Bab I Pendahuluan]], [[Bab II Kajian Pustaka]], [[Bab III Metode Penelitian]], [[Bab IV Hasil dan Pembahasan]], [[Bab V Kesimpulan dan Saran]], [[Daftar Pustaka]], [[Lampiran]]
- **Kerangka Pemikiran:** [[Gambar 2.1 Kerangka Pemikiran]] (diadaptasi dari alur Kusdarwati dkk. 2023 dan Astuti dkk. 2018)
- **Artikel Terkait:** [[Tabel 2.1 Penelitian Terdahulu]] (15 artikel 2016–2026), [[Artikel Tidak Dipakai]]
- **Buku Teori:** [[Sudaryono 2021]], [[Rujukan Lain]]; dilepas: Wilks 2019
- **Data & Analisis:** [[Data BPS 72 Bulan]], [[Revisi BPS 2024]], [[Catatan Kualitas Data]]
- **Flowchart penelitian (awal sampai akhir):** [[Flowchart Penelitian]]
- **Metode Analisis:** [[Alur Regresi Harmonik]] (5 tahap: data 72 bulan, statistik deskriptif, sin/cos + OLS, uji F + R²/Adjusted R²/RMSE, ramalan 2026)
- **Status & Panduan:** [[Daftar Tugas]], [[Log Verifikasi]], [[Pertanyaan Terbuka]]
- **Tim:** [[Anggota Kelompok]]
- **Panduan Pemahaman Mahasiswa (Bahasa Manusia):** [[00 Mulai Di Sini]] dan [[05 Bedah 15 Artikel dan Rujukan]] (folder `Panduan/`)
- **Berkas & Aset:** [[Berkas]]
- **Revisi berikutnya (belum dikerjakan):** [[Revisi Berikutnya]]

## Angka Kunci Penelitian (Data dan Rancangan)
- **Periode Data:** n = 72 bulan (Januari 2020 – Desember 2025). Seluruhnya dipakai menyusun model; ramalan untuk 12 bulan tahun 2026.
- **Statistik Deskriptif:** Mean 174,80 mm, Median 173,70 mm, Modus 0,00 mm, Simpangan Baku Sampel 135,35 mm.
- **Model:** Regresi Harmonik orde k=1 (periode T = 12 bulan), $Y_t = b_0 + b_1 \sin(2\pi t/12) + b_2 \cos(2\pi t/12) + \varepsilon_t$, estimasi OLS.
- **Hasil (v6):** F = 30,54 > F tabel 3,13 (bersyarat asumsi galat); R² 0,4696, Adjusted R² 0,4542, RMSE 97,89 mm pada 72 bulan; ramalan 2026 tertinggi Januari 304,86 mm, terendah Juli 44,74 mm, total 2.097,55 mm.
- **Dasar penelitian:** Kusdarwati dkk. (2023) untuk alur metode dan Astuti dkk. (2018) untuk Kota Mataram yang dilanjutkan.
