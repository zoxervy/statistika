# 3. Uji F

**Apakah gelombang 12 bulan memperbaiki kecocokan model secara signifikan?** Uji F membandingkan dua model yang memakai 72 data yang sama.

| Model | Cara menduga | Jumlah kuadrat galat |
|---|---|---:|
| Garis datar | Pakai rata-rata 174,80 mm untuk setiap bulan | 1.300.637,97 mm² |
| Gelombang | Pakai rata-rata, sinus, dan kosinus | 689.889,03 mm² |

- **$H_0$** menyatakan kedua koefisien musiman sama dengan nol. Modelnya garis datar.
- **$H_1$** menyatakan minimal satu dari dua koefisien musiman berbeda dari nol.

Gelombang mengurangi jumlah kuadrat galat sebesar **610.748,94 mm²**. Uji F membandingkan pengurangan itu dengan galat yang masih tersisa, setelah masing-masing dibagi derajat bebasnya.

$$
F=\frac{610\,748{,}94/2}{689\,889{,}03/69}=30{,}54.
$$

**2** berasal dari dua koefisien musiman yang diuji. **69** berasal dari 72 observasi dikurangi tiga koefisien model (intersep, sinus, kosinus).

Pada taraf 5%, **F hitung 30,54 melewati F kritis 3,13**. Nilai-p **$3{,}16\times10^{-10}$** juga lebih kecil dari 0,05. Jadi **tolak $H_0$**. Dengan asumsi uji F, ada bukti bahwa komponen musiman 12 bulan membantu menjelaskan data. Salah satu asumsi uji ini adalah galat antarbulan saling bebas. Laporan belum mengecek autokorelasi sisaan.

> [!question] Cek paham
> Kalau dosen tanya “30,54 itu membandingkan apa?”, gimana jawaban lu?

> [!success]- Jawaban
> Itu rasio pengurangan jumlah kuadrat galat karena penambahan sinus dan kosinus terhadap jumlah kuadrat galat yang masih tersisa, setelah masing-masing dibagi derajat bebasnya.

Lanjut ke [[Belajar Statistika/04 Kecocokan dan Ramalan|Kecocokan dan ramalan]].
