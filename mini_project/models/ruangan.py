"""Data Ruangan (berbentuk dictionary)."""


def buat_ruangan(nama, deskripsi):
    return {
        "nama": nama,
        "deskripsi": deskripsi,
        "daftar_item": [],  # ARRAY LIST: item di ruangan
        "pintu": {},        # DICTIONARY: {nama ruangan tujuan: ruangan}
    }


def tambah_item(ruangan, item):
    ruangan["daftar_item"].append(item)


def hapus_item(ruangan, item):
    ruangan["daftar_item"].remove(item)


def hubungkan(ruangan, ruangan_lain):
    """Hubungkan dua ruangan dua arah."""
    ruangan["pintu"][ruangan_lain["nama"]] = ruangan_lain
    ruangan_lain["pintu"][ruangan["nama"]] = ruangan
