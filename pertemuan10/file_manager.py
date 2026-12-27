import csv
import json
import shutil
from pathlib import Path


class FileManager:
    def __init__(self, base_dir="data"):
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)

    def get_path(self, filename):
        path = (self.base_dir / filename).resolve()

        # Mencegah akses ke luar direktori utama
        if not path.is_relative_to(self.base_dir.resolve()):
            raise ValueError("Path file tidak diizinkan.")

        return path

    # 1. Membaca CSV
    def read_csv(self, filename):
        path = self.get_path(filename)

        with path.open("r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                raise ValueError("Header CSV tidak ditemukan.")

            return list(reader)

    # 2. Menulis CSV
    def write_csv(self, filename, data, fieldnames=None):
        path = self.get_path(filename)

        if fieldnames is None:
            if not data:
                raise ValueError("Fieldnames wajib untuk data kosong.")

            fieldnames = list(data[0].keys())

        if not fieldnames:
            raise ValueError("Fieldnames tidak boleh kosong.")

        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(
                file, fieldnames=fieldnames, extrasaction="raise"
            )

            writer.writeheader()
            writer.writerows(data)

    # 3. Membaca JSON
    def read_json(self, filename):
        path = self.get_path(filename)

        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    # 4. Menulis JSON
    def write_json(self, filename, data):
        path = self.get_path(filename)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    # 5. Membuat backup
    def backup(self, filename, backup_filename=None):
        source = self.get_path(filename)

        if not source.is_file():
            raise FileNotFoundError(source)

        if backup_filename is None:
            backup_filename = filename + ".bak"

        destination = self.get_path(backup_filename)
        destination.parent.mkdir(parents=True, exist_ok=True)

        if source == destination:
            raise ValueError("File sumber dan backup tidak boleh sama.")

        shutil.copy2(source, destination)

        print(f"Backup berhasil: {destination}")

        return destination

    # 6. Restore backup
    def restore(self, filename, backup_filename=None):
        destination = self.get_path(filename)

        if backup_filename is None:
            backup_filename = filename + ".bak"

        source = self.get_path(backup_filename)

        if not source.is_file():
            raise FileNotFoundError(source)

        if source == destination:
            raise ValueError("File sumber dan tujuan tidak boleh sama.")

        destination.parent.mkdir(parents=True, exist_ok=True)

        shutil.copy2(source, destination)

        print(f"Restore berhasil: {destination}")


# ==================================
# IMPLEMENTASI FILEMANAGER
# ==================================

fm = FileManager("data")

try:
    # Menulis CSV
    mahasiswa = [
        {"NIM": "23001", "Nama": "Budi", "Jurusan": "Sistem Informasi"},
        {"NIM": "23002", "Nama": "Siti", "Jurusan": "Informatika"},
    ]

    fm.write_csv("mahasiswa.csv", mahasiswa)

    # Membaca CSV
    data_csv = fm.read_csv("mahasiswa.csv")
    print("Data CSV:", data_csv)

    # Menulis JSON
    fm.write_json("mahasiswa.json", data_csv)

    # Membaca JSON
    data_json = fm.read_json("mahasiswa.json")
    print("Data JSON:", data_json)

    # Membuat backup
    fm.backup("mahasiswa.json")

    # Restore backup
    fm.restore("mahasiswa.json")

except (
    FileNotFoundError,
    PermissionError,
    OSError,
    ValueError,
    csv.Error,
    json.JSONDecodeError,
) as error:
    print(f"Terjadi kesalahan: {error}")
