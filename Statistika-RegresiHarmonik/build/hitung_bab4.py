#!/usr/bin/env python3
"""Hitung Bab IV: regresi harmonik k = 1 pada 72 bulan curah hujan Kota Mataram (Jan 2020 - Des 2025), ramalan 2026.

Masukan : Berkas/curah_hujan_bulanan_bps_bmkg.csv (72 baris)
Keluaran: Berkas/bab4/hasil_bab4.json, tiga grafik PNG, dan rincian_bulanan.csv
Langkah mengikuti Bab III 3.9: OLS dari seluruh 72 bulan, uji F (H0: b1 = b2 = 0, alpha 0,05),
R^2, Adjusted R^2 dan RMSE pada 72 bulan, ramalan t = 72..83.
Jalankan dari folder statistika:  .venv/bin/python Statistika-RegresiHarmonik/build/hitung_bab4.py
"""

import argparse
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
DATA = VAULT / "Berkas" / "curah_hujan_bulanan_bps_bmkg.csv"
W = 2 * math.pi / 12
BLN = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "Mei",
    "Jun",
    "Jul",
    "Agu",
    "Sep",
    "Okt",
    "Nov",
    "Des",
]
BULAN = [
    "Januari",
    "Februari",
    "Maret",
    "April",
    "Mei",
    "Juni",
    "Juli",
    "Agustus",
    "September",
    "Oktober",
    "November",
    "Desember",
]


def baca_data(path):
    """Pastikan setiap bulan muncul tepat sekali sebelum memberi nomor t."""
    df = pd.read_csv(path)
    kolom = ["tahun", "bulan", "curah_hujan_mm"]
    kurang = set(kolom) - set(df.columns)
    if kurang:
        raise ValueError(f"Kolom tidak ditemukan: {sorted(kurang)}")
    for nama in kolom:
        df[nama] = pd.to_numeric(df[nama], errors="raise")
    df = df.sort_values(["tahun", "bulan"]).reset_index(drop=True)
    kalender = pd.MultiIndex.from_product([range(2020, 2026), range(1, 13)])
    aktual = pd.MultiIndex.from_frame(df[["tahun", "bulan"]])
    if not aktual.equals(kalender):
        raise ValueError(
            "Harus ada tepat satu baris per bulan dari Januari 2020 sampai Desember 2025. "
            f"Hilang: {kalender.difference(aktual).tolist()}. "
            f"Duplikat: {aktual[aktual.duplicated()].tolist()}. "
            f"Di luar periode: {aktual.difference(kalender).tolist()}."
        )
    df[["tahun", "bulan"]] = df[["tahun", "bulan"]].astype(int)
    y = df.curah_hujan_mm
    if not np.isfinite(y).all() or (y < 0).any():
        raise ValueError("Curah hujan harus berupa angka terhingga dan tidak negatif.")
    return df


def desain(t):
    """Kolom OLS untuk intersep, sinus, dan kosinus tahunan."""
    return np.column_stack([np.ones_like(t), np.sin(W * t), np.cos(W * t)])


def taksir(y, X, mask):
    """Pertahankan nomor bulan asli saat mengeluarkan data 2024."""
    f2 = sm.OLS(y[mask], X[mask]).fit()
    bulanan = f2.predict(desain(np.arange(12)))
    return {
        "n": int(mask.sum()),
        "R2": float(f2.rsquared),
        "RMSE": float(math.sqrt(np.mean(f2.resid**2))),
        "F": float(f2.fvalue),
        "p": float(f2.f_pvalue),
        "tertinggi": BULAN[bulanan.argmax()],
        "terendah": BULAN[bulanan.argmin()],
    }


