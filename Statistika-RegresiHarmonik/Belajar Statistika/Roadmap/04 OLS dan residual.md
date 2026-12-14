# 4. OLS dan residual

[[Belajar Statistika/Roadmap/03 Regresi harmonik|← Sebelumnya]] · [[Belajar Statistika/00 Mulai Belajar|Roadmap]] · [[Belajar Statistika/Roadmap/05 Uji F musiman|Lanjut →]]

**Dari mana tiga angka dalam persamaan itu?**

![[Belajar Statistika/Roadmap/Video/tahap-04.mp4|320]]

## Mulai dari selisih

Januari 2020 punya nilai aktual $Y=182{,}20$ mm dan dugaan $\widehat Y=304{,}86$ mm.

$$e=Y-\widehat Y=182{,}20-304{,}86=-122{,}66\text{ mm}$$

Residual negatif berarti model menduga terlalu tinggi. Kalau dua residual bernilai +3 dan −3, jumlahnya nol meski dua-duanya meleset. Setelah dikuadratkan, jumlahnya 9 + 9 = 18 mm².

**OLS** (*Ordinary Least Squares*) memilih tiga koefisien yang membuat $SSE=\sum e_t^2$ sekecil mungkin untuk 72 bulan. Hasilnya **689.889,03 mm²**.

## Coba telusuri koefisiennya

Khusus data kita, ada enam putaran lengkap tanpa bulan yang hilang. Kolom sinus dan kosinus masing-masing berjumlah nol, jumlah hasil kali keduanya nol, dan jumlah kuadrat masing-masing 36. Karena itu hitungan OLS bisa disederhanakan.

| Koefisien | Cara menghitung dari 72 baris | Hasil |
|---|---|---:|
| Tengah | 12.585,30 ÷ 72 | 174,80 |
| Sinus | Jumlah dari $Y_t\sin\theta_t$ dibagi 36 = 253,2213 ÷ 36 | 7,03 |
| Kosinus | Jumlah dari $Y_t\cos\theta_t$ dibagi 36 = 4.682,1833 ÷ 36 | 130,06 |

Contoh baris Januari 2020 menyumbang $182{,}20\times0=0$ ke jumlah sinus dan $182{,}20\times1=182{,}20$ ke jumlah kosinus. Ulangi untuk 71 baris berikutnya.

> [!question] Cek paham
> Juli 2020 tercatat 13,30 mm. Kalau dugaannya 44,74 mm, berapa residualnya?

> [!success]- Buka jawaban setelah mencoba
> 13,30 − 44,74 = −31,44 mm. Model menduga terlalu tinggi sebesar 31,44 mm.

[[Belajar Statistika/Roadmap/03 Regresi harmonik|← Sebelumnya]] · [[Belajar Statistika/00 Mulai Belajar|Roadmap]] · [[Belajar Statistika/Roadmap/05 Uji F musiman|Lanjut →]]
