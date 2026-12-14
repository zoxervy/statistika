# BAB IV  Regresi harmonik k = 1, curah hujan Kota Mataram

Data: 72 bulan (Jan 2020 - Des 2025), periode 12 bulan, OLS

## Tabel 4.3  Koefisien regresi harmonik

| Koefisien | Taksiran |
| --- | ---: |
| b0 | 174,7958 |
| b1 (sin) | 7,0339 |
| b2 (cos) | 130,0606 |

Model: Ŷ = 174,80 + 7,03 sin(2πt/12) + 130,06 cos(2πt/12)

## Tabel 4.4  Analisis varians uji F

| Sumber | db | JK | KT | F |
| --- | ---: | ---: | ---: | ---: |
| Regresi | 2 | 610.748,94 | 305.374,47 | 30,54 |
| Galat | 69 | 689.889,03 | 9.998,39 |  |
| Total | 71 | 1.300.637,97 |  |  |

F hitung 30,54 > F tabel 3,1296 (α = 0,05; db 2, 69), p = 3.16e-10

Keputusan: Tolak H0. Komponen musiman signifikan dengan asumsi uji F terpenuhi.

## Tabel 4.5  Ukuran kecocokan model pada 72 bulan

R² = 0,4696   R² disesuaikan = 0,4542   RMSE = 97,89 mm

## Tabel 4.6  Ramalan curah hujan bulanan Kota Mataram tahun 2026

| Bulan | t | Ramalan 2026 | Rata 2020-2025 |
| --- | ---: | ---: | ---: |
| Januari | 72 | 304,86 | 215,83 |
| Februari | 73 | 290,95 | 290,95 |
| Maret | 74 | 245,92 | 247,72 |
| April | 75 | 181,83 | 188,33 |
| Mei | 76 | 115,86 | 120,38 |
| Juni | 77 | 65,68 | 92,87 |
| Juli | 78 | 44,74 | 43,20 |
| Agustus | 79 | 58,64 | 45,60 |
| September | 80 | 103,67 | 53,12 |
| Oktober | 81 | 167,76 | 179,27 |
| November | 82 | 233,73 | 269,42 |
| Desember | 83 | 283,91 | 350,87 |
| Jumlah |  | 2.097,55 | 2.097,55 |

R² dan RMSE di atas mengukur kecocokan 2020–2025. Akurasi 2026 perlu data aktual.

## Contoh residual terbesar

Terbesar: Desember 2024, data 672,50 mm, duga 283,91 mm, galat 388,59 mm

Rincian uji kepekaan untuk Lampiran C ada di hasil_bab4.json.

Hasil tersimpan di `Berkas/bab4/` (JSON, CSV dan 3 grafik PNG).
