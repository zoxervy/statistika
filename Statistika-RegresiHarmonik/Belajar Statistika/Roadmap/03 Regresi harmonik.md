# 3. Regresi harmonik

[[Belajar Statistika/Roadmap/02 Statistik deskriptif|← Sebelumnya]] · [[Belajar Statistika/00 Mulai Belajar|Roadmap]] · [[Belajar Statistika/Roadmap/04 OLS dan residual|Lanjut →]]

**Kenapa satu putaran sama dengan satu tahun?**

![[Belajar Statistika/Roadmap/Video/tahap-03.mp4|320]]

Satu tahun punya 12 bulan. Bayangkan titik yang berputar **360° ÷ 12 = 30° tiap bulan**. Kosinus menunjukkan posisi mendatar, sinus menunjukkan posisi vertikal. Setelah satu putaran, keduanya kembali ke posisi awal.

$$\theta=\frac{2\pi t}{12},\quad \widehat Y_t=174{,}80+7{,}03\sin\theta+130{,}06\cos\theta$$

$\widehat Y_t$ dibaca “Y topi”, yaitu curah hujan yang diduga model. Angka 174,80 adalah garis tengah. Dua koefisien lainnya bersama-sama menentukan tinggi dan waktu puncak gelombang.

| Bulan 2020 | $t$ | Sudut | sin | cos | Dugaan (mm) |
|---|---:|---:|---:|---:|---:|
| Januari | 0 | 0° | 0 | 1 | 304,86 |
| April | 3 | 90° | 1 | 0 | 181,83 |
| Juli | 6 | 180° | 0 | −1 | 44,74 |
| Oktober | 9 | 270° | −1 | 0 | 167,76 |

**Coba Juli.** Hitung $174{,}80+7{,}03(0)+130{,}06(-1)=44{,}74$ mm. Kalau kalkulator lu pakai derajat, pilih DEG. Untuk rumus dengan $\pi$, pilih RAD.

Satu pasangan sinus dan kosinus disebut **orde pertama**. Kelompok memilihnya untuk merangkum satu siklus tahunan. Laporan belum membandingkan orde lain.

> [!question] Cek paham
> Kenapa Januari 2021 punya dugaan yang sama dengan Januari 2020?

> [!success]- Buka jawaban setelah mencoba
> Nomor bulannya 12. Sudut 360° punya sinus dan kosinus yang sama dengan 0°. Data aktual kedua Januari tetap bisa berbeda.

[[Belajar Statistika/Roadmap/02 Statistik deskriptif|← Sebelumnya]] · [[Belajar Statistika/00 Mulai Belajar|Roadmap]] · [[Belajar Statistika/Roadmap/04 OLS dan residual|Lanjut →]]
