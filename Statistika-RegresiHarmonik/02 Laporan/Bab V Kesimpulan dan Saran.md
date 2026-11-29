---
tipe: bab
tags: [statistika, regresi-harmonik, laporan]
---

# Bab V Kesimpulan dan Saran

## 5.1 Kesimpulan

Regresi harmonik orde pertama yang ditaksir dari 72 data bulanan Januari 2020 sampai Desember 2025 menghasilkan persamaan $\hat{Y}_t = 174{,}80 + 7{,}03 \sin(2\pi t/12) + 130{,}06 \cos(2\pi t/12)$. Uji F menolak $H_0: b_1 = b_2 = 0$ (F = 30,54; nilai-p $3{,}16 \times 10^{-10}$), sehingga curah hujan bulanan Kota Mataram memiliki pola musiman tahunan yang nyata. Model menjelaskan 46,96% keragaman data ($R^2$ = 0,4696) dengan RMSE 97,89 mm. Gelombang musiman memiliki amplitudo 130,25 mm, puncak pada awal Januari, dan lembah pada awal Juli.

Ramalan curah hujan bulanan Kota Mataram tahun 2026 berkisar 44,74 mm pada Juli sampai 304,86 mm pada Januari, dengan jumlah setahun 2.097,55 mm. Ramalan mengikuti pola musim hujan November–April dan kemarau Mei–Oktober, tetapi model belum menjangkau puncak hujan yang tinggi, seperti Desember 2024, dan menempatkan puncak sekitar satu bulan lebih lambat dari bulan terbasah pada data.

## 5.2 Saran

1. Ramalan 2026 dicocokkan dengan data aktual setelah *Kota Mataram dalam Angka 2027* terbit, supaya akurasinya dapat diukur.
2. Penelitian lanjutan dapat menambah orde harmonik atau memodelkan sisaan dengan ARMA dan pencilan seperti pada Kusdarwati (2023), agar puncak hujan yang tinggi lebih terjangkau.
3. Autokorelasi sisaan perlu diperiksa sebelum memakai nilai-p uji F untuk keputusan.
4. Variabel iklim lain, misalnya indeks ENSO, dapat ditambahkan untuk menjelaskan perbedaan curah hujan antartahun.

Sebelumnya: [[Bab IV Hasil dan Pembahasan]]. Berikutnya: [[Daftar Pustaka]]
