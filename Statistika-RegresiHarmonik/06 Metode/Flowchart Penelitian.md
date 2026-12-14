---
tipe: metode
tags: [statistika, regresi-harmonik, metode, flowchart]
---

# Flowchart Penelitian

```mermaid
flowchart TD
    A["1. Periksa 72 bulan data BPS (2020–2025)"] --> B["2. Ringkas data dan lihat pola hujan"]
    B --> C["3. Bentuk sinus dan kosinus tahunan, lalu taksir dengan OLS"]
    C --> D["4. Uji F dan evaluasi dengan R², Adjusted R², RMSE serta grafik"]
    D --> E["5. Ramalkan Januari sampai Desember 2026"]
```

*Diadaptasi dari Kusdarwati dkk. (2023) dan Astuti dkk. (2018).*

Penjelasan tiap langkah ada di [[Alur Regresi Harmonik]].
