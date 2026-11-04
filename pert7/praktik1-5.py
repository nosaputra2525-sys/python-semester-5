"""Jawaban Soal Praktik 1-5: Modul Pemrograman Python (Program Studi Sistem Informasi).

Soal 6 (pre-commit) terdapat pada berkas .pre-commit-config.yaml.

Cara menjalankan:
    python praktik.py            -> menjalankan demonstrasi Soal 1, 2, 3, 5
    python praktik.py test       -> menjalankan unit test Soal 4
"""

import csv
import logging
import os
import sys
import tempfile
import unittest
from logging.handlers import RotatingFileHandler
from typing import Dict, List, Optional


# =============================================================================
# SOAL 1: Membaca CSV mahasiswa dengan exception handling lengkap
# =============================================================================
def baca_csv_mahasiswa(path: str) -> Optional[List[Dict[str, object]]]:
    """Membaca data mahasiswa (nim, nama, ipk) dari berkas CSV.

    Args:
        path: Lokasi berkas CSV.

    Returns:
        Daftar dict mahasiswa jika berhasil, None jika gagal.
    """
    f = None
    data: Optional[List[Dict[str, object]]] = None
    try:
        f = open(path, newline="", encoding="utf-8")
        reader = csv.DictReader(f, strict=True)
        data = []
        for baris in reader:
            data.append(
                {
                    "nim": baris["nim"].strip(),
                    "nama": baris["nama"].strip(),
                    "ipk": float(baris["ipk"]),  # dapat memicu ValueError
                }
            )
    except FileNotFoundError:
        print(f"[ERROR] Berkas '{path}' tidak ditemukan.")
        data = None
    except csv.Error as e:
        print(f"[ERROR] Format CSV tidak valid: {e}")
        data = None
    except ValueError as e:
        print(f"[ERROR] Nilai IPK tidak dapat dikonversi: {e}")
        data = None
    except KeyError as e:
        print(f"[ERROR] Kolom wajib tidak ada: {e}")
        data = None
    else:
        # Dijalankan hanya jika pembacaan berhasil
        jumlah = len(data)
        rata = sum(m["ipk"] for m in data) / jumlah if jumlah else 0.0
        print(f"[OK] {jumlah} mahasiswa dibaca. Rata-rata IPK = {rata:.2f}")
    finally:
        if f is not None:
            f.close()
            print("[INFO] Berkas ditutup.")
    return data


def demo_soal_1() -> None:
    """Demonstrasi Soal 1 dengan tiga skenario."""
    print("\n=== SOAL 1: CSV + Exception Handling ===")
    with tempfile.TemporaryDirectory() as tmp:
        valid = os.path.join(tmp, "valid.csv")
        with open(valid, "w", encoding="utf-8") as f:
            f.write(
                "nim,nama,ipk\n2021001234,Andi Pratama,3.50\n"
                "2021001235,Budi Santoso,3.20\n"
            )
        invalid = os.path.join(tmp, "invalid.csv")
        with open(invalid, "w", encoding="utf-8") as f:
            f.write("nim,nama,ipk\n2021001236,Citra,tiga koma lima\n")

        baca_csv_mahasiswa(valid)
        baca_csv_mahasiswa(invalid)
        baca_csv_mahasiswa(os.path.join(tmp, "tidak_ada.csv"))


# =============================================================================
# SOAL 2: Hierarki custom exception - Sistem Informasi Perpustakaan
# =============================================================================
class PerpustakaanError(Exception):
    """Base exception untuk seluruh error SI Perpustakaan."""


class BukuNotFoundError(PerpustakaanError):
    """Buku tidak ditemukan di katalog."""

    def __init__(self, kode_buku: str) -> None:
        self.kode_buku = kode_buku
        super().__init__(f"Buku '{kode_buku}' tidak ditemukan")


