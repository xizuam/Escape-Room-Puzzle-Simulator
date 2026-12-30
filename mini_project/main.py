"""Escape Room Puzzle Simulator (CLI) - menu utama."""
import importlib
import os
import sys

from services import project_service as ps
from structures.linked_list import tampilkan_riwayat

GARIS = "=" * 56


def bersihkan():
    """Hapus layar supaya tampilan sebelumnya tidak menumpuk (dilewati kalau output bukan terminal)."""
    if sys.stdout.isatty():
        os.system("cls" if os.name == "nt" else "clear")


def jeda():
    input("\nTekan Enter untuk lanjut...")


def baca_tombol(pesan):
    """Baca satu tombol tanpa perlu Enter (pakai input biasa kalau bukan terminal)."""
    if not sys.stdin.isatty():
        return input(pesan).strip()
    print(pesan, end="", flush=True)
    tombol = "\n"
    while tombol in ("\r", "\n"):  # Enter diabaikan
        if os.name == "nt":
            import msvcrt
            tombol = msvcrt.getwch()
            if tombol in ("\x00", "\xe0"):  # tombol panah / F1 dkk.
                msvcrt.getwch()
                tombol = "\n"
        else:
            import termios
            import tty
            fd = sys.stdin.fileno()
            lama = termios.tcgetattr(fd)
            try:
                tty.setcbreak(fd)
                tombol = os.read(fd, 32).decode(errors="ignore")[:1]
            finally:
                termios.tcsetattr(fd, termios.TCSADRAIN, lama)
    if tombol == "\x03":
        raise KeyboardInterrupt
    if tombol in ("\x04", "\x1a"):
        raise EOFError
    print(tombol if tombol.isprintable() else "")
    return tombol.strip()


def menu_awal(sudah_mulai):
    bersihkan()
    print(GARIS)
    print("|" + " " * 54 + "|")
    print("|" + "ESCAPE ROOM PUZZLE SIMULATOR".center(54) + "|")
    print("|" + "TERJEBAK DI RUMAH TERBANGKALAI".center(54) + "|")
    print("|" + " " * 54 + "|")
    print(GARIS)
    print("  Anda terjebak di rumah terbengkalai. Cari jalan keluar!")
    print("\n  Cara bermain:")
    print("  1. Jelajahi ruangan (menu Pindah ke Ruangan Lain).")
    print("  2. Ambil barang (menu Lihat Sekitar Ruangan Ini).")
    print("  3. Pakai barang untuk membuka yang terkunci.")
    print("  4. Temukan Nota 1 dan Nota 2.")
    print("  5. Masukkan kode 6 digit di Ruang Tamu.")
    print("\n  Bingung? Buka menu Lihat Hint.")
    print("\n" + "-" * 56)
    print("  [1] " + ("Lanjutkan Permainan" if sudah_mulai else "Mulai Permainan"))
    if sudah_mulai:
        print("  [2] Ulang dari Awal")
    print("  [0] Keluar")
    print("-" * 56)
    return baca_tombol("Pilih menu: ")


def menu_utama():
    bersihkan()
    print(GARIS)
    print(f"ANDA BERADA DI : {ps.ruangan_sekarang['nama']}")
    print(GARIS)
    print("1. Lihat Sekitar Ruangan Ini (Dictionary)")
    print("2. Buka Inventaris (List)")
    print("3. Lihat Peta (Dictionary)")
    print("4. Pindah ke Ruangan Lain (Graph)")
    print("5. Lihat Jurnal Riwayat (Linked List)")
    print("6. Lihat Hint (Queue)")
    print("7. Cari Jalur ke Ruangan (BFS)")
    print("0. Kembali ke Menu")
    return baca_tombol("Pilih menu: ")


def pilih_nomor(judul, daftar, tampil, objek):
    """Tampilkan daftar bernomor, kembalikan pilihan (None kalau kembali/tidak valid)."""
    print(f"\n--- {judul} ---")
    for i, x in enumerate(daftar, 1):
        print(f"{i}. {tampil(x)}")
    print("0. Kembali")
    pilih = baca_tombol(f"Pilih nomor {objek} (1-{len(daftar)} / 0): ")
    if pilih == "0":
        return None
    if pilih.isdigit() and 1 <= int(pilih) <= len(daftar):
        return daftar[int(pilih) - 1]
    print(f"--> Nomor {objek} tidak valid!")
    jeda()
    return None


