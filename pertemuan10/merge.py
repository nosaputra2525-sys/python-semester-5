import csv
import json
from pathlib import Path


def read_csv(path, required_columns):
    with path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError(f"Header {path} tidak ditemukan.")

        if not set(required_columns).issubset(reader.fieldnames):
            raise ValueError(f"Kolom {path} tidak lengkap.")

        return list(reader)


def merge_data(file_mahasiswa, file_nilai, output_json):
    mahasiswa_path = Path(file_mahasiswa)
    nilai_path = Path(file_nilai)
    output_path = Path(output_json)

    try:
        mahasiswa = read_csv(mahasiswa_path, ["NIM", "Nama", "Jurusan"])

        nilai = read_csv(nilai_path, ["NIM", "Mata_Kuliah", "Nilai"])

        # Membuat dictionary berdasarkan NIM
        mahasiswa_dict = {}

        for row in mahasiswa:
            nim = row["NIM"].strip()

            if not nim or not row["Nama"].strip():
                raise ValueError("NIM atau nama mahasiswa kosong.")

            if nim in mahasiswa_dict:
                raise ValueError(f"NIM duplikat: {nim}")

            mahasiswa_dict[nim] = {
                "NIM": nim,
                "Nama": row["Nama"].strip(),
                "Jurusan": row["Jurusan"].strip(),
            }

        hasil = []
        nim_nilai = set()

        for row in nilai:
            nim = row["NIM"].strip()

            if not nim:
                raise ValueError("NIM pada file nilai kosong.")

            if nim in nim_nilai:
                raise ValueError(f"NIM duplikat pada nilai: {nim}")

            nim_nilai.add(nim)

            if nim not in mahasiswa_dict:
                raise ValueError(
                    f"NIM {nim} tidak ditemukan pada data mahasiswa."
                )

            mata_kuliah = row["Mata_Kuliah"].strip()

            if not mata_kuliah:
                raise ValueError("Nama mata kuliah kosong.")

            try:
                angka_nilai = float(row["Nilai"])
            except ValueError:
                raise ValueError(f"Nilai NIM {nim} bukan angka.")

            if not 0 <= angka_nilai <= 100:
                raise ValueError(f"Nilai NIM {nim} di luar rentang 0-100.")

            data = mahasiswa_dict[nim].copy()
            data["Mata_Kuliah"] = mata_kuliah
            data["Nilai"] = angka_nilai

            hasil.append(data)

        # Menyimpan hasil penggabungan
        with output_path.open("w", encoding="utf-8") as file:
            json.dump(hasil, file, indent=4, ensure_ascii=False)

        print("Penggabungan data berhasil.")
        print(f"Total data: {len(hasil)} mahasiswa.")
        print(f"Hasil disimpan ke: {output_path}")

    except FileNotFoundError as error:
        print(f"File tidak ditemukan: {error.filename}")

    except (ValueError, csv.Error) as error:
        print(f"Validasi gagal: {error}")

    except OSError as error:
        print(f"Kesalahan operasi file: {error}")


merge_data("mahasiswa.csv", "nilai.csv", "hasil_gabungan.json")
