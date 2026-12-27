"""Soal 2: analisis data 50 karyawan."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

OUTPUT = Path(__file__).parent / "output"
OUTPUT.mkdir(exist_ok=True)
TAHUN_ACUAN = 2026

rng = np.random.default_rng(42)
n = 50
df = pd.DataFrame(
    {
        "NIP": [f"K{i:03d}" for i in range(1, n + 1)],
        "Nama": [f"Karyawan {i}" for i in range(1, n + 1)],
        "Departemen": rng.choice(["IT", "HRD", "Keuangan", "Marketing"], n),
        "Gaji": rng.integers(50, 201, n) * 100_000,
        "Tahun_Masuk": rng.integers(2010, TAHUN_ACUAN, n),
    }
)
df["Masa_Kerja"] = TAHUN_ACUAN - df["Tahun_Masuk"]

rata_gaji = (
    df.groupby("Departemen")["Gaji"].mean().sort_values(ascending=False)
)
print("Rata-rata gaji per departemen:\n", rata_gaji.round(0), sep="")
print("\nKaryawan bergaji tertinggi:")
print(df[df["Gaji"] == df["Gaji"].max()].to_string(index=False))
print("\nStatistik masa kerja:\n", df["Masa_Kerja"].describe(), sep="")

fig, axes = plt.subplots(1, 3, figsize=(17, 5))
sns.barplot(x=rata_gaji.index, y=rata_gaji.values, ax=axes[0])
axes[0].set_title("Rata-rata Gaji per Departemen")
axes[0].set_ylabel("Gaji (Rp)")
sns.boxplot(data=df, x="Departemen", y="Gaji", ax=axes[1])
axes[1].set_title("Sebaran Gaji")
sns.boxplot(data=df, x="Departemen", y="Masa_Kerja", ax=axes[2])
axes[2].set_title("Distribusi Masa Kerja (tahun)")
plt.tight_layout()
plt.savefig(OUTPUT / "soal2_karyawan.png", dpi=150)
plt.show()
