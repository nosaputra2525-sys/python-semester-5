
def validasi_data(data, schema, *args, **kwargs):
    errors = []

    required_fields = kwargs.get("required_fields", [])
    allow_extra = kwargs.get("allow_extra", False)

    for field in required_fields:
        if field not in data:
            errors.append(f"Field '{field}' wajib diisi")

    for field, value in data.items():
        if field not in schema:
            if not allow_extra:
                errors.append(f"Field '{field}' tidak dikenal")
            continue

        expected_type = schema[field]

        if not isinstance(value, expected_type):
            errors.append(
                f"Field '{field}' harus bertipe "
                f"{expected_type.__name__}"
            )

    for arg in args:
        print("Parameter tambahan:", arg)

    return len(errors) == 0, errors


data_mahasiswa = {
    "nama": "Oja",
    "umur": "dua puluh"
}

schema_mahasiswa = {
    "nama": str,
    "umur": int
}

valid, errors = validasi_data(
    data_mahasiswa,
    schema_mahasiswa,
    "Pemeriksaan mahasiswa",
    required_fields=["nama", "umur"]
)

print("Data valid:", valid)
print("Kesalahan:", errors)
