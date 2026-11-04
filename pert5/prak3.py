
from utilitas_akademik import (
    hitung_ipk,
    konversi_nilai_huruf,
    generate_transkrip
)

nama = "Oja"
nilai = [85, 90, 80, 75]

print("Nama:", nama)
print("Nilai:", nilai)
print("Rata-rata:", hitung_ipk(nilai))
print("Nilai huruf:", konversi_nilai_huruf(85))

transkrip = generate_transkrip(nama, nilai)

print("Transkrip:", transkrip)
