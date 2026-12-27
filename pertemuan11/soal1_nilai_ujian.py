"""Soal 1: simulasi 10.000 nilai ujian berdistribusi normal."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUTPUT = Path(__file__).parent / "output"
OUTPUT.mkdir(exist_ok=True)

rng = np.random.default_rng(42)
# Nilai dibatasi pada rentang 0-100
nilai = np.clip(rng.normal(loc=75, scale=10, size=10_000), 0, 100)

kategori = {
    "A (>85)": nilai > 85,
    "B (70-85)": (nilai >= 70) & (nilai <= 85),
    "C (55-<70)": (nilai >= 55) & (nilai < 70),
    "D (<55)": nilai < 55,
}
print(f"Rata-rata: {nilai.mean():.2f}, Standar deviasi: {nilai.std():.2f}")
for nama, mask in kategori.items():
    print(f"{nama:12s}: {mask.mean() * 100:6.2f}%")

plt.figure(figsize=(10, 6))
plt.hist(nilai, bins=40, color="#1B6B7A", edgecolor="white")
for batas in (55, 70, 85):
    plt.axvline(batas, color="red", linestyle="--")
plt.title("Distribusi Nilai Ujian")
plt.xlabel("Nilai")
plt.ylabel("Frekuensi")
plt.tight_layout()
plt.savefig(OUTPUT / "soal1_histogram.png", dpi=150)
plt.show()
