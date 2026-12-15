---
tipe: berkas
tags: [statistika, regresi-harmonik, presentasi]
---

# Bahan Presentasi dan Poster

**Versi lima tahap** · [[Laporan Ringkas]] · [[Alur Regresi Harmonik]] · [[Presentasi Lima Tahap]]

PDF dan video lama merupakan bahan pendamping versi sebelumnya.

Berkas pendukung presentasi dan poster (dibuat 3–8 Des 2026). Semua angka sama dengan laporan v6 lama (`Laporan_Curah_Hujan_Regresi_Harmonik_v6`, Bab I–IV) dan `Berkas/bab4/hasil_bab4.json`.

> [!warning] Posisi kini (15 Des 2026)
> Laporan akhir sekarang [[Laporan-Statistika-Pangkas-v6.docx]] (Bab I–V, lima tahap). Angka model sama, tetapi berkas di halaman ini belum disamakan dengan v6 pangkas: flowchart poster 8 tahap, sedangkan Gambar 2.1 laporan 5 tahap; isi Bab V dan Adjusted R² belum dicek di teks poster. Sinkronisasi poster ditunda. Untuk latihan lisan versi kini, pakai [[Presentasi Lima Tahap]].

## Pegangan presentasi (folder ini)
| Berkas | Isi |
|---|---|
| `Ringkasan_Inti_Penelitian.pdf` | 2 halaman: judul, alasan, rumusan, tujuan, manfaat, batasan, hasil inti, 4 tanya-jawab |
| `Tanya_Jawab_Bab_I.pdf` | 15 tanya-jawab Bab I dari dokumen teman; 10 bertanda WAJIB; jawaban diselaraskan dengan laporan (judul nomor 1 dibetulkan: data 2020–2025, ramalan 2026) |

## Poster (`Poster/`)
| Berkas | Isi |
|---|---|
| `Teks_Poster.docx` / `.pdf` | Teks lengkap per bagian poster (mengikuti contoh poster UBG), data grafik ramalan 2026, catatan desain |
| `Panduan_Revisi_Poster.pdf` | Hasil cek draf Canva teman (8 Des 2026): bagian yang harus diganti, teks pengganti versi pendek, prioritas, checklist sebelum cetak |
| `flowchart_ringkas_2kolom.svg/.png/.pdf` | Flowchart alur penelitian 8 tahap + kotak keputusan uji F, tata letak 2 kolom (disarankan untuk poster) |
| `flowchart_vertikal.svg/.png/.pdf` | Flowchart yang sama, satu kolom |
| `Sumber_Flowchart.pdf` | Asal tiap kotak flowchart dari penelitian terdahulu dan keterangan gambar siap pakai |

Flowchart dibuat ulang dengan `build/buat_flowchart.py`. Alurnya: Studi Literatur → Pengumpulan Data → Identifikasi Pola → Penetapan Orde Harmonik → Estimasi OLS → ◇ Uji F → (Ya) Evaluasi Model → Peramalan 2026 → Kesimpulan. Keterangan gambar: *Diadaptasi dari Kusdarwati dkk. (2023), Astuti dkk. (2018), dan Kotarumalos dkk. (2025).* Flowchart poster lebih rinci dari Gambar 2.1 laporan (5 kotak), urutannya sama.

## Status poster
Draf Canva teman masih memakai teks templat (judul, ringkasan, metodologi, dan "Sumber Data" berisi teks contoh). Perbaikannya ada di `Panduan_Revisi_Poster.pdf`. Ukuran poster belum diketahui (tautan Canva perlu login).

Terkait: [[Anggota Kelompok]], [[Bab IV Hasil dan Pembahasan]]. Kembali: [[00 Peta Proyek]]