class BukuTidakTersediaError(PerpustakaanError):
    """Stok buku habis."""

    def __init__(self, judul: str) -> None:
        self.judul = judul
        super().__init__(f"Buku '{judul}' sedang tidak tersedia")


class AnggotaNotFoundError(PerpustakaanError):
    """Anggota tidak terdaftar."""

    def __init__(self, id_anggota: str) -> None:
        self.id_anggota = id_anggota
        super().__init__(f"Anggota '{id_anggota}' tidak terdaftar")


KATALOG = {
    "B001": {"judul": "Pemrograman Python", "stok": 2},
    "B002": {"judul": "Basis Data", "stok": 0},
}
ANGGOTA = {"A01": "Andi", "A02": "Budi"}


def pinjam_buku(id_anggota: str, kode_buku: str) -> str:
    """Memproses peminjaman buku.

    Raises:
        AnggotaNotFoundError: Anggota tidak terdaftar.
        BukuNotFoundError: Kode buku tidak ada di katalog.
        BukuTidakTersediaError: Stok buku nol.
    """
    if id_anggota not in ANGGOTA:
        raise AnggotaNotFoundError(id_anggota)
    if kode_buku not in KATALOG:
        raise BukuNotFoundError(kode_buku)
    buku = KATALOG[kode_buku]
    if buku["stok"] <= 0:
        raise BukuTidakTersediaError(buku["judul"])
    buku["stok"] -= 1
    return f"{ANGGOTA[id_anggota]} berhasil meminjam '{buku['judul']}'"


def demo_soal_2() -> None:
    """Demonstrasi penanganan setiap jenis exception perpustakaan."""
    print("\n=== SOAL 2: Custom Exception Perpustakaan ===")
    skenario = [
        ("A01", "B001"),
        ("A01", "B002"),
        ("A01", "B999"),
        ("A99", "B001"),
    ]
    for id_anggota, kode in skenario:
        try:
            print("[OK]", pinjam_buku(id_anggota, kode))
        except BukuNotFoundError as e:
            print("[BukuNotFound]", e)
        except BukuTidakTersediaError as e:
            print("[BukuTidakTersedia]", e)
        except AnggotaNotFoundError as e:
            print("[AnggotaNotFound]", e)
        except PerpustakaanError as e:  # penangkap umum (superclass)
            print("[PerpustakaanError]", e)


# =============================================================================
# SOAL 3: Konfigurasi logging (RotatingFileHandler + Console)
# =============================================================================
def konfigurasi_logger(
    nama: str = "si_app", file_log: str = "si_app.log"
) -> logging.Logger:
    """Membuat logger dengan dua handler.

    - File handler (rotasi 5 MB, 3 backup): level DEBUG ke atas
    - Console handler: level WARNING ke atas
    """
    logger = logging.getLogger(nama)
    logger.setLevel(logging.DEBUG)
    if logger.handlers:  # cegah handler ganda saat dipanggil ulang
        return logger

    fmt = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    file_handler = RotatingFileHandler(
        file_log, maxBytes=5 * 1024 * 1024, backupCount=3, encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(fmt)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.WARNING)
    console_handler.setFormatter(fmt)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    return logger


def demo_soal_3() -> None:
    """Menulis pesan pada lima level dan memverifikasi isi berkas log."""
    print("\n=== SOAL 3: Logging ===")
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "si_app.log")
        logger = konfigurasi_logger("si_demo", path)
        logger.debug("Query SQL: SELECT * FROM mahasiswa")
        logger.info("User admin berhasil login")
        logger.warning("Penggunaan memori mencapai 85%")
        logger.error("Gagal mengirim email notifikasi")
        logger.critical("Koneksi database utama terputus")
        for h in logger.handlers:
            h.flush()
        with open(path, encoding="utf-8") as f:
            isi = f.readlines()
        print(
            f"\n[Verifikasi] Berkas log berisi {len(isi)} baris "
            "(harapan: 5, semua level); konsol hanya menampilkan "
            "WARNING ke atas (3 baris di atas)."
        )
        for h in list(
            logger.handlers
        ):  # tutup handler agar berkas bisa dihapus
            h.close()
            logger.removeHandler(h)


