#!/usr/bin/env python3
"""Hitung Bab IV: regresi harmonik k = 1 pada 72 bulan curah hujan Kota Mataram (Jan 2020 - Des 2025), ramalan 2026.

Masukan : Berkas/curah_hujan_bulanan_bps_bmkg.csv (72 baris)
Keluaran: Berkas/bab4/hasil_bab4.json dan Berkas/bab4/gambar_4_*.png
Langkah mengikuti Bab III 3.9: OLS dari seluruh 72 bulan, uji F (H0: b1 = b2 = 0, alpha 0,05),
R^2 dan RMSE pada 72 bulan, amplitudo dan fase, ramalan t = 72..83.
Jalankan dari folder statistika:  .venv/bin/python Statistika-RegresiHarmonik/build/hitung_bab4.py
"""
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

VAULT = Path(__file__).resolve().parents[1]
OUT = VAULT / "Berkas" / "bab4"
OUT.mkdir(parents=True, exist_ok=True)
BLN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]

df = pd.read_csv(VAULT / "Berkas" / "curah_hujan_bulanan_bps_bmkg.csv").sort_values(["tahun", "bulan"]).reset_index(drop=True)
assert len(df) == 72 and df.tahun.min() == 2020 and df.tahun.max() == 2025
y = df.curah_hujan_mm.to_numpy(float)
n = len(y)
t = np.arange(n)                     # t = 0 pada Januari 2020
w = 2 * math.pi / 12

X = sm.add_constant(np.column_stack([np.sin(w * t), np.cos(w * t)]))
fit = sm.OLS(y, X).fit()
b0, b1, b2 = (float(v) for v in fit.params)
yhat = fit.fittedvalues
resid = y - yhat

sse = float(np.sum(resid ** 2)); sst = float(np.sum((y - y.mean()) ** 2)); ssr = sst - sse
r2 = 1 - sse / sst
rmse = math.sqrt(sse / n)
df1, df2 = 2, n - 3
F = (ssr / df1) / (sse / df2)
p = float(stats.f.sf(F, df1, df2))
fcrit = float(stats.f.isf(0.05, df1, df2))
assert abs(F - fit.fvalue) < 1e-8 and abs(r2 - fit.rsquared) < 1e-12

A = math.hypot(b1, b2)
phi = math.atan2(b1, b2)             # b1 sin + b2 cos = A cos(wt - phi)
t_puncak = (phi / w) % 12
t_lembah = (t_puncak + 6) % 12

t26 = np.arange(72, 84)
ramal = b0 + b1 * np.sin(w * t26) + b2 * np.cos(w * t26)

rata_bulan = df.groupby("bulan").curah_hujan_mm.mean()
duga_bulan = [float(b0 + b1 * math.sin(w * k) + b2 * math.cos(w * k)) for k in range(12)]
selisih_abs = np.abs(resid)
i_maks = int(np.argmax(selisih_abs))

hasil = {
    "n": n, "b0": b0, "b1": b1, "b2": b2,
    "se": [float(s) for s in fit.bse],
    "SSR": ssr, "SSE": sse, "SST": sst, "MSR": ssr / df1, "MSE": sse / df2,
    "F": F, "df": [df1, df2], "p": p, "F_kritis_0_05": fcrit,
    "R2": r2, "R2_adj": float(fit.rsquared_adj), "RMSE": rmse,
    "A": A, "phi_rad": phi, "t_puncak": t_puncak, "t_lembah": t_lembah,
    "puncak_atas": b0 + A, "lembah_bawah": b0 - A,
    "ramalan_2026": [{"bulan": BULAN[k], "t": int(t26[k]), "mm": float(ramal[k])} for k in range(12)],
    "rata_bulan_data": [float(rata_bulan[k + 1]) for k in range(12)],
    "nilai_duga_bulan": duga_bulan,
    "galat_terbesar": {"tahun": int(df.tahun[i_maks]), "bulan": BULAN[int(df.bulan[i_maks]) - 1],
                       "data": float(y[i_maks]), "duga": float(yhat[i_maks]), "galat": float(resid[i_maks])},
    "galat_tahunan_rmse": {int(th): float(math.sqrt(np.mean(resid[df.tahun.to_numpy() == th] ** 2))) for th in sorted(df.tahun.unique())},
}
# uji kepekaan: taksir ulang tanpa data yang dicurigai (tabel BPS 2024, lihat Bab III 3.5)
def taksir(mask):
    f2 = sm.OLS(y[mask], X[mask]).fit(); c0, c1, c2 = (float(v) for v in f2.params)
    return {"n": int(mask.sum()), "b0": c0, "b1": c1, "b2": c2, "R2": float(f2.rsquared), "RMSE": float(math.sqrt(np.mean(f2.resid ** 2))),
            "F": float(f2.fvalue), "p": float(f2.f_pvalue), "A": math.hypot(c1, c2), "t_puncak": (math.atan2(c1, c2) / w) % 12}