def analisis(df):
    y = df.curah_hujan_mm.to_numpy(float)
    n = len(y)
    t = np.arange(n)  # t = 0 pada Januari 2020

    X = desain(t)
    fit = sm.OLS(y, X).fit()
    b0, b1, b2 = (float(v) for v in fit.params)
    yhat = fit.fittedvalues
    resid = y - yhat

    # Uji F membandingkan gelombang dengan garis rata-rata.
    sse = float(np.sum(resid**2))
    sst = float(np.sum((y - y.mean()) ** 2))
    ssr = sst - sse
    if sst == 0 or np.allclose(y, yhat, rtol=1e-13, atol=0):
        raise ValueError(
            "Variasi data atau galat terlalu kecil untuk menghitung uji F."
        )
    r2 = 1 - sse / sst
    rmse = math.sqrt(sse / n)
    df1, df2 = 2, n - 3
    F = (ssr / df1) / (sse / df2)
    p = float(stats.f.sf(F, df1, df2))
    fcrit = float(stats.f.isf(0.05, df1, df2))
    if not (
        math.isclose(F, fit.fvalue, abs_tol=1e-10)
        and math.isclose(r2, fit.rsquared, abs_tol=1e-12)
    ):
        raise ArithmeticError("Hitungan F atau R² berbeda dari hasil statsmodels.")

    t26 = np.arange(n, n + 12)
    ramal = fit.predict(desain(t26))

    rata_bulan = df.groupby("bulan").curah_hujan_mm.mean()
    duga_bulan = [
        float(b0 + b1 * math.sin(W * k) + b2 * math.cos(W * k)) for k in range(12)
    ]
    selisih_abs = np.abs(resid)
    i_maks = int(np.argmax(selisih_abs))

    hasil = {
        "n": n,
        "b0": b0,
        "b1": b1,
        "b2": b2,
        "SSR": ssr,
        "SSE": sse,
        "SST": sst,
        "MSR": ssr / df1,
        "MSE": sse / df2,
        "F": F,
        "df": [df1, df2],
        "p": p,
        "F_kritis_0_05": fcrit,
        "R2": r2,
        "R2_adj": float(fit.rsquared_adj),
        "RMSE": rmse,
        "ramalan_2026": [
            {"bulan": BULAN[k], "t": int(t26[k]), "mm": float(ramal[k])}
            for k in range(12)
        ],
        "rata_bulan_data": [float(rata_bulan[k + 1]) for k in range(12)],
        "nilai_duga_bulan": duga_bulan,
        "galat_terbesar": {
            "tahun": int(df.tahun[i_maks]),
            "bulan": BULAN[int(df.bulan[i_maks]) - 1],
            "data": float(y[i_maks]),
            "duga": float(yhat[i_maks]),
            "galat": float(resid[i_maks]),
        },
    }
    th_, bl_ = df.tahun.to_numpy(), df.bulan.to_numpy()
    hasil["uji_kepekaan"] = {
        "tanpa_des_2024": taksir(y, X, ~((th_ == 2024) & (bl_ == 12))),
        "tanpa_2024": taksir(y, X, th_ != 2024),
    }

    rincian = df[["tahun", "bulan", "curah_hujan_mm"]].assign(
        t=t,
        sinus=X[:, 1],
        kosinus=X[:, 2],
        dugaan_mm=yhat,
        residual_mm=resid,
        kuadrat_residual_mm2=resid**2,
    )
    return hasil, rincian


