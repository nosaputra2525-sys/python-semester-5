
from sistem_informasi.model.mahasiswa import Mahasiswa

data_mahasiswa = {}


def tambah_mahasiswa(nama, nim, jurusan):
    if nim in data_mahasiswa:
        return "NIM sudah terdaftar"

    mahasiswa = Mahasiswa(nama, nim, jurusan)
    data_mahasiswa[nim] = mahasiswa

    return "Mahasiswa berhasil ditambahkan"


def tampilkan_semua():
    return [
        mahasiswa.tampilkan_info()
        for mahasiswa in data_mahasiswa.values()
    ]