# =============================================================================
# SOAL 4: Unit test - hitung_ipk, validasi_nim, konversi_nilai_huruf
# =============================================================================
def hitung_ipk(nilai_list: List[Dict[str, float]]) -> float:
    """Menghitung IPK = sum(bobot * sks) / sum(sks)."""
    if not nilai_list:
        return 0.0
    total_sks = sum(n["sks"] for n in nilai_list)
    if total_sks == 0:
        return 0.0
    return sum(n["bobot"] * n["sks"] for n in nilai_list) / total_sks


def validasi_nim(nim: str) -> bool:
    """NIM valid jika string berisi tepat 10 digit angka."""
    return isinstance(nim, str) and len(nim) == 10 and nim.isdigit()


def konversi_nilai_huruf(angka: float) -> str:
    """Mengonversi nilai angka 0-100 menjadi huruf mutu.

    Raises:
        TypeError: Jika angka bukan bilangan.
        ValueError: Jika angka di luar rentang 0-100.
    """
    if isinstance(angka, bool) or not isinstance(angka, (int, float)):
        raise TypeError("Nilai harus berupa bilangan")
    if not 0 <= angka <= 100:
        raise ValueError("Nilai harus berada pada rentang 0-100")
    batas = [
        (85, "A"),
        (80, "A-"),
        (75, "B+"),
        (70, "B"),
        (65, "B-"),
        (60, "C+"),
        (55, "C"),
        (40, "D"),
    ]
    for minimum, huruf in batas:
        if angka >= minimum:
            return huruf
    return "E"


class TestHitungIPK(unittest.TestCase):
    def test_normal(self):
        nilai = [
            {"bobot": 4.0, "sks": 3},
            {"bobot": 3.0, "sks": 2},
            {"bobot": 3.7, "sks": 3},
        ]
        # (12 + 6 + 11.1) / 8 = 3.6375
        self.assertAlmostEqual(hitung_ipk(nilai), 3.6375)

    def test_kosong(self):
        self.assertEqual(hitung_ipk([]), 0.0)

    def test_total_sks_nol(self):
        self.assertEqual(hitung_ipk([{"bobot": 4.0, "sks": 0}]), 0.0)

    def test_satu_mata_kuliah(self):
        self.assertAlmostEqual(hitung_ipk([{"bobot": 3.0, "sks": 2}]), 3.0)

    def test_kunci_hilang(self):
        with self.assertRaises(KeyError):
            hitung_ipk([{"bobot": 4.0}])


