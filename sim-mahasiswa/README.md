# Sistem Informasi Mahasiswa (SIM)

Aplikasi console-based untuk mengelola data mahasiswa
pada Program Studi Sistem Informasi.

## Identitas
- Nama: Nosa Putra
- NIM: 20241320025
- Kelas: A-1 24

## Fitur
- Tambah data mahasiswa (NIM, nama, prodi, angkatan, IPK)
- Tampilkan seluruh data dalam tabel
- Cari mahasiswa berdasarkan NIM
- Hapus data mahasiswa
- Edit IPK mahasiswa (validasi 0.0-4.0)
- Validasi data input

## Prasyarat
- Python 3.10+
- pip

## Instalasi
git clone https://github.com/nosaputra2525-sys/sim-mahasiswa.git
cd sim-mahasiswa
python -m venv venv
venv\Scripts\activate        # Windows (Linux/macOS: source venv/bin/activate)
pip install -r requirements.txt


## Penggunaan
python -m src.main


## Pengujian
pytest tests/ -v


## Struktur Proyek
- src/models.py: Model data Mahasiswa
- src/main.py: Program utama dan menu
- tests/: Unit test

## Setup Checklist
- [✓] Python terinstal (versi: 3.14.7)
- [✓] Virtual environment dibuat & diaktivasi
- [✓] Paket terinstal via requirements.txt
- [✓] Program berjalan tanpa error
- [✓] Unit test lulus
- [✓] Repositori Git diinisiasi
- [✓] Push ke GitHub berhasil
- [✓] README.md lengkap