from structures.graph import can_enter


def buat_win_condition(rumah):
    """Kondisi menang. Nota & password pintu keluar dicek lewat Graph."""
    return {"rumah": rumah}


# Memeriksa nota & password pintu keluar (alasan gagal dicetak oleh Graph)
def cek_password(win, password, inventory):

    if not can_enter(win["rumah"], "Keluar", inventory, password):
        return False

    print("\n==============================")
    print("SELAMAT! KAMU BERHASIL KELUAR!")
    print("==============================")

    return True
