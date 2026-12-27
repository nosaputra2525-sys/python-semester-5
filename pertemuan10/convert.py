import csv
import json
from pathlib import Path


def convert_csv_to_json(file_csv, file_json):
    path_csv = Path(file_csv)
    path_json = Path(file_json)

    try:
        with path_csv.open("r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                raise ValueError("header csv not found")

            data = list(reader)

        with path_json.open("w", encoding="utf-8", newline="") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
        print("konvert csv json works")
        print(f"file save: {path_json}")

    except FileNotFoundError:
        print("file csv not found")
    except (ValueError, csv.Error) as error:
        print(f"Kesalahan CSV: {error}")


convert_csv_to_json("mahasiswa.csv", "mahasiswa.json")
