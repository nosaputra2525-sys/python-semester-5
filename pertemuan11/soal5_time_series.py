"""Soal 5: analisis time-series transaksi harian."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = Path(__file__).parent
(BASE / "output").mkdir(exist_ok=True)

df = pd.read_csv(BASE / "data" / "data_transaksi.csv", parse_dates=["Tanggal"])
df = df.drop_duplicates(subset="Tanggal").set_index("Tanggal").sort_index()

mingguan = df.resample("W").sum()
bulanan = df.resample("MS").sum()
print("Mingguan:\n", mingguan.head(), sep="")
print("\nBulanan:\n", bulanan, sep="")

# Moving average 7 hari dan interval kepercayaan 95% (pendekatan normal)
rolling = df["Total_Nilai"].rolling("7D", min_periods=7)
ma = rolling.mean()
margin = 1.96 * rolling.std() / np.sqrt(7)

fig, axes = plt.subplots(3, 1, figsize=(13, 12))
axes[0].plot(df.index, df["Total_Nilai"] / 1e6, alpha=0.4, label="Harian")
axes[0].plot(ma.index, ma / 1e6, color="red", label="MA 7 hari")
axes[0].fill_between(
    ma.index,
    (ma - margin) / 1e6,
    (ma + margin) / 1e6,
    color="red",
    alpha=0.2,
    label="CI 95%",
)
axes[0].set_title("Tren Harian (juta Rp)")
axes[0].legend()
axes[1].plot(mingguan.index, mingguan["Total_Nilai"] / 1e6, marker="o")
axes[1].set_title(
    "Total Mingguan (juta Rp), minggu awal/akhir bisa tidak penuh"
)
axes[2].plot(bulanan.index, bulanan["Total_Nilai"] / 1e6, marker="o")
axes[2].set_title("Total Bulanan (juta Rp)")
plt.tight_layout()
plt.savefig(BASE / "output" / "soal5_tren.png", dpi=150)
plt.show()
