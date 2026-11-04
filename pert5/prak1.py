
import statistics


def hitung_statistik(data):
    if not data:
        return "Data tidak boleh kosong"

    hasil = {
        "rata_rata": statistics.mean(data),
        "median": statistics.median(data),
        "modus": statistics.multimode(data),
        "rentang": max(data) - min(data),
        "simpangan_baku": statistics.pstdev(data)
    }

    return hasil


nilai = [60, 70, 80, 90, 100]

hasil = hitung_statistik(nilai)

print("Data nilai:", nilai)
print("Hasil statistik:")

if isinstance(hasil, dict):
    for nama, angka in hasil.items():
        print(f"{nama}: {angka}")
else:
    print(hasil)
