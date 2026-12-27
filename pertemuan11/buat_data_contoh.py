"""Membuat file CSV contoh untuk soal 3, 4, 5, dan 6 di folder data/."""
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).parent / "data"


def main():
    DATA.mkdir(exist_ok=True)
    rng = np.random.default_rng(42)

    # Soal 3 dan 6: data penjualan (sengaja ada missing value dan duplikat)
    n = 500
    jual = pd.DataFrame(
        {
            "Tanggal": rng.choice(
                pd.date_range("2025-01-01", "2025-06-30"), n
            ),
            "Kategori": rng.choice(
                ["Elektronik", "ATK", "Furnitur", "Makanan"], n
            ),
            "Kuantitas": rng.integers(1, 10, n).astype(float),
            "Harga": rng.integers(10, 500, n) * 1000.0,
        }
    )
    jual.insert(0, "ID_Transaksi", [f"T{i:04d}" for i in range(1, n + 1)])
    for kolom in ["Kategori", "Kuantitas", "Harga"]:
        jual.loc[rng.choice(n, 10, replace=False), kolom] = np.nan
    jual = pd.concat([jual, jual.sample(15, random_state=1)])
    jual.to_csv(DATA / "data_penjualan.csv", index=False)

    # Soal 4: data mahasiswa dan nilai
    nim = [f"22{i:03d}" for i in range(1, 61)]
    pd.DataFrame(
        {
            "NIM": nim,
            "Nama": [f"Mahasiswa {i}" for i in range(1, 61)],
            "Prodi": rng.choice(["SI", "SK", "TI"], 60),
        }
    ).to_csv(DATA / "data_mahasiswa.csv", index=False)
    pd.DataFrame(
        [
            (m, f"IF10{k}", int(np.clip(rng.normal(75, 12), 0, 100)))
            for m in nim
            for k in range(1, 6)
        ],
        columns=["NIM", "Kode_MK", "Nilai"],
    ).to_csv(DATA / "data_nilai.csv", index=False)

    # Soal 5: transaksi harian
    hari = pd.date_range("2025-01-01", periods=180)
    jumlah = rng.poisson(100 + np.linspace(0, 40, 180))
    pd.DataFrame(
        {
            "Tanggal": hari,
            "Jumlah_Transaksi": jumlah,
            "Total_Nilai": (jumlah * rng.normal(150_000, 20_000, 180)).round(),
        }
    ).to_csv(DATA / "data_transaksi.csv", index=False)

    print(f"Data contoh dibuat di {DATA}")


if __name__ == "__main__":
    main()
