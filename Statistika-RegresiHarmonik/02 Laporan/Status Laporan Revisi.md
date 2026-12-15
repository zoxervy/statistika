---
tipe: status
tags: [statistika, regresi-harmonik, laporan]
---

# Status Laporan Revisi (Regresi Harmonik)

## Posisi kini (15 Des 2026): Word v6 versi pangkas

**Dokumen akhir:** [[Laporan-Statistika-Pangkas-v6.docx]] (`Berkas Laporan/Laporan-Statistika-Pangkas-v6.docx`). Naskah berhenti di v6; tidak ada v7. Word ini diedit pengguna; jangan diubah tanpa perintah ([[Aturan Kerja]]).

Catatan bab di vault sudah disamakan dengan teks v6 (15 Des 2026): [[Abstrak dan Kata Pengantar]], [[Bab I Pendahuluan]], [[Bab II Kajian Pustaka]], [[Gambar 2.1 Kerangka Pemikiran]], [[Bab III Metode Penelitian]], [[Bab IV Hasil dan Pembahasan]], [[Bab V Kesimpulan dan Saran]], [[Lampiran]]. [[Daftar Pustaka]] dan [[Tabel 2.1 Penelitian Terdahulu]] sudah sama sebelumnya. Baca semuanya sekaligus di [[Laporan Ringkas]].

Isi v6:
- Bab I–V, Daftar Pustaka (22 entri), Lampiran A–C.
- Abstrak 4 paragraf (tujuan, metode, hasil, kesimpulan). Delapan pembuka tebal: empat di Abstrak, dua di Kesimpulan 5.1, dua di Saran 5.2.
- Latar belakang 7 paragraf, 1 rumusan masalah dan 1 tujuan: ramalan curah hujan bulanan Kota Mataram 2026.
- Dua pondasi: Kusdarwati dkk. (2023) untuk alur harmonik dan Astuti dkk. (2018) untuk Kota Mataram. Tabel 2.1 memuat 15 penelitian.
- Lima tahap (Gambar 2.1 dan Subbab 3.9): data 72 bulan, statistik deskriptif, sinus-kosinus + OLS, uji F + R²/Adjusted R²/RMSE + grafik, ramalan 2026.
- Seluruh 72 bulan (Jan 2020–Des 2025) menyusun model, lalu langsung meramal Januari–Desember 2026. Tidak ada data uji.
- Regresi harmonik orde 1, periode 12 bulan, OLS. Uji F (2, 69) dibaca bersyarat: berlaku jika galat saling bebas, normal, dan bervarians sama; v6 tidak menyatakan syarat itu terpenuhi.
- Kecocokan: R² 0,4696, Adjusted R² 0,4542, RMSE 97,89 mm, semuanya pada data 2020–2025 (historis). Akurasi ramalan 2026 belum diuji.
- Uji autokorelasi Breusch-Godfrey (BG) tidak dimuat di v6.
- Saran 5.2 masih memuat ARMA dan pencilan (Kusdarwati dkk., 2023). Lampiran C (pengaruh data 2024) tetap ada.
- Sinkronisasi poster dengan v6 ditunda ([[Bahan Presentasi dan Poster]]).

## Arsip berkas laporan (jangan dihapus)

Urutan dari lama ke baru. Hanya v6 pangkas yang menjadi posisi kini.

| Berkas di `Berkas Laporan/` | Keterangan |
|---|---|
| `Laporan_Curah_Hujan_Regresi_Harmonik_v6.docx` / `.pdf` | "v6 lama" (30 Nov–8 Des 2026): Bab I–IV, tanpa NIM. Bukan v6 pangkas. |
| `Laporan_Curah_Hujan_Regresi_Harmonik_v7.pdf` | PDF v7 lama, sebelum penyederhanaan lima tahap. |
| `Laporan_Curah_Hujan_Regresi_Harmonik-pangkas.docx` / `.pdf` | Build pertama versi pangkas dari Markdown (`build/buat_docx_pangkas.py`, 14 Des 2026, commit `9aee419`). |
| `Laporan-Statistika-Pangkas-Humanizer-Layout-v7-Revisi-Halaman.docx` | Draf Word pangkas dengan perbaikan halaman (commit `d4e9455`). |
| `Laporan-Statistika-Pangkas-v6.docx` | **Posisi kini.** |

Draf Word antara (Humanizer, Layout-v7, Selaras-Poster-v2, v3–v5) dan `Laporan-Statistika-Pangkas.md` hanya ada di folder lokal, tidak masuk repo.

## Catatan lama: versi statistika-pangkas (14 Des 2026)

Teks asli bagian ini sebelum v6, disimpan sebagai sejarah:

> Baca [[Laporan Ringkas]] untuk naskah Bab I–V atau [[Presentasi Lima Tahap]] untuk penjelasan lisan. Versi ringkas dalam Word dan PDF: `Berkas Laporan/Laporan_Curah_Hujan_Regresi_Harmonik-pangkas.docx` dan `.pdf` (dibuat `build/buat_docx_pangkas.py`, 14 Des 2026). PDF v7 dan Word v6 adalah salinan sebelum penyederhanaan.
>
> - Abstrak empat paragraf, latar belakang tujuh paragraf, satu rumusan masalah dan satu tujuan.
> - [[Tabel 2.1 Penelitian Terdahulu]] tetap mencakup 15 artikel. Sudaryono (2021) tetap menjadi rujukan statistik deskriptif.
> - [[Bab III Metode Penelitian#3.9 Teknik Analisis Data dan Uji Hipotesis]] memuat lima tahap. Bab IV memuat Tabel 4.1–4.6 dan Gambar 4.1–4.3.
> - Lampiran A dan B mencatat sumber tangkapan BPS dan Excel. Lampiran C memuat pemeriksaan pengaruh data 2024.
> - Saat ekspor berikutnya, perbarui daftar isi, tabel, gambar dan lampiran. Gunakan [[Gambar 2.1 Kerangka Pemikiran]] untuk alur lima tahap.

Riwayat lengkap: [[Riwayat Pekerjaan]]. Kembali: [[00 Peta Proyek]]