def grafik(hasil, tabel, out):
    """Tiga gambar laporan dengan skala waktu dan warna yang konsisten."""
    t = tabel.t.to_numpy()
    y = tabel.curah_hujan_mm.to_numpy()
    biru, hijau, jingga = "#244765", "#00776F", "#B74819"
    ramal = np.array([r["mm"] for r in hasil["ramalan_2026"]])
    t26 = np.arange(72, 84)
    for i, (nama, judul_grafik) in enumerate(
        [
            ("deret_waktu", "Curah hujan bulanan di Mataram"),
            ("data_dan_nilai_duga", "Data aktual dan pola musiman"),
            ("ramalan_2026", "Curah hujan historis dan ramalan 2026"),
        ],
        1,
    ):
        fig, ax = plt.subplots(figsize=(8, 3.65))
        fig.subplots_adjust(left=0.10, right=0.97, bottom=0.16, top=0.75)
        fig.text(0.1, 0.91, judul_grafik, fontsize=14, weight="bold", color=biru)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#DEE6EA", lw=0.7)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=6, labelsize=9, colors=biru)
        ax.set_ylabel("Curah hujan (mm)", color=biru)
        akhir = 84 if i == 3 else 72
        ax.set_xticks(
            np.arange(0, akhir, 12),
            [f"Jan {th}" for th in range(2020, 2020 + akhir // 12)],
        )
        ax.set(xlim=(-1, akhir), ylim=(0, max(y.max(), ramal.max()) * 1.12))
        if i == 1:
            ax.plot(t, y, "o-", ms=3, lw=1.4, color=hijau, label="Aktual 2020–2025")
            ax.axhline(
                y.mean(),
                ls="--",
                color=biru,
                lw=1.2,
                label=f"Rata-rata {fm(y.mean())} mm",
            )
            k = int(y.argmax())
            ax.annotate(
                f"{BLN[tabel.bulan.iat[k]-1]} {tabel.tahun.iat[k]} · {fm(y[k])} mm",
                (k, y[k]),
                xytext=(-9, 0),
                textcoords="offset points",
                ha="right",
                va="center",
                fontsize=9,
                color=biru,
            )
        elif i == 2:
            ax.scatter(t, y, s=16, color=biru, label="Aktual 2020–2025")
            tt = np.linspace(0, 71, 600)
            ax.plot(
                tt,
                desain(tt) @ [hasil["b0"], hasil["b1"], hasil["b2"]],
                lw=2,
                color=jingga,
                label="Dugaan regresi harmonik",
            )
        else:
            ax.plot(t, y, color=biru, lw=1.25, label="Aktual 2020–2025")
            ax.axvspan(71.5, 84, color="#FFF1E5", zorder=0)
            ax.plot(
                t26, ramal, "o-", ms=3.5, lw=1.8, color=jingga, label="Ramalan 2026"
            )
            for k, tinggi in [(ramal.argmax(), 0.86), (ramal.argmin(), 0.74)]:
                ax.text(
                    77.5,
                    tinggi,
                    f"{BLN[k]} {fm(ramal[k])}",
                    transform=ax.get_xaxis_transform(),
                    ha="center",
                    fontsize=8,
                    color=jingga,
                )
        ax.legend(
            loc="lower left",
            bbox_to_anchor=(0, 1.01),
            borderaxespad=0,
            ncol=2,
            frameon=False,
            fontsize=9,
        )
        fig.savefig(out / f"gambar_4_{i}_{nama}.png", dpi=200)
        plt.close(fig)


def fm(x, d=2):
    return f"{x:,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def judul(s):
    print(f"\n{s}\n{'-' * len(s)}")


def ringkasan(hasil):
    n = hasil["n"]
    b0, b1, b2 = hasil["b0"], hasil["b1"], hasil["b2"]
    df1, df2 = hasil["df"]
    ssr, sse, sst = hasil["SSR"], hasil["SSE"], hasil["SST"]
    F, p, fcrit = hasil["F"], hasil["p"], hasil["F_kritis_0_05"]
    r2, rmse = hasil["R2"], hasil["RMSE"]
    total = sum(r["mm"] for r in hasil["ramalan_2026"])
    print("=" * 64)
    print(" BAB IV  Regresi harmonik k = 1, curah hujan Kota Mataram")
    print(f" Data: {n} bulan (Jan 2020 - Des 2025), periode 12 bulan, OLS")
    print("=" * 64)

    judul("Tabel 4.3  Koefisien regresi harmonik")
    print(f"{'Koefisien':<10}{'Taksiran':>12}")
    for nama, b in zip(["b0", "b1 (sin)", "b2 (cos)"], (b0, b1, b2)):
        print(f"{nama:<10}{fm(b, 4):>12}")
    print(f"Model: Ŷ = {fm(b0)} + {fm(b1)} sin(2πt/12) + {fm(b2)} cos(2πt/12)")

    judul("Tabel 4.4  Analisis varians uji F")
    print(f"{'Sumber':<10}{'db':>4}{'JK':>16}{'KT':>14}{'F':>9}")
    print(f"{'Regresi':<10}{df1:>4}{fm(ssr):>16}{fm(ssr / df1):>14}{fm(F):>9}")
    print(f"{'Galat':<10}{df2:>4}{fm(sse):>16}{fm(sse / df2):>14}")
    print(f"{'Total':<10}{n - 1:>4}{fm(sst):>16}")
    print(
        f"F hitung {fm(F)} {'>' if F > fcrit else '<='} F tabel {fm(fcrit, 4)} (α = 0,05; db {df1}, {df2}), p = {p:.2e}"
    )
    print(
        "Keputusan:",
        (
            "Tolak H0. Komponen musiman signifikan dengan asumsi uji F terpenuhi."
            if p < 0.05
            else "Gagal menolak H0. Bukti pola musiman belum cukup."
        ),
    )

    judul("Tabel 4.5  Ukuran kecocokan model pada 72 bulan")
    print(
        f"R² = {fm(r2, 4)}   R² disesuaikan = {fm(hasil['R2_adj'], 4)}   RMSE = {fm(rmse)} mm"
    )
    judul("Tabel 4.6  Ramalan curah hujan bulanan Kota Mataram tahun 2026")
    print(f"{'Bulan':<11}{'t':>4}{'Ramalan 2026':>14}{'Rata 2020-2025':>16}")
    for r, m in zip(hasil["ramalan_2026"], hasil["rata_bulan_data"]):
        print(f"{r['bulan']:<11}{r['t']:>4}{fm(r['mm']):>14}{fm(m):>16}")
    print(f"{'Jumlah':<15}{fm(total):>14}{fm(sum(hasil['rata_bulan_data'])):>16}")

    print(
        "R² dan RMSE di atas mengukur kecocokan 2020–2025. Akurasi 2026 perlu data aktual."
    )
    judul("Contoh residual terbesar")
    g = hasil["galat_terbesar"]
    print(
        f"Terbesar: {g['bulan']} {g['tahun']}, data {fm(g['data'])} mm, duga {fm(g['duga'])} mm, galat {fm(g['galat'])} mm"
    )


def main():
    parser = argparse.ArgumentParser(
        description="Hitung Bab IV regresi harmonik Mataram"
    )
    parser.add_argument(
        "--data", type=Path, default=DATA, help="Lokasi CSV curah hujan"
    )
    parser.add_argument("--output", type=Path, default=OUT, help="Folder hasil")
    args = parser.parse_args()
    try:
        df = baca_data(args.data)
        hasil, rincian = analisis(df)
    except (ValueError, FileNotFoundError) as exc:
        parser.error(str(exc))
    out = args.output
    out.mkdir(parents=True, exist_ok=True)
    grafik(hasil, rincian, out)
    (out / "hasil_bab4.json").write_text(
        json.dumps(hasil, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    rincian.to_csv(out / "rincian_bulanan.csv", index=False)
    ringkasan(hasil)
    print("Rincian uji kepekaan untuk Lampiran C ada di hasil_bab4.json.")
    print(f"\nHasil tersimpan di {out} (JSON, CSV dan 3 grafik PNG).")


if __name__ == "__main__":
    main()
