# 5. Uji F musiman

[[Belajar Statistika/Roadmap/04 OLS dan residual|← Sebelumnya]] · [[Belajar Statistika/00 Mulai Belajar|Roadmap]] · [[Belajar Statistika/Roadmap/06 R² dan RMSE|Lanjut →]]

**Apakah gelombang membantu menjelaskan hujan?**

![[Belajar Statistika/Roadmap/Video/tahap-05.mp4|320]]

**Hipotesis nol** ($H_0$) menyatakan kedua koefisien musiman sama dengan nol. Kalau benar, kita tinggal punya garis rata-rata. **Hipotesis alternatif** ($H_1$) menyatakan setidaknya satu koefisien musiman berbeda dari nol.

| Model | Jumlah kuadrat galat |
|---|---:|
| Garis rata-rata | 1.300.637,97 mm² |
| Gelombang tahunan | 689.889,03 mm² |
| Pengurangan galat | 610.748,94 mm² |

Menambah variabel bisa memperkecil galat pada data latihan. Uji F menilai besar perbaikan itu dibandingkan dengan galat yang masih tersisa.

1. Bagi perbaikan dengan **2** karena ada dua koefisien tambahan.
2. Bagi sisa dengan **69** karena 72 pengamatan dipakai untuk menaksir 3 koefisien.
3. Bagi kedua hasil tadi.

$$F=\frac{610.748{,}94/2}{689.889{,}03/69}=\frac{305.374{,}47}{9.998{,}39}=30{,}54$$

Pada taraf 5% dengan derajat bebas (2, 69), batasnya 3,13. Karena **30,54 > 3,13**, kita menolak $H_0$. Nilai-p sekitar $3{,}16\times10^{-10}$ juga di bawah 0,05.

Kesimpulan ini bergantung pada asumsi uji, termasuk galat saling bebas, bervarians konstan, dan normal untuk uji F klasik eksak. Laporan belum memeriksa autokorelasi sisaan antarbulan.

> [!question] Cek paham
> Apakah F sebesar 30,54 membuktikan orde pertama paling bagus?

> [!success]- Buka jawaban setelah mencoba
> Belum. Perbandingannya hanya antara garis rata-rata dan model dengan satu pasangan sinus-kosinus. Orde lain belum ikut diuji.

[[Belajar Statistika/Roadmap/04 OLS dan residual|← Sebelumnya]] · [[Belajar Statistika/00 Mulai Belajar|Roadmap]] · [[Belajar Statistika/Roadmap/06 R² dan RMSE|Lanjut →]]
