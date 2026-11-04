from sistem_informasi.service.mahasiswa_service import (
    tambah_mahasiswa,
    tampilkan_semua,
)
from sistem_informasi.utils.format_data import tampilkan_data

print(tambah_mahasiswa("Oja", "20241320025", "Sistem Informasi"))
print(tambah_mahasiswa("Budi", "20241320026", "Informatika"))

data = tampilkan_semua()
tampilkan_data(data)
