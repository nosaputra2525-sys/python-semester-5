import json
from pathlib import Path


def update_config(nama_file):
    path = Path(nama_file)

    try:
        with path.open("r", encoding="utf-8") as file:
            config = json.load(file)

            # modif konfigurasi
            config["max_users"] = 200
            config["debug"] = False

            # save config
            with path.open("w", encoding="utf-8") as file:
                json.dump(config, file, indent=4, ensure_ascii=False)
            print("Config works")
    except FileNotFoundError:
        print("File config not found")
    except json.JSONDecodeError as error:
        print(f"Format JSON tidak valid: {error}")


update_config("configure.json")
