"""Soal 4: merge data mahasiswa dan nilai, hitung IPK, top-10, visualisasi.

Asumsi konversi nilai ke bobot: >=85 = 4, >=70 = 3, >=55 = 2, >=40 = 1, sisanya 0.
Sesuaikan dengan aturan kampus Anda.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

BASE = Path(__file__).parent
(BASE / "output").mkdir(exist_ok=True)

mhs = pd.read_csv(BASE / "data" / "data_mahasiswa.csv", dtype={"NIM": str})
nilai = pd.read_csv(BASE / "data" / "data_nilai.csv", dtype={"NIM": str})

mhs = mhs.drop_duplicates(subset="NIM")
nilai = nilai.drop_duplicates(subset=["NIM", "Kode_MK"]).dropna(
    subset=["Nilai"]
)

df = pd.merge(nilai, mhs, on="NIM", how="inner")
df["Bobot"] = np.select(
    [
        df["Nilai"] >= 85,
        df["Nilai"] >= 70,
        df["Nilai"] >= 55,
        df["Nilai"] >= 40,
    ],
    [4, 3, 2, 1],
    default=0,
)

# Semua mata kuliah berbobot sama, jadi IPK = rata-rata bobot
ipk = (
    df.groupby(["NIM", "Nama", "Prodi"], as_index=False)["Bobot"]
    .mean()
    .rename(columns={"Bobot": "IPK"})
)

print("Top-10 mahasiswa:")
print(ipk.nlargest(10, "IPK").to_string(index=False))

plt.figure(figsize=(9, 6))
sns.boxplot(data=ipk, x="Prodi", y="IPK", color="#9fd3dc")
sns.stripplot(data=ipk, x="Prodi", y="IPK", color="black", alpha=0.5)
plt.title("Distribusi IPK per Prodi")
plt.tight_layout()
plt.savefig(BASE / "output" / "soal4_ipk.png", dpi=150)
plt.show()
