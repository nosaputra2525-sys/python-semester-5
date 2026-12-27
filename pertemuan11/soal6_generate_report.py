"""Soal 6: pipeline lengkap generate_report(data_path, output_dir)."""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE = Path(__file__).parent


def bersihkan(df):
    """Buang duplikat, perbaiki tipe data, dan isi missing values."""
    df = (
        df.drop_duplicates().dropna(how="all").dropna(axis=1, how="all").copy()
    )
    for kolom in df.columns:
        if pd.api.types.is_numeric_dtype(df[kolom]):
            continue
        # Ubah ke angka atau tanggal jika seluruh isinya cocok
        angka = pd.to_numeric(df[kolom], errors="coerce")
        if angka.notna().sum() == df[kolom].notna().sum():
            df[kolom] = angka
        elif "tanggal" in kolom.lower():
            df[kolom] = pd.to_datetime(df[kolom], errors="coerce")
    for kolom in df.columns:
        if pd.api.types.is_numeric_dtype(df[kolom]):
            df[kolom] = df[kolom].fillna(df[kolom].median())
        elif not pd.api.types.is_datetime64_any_dtype(df[kolom]):
            df[kolom] = df[kolom].fillna("Tidak Diketahui")
    return df


def simpan(path):
    plt.tight_layout()
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close("all")


def generate_report(data_path, output_dir):
    """Jalankan pipeline. Mengembalikan True jika berhasil."""
    try:
        mentah = pd.read_csv(data_path)
        if mentah.empty:
            raise ValueError("File data kosong")
        output = Path(output_dir)
        output.mkdir(parents=True, exist_ok=True)

        df = bersihkan(mentah)
        numerik = df.select_dtypes("number")
        # Kolom kategorikal: teks dengan jumlah nilai unik sedikit
        kategori = [
            k
            for k in df.select_dtypes(exclude=["number", "datetime"])
            if df[k].nunique() <= 20
        ]

        ringkasan = [
            f"Sumber data   : {data_path}",
            f"Baris awal    : {len(mentah)}",
            f"Baris bersih  : {len(df)}",
            f"Missing awal  : {int(mentah.isna().sum().sum())}",
            "",
            "STATISTIK DESKRIPTIF",
            df.describe().to_string(),
        ]

        if numerik.shape[1] >= 2:
            korelasi = numerik.corr()
            ringkasan += ["", "KORELASI", korelasi.round(2).to_string()]
            sns.heatmap(
                korelasi, annot=True, fmt=".2f", cmap="RdBu_r", vmin=-1, vmax=1
            )
            simpan(output / "heatmap_korelasi.png")
            sns.pairplot(numerik, corner=True, diag_kind="kde")
            simpan(output / "pairplot.png")

        if kategori and not numerik.empty:
            grup, angka = kategori[0], numerik.columns[-1]
            agregasi = df.groupby(grup)[angka].agg(["count", "mean", "sum"])
            ringkasan += [
                "",
                f"AGREGASI {angka} per {grup}",
                agregasi.to_string(),
            ]
            plt.figure(figsize=(9, 5))
            sns.barplot(x=agregasi.index, y=agregasi["sum"])
            plt.ylabel(f"Total {angka}")
            simpan(output / "barplot_agregasi.png")

        (output / "summary.txt").write_text(
            "\n".join(ringkasan), encoding="utf-8"
        )
        print(f"Laporan disimpan di {output}")
        return True
    except FileNotFoundError:
        print(f"Error: file '{data_path}' tidak ditemukan")
    except (pd.errors.ParserError, pd.errors.EmptyDataError, ValueError) as e:
        print(f"Error data: {e}")
    except OSError as e:
        print(f"Error file: {e}")
    return False


if __name__ == "__main__":
    data = (
        sys.argv[1]
        if len(sys.argv) > 1
        else BASE / "data" / "data_penjualan.csv"
    )
    out = (
        sys.argv[2] if len(sys.argv) > 2 else BASE / "output" / "soal6_laporan"
    )
    sys.exit(0 if generate_report(data, out) else 1)