class TestValidasiNIM(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(validasi_nim("2021001234"))

    def test_terlalu_pendek(self):
        self.assertFalse(validasi_nim("202100123"))

    def test_terlalu_panjang(self):
        self.assertFalse(validasi_nim("20210012345"))

    def test_mengandung_huruf(self):
        self.assertFalse(validasi_nim("2021AB1234"))

    def test_string_kosong(self):
        self.assertFalse(validasi_nim(""))

    def test_bukan_string(self):
        self.assertFalse(validasi_nim(2021001234))


class TestKonversiNilaiHuruf(unittest.TestCase):
    def test_happy_path(self):
        kasus = {
            100: "A",
            85: "A",
            80: "A-",
            75: "B+",
            70: "B",
            65: "B-",
            60: "C+",
            55: "C",
            40: "D",
            0: "E",
        }
        for angka, huruf in kasus.items():
            with self.subTest(angka=angka):
                self.assertEqual(konversi_nilai_huruf(angka), huruf)

    def test_batas_bawah_kategori(self):
        self.assertEqual(konversi_nilai_huruf(84.99), "A-")
        self.assertEqual(konversi_nilai_huruf(39.99), "E")

    def test_di_luar_rentang(self):
        for angka in (-1, 100.1):
            with self.subTest(angka=angka):
                with self.assertRaises(ValueError):
                    konversi_nilai_huruf(angka)

    def test_tipe_salah(self):
        for nilai in ("80", None, True):
            with self.subTest(nilai=nilai):
                with self.assertRaises(TypeError):
                    konversi_nilai_huruf(nilai)


# =============================================================================
# SOAL 5: Code smell -> refactoring
# =============================================================================
# ---- SEBELUM (mengandung 5 code smell) --------------------------------------
def proses(d):  # Smell: nama tidak bermakna, tanpa docstring/type hints
    # Smell 1 - Long Method: validasi, hitung, dan cetak digabung dalam satu fungsi
    hasil = []
    for m in d:
        if m:
            if m.get("nim"):
                if m.get("nilai"):  # Smell 2 - Deep Nesting
                    t = 0
                    for n in m["nilai"]:
                        t = t + n
                    r = t / len(m["nilai"])
                    if r >= 85:  # Smell 3 - Magic Number
                        h = "A"
                    elif r >= 70:
                        h = "B"
                    else:
                        h = "C"
                    # Smell 4 - Duplicate Code: logika validasi NIM disalin
                    if len(m["nim"]) != 10 or not m["nim"].isdigit():
                        h = "NIM tidak valid"
                    hasil.append((m["nim"], r, h))
    return hasil


def proses_lama_tidak_dipakai(d):  # Smell 5 - Dead Code
    return d


# ---- SESUDAH (hasil refactoring) --------------------------------------------
BATAS_NILAI_A = 85
BATAS_NILAI_B = 70


def rata_rata(nilai: List[float]) -> float:
    """Menghitung rata-rata daftar nilai."""
    return sum(nilai) / len(nilai)


def tentukan_huruf(rata: float) -> str:
    """Menentukan huruf mutu dari rata-rata (Replace Magic Number)."""
    if rata >= BATAS_NILAI_A:
        return "A"
    if rata >= BATAS_NILAI_B:
        return "B"
    return "C"


def nim_valid(nim: str) -> bool:
    """Validasi NIM terpusat (DRY)."""
    return len(nim) == 10 and nim.isdigit()


def proses_mahasiswa(mhs: Optional[dict]) -> Optional[tuple]:
    """Memproses satu mahasiswa; None jika data tidak lengkap (Guard Clause)."""
    if not mhs:
        return None
    if not mhs.get("nim") or not mhs.get("nilai"):
        return None
    rata = rata_rata(mhs["nilai"])
    huruf = (
        tentukan_huruf(rata) if nim_valid(mhs["nim"]) else "NIM tidak valid"
    )
    return (mhs["nim"], rata, huruf)


def proses_semua(daftar: List[Optional[dict]]) -> List[tuple]:
    """Memproses seluruh daftar mahasiswa, melewati data tidak lengkap."""
    hasil = (proses_mahasiswa(m) for m in daftar)
    return [h for h in hasil if h is not None]


def demo_soal_5() -> None:
    """Memastikan perilaku kode sebelum dan sesudah refactoring identik."""
    print("\n=== SOAL 5: Refactoring Code Smell ===")
    data = [
        {"nim": "2021001234", "nilai": [90, 88]},
        {"nim": "2021001235", "nilai": [72, 70]},
        {"nim": "ABC", "nilai": [60, 50]},
        {"nim": "2021001236"},
        None,
    ]
    sebelum, sesudah = proses(data), proses_semua(data)
    print("Sebelum:", sebelum)
    print("Sesudah:", sesudah)
    print("Perilaku identik:", sebelum == sesudah)


# =============================================================================
def main() -> None:
    """Titik masuk program."""
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        unittest.main(argv=[sys.argv[0]], verbosity=2)
        return
    demo_soal_1()
    demo_soal_2()
    demo_soal_3()
    demo_soal_5()


if __name__ == "__main__":
    main()
