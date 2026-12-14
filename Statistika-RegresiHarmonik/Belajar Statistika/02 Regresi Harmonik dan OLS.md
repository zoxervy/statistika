# 2. Regresi harmonik dan OLS

**Regresi harmonik orde pertama** membentuk satu gelombang dari satu pasangan sinus dan kosinus. Setiap bulan sudutnya bertambah $2\pi/12$ radian. Setelah 12 bulan, sudut bertambah satu putaran penuh dan nilai gelombangnya kembali sama.

Data Mataram menghasilkan persamaan ini.

$$
\widehat Y_t = 174{,}80 + 7{,}03\sin(2\pi t/12) + 130{,}06\cos(2\pi t/12).
$$

$\widehat Y_t$ adalah nilai duga bulan ke-$t$. Angka **174,80** adalah level tengah gelombang. Angka **7,03** dan **130,06** bersama-sama menentukan tinggi gelombang dan posisi puncaknya.

## Hitung satu baris

Untuk Januari 2020, $t=0$, sehingga $\sin(0)=0$ dan $\cos(0)=1$.

- **Nilai duga** = 174,80 + 7,03 × 0 + 130,06 × 1 = **304,86 mm**.
- **Sisaan** = aktual − nilai duga = 182,20 − 304,86 = **−122,66 mm**. Model menduga terlalu tinggi.

## Dari mana tiga koefisien itu?

Python menyiapkan kolom sinus dan kosinus dari nomor urut bulan. Lalu **OLS** (*Ordinary Least Squares*) menaksir tiga koefisien sekaligus dengan memilih nilai yang membuat **jumlah kuadrat sisaan dari 72 bulan sekecil mungkin**. Selisih dikuadratkan supaya sisaan positif dan negatif tidak saling meniadakan. Setelah model ditaksir, jumlah kuadrat sisaan itu, **SSE**, adalah **689.889,03 mm²**.

> [!question] Cek paham
> Juli 2020 punya $t=6$ dan curah hujan aktual 13,30 mm. Berapa nilai duga dan sisaannya? Pakai $\sin(\pi)=0$ dan $\cos(\pi)=-1$.

> [!success]- Jawaban
> Nilai duga 174,80 − 130,06 = **44,74 mm**. Sisaan 13,30 − 44,74 = **−31,44 mm**.

Lanjut ke [[Belajar Statistika/03 Uji F|Uji F]].
