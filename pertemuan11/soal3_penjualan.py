"""Soal 3: analisis_data(csv_path) untuk data penjualan.

Kolom wajib: Tanggal, Kategori, Kuantitas, Harga
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE = Path(__file__).parent


def analisis_data(
    csv_path, output_path=BASE / "output" / "soal3_dashboard.png"
):
    df = pd.read_csv(csv_path)
    kurang = {"Tanggal", "Kategori", "Kuantitas", "Harga"} - set(df.columns)
    if kurang:
        raise ValueError(f"Kolom tidak ditemukan: {sorted(kurang)}")

    # Pembersihan
    df = df.drop_duplicates().copy()
    df["Tanggal"] = pd.to_datetime(df["Tanggal"], errors="coerce")
    for kolom in ["Kuantitas", "Harga"]:
        df[kolom] = pd.to_numeric(df[kolom], errors="coerce")
        df[kolom] = df[kolom].fillna(df[kolom].median())
    df["Kategori"] = df["Kategori"].fillna("Tidak Diketahui")
    df = df.dropna(subset=["Tanggal"])

    # Analisis
    df["Pendapatan"] = df["Kuantitas"] * df["Harga"]
    df["Bulan"] = df["Tanggal"].dt.strftime("%Y-%m")
    per_bulan = df.groupby("Bulan")["Pendapatan"].sum()
    per_kategori = (
        df.groupby("Kategori")["Pendapatan"].sum().sort_values(ascending=False)
    )
    pivot = df.pivot_table(
        index="Kategori",
        columns="Bulan",
        values="Pendapatan",
        aggfunc="sum",
        fill_value=0,
    )

    # Dashboard 2x2
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    axes[0, 0].plot(per_bulan.index, per_bulan.values / 1e6, marker="o")
    axes[0, 0].set_title("Pendapatan per Bulan (juta Rp)")
    sns.barplot(
        x=per_kategori.index, y=per_kategori.values / 1e6, ax=axes[0, 1]
    )
    axes[0, 1].set_title("Pendapatan per Kategori (juta Rp)")
    sns.histplot(df["Pendapatan"] / 1e3, kde=True, ax=axes[1, 0])
    axes[1, 0].set_title("Distribusi Nilai Transaksi (ribu Rp)")
    sns.heatmap(
        pivot / 1e6, annot=True, fmt=".1f", cmap="Blues", ax=axes[1, 1]
    )
    axes[1, 1].set_title("Kategori x Bulan (juta Rp)")
    plt.tight_layout()
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, dpi=150)
    plt.show()

    return per_bulan, per_kategori


if __name__ == "__main__":
    path = (
        sys.argv[1]
        if len(sys.argv) > 1
        else BASE / "data" / "data_penjualan.csv"
    )
    bulan, kategori = analisis_data(path)
    print(bulan, kategori, sep="\n\n")
