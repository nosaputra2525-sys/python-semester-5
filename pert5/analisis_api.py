
import requests
import json


def ambil_data_api():
    url = "https://jsonplaceholder.typicode.com/posts"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print("Gagal mengambil data:", error)
        return []


def analisis_data(data):
    hasil = []

    for item in data:
        hasil.append({
            "id": item["id"],
            "judul": item["title"],
            "panjang_judul": len(item["title"])
        })

    hasil = [
        item for item in hasil
        if item["panjang_judul"] > 50
    ]

    hasil.sort(
        key=lambda item: item["panjang_judul"],
        reverse=True
    )

    return hasil


def simpan_json(data, nama_file):
    with open(nama_file, "w", encoding="utf-8") as file:
        json.dump(data[:10], file, indent=4, ensure_ascii=False)


data = ambil_data_api()

if data:
    hasil = analisis_data(data)
    simpan_json(hasil, "hasil_analisis.json")

    print("Total data API:", len(data))
    print("Judul lebih dari 50 karakter:", len(hasil))
    print("Hasil analisis disimpan ke hasil_analisis.json")

    print("\nTiga data teratas:")
    for item in hasil[:3]:
        print(item)
else:
    print("Tidak ada data yang berhasil diproses.")
