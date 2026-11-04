
def tampilkan_data(data):
    if not data:
        print("Belum ada data mahasiswa")
        return

    for nomor, mahasiswa in enumerate(data, start=1):
        print(f"\nMahasiswa ke-{nomor}")
        print("Nama:", mahasiswa["nama"])
        print("NIM:", mahasiswa["nim"])
        print("Jurusan:", mahasiswa["jurusan"])
