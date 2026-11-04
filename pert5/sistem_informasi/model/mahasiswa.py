
class Mahasiswa:
    def __init__(self, nama, nim, jurusan):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan

    def tampilkan_info(self):
        return {
            "nama": self.nama,
            "nim": self.nim,
            "jurusan": self.jurusan
        }
