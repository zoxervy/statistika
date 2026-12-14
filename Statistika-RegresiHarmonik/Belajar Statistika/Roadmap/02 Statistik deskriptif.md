# 2. Statistik deskriptif

[[Belajar Statistika/Roadmap/01 Memahami penelitian|← Sebelumnya]] · [[Belajar Statistika/00 Mulai Belajar|Roadmap]] · [[Belajar Statistika/Roadmap/03 Regresi harmonik|Lanjut →]]

**Apa bedanya rata-rata, median, dan simpangan baku?**

![[Belajar Statistika/Roadmap/Video/tahap-02.mp4|320]]

## Tiga ukuran, tiga pertanyaan

**1. Berapa rata-rata per bulan?** Jumlahkan seluruh curah hujan, lalu bagi banyaknya bulan.

$$\bar Y=\frac{12.585{,}30}{72}=174{,}7958\ldots\approx174{,}80\text{ mm}$$

**2. Berapa nilai tengahnya?** Urutkan salinan 72 angka dari kecil ke besar. Karena jumlahnya genap, ambil posisi ke-36 dan ke-37.

$$\text{Median}=\frac{173{,}60+173{,}80}{2}=173{,}70\text{ mm}$$

**3. Seberapa menyebar nilainya?** Kurangi tiap nilai dengan rata-rata, kuadratkan selisihnya, lalu jumlahkan. Untuk simpangan baku sampel, bagi dengan $n-1=71$ dan ambil akarnya.

$$s=\sqrt{\frac{1.300.637{,}97}{71}}=135{,}35\text{ mm}$$

Angka 135,35 mm menggambarkan sebaran **data hujan**. Nanti, RMSE membahas selisih terhadap **dugaan model**.

> [!question] Cek paham
> Kalau nilai terbesar naik 72 mm dan tetap paling besar, apa yang terjadi pada mean dan median?

> [!success]- Buka jawaban setelah mencoba
> Mean naik 72 ÷ 72 = 1 mm. Median tetap karena nilai pada posisi 36 dan 37 tidak berubah.

[[Belajar Statistika/Roadmap/01 Memahami penelitian|← Sebelumnya]] · [[Belajar Statistika/00 Mulai Belajar|Roadmap]] · [[Belajar Statistika/Roadmap/03 Regresi harmonik|Lanjut →]]
