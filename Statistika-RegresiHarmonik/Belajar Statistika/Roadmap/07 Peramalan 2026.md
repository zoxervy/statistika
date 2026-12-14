# 7. Peramalan 2026

[[Belajar Statistika/Roadmap/06 R² dan RMSE|← Sebelumnya]] · [[Belajar Statistika/00 Mulai Belajar|Roadmap]]

**Bagaimana menghitung ramalan sendiri?**

![[Belajar Statistika/Roadmap/Video/tahap-07.mp4|320]]

Januari 2020 dimulai dari $t=0$. Desember 2025 punya $t=71$. Lanjutkan ke **Januari 2026 dengan $t=72$**.

$$\theta=2\pi\times72/12=12\pi$$

Enam putaran penuh membuat sinus kembali 0 dan kosinus kembali 1.

$$\widehat Y_{72}=174{,}80+7{,}03(0)+130{,}06(1)=304{,}86\text{ mm}$$

## Ramalan bulanan 2026

| Bulan | $t$ | Ramalan (mm) |
|---|---:|---:|
| Januari | 72 | 304,86 |
| Februari | 73 | 290,95 |
| Maret | 74 | 245,92 |
| April | 75 | 181,83 |
| Mei | 76 | 115,86 |
| Juni | 77 | 65,68 |
| Juli | 78 | 44,74 |
| Agustus | 79 | 58,64 |
| September | 80 | 103,67 |
| Oktober | 81 | 167,76 |
| November | 82 | 233,73 |
| Desember | 83 | 283,91 |

Tabel memakai koefisien lengkap sebelum pembulatan. Kalau lu hitung dengan persamaan dua desimal, hasilnya bisa selisih 0,01 mm.

## Latihan presentasi

> Kami menggunakan 72 pengamatan bulanan untuk merangkum pola hujan Mataram dengan regresi harmonik. OLS menentukan koefisiennya. Dengan asumsi uji F, komponen musiman signifikan. Model menjelaskan sekitar 47% variasi data lama. Ramalan 2026 tertinggi pada Januari dan terendah pada Juli. Akurasinya perlu dinilai dengan data aktual.

Karena model hanya memuat siklus 12 bulan tanpa tren, semua Januari mendapat nilai model yang sama. Cuaca ekstrem pada satu tahun bisa membuat kenyataannya berbeda.

> [!question] Cek paham
> Tanpa melihat tabel, coba hitung ramalan Juli 2026. Berapa nomor bulan dan nilai kosinusnya?

> [!success]- Buka jawaban setelah mencoba
> t = 78, jadi sudutnya 13π. Sinus 0 dan kosinus −1. Ramalannya 174,80 − 130,06 = 44,74 mm.

[[Belajar Statistika/Roadmap/06 R² dan RMSE|← Sebelumnya]] · [[Belajar Statistika/00 Mulai Belajar|Roadmap]]
