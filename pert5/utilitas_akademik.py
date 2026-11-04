
def hitung_ipk(nilai):
    if not nilai:
        return 0

    return sum(nilai) / len(nilai)


def konversi_nilai_huruf(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"


def generate_transkrip(mahasiswa, nilai):
    ipk = hitung_ipk(nilai)

    return {
        "nama": mahasiswa,
        "nilai": nilai,
        "ipk": round(ipk, 2)
    }