th_, bl_ = df.tahun.to_numpy(), df.bulan.to_numpy()
hasil["uji_kepekaan"] = {"tanpa_des_2024": taksir(~((th_ == 2024) & (bl_ == 12))), "tanpa_2024": taksir(th_ != 2024)}
(OUT / "hasil_bab4.json").write_text(json.dumps(hasil, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- grafik ----
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
lab = [f"{BLN[m - 1]}\n{th}" if m == 1 else "" for th, m in zip(df.tahun, df.bulan)]


def sumbu_waktu(ax, n_titik, label):
    ax.set_xticks(range(0, n_titik, 12)); ax.set_xticklabels([l for l in label if l]); ax.set_ylabel("Curah hujan (mm)")


f, ax = plt.subplots(figsize=(7.2, 3.0))
ax.plot(t, y, marker="o", ms=3, lw=1.2, color="#1F2A36")
ax.axhline(y.mean(), color="#8A96A3", lw=1, ls="--", label=f"Rata-rata {y.mean():.2f} mm".replace(".", ","))
sumbu_waktu(ax, n, lab); ax.legend(frameon=False, loc="upper left")
f.tight_layout(); f.savefig(OUT / "gambar_4_1_deret_waktu.png", dpi=200); plt.close(f)

f, ax = plt.subplots(figsize=(7.2, 3.0))
ax.plot(t, y, marker="o", ms=3, lw=0, color="#1F2A36", label="Data aktual")
tt = np.linspace(0, n - 1, 600)
ax.plot(tt, b0 + b1 * np.sin(w * tt) + b2 * np.cos(w * tt), color="#C0392B", lw=1.6, label="Nilai duga regresi harmonik")
sumbu_waktu(ax, n, lab); ax.legend(frameon=False, loc="upper left")
f.tight_layout(); f.savefig(OUT / "gambar_4_2_data_dan_nilai_duga.png", dpi=200); plt.close(f)

f, ax = plt.subplots(figsize=(7.2, 3.0))
ax.plot(t, y, lw=1.0, color="#8A96A3", label="Data aktual 2020–2025")
ax.plot(t26, ramal, marker="o", ms=4, lw=1.6, color="#C0392B", label="Ramalan 2026")
lab84 = lab + [f"Jan\n2026"] + [""] * 11
sumbu_waktu(ax, 84, lab84); ax.legend(frameon=False, loc="upper left")
f.tight_layout(); f.savefig(OUT / "gambar_4_3_ramalan_2026.png", dpi=200); plt.close(f)

# ---- ringkasan di layar (format angka Indonesia: 1.234,56) ----
def fm(x, d=2):
    return f"{x:,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def judul(s):
    print(f"\n{s}\n{'-' * len(s)}")


print("=" * 64)
print(" BAB IV  Regresi harmonik k = 1, curah hujan Kota Mataram")
print(f" Data: {n} bulan (Jan 2020 - Des 2025), periode 12 bulan, OLS")
print("=" * 64)

judul("Tabel 4.3  Koefisien regresi harmonik")
print(f"{'Koefisien':<10}{'Taksiran':>12}{'Galat baku':>14}")
for nama, b, s in zip(["b0", "b1 (sin)", "b2 (cos)"], (b0, b1, b2), fit.bse):
    print(f"{nama:<10}{fm(b, 4):>12}{fm(s, 4):>14}")
print(f"Model: Y = {fm(b0)} + {fm(b1)} sin(2πt/12) + {fm(b2)} cos(2πt/12)")

judul("Tabel 4.4  Analisis varians uji F")
print(f"{'Sumber':<10}{'db':>4}{'JK':>16}{'KT':>14}{'F':>9}")
print(f"{'Regresi':<10}{df1:>4}{fm(ssr):>16}{fm(ssr / df1):>14}{fm(F):>9}")
print(f"{'Galat':<10}{df2:>4}{fm(sse):>16}{fm(sse / df2):>14}")
print(f"{'Total':<10}{n - 1:>4}{fm(sst):>16}")
print(f"F hitung {fm(F)} {'>' if F > fcrit else '<='} F tabel {fm(fcrit, 4)} (α = 0,05; db {df1}, {df2}), p = {p:.2e}")
print("Keputusan:", "H0 ditolak, pola musiman 12 bulan nyata." if p < 0.05 else "H0 diterima, pola musiman tidak nyata.")

judul("Tabel 4.5  Ukuran kecocokan model pada 72 bulan")
print(f"R² = {fm(r2, 4)}   R² disesuaikan = {fm(hasil['R2_adj'], 4)}   RMSE = {fm(rmse)} mm")
print(f"Amplitudo A = {fm(A)} mm, fase φ = {fm(phi, 4)} rad")
print(f"Puncak t = {fm(t_puncak)} (≈ {BULAN[round(t_puncak) % 12]}), {fm(b0 + A)} mm;"
      f" lembah t = {fm(t_lembah)} (≈ {BULAN[round(t_lembah) % 12]}), {fm(b0 - A)} mm")

judul("Tabel 4.6  Ramalan curah hujan bulanan Kota Mataram tahun 2026")
print(f"{'Bulan':<11}{'t':>4}{'Ramalan 2026':>14}{'Rata 2020-2025':>16}")
for r, m in zip(hasil["ramalan_2026"], hasil["rata_bulan_data"]):
    print(f"{r['bulan']:<11}{r['t']:>4}{fm(r['mm']):>14}{fm(m):>16}")
print(f"{'Jumlah':<15}{fm(float(ramal.sum())):>14}{fm(sum(hasil['rata_bulan_data'])):>16}")

judul("Galat")
g = hasil["galat_terbesar"]
print(f"Terbesar: {g['bulan']} {g['tahun']}, data {fm(g['data'])} mm, duga {fm(g['duga'])} mm, galat {fm(g['galat'])} mm")
print("RMSE per tahun:", "; ".join(f"{th} {fm(v)}" for th, v in hasil["galat_tahunan_rmse"].items()))

judul("Uji kepekaan (data BPS 2024 yang dicurigai dikeluarkan)")
print(f"{'Skenario':<16}{'n':>4}{'R²':>9}{'RMSE':>9}{'F':>8}{'A':>9}{'t puncak':>10}")
for nama, v in [("Semua data", {"n": n, "R2": r2, "RMSE": rmse, "F": F, "A": A, "t_puncak": t_puncak}),
                ("Tanpa Des 2024", hasil["uji_kepekaan"]["tanpa_des_2024"]),
                ("Tanpa 2024", hasil["uji_kepekaan"]["tanpa_2024"])]:
    print(f"{nama:<16}{v['n']:>4}{fm(v['R2'], 4):>9}{fm(v['RMSE']):>9}{fm(v['F']):>8}{fm(v['A']):>9}{fm(v['t_puncak']):>10}")

print(f"\nTersimpan di {OUT}: hasil_bab4.json, gambar_4_1..4_3 (.png)")
