"""Subpackage service: operasi CRUD mahasiswa."""

from .mahasiswa_service import (
    ambil_mahasiswa,
    hapus_mahasiswa,
    semua_mahasiswa,
    tambah_mahasiswa,
    ubah_mahasiswa,
)

__all__ = [
    "tambah_mahasiswa",
    "ambil_mahasiswa",
    "semua_mahasiswa",
    "ubah_mahasiswa",
    "hapus_mahasiswa",
]
