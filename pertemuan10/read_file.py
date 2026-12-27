import csv
from collections import defaultdict


def rata_rata_gaji(nama_file):
    data_gaji = defaultdict(list)

    try:
        with open(nama_file, "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            kolom_wajib = {"NIP", "Nama", "Jabatan", "Gaji"}

            if not kolom_wajib.issubset(reader.fieldnames or []):
                raise ValueError("Header CSV tidak lengkap.")

            for row in reader:
                jabatan = row["Jabatan"].strip()
                gaji = float(row["Gaji"])

                if not jabatan or gaji < 0:
                    raise ValueError("Data jabatan atau gaji tidak valid.")

                data_gaji[jabatan].append(gaji)

        print("Rata-rata Gaji per Jabatan")
        print("-" * 35)

        for jabatan, daftar_gaji in data_gaji.items():
            rata_rata = sum(daftar_gaji) / len(daftar_gaji)
            print(f"{jabatan}: Rp{rata_rata:,.2f}")

    except FileNotFoundError:
        print("File karyawan tidak ditemukan.")
    except ValueError as error:
        print(f"Kesalahan data: {error}")


rata_rata_gaji("karyawan.csv")