def menu_pindah():
    bersihkan()
    ps.tampilkan_peta(ps.ruangan_sekarang["nama"])
    daftar = ps.daftar_tujuan()
    print("\n--- PILIH RUANGAN TUJUAN (Graph) ---")
    for i, n in enumerate(daftar, 1):
        status = " [TERKUNCI]" if ps.terkunci(n) else ""
        print(f"{i}. {n}{status}")
    print("9. Kembali ke Ruangan Sebelumnya (Stack)")
    print("0. Kembali")
    pilih = baca_tombol(f"Pilih nomor ruangan (1-{len(daftar)} / 9 / 0): ")
    if pilih == "0":
        return
    if pilih == "9":
        ps.kembali_ruangan()
    elif pilih.isdigit() and 1 <= int(pilih) <= len(daftar):
        ps.pindah_ruangan(daftar[int(pilih) - 1])
    else:
        print("--> Nomor ruangan tidak valid!")
    jeda()


def menu_lihat_ruangan():
    bersihkan()
    ps.tampilkan_ruangan()
    if ps.ruangan_sekarang["nama"] == "Ruang Tamu":
        print("\n1. Buka Pintu Keluar (Graph)")
        print("2. Nanti dulu")
        pilih = baca_tombol("Pilih (1-2): ")
        if pilih == "1":
            return menu_keluar()
        if pilih != "2":
            print("Pilihan tidak valid.")
            jeda()
        return False
    items = [i for i in ps.ruangan_sekarang["daftar_item"] if i["bisa_diambil"]]
    if not items:
        jeda()
        return False
    print("\n1. Ambil barangnya (List)")
    print("2. Nanti dulu")
    pilih = baca_tombol("Pilih (1-2): ")
    if pilih == "1":
        ps.ambil_item(items[0])
        jeda()
    elif pilih != "2":
        print("Pilihan tidak valid.")
        jeda()
    return False


def menu_jalur():
    daftar = [n for n in ps.rooms if n != ps.ruangan_sekarang["nama"]]
    bersihkan()
    tujuan = pilih_nomor("CARI JALUR KE (BFS)", daftar, str, "ruangan")
    if tujuan:
        ps.cari_jalur(tujuan)
        jeda()


def menu_keluar():
    """Return True kalau pemain menang."""
    kode = input("Masukkan 6 digit kode pintu keluar (0 untuk kembali): ").strip()
    if kode == "0":
        return False
    if not (kode.isascii() and kode.isdigit() and len(kode) == 6):
        print("--> Kode harus berupa 6 digit angka!")
        jeda()
        return False
    if not ps.buka_pintu_keluar(kode):
        jeda()
        return False
    tampilkan_riwayat(ps.riwayat)
    return True


def main_game(lanjut):
    """Return True kalau pemain menang, False kalau kembali ke menu awal."""
    if not lanjut:
        bersihkan()
        print("Anda terbangun di sebuah kamar.")
        jeda()
    while True:
        pilihan = menu_utama()
        if pilihan == "1":
            if menu_lihat_ruangan():
                return True
        elif pilihan == "2":
            ps.tampilkan_inventaris()
            jeda()
        elif pilihan == "3":
            ps.tampilkan_peta()
            jeda()
        elif pilihan == "4":
            menu_pindah()
        elif pilihan == "5":
            tampilkan_riwayat(ps.riwayat)
            jeda()
        elif pilihan == "6":
            ps.tampilkan_hint()
            jeda()
        elif pilihan == "7":
            menu_jalur()
        elif pilihan == "0":
            return False
        else:
            print("Pilihan tidak valid.")
            jeda()


def main():
    sudah_mulai = False
    while True:
        pilihan = menu_awal(sudah_mulai)
        if pilihan == "1":
            if main_game(sudah_mulai):
                break
            sudah_mulai = True
        elif pilihan == "2" and sudah_mulai:
            importlib.reload(ps)  # muat ulang data game: barang, inventaris, riwayat, posisi
            if main_game(False):
                break
        elif pilihan == "0":
            print("Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid.")
            jeda()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nPermainan dihentikan. Sampai jumpa!")
