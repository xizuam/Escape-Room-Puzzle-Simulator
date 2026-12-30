"""Data Item (berbentuk dictionary)."""


def buat_item(nama, deskripsi, bisa_diambil=True, syarat=None):
    return {
        "nama": nama,
        "deskripsi": deskripsi,
        "bisa_diambil": bisa_diambil,
        "syarat": syarat,  # nama item yang dibutuhkan untuk mengambil item ini
    }


def teks_item(item):
    return f"{item['nama']} - {item['deskripsi']}"
